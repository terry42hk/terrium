#!/bin/sh
# Dry-run self-test. Needs no real URL and no real token. Sends nothing anywhere:
# the one live-mode check points at a .invalid name, which can never resolve.
# Everything happens in a fresh temp folder that is deleted at the end.
#   sh tests/dry-run.sh        -> prints each check, exits 0 if all pass
set -u
HERE="$(cd "$(dirname "$0")/.." && pwd)"
BIN="$HERE/bin"
SB="$(mktemp -d "${TMPDIR:-/tmp}/event-messager-test.XXXXXX")"
trap 'rm -rf "$SB"' EXIT
export STATUS_NOTIFY_HOME="$SB"
export STATUS_NOTIFY_ENV_FILE="$SB/no-such-env-file"
export STATUS_NOTIFY_MACHINE="test-box"
unset STATUS_NOTIFY_FAKE
mkdir -p "$SB/results"

PASS=0; FAIL=0
OUT="$SB/.out"
run() { "$@" > "$OUT" 2>&1; RC=$?; }
check() { # check <label> <expected exit> <grep pattern>
  if [ "$RC" = "$2" ] && grep -q -- "$3" "$OUT"; then
    PASS=$((PASS+1)); echo "ok   $1"
  else
    FAIL=$((FAIL+1)); echo "FAIL $1 (exit $RC, wanted $2 and /$3/)"; sed 's/^/     | /' "$OUT"
  fi
}

echo "## 1. Plain dry run: prints what it would send, sends nothing"
run "$BIN/dispatch" job-a 60;                        check "dispatch records a job"      0 "DISPATCHED job-a"
printf 'STATUS: done\nsummary\n' > "$SB/results/job-a.md"
run "$BIN/ring" "$SB/results/job-a.md";              check "ring prints the payload"     0 'DRY-RUN would POST: {"job": "job-a", "status": "done"'
grep -q '"machine": "test-box"' "$OUT" && { PASS=$((PASS+1)); echo "ok   machine label comes from STATUS_NOTIFY_MACHINE"; } || { FAIL=$((FAIL+1)); echo "FAIL machine label"; }
[ ! -f "$SB/notified" ] && { PASS=$((PASS+1)); echo "ok   dry run records nothing as notified"; } || { FAIL=$((FAIL+1)); echo "FAIL dry run wrote notified"; }
printf 'STATUS: DONE\n' > "$SB/results/job-b.md"
run "$BIN/ring" "$SB/results/job-b.md";              check "bad first line -> bad-format" 0 '"status": "bad-format"'
printf 'STATUS: do' > "$SB/results/job-c.md.tmp"
run "$BIN/ring" "$SB/results/job-c.md.tmp";          check "half-written .tmp is skipped" 2 "SKIP:"
printf 'STATUS: done\n' > "$SB/outside.md"
run "$BIN/ring" "$SB/outside.md";                    check "file outside results/ refused" 2 "only files directly in"
printf 'job-late\t2020-01-01T09:00:00+00:00\t2020-01-01T10:00:00+00:00\topen\n' >> "$SB/dispatch-log"
run "$BIN/overdue";                                  check "overdue lists a late job"    0 "OVERDUE: job-late"
run "$BIN/overdue" --notify;                         check "overdue --notify dry run"    0 '"status": "no-reply"'

echo "## 2. --send guard: refuses without a usable env file"
run "$BIN/ring" --send "$SB/results/job-a.md";       check "no env file -> exit 3"       3 "cannot read the env file"
printf 'STATUS_NOTIFY_URL=http://receiver.example.invalid/x\nSTATUS_NOTIFY_TOKEN=dummy\n' > "$SB/test.env"
run env STATUS_NOTIFY_ENV_FILE="$SB/test.env" "$BIN/ring" --send "$SB/results/job-a.md"
check "http:// URL refused"         3 "must start with https://"
run env STATUS_NOTIFY_MACHINE="bad name!" "$BIN/ring" "$SB/results/job-a.md"
check "bad machine label refused"   2 "STATUS_NOTIFY_MACHINE must be"

echo "## 3. Simulated receiver (no network): dedupe, failure, retry"
run env STATUS_NOTIFY_FAKE=ok "$BIN/ring" "$SB/results/job-a.md"
check "fake mode refused outside a sandbox" 2 "needs a .sandbox file"
touch "$SB/.sandbox"
export STATUS_NOTIFY_FAKE=ok
run "$BIN/ring" "$SB/results/job-a.md";              check "simulated 200"               0 "FAKE POST (simulated 200)"
run "$BIN/ring" "$SB/results/job-a.md";              check "same file again -> no resend" 0 "ALREADY NOTIFIED"
export STATUS_NOTIFY_FAKE=fail
printf 'STATUS: blocked\n' > "$SB/results/job-d.md"
run "$BIN/ring" "$SB/results/job-d.md";              check "send failure kept in pending" 1 "kept as pending/"
export STATUS_NOTIFY_FAKE=ok
run "$BIN/ring" "$SB/results/job-d.md";              check "retry when receiver is back" 0 "RETRY ok"
run "$BIN/overdue" --notify;                         check "no-reply sent once"          0 "FAKE POST (simulated 200).*no-reply"
run "$BIN/overdue" --notify;                         check "no-reply not repeated"       0 "OVERDUE: none"
unset STATUS_NOTIFY_FAKE

echo "## 4. Secrets never leak (fake URL and token, network call forced to fail)"
printf 'STATUS_NOTIFY_URL=https://receiver.example.invalid/hook-SECRETPATH\nSTATUS_NOTIFY_TOKEN=dummy-token-XYZ\n' > "$SB/leak.env"
rm -f "$SB/.sandbox"
printf 'STATUS: failed\n' > "$SB/results/job-e.md"
run env STATUS_NOTIFY_ENV_FILE="$SB/leak.env" "$BIN/ring" --send "$SB/results/job-e.md"
check "unreachable receiver -> pending" 1 "SEND FAILED"
if cat "$OUT" "$SB/ring.log" "$SB"/pending/*.json 2>/dev/null | grep -qE "SECRETPATH|dummy-token-XYZ|example\.invalid"; then
  FAIL=$((FAIL+1)); echo "FAIL URL or token leaked into output, ring.log or pending/"
else
  PASS=$((PASS+1)); echo "ok   URL and token absent from output, ring.log and pending/"
fi

echo
echo "passed $PASS, failed $FAIL"
[ "$FAIL" = 0 ]

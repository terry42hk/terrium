#!/usr/bin/env python3
"""Event Messager: a job "rings a bell" when it finishes.

No daemon, no scheduler. A worker job runs `ring <result-file>` as its last step.
Whoever sends jobs out (the dispatcher) runs `dispatch` before sending one,
and `overdue` now and then to catch jobs that never reported back.

Default is DRY RUN: print what would be sent, send nothing.
A real send needs BOTH the --send flag AND two keys in the env file:
    STATUS_NOTIFY_URL=https://...      (your receiver's webhook URL)
    STATUS_NOTIFY_TOKEN=...            (sent as Authorization: Bearer ...)
URL and token are never printed, logged or put in pending files.

Payload (exactly four fields): {"job", "status", "time", "machine"}
status is one of: done needs-human blocked failed bad-format no-reply

Settings (environment variables):
    STATUS_NOTIFY_HOME      data folder (default: $XDG_STATE_HOME/event-messager,
                            or ~/.local/state/event-messager)
    STATUS_NOTIFY_ENV_FILE  env file with the two keys (default: <data folder>/.env)
    STATUS_NOTIFY_MACHINE   short label for this machine (default: unnamed)

Files in the data folder (keep them out of git):
    results/<job>.md   result files; line 1 = STATUS: <state>
    dispatch-log       TSV: job, start, deadline, state(open|notified|no-reply)
    notified           TSV: job, status, mtime_ns, sha256, sent_at  (only after 2xx)
    pending/*.json     payloads that failed to send; retried on next ring/overdue
    ring.log           one line per action, capped in size
Test-only: STATUS_NOTIFY_FAKE=ok|fail replaces the network with a simulated
reply. It is refused unless the data folder holds a file named .sandbox.
"""
import argparse
import datetime as dt
import fcntl
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

VALID = ("done", "needs-human", "blocked", "failed")
JOB_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,79}$")
LOG_CAP = 200 * 1024
PENDING_WARN = 3      # this many unsent payloads -> warn: tell the owner by another route
PENDING_PER_RUN = 10  # resend at most this many per run
HTTP_TIMEOUT = 10


MACHINE_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,39}$")


def home():
    h = os.environ.get("STATUS_NOTIFY_HOME")
    if not h:
        base = os.environ.get("XDG_STATE_HOME") or os.path.join(os.path.expanduser("~"), ".local", "state")
        h = os.path.join(base, "event-messager")
    return os.path.realpath(os.path.expanduser(h))


def env_file():
    f = os.environ.get("STATUS_NOTIFY_ENV_FILE")
    return os.path.expanduser(f) if f else p(".env")


def is_sandbox():
    return os.path.isfile(p(".sandbox"))


def p(*parts):
    return os.path.join(home(), *parts)


def die(msg, code=2):
    print("ring: " + msg, file=sys.stderr)
    sys.exit(code)


def now_iso():
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def parse_iso(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%S%z")


def machine():
    m = os.environ.get("STATUS_NOTIFY_MACHINE", "unnamed")
    if not MACHINE_RE.match(m):
        die("STATUS_NOTIFY_MACHINE must be letters, digits, . _ - (max 40)")
    return m


class Lock:
    def __enter__(self):
        os.makedirs(home(), exist_ok=True)
        self.f = open(p(".lock"), "a")
        fcntl.flock(self.f, fcntl.LOCK_EX)
        return self

    def __exit__(self, *a):
        fcntl.flock(self.f, fcntl.LOCK_UN)
        self.f.close()


def log(line):
    path = p("ring.log")
    try:
        if os.path.exists(path) and os.path.getsize(path) > LOG_CAP:
            with open(path, "rb") as f:
                f.seek(-LOG_CAP // 2, os.SEEK_END)
                keep = f.read()
            atomic_write(path, keep.split(b"\n", 1)[-1].decode("utf-8", "replace"))
        with open(path, "a") as f:
            f.write("%s %s\n" % (now_iso(), line))
    except OSError:
        pass


def atomic_write(path, text):
    tmp = path + ".tmp-%d" % os.getpid()
    with open(tmp, "w") as f:
        f.write(text)
    os.replace(tmp, path)


def read_tsv(path):
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return [l.rstrip("\n").split("\t") for l in f if l.strip() and not l.startswith("#")]


def write_tsv(path, rows, header):
    atomic_write(path, header + "\n" + "".join("\t".join(r) + "\n" for r in rows))


DISPATCH_HDR = "# job\tstart\tdeadline\tstate"
NOTIFIED_HDR = "# job\tstatus\tmtime_ns\tsha256\tsent_at"


def set_dispatch_state(job, state):
    rows = read_tsv(p("dispatch-log"))
    hit = False
    for r in rows:
        if r[0] == job:
            r[3] = state
            hit = True
    if hit:
        write_tsv(p("dispatch-log"), rows, DISPATCH_HDR)
    return hit


# ---------- sending ----------

def load_env():
    """Read only the two keys. Values never leave this function's caller."""
    vals = {}
    try:
        with open(env_file()) as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                k = k.strip()
                if k.startswith("export "):
                    k = k[7:].strip()
                if k in ("STATUS_NOTIFY_URL", "STATUS_NOTIFY_TOKEN"):
                    vals[k] = v.strip().strip('"').strip("'")
    except OSError:
        return None
    return vals


class Sender:
    """mode: dry | fake-ok | fake-fail | live"""

    def __init__(self, send_flag):
        fake = os.environ.get("STATUS_NOTIFY_FAKE")
        if fake and not is_sandbox():
            die("STATUS_NOTIFY_FAKE is test-only: the data folder needs a .sandbox file; nothing sent")
        if fake in ("ok", "fail"):
            self.mode = "fake-" + fake
        elif send_flag:
            env = load_env()
            if env is None:
                die("--send given but cannot read the env file; nothing sent", 3)
            url, tok = env.get("STATUS_NOTIFY_URL", ""), env.get("STATUS_NOTIFY_TOKEN", "")
            if not url or not tok:
                die("--send given but STATUS_NOTIFY_URL / STATUS_NOTIFY_TOKEN missing in the env file; nothing sent", 3)
            if not url.startswith("https://"):
                die("STATUS_NOTIFY_URL must start with https://; nothing sent", 3)
            self._url, self._tok = url, tok
            self.mode = "live"
        else:
            self.mode = "dry"

    def send(self, payload):
        """Return (acked: bool, note: str). note never contains URL or token."""
        body = json.dumps(payload, ensure_ascii=False)
        if self.mode == "dry":
            print("DRY-RUN would POST: " + body)
            return False, "dry-run"
        if self.mode == "fake-ok":
            print("FAKE POST (simulated 200): " + body)
            return True, "fake 200"
        if self.mode == "fake-fail":
            print("FAKE POST (simulated failure): " + body)
            return False, "fake failure"
        req = urllib.request.Request(
            self._url, data=body.encode("utf-8"), method="POST",
            headers={"Content-Type": "application/json",
                     "Authorization": "Bearer " + self._tok,
                     "User-Agent": "event-messager/1"})
        try:
            with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT) as r:
                code = r.status
        except urllib.error.HTTPError as e:
            return False, "HTTP %d" % e.code
        except Exception as e:  # never print str(e): may contain the URL
            return False, "error " + type(e).__name__
        if 200 <= code < 300:
            print("SENT: " + body)
            return True, "HTTP %d" % code
        return False, "HTTP %d" % code


def queue_pending(payload, key):
    os.makedirs(p("pending"), exist_ok=True)
    name = "%d-%s.json" % (time.time_ns(), payload["job"])
    atomic_write(p("pending", name), json.dumps({"payload": payload, "key": key}))
    return name


def key_in_pending(key):
    d = p("pending")
    if not os.path.isdir(d):
        return False
    for name in os.listdir(d):
        if name.endswith(".json"):
            with open(os.path.join(d, name)) as f:
                if json.load(f).get("key") == key:
                    return True
    return False


def flush_pending(sender):
    """Resend earlier failures. Only in fake/live modes (dry-run never sends)."""
    d = p("pending")
    if not os.path.isdir(d):
        return
    files = sorted(f for f in os.listdir(d) if f.endswith(".json"))
    if sender.mode == "dry":
        if files:
            print("DRY-RUN: %d unsent payload(s) waiting in pending/ (not retried in dry-run)" % len(files))
        return
    for name in files[:PENDING_PER_RUN]:
        path = os.path.join(d, name)
        with open(path) as f:
            item = json.load(f)
        ok, note = sender.send(item["payload"])
        if ok:
            on_acked(item["payload"], item.get("key"))
            os.remove(path)
            print("RETRY ok (%s): %s" % (note, name))
            log("retry-ok %s %s" % (item["payload"]["job"], item["payload"]["status"]))
        else:
            print("RETRY failed (%s): %s stays in pending/" % (note, name))
            log("retry-fail %s %s %s" % (item["payload"]["job"], item["payload"]["status"], note))
            break  # endpoint is down; stop hammering it
    left = len([f for f in os.listdir(d) if f.endswith(".json")])
    if left >= PENDING_WARN:
        print("WARNING: %d payloads unsent. Tell the owner by another route." % left)
        log("warn pending=%d" % left)


def on_acked(payload, key):
    """Record success. key = [job, status, mtime_ns, sha256] for ring;
    ["no-reply", job, deadline] for overdue."""
    if key and key[0] == "no-reply":
        set_dispatch_state(payload["job"], "no-reply")
    elif key:
        rows = read_tsv(p("notified"))
        rows.append(key + [now_iso()])
        write_tsv(p("notified"), rows, NOTIFIED_HDR)
        set_dispatch_state(payload["job"], "notified")


def deliver(sender, payload, key):
    ok, note = sender.send(payload)
    if ok:
        on_acked(payload, key)
        log("sent %s %s (%s)" % (payload["job"], payload["status"], note))
        return 0
    if sender.mode == "dry":
        print("DRY-RUN: would then record notified%s"
              % (" (dispatch-log -> no-reply)" if key[0] == "no-reply"
                 else " key=%s/%s/%s/%s" % (key[0], key[1], key[2], key[3][:12])))
        log("dry %s %s" % (payload["job"], payload["status"]))
        return 0
    name = queue_pending(payload, key)
    print("SEND FAILED (%s): kept as pending/%s for retry" % (note, name))
    log("fail %s %s %s" % (payload["job"], payload["status"], note))
    return 1


# ---------- commands ----------

def cmd_ring(a):
    raw = a.file
    if raw.endswith(".tmp") or ".tmp-" in os.path.basename(raw):
        print("SKIP: %s is a half-written .tmp file. Finish writing and mv it first. Nothing sent." % os.path.basename(raw))
        log("skip-tmp %s" % os.path.basename(raw))
        return 2
    results = os.path.realpath(p("results"))
    real = os.path.realpath(raw)
    if os.path.dirname(real) != results:
        die("only files directly in %s are accepted; nothing sent" % results)
    base = os.path.basename(real)
    if not base.endswith(".md"):
        die("result file must end in .md; nothing sent")
    job = base[:-3]
    if not JOB_RE.match(job):
        die("job name must be letters, digits, . _ - (max 80); nothing sent")
    if not os.path.isfile(real):
        die("no such file: results/%s; nothing sent" % base)

    with Lock():
        st = os.stat(real)
        with open(real, "rb") as f:
            data = f.read()
        first = data.split(b"\n", 1)[0].decode("utf-8", "replace").rstrip("\r")
        m = re.match(r"^STATUS: (%s)$" % "|".join(VALID), first)
        status = m.group(1) if m else "bad-format"
        sha = hashlib.sha256(data).hexdigest()
        key = [job, status, str(st.st_mtime_ns), sha]

        if status == "bad-format":
            print("BAD FORMAT: line 1 of results/%s is not one of 'STATUS: %s'" % (base, " / ".join(VALID)))
        for r in read_tsv(p("notified")):
            if r[:4] == key:
                print("ALREADY NOTIFIED: %s %s (same file, same mtime). Nothing sent." % (job, status))
                log("dup %s %s" % (job, status))
                return 0

        sender = Sender(a.send)
        if sender.mode != "dry" and key_in_pending(key):
            print("ALREADY QUEUED: %s %s waits in pending/; retrying it now." % (job, status))
            flush_pending(sender)
            return 0 if not key_in_pending(key) else 1
        flush_pending(sender)
        payload = {"job": job, "status": status, "time": now_iso(), "machine": machine()}
        return deliver(sender, payload, key)


def cmd_dispatch(a):
    if not JOB_RE.match(a.job):
        die("job name must be letters, digits, . _ - (max 80)")
    if a.minutes <= 0:
        die("minutes must be > 0")
    with Lock():
        rows = read_tsv(p("dispatch-log"))
        if any(r[0] == a.job and r[3] == "open" for r in rows):
            die("job %s is already open in dispatch-log" % a.job)
        start = dt.datetime.now().astimezone().replace(microsecond=0)
        dl = start + dt.timedelta(minutes=a.minutes)
        rows = [r for r in rows if r[0] != a.job]  # a re-dispatch replaces the old line
        rows.append([a.job, start.isoformat(), dl.isoformat(), "open"])
        write_tsv(p("dispatch-log"), rows, DISPATCH_HDR)
        os.makedirs(p("results"), exist_ok=True)
        print("DISPATCHED %s deadline %s" % (a.job, dl.isoformat()))
        print("Brief line: result file %s" % os.path.join(p("results"), a.job + ".md"))
        log("dispatch %s %s" % (a.job, dl.isoformat()))
    return 0


def cmd_overdue(a):
    with Lock():
        sender = Sender(a.send) if a.notify else None
        if sender:
            flush_pending(sender)  # first, so the list below sees what just got through
        now = dt.datetime.now().astimezone()
        late = []
        for r in read_tsv(p("dispatch-log")):
            job, _start, deadline, state = r[:4]
            if state != "open":
                continue
            if parse_iso(deadline) > now:
                continue
            if os.path.isfile(p("results", job + ".md")):
                # result exists but ring never confirmed: not silent, but say so
                print("LATE-RING: %s has results/%s.md but no confirmed ring. Run ring on it." % (job, job))
                continue
            late.append((job, deadline))
        if not late:
            print("OVERDUE: none")
        for job, deadline in late:
            print("OVERDUE: %s (deadline %s, no results/%s.md)" % (job, deadline, job))
        if not a.notify:
            if late:
                print("(list only; add --notify to send no-reply)")
            return 0
        rc = 0
        for job, deadline in late:
            key = ["no-reply", job, deadline]
            if sender.mode != "dry" and key_in_pending(key):
                print("ALREADY QUEUED: no-reply for %s waits in pending/" % job)
                rc = 1
                continue
            payload = {"job": job, "status": "no-reply", "time": now_iso(), "machine": machine()}
            rc |= deliver(sender, payload, key)
        return rc


def cmd_retry(a):
    with Lock():
        flush_pending(Sender(a.send))
    return 0


def cmd_config_check(_a):
    env = load_env()
    if env is None:
        print("env file: cannot read")
        return 3
    print("STATUS_NOTIFY_URL present: %s" % ("yes" if env.get("STATUS_NOTIFY_URL") else "no"))
    print("STATUS_NOTIFY_TOKEN present: %s" % ("yes" if env.get("STATUS_NOTIFY_TOKEN") else "no"))
    return 0


def main():
    ap = argparse.ArgumentParser(prog="notify.py")
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("ring", help="check a result file, record, notify")
    r.add_argument("file")
    r.add_argument("--send", action="store_true", help="really send (needs the two env-file keys)")
    d = sp.add_parser("dispatch", help="add a job to the dispatch-log")
    d.add_argument("job")
    d.add_argument("minutes", type=int, help="deadline in minutes from now (brief CAP)")
    o = sp.add_parser("overdue", help="list open jobs past deadline with no result")
    o.add_argument("--notify", action="store_true", help="also send no-reply (dry-run unless --send)")
    o.add_argument("--send", action="store_true")
    t = sp.add_parser("retry", help="resend pending payloads")
    t.add_argument("--send", action="store_true")
    sp.add_parser("config-check", help="say whether the two env-file keys are present (never prints them)")
    a = ap.parse_args()
    return {"ring": cmd_ring, "dispatch": cmd_dispatch, "overdue": cmd_overdue,
            "retry": cmd_retry, "config-check": cmd_config_check}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())

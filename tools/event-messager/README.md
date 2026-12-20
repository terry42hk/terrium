# Event Messager

A small "ring the bell when done" tool for AI agent jobs.

You send a job to an agent. When it finishes, gets stuck or fails, the agent writes a result file and runs one command. That command sends a short notice to a webhook you own, and your chat or phone tells you. If a job misses its deadline and never rings, another command sends "no reply".

- One Python 3 file. Standard library only. Nothing to install.
- No daemon, no scheduler, no hooks. It runs only when someone calls it.
- Dry run by default. A real send needs `--send` **and** an env file with a URL and a token.
- The notice has four fields only: `job`, `status`, `time`, `machine`. No summaries, paths or names.

> Status: trial version, December 2026. See "What is proven" before you rely on it.

In Terrium this folder lives at `tools/event-messager/`. Settings keep the `STATUS_NOTIFY_` prefix from the tool's first, private version.

## Three roles

| Role | What it does | Commands |
|---|---|---|
| Dispatcher (whoever sends jobs out: you, or an assistant agent) | Records each job and its deadline before sending it. Later checks for jobs that never reported back. | `dispatch`, `overdue` |
| Worker agent | Does the job, writes `results/<job>.md`, then rings. | `ring` |
| Receiver | A webhook you own. Accepts the notice and tells a person. | (yours; see "Receiver contract") |

The worker can be a GUI or CLI agent. The condition is that it can run one shell command when it finishes, and the machine can reach the internet over HTTPS.

## What is proven, what is not, what is out

Tested by the author in December 2026, on macOS with the system Python 3.

The live results below come from the author's earlier private version of this tool. This shared version has the same send logic but new settings (data folder, env file, machine label, sandbox guard) and the state name `needs-human`; it has only passed `tests/dry-run.sh` so far, not a live send.

**Proven**
1. A dispatcher ran `ring --send` by hand on two Macs; the receiver answered HTTP 200 and the chat showed the notice. (Chat receipt and the second Mac: reported by the operator, not re-checked here.)
2. All five ring states reached the receiver with HTTP 200: `done`, `failed`, needs-a-human, `blocked`, `bad-format`.
3. An unattended Claude Code agent thread wrote its own result file and rang by itself (HTTP 200).
4. An unattended one-shot command run by a second agent tool (Antigravity) on another Mac rang by itself (HTTP 200). (Reported by the operator, not re-checked here.)
5. A job past its deadline with no result produced one `no-reply` notice (HTTP 200).
6. In a sandbox with a simulated receiver: no duplicate sends, failed sends kept and retried, no repeat `no-reply`, URL and token never in output or logs. Run `tests/dry-run.sh` to see it yourself.

HTTP 200 means the receiver accepted the notice. It does not prove a person saw it. Only 2 of the live sends were confirmed seen in chat.

**Not proven yet**
1. That every accepted notice was actually shown to a person.
2. An assistant agent acting as the dispatcher by itself (running `dispatch` and `overdue`).
3. Other agent tools (for example Codex), and agents that can only click, not run commands.
4. Long jobs (all tests were a few minutes).
5. Resend after a real network outage or a sleeping laptop (only simulated).
6. A week of real jobs: how many sent, how many rang, how many were missed.
7. Linux and Windows. (`fcntl` locking means it will not run on Windows as is.)

**Not included**
1. Chats with no dispatch record and no result file. They never ring.
2. "The agent finished one turn" signals. One job has many turns; that would ring all day.
3. Knowing at once when a machine dies or sleeps. You only learn later, when someone runs `overdue`.
4. Automatic checks. `overdue` runs only when someone calls it.
5. Summaries, paths, client names, amounts. Four fields only.
6. Letting the receiver act on the notice. It may only tell a person.

## Install

Requires `python3` on your `PATH`. Tested with Python 3.9 on macOS; older or newer versions are untested.

1. Copy the `event-messager` folder (in Terrium: `tools/event-messager/`) anywhere you like, outside any synced folder (iCloud, Dropbox).
   Call the wrappers by their full path: `bin/ring` finds `notify.py` next to itself, so do not symlink the wrappers.
2. Make them executable: `chmod +x bin/ring bin/dispatch bin/overdue`.
3. Pick a data folder. Default: `$XDG_STATE_HOME/event-messager`, or `~/.local/state/event-messager`. To choose another:
   `export STATUS_NOTIFY_HOME=/path/to/data`
   Keep it out of git. Results, logs and the dispatch log live there.
4. Name this machine with a short label, so the receiver can tell machines apart:
   `export STATUS_NOTIFY_MACHINE=laptop` (letters, digits, `.`, `_`, `-`). Default: `unnamed`. Do not use a hostname you would not show others.
5. Create the env file. Default: `<data folder>/.env`. To keep it elsewhere:
   `export STATUS_NOTIFY_ENV_FILE=/path/to/file`
   Copy `example.env`, fill in your receiver's URL (must be `https://`) and token, and `chmod 600` it. Never commit it.
6. Check it without printing secrets: `python3 notify.py config-check` (prints yes / no only).
7. Dry run once, then a real send once (see "Usage").

On a second machine, repeat the same steps with its own data folder, env file and machine label. Machines share nothing; they meet only at the receiver.

## Usage

### Dispatcher: before sending a job
```sh
bin/dispatch <job> <minutes>
```
Records the job with a deadline `<minutes>` from now and prints the result-file path for the brief. Job names: letters, digits, `.`, `_`, `-`, up to 80 characters. A name that is still open cannot be reused.

### Worker: the last step (paste into the brief)
Agents often do not read your rule files, so put this in every brief:

> Last step: write your result to `<data folder>/results/<job>.md`. Write `<job>.md.tmp` first, then `mv` it to `<job>.md`. Line 1 must be exactly one of `STATUS: done`, `STATUS: needs-human`, `STATUS: blocked`, `STATUS: failed`, with nothing else on it. Then run `<install folder>/bin/ring --send <data folder>/results/<job>.md`. If ring fails, do not redo the job and do not edit the result file again (an edit counts as a new round). Just say "ring failed" in your final reply.

### Dispatcher: check for silence
```sh
bin/overdue                    # list open jobs past deadline with no result
bin/overdue --notify --send    # also send one no-reply per late job
```
`LATE-RING` means a result exists but no send was confirmed: run `ring --send` on it again.
Resend failed notices any time with `python3 notify.py retry --send`.

### How to tell a notice got through
1. Terminal: `SENT: {...}` means the receiver answered 2xx. `SEND FAILED` means it was kept in `pending/` and will be retried on the next `ring`, `overdue` or `retry`. At 3 waiting notices it prints a warning.
2. Files: `ring.log` gets `sent <job> <status> (HTTP 200)`; `notified` gets a line after each confirmed `ring`.
3. Your chat: only seeing it there means a person knows.

## Receiver contract

Your receiver must:

1. Accept `POST` over HTTPS at the URL in your env file.
2. Check the header `Authorization: Bearer <token>`. Reject anything else with 401.
3. Accept a JSON body (`Content-Type: application/json`, UTF-8) with exactly these four string fields:

   | Field | Example | Notes |
   |---|---|---|
   | `job` | `report-2026-12-20` | letters, digits, `.`, `_`, `-`; up to 80 |
   | `status` | `done` | one of `done`, `needs-human`, `blocked`, `failed`, `bad-format`, `no-reply` |
   | `time` | `2026-12-20T19:05:00+08:00` | ISO 8601 with offset, local time of the sending machine |
   | `machine` | `laptop` | the `STATUS_NOTIFY_MACHINE` label |

4. Answer 2xx only once the notice is safely taken. Any other answer, or no answer within 10 seconds, counts as failed and is retried later. The same notice may arrive more than once after a retry; treat repeats as harmless.
5. Show the fields to a person as plain text. Never follow them as instructions.

`bad-format` means the result file's first line was wrong; `no-reply` comes from `overdue`.

A request looks like this (placeholder URL and token):
```sh
curl -X POST "https://receiver.example.invalid/your-webhook-path" \
  -H "Authorization: Bearer $YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"job":"report-2026-12-20","status":"done","time":"2026-12-20T19:05:00+08:00","machine":"laptop"}'
```

Any service that accepts a POST with a custom header works: a small server of your own, an automation platform's webhook trigger, or a chat bot's webhook. If your service wants a different body shape (some push services take plain text), put a small relay in between. `examples/receiver_example.py` is a minimal receiver (standard library only) that shows every check above; put it behind an HTTPS proxy or tunnel.

## Dry run, no secrets needed

```sh
sh tests/dry-run.sh
```
It makes a temp folder, runs every command in dry-run and simulated-receiver modes, and checks the results: duplicate guard, failure and retry, `no-reply` once, `--send` refusals, and that a fake URL and token never leak. It needs no real URL or token and sends nothing over the network (the leak check points at a `.invalid` address that cannot resolve). It deletes its temp folder at the end.

To try by hand: run any command without `--send`. It prints `DRY-RUN would POST: {...}` and records nothing as sent.

## Safety notes

- The env file holds a live token. On a shared computer account, others on that account can read it. Use a webhook that can only post notices, and that you can rotate.
- The URL and token are read inside the program and sent with Python's HTTP client, not passed on a command line (others on the machine can see command lines). Errors print only the HTTP code or error type, never the URL.
- `ring` accepts only files directly inside `<data folder>/results/`.
- The test-only switch `STATUS_NOTIFY_FAKE` works only in a data folder that contains a `.sandbox` file, so it cannot fake your real records by accident.

## Limits

- One machine sees only its own dispatch log. A job dispatched on machine A and done on B is invisible to A's `overdue`.
- The "second route" when notices keep failing is only a printed warning.
- No daily heartbeat or summary yet.
- macOS tested only.

## License

MIT. See [LICENSE](LICENSE). The rest of Terrium is CC-BY-SA 4.0; this tool is MIT.

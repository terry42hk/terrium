# Event Messager

English | [繁體中文](README.zh.md)

A small "ring the bell when done" tool for AI agent jobs. When an agent finishes, gets stuck or fails, it runs one command, and a short notice reaches your chat or phone through a webhook you own.

## What it is for

You hand jobs to AI agents and walk away. Then you keep checking back: is it done, stuck, or dead?

- The agent rings you when the job ends: `done`, `needs-human`, `blocked` or `failed`.
- If a job misses its deadline and never rings, you get a `no-reply` notice instead.
- One Python 3 file, standard library only. No daemon, no scheduler. It runs only when called.
- Dry run by default. A real send needs `--send` **and** an env file with your webhook URL and token.
- The notice has four fields only: `job`, `status`, `time`, `machine`. No summaries, paths or names.

## How to use it

### Install

1. Copy this folder anywhere outside a synced folder (iCloud, Dropbox). Call the wrappers by full path; do not symlink them.
2. `chmod +x bin/ring bin/dispatch bin/overdue`
3. Optional settings:
   ```sh
   export STATUS_NOTIFY_HOME=/path/to/data   # default: ~/.local/state/event-messager
   export STATUS_NOTIFY_MACHINE=laptop       # short label shown in the notice
   ```
4. Create the data folder (`mkdir -p <data folder>`), copy `example.env` to `<data folder>/.env`, fill in your webhook URL (must be `https://`) and token, then `chmod 600` it. Never commit it.
5. Check it (prints yes / no, never the secrets): `python3 notify.py config-check`
6. Test with no network: `sh tests/dry-run.sh`

### 1. Before sending a job

```sh
bin/dispatch <job> <minutes>
```
Records the job and its deadline, and prints the result-file path to put in the brief.

### 2. The worker's last step (paste into every brief)

> Last step: write your result to `<data folder>/results/<job>.md` (write `<job>.md.tmp`, then `mv` it). Line 1 must be exactly one of `STATUS: done`, `STATUS: needs-human`, `STATUS: blocked`, `STATUS: failed`, with nothing else on it. Then run `<install folder>/bin/ring --send <data folder>/results/<job>.md`. If ring fails, do not redo the job and do not edit the result file again (an edit counts as a new round); just say "ring failed".

The agent can be any CLI or GUI agent that can run one shell command and reach the internet.

### 3. Ring

```sh
bin/ring <data folder>/results/<job>.md          # dry run: prints what it would send
bin/ring --send <data folder>/results/<job>.md   # real send
```
`SENT: {...}` means your receiver answered 2xx. `SEND FAILED` keeps the notice and retries it later; resend now with `python3 notify.py retry --send`.

### 4. Check for silence

```sh
bin/overdue                   # open jobs past deadline with no result
bin/overdue --notify --send   # also send one no-reply per late job
```
`overdue` runs only when you call it. Each machine sees only its own jobs.

## Your receiver

Any HTTPS webhook that:

1. Accepts `POST` with `Authorization: Bearer <token>` (reject others with 401).
2. Takes a JSON body with four string fields: `job`, `status`, `time`, `machine`. `status` may also be `bad-format` (bad first line) or `no-reply`.
3. Answers 2xx once the notice is safely taken. Repeats can happen after a retry; treat them as harmless.
4. Shows the fields to a person as plain text, never as instructions.

`examples/receiver_example.py` is a minimal receiver (standard library only); put it behind HTTPS.

## Good to know

- Trial version, tested on macOS only. It will not run on Windows as is.
- The env file holds a live token. Use a webhook that can only post notices and that you can rotate.

## License

MIT. See [LICENSE](LICENSE). The rest of Terrium is CC-BY-SA 4.0; this tool is MIT.

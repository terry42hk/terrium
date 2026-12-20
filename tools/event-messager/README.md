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

## Install

You only paste one message, then give your agent the webhook URL and token when it asks.

```text
Install Event Messager from https://github.com/terry42hk/terrium/tree/master/tools/event-messager

Download only the tools/event-messager folder into ~/.local/share/event-messager. Do not put it in iCloud or Dropbox. Make bin/ring, bin/dispatch and bin/overdue executable if they are not.

Create ~/.local/state/event-messager, copy example.env there as .env, and chmod 600 that file. Do not invent a webhook URL or token.

Run: sh ~/.local/share/event-messager/tests/dry-run.sh

Then ask me for my webhook URL and token. When I give them, write them into ~/.local/state/event-messager/.env, run python3 ~/.local/share/event-messager/notify.py config-check, and tell me only yes or no. Do not print the secrets. Do not send anything for real.
```

Works with any agent that can run shell commands, such as Claude Code, Codex or Antigravity. It is not an npm package; there is no `npx` install.

### If you install it yourself

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/terry42hk/terrium.git && cd terrium && git sparse-checkout set tools/event-messager && mkdir -p ~/.local/share ~/.local/state/event-messager && rm -rf ~/.local/share/event-messager && cp -R tools/event-messager ~/.local/share/event-messager && cp ~/.local/share/event-messager/example.env ~/.local/state/event-messager/.env && chmod 600 ~/.local/state/event-messager/.env && chmod +x ~/.local/share/event-messager/bin/ring ~/.local/share/event-messager/bin/dispatch ~/.local/share/event-messager/bin/overdue && sh ~/.local/share/event-messager/tests/dry-run.sh
```

Then put your webhook URL (must be `https://`) and token in `~/.local/state/event-messager/.env`, and check it with `python3 ~/.local/share/event-messager/notify.py config-check`. The check prints yes or no, never the secrets. Never commit the env file.

## How to use it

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

- Optional: `STATUS_NOTIFY_HOME` changes the data folder (default `~/.local/state/event-messager`). `STATUS_NOTIFY_MACHINE` is the short label shown in the notice.

## License

MIT. See [LICENSE](LICENSE). The rest of Terrium is CC-BY-SA 4.0; this tool is MIT.

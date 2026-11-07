# 04. Grok Bot Beginner Pains

Beginner path, fourth note, after [why a Markdown vault](03-why-a-markdown-vault.md). The fleet notes still start at [the picture of the desks](10-architecture.md) when you are ready for more than one desk.

A page for the week after you open a second chat window — or a second bot — and the work gets more expensive instead of clearer.

Most of these pains are **chat-only-era** problems. People hit them in ChatGPT, Claude, custom GPTs, and when they switch tools mid-task. They are **not** Grok Bot exclusives. Groups 1, 3, 4, and 5 are general. Groups 2 and part of 6 are how Grok Bot actually works: one shared box computer, no hive mind, skills first, and idle vs fan-out.

Do **not** write (or believe) "Twitter is full of people who opened 10 Grok Bots." The pain is well documented in the chat-only era. Grok Bot's useful difference is a **shared computer plus files** — if you actually write the work out of the chat.

Threads (Meta) social signal was weak in the research round behind this page. Do not overclaim.

You do **not** need a new knowledge base on the shared box. Markdown files you already own — a vault, or even one progress page — are enough.

License for this page: [CC-BY-SA 4.0](../LICENSE). Attribute Terry Chan / Terrium.

---

## Contents

- [Short teaching sequence](#short-teaching-sequence)
- [1. Work lives only in chat](#1-work-lives-only-in-chat)
- [2. Opening several windows is not a team](#2-opening-several-windows-is-not-a-team)
- [3. Cross-window tax](#3-cross-window-tax)
- [4. No single source of truth](#4-no-single-source-of-truth)
- [5. Handoff extremes](#5-handoff-extremes)
- [6. New specialist too early / one giant prompt](#6-new-specialist-too-early--one-giant-prompt)
- [Article-safe line](#article-safe-line)
- [Related](#related)

---

## Short teaching sequence

Keep this short. Do not let it overwrite the six groups below.

- A one-off question can stay chat-only.
- When work repeats, spans days, or must be handed over, write a Markdown index (who does what, where things stand, when to use whom).
- Then consider splitting by responsibility — by context boundary, not by org chart.
- Skills are written repeatable steps, loaded on demand.
- Open a dedicated specialist only when the job is clear **and** frequent.
- Idle is not the cost. Fan-out and re-teaching are.
- A full Soft CoS fleet is an advanced example. Do not ask beginners to copy every bot.

---

## 1. Work lives only in chat

### Problem

- No files. Every new chat needs a full re-brief.
- Long chats rot or miss earlier details; a new chat forgets.
- Saying "remember that" instead of writing it down.

### Why

- Chat is short-term memory. Close it, fill the window, or open a new one, and the conclusion is unstable.
- "Remember" with nothing on disk is invisible to tomorrow's you — or to another window.

### Situation

- The same project spans days and windows. Pasted summaries still miss what was already rejected.
- Public examples of re-brief fatigue and "new chat = stranger" show up across ChatGPT / Claude threads (see the research note that fed this page; do not invent engagement numbers here).

### Impact

- Re-teaching. Rejected ideas return. Style and decisions wobble.
- It feels like starting over with someone who only skimmed a paragraph.

### Fix

- Keep **one progress page**: where we are, what was tried and rejected, where the latest draft lives.
- Put the conclusion in Markdown. Later messages point at the path instead of retelling the story.

---

## 2. Opening several windows is not a team

### Problem

- Spawning many specialists too early.
- Thinking each window has its own computer.
- Thinking the windows form one brain.
- Thinking a specialist remembers another window's chat.

### Why

- Several chat windows are not a shared memory.
- On Grok Bot: agents share **one** box computer; each bot has its own chat, memory, and desktop; nobody polls idle bots; a specialist does not inherit another window's chat.

### Situation

- Many "specialist" windows open before jobs are written down; progress lives only in each window's scrollback.
- It feels like a team because there are more tabs.

### Impact

- Each window guesses. Parallel decisions collide. Files step on each other.
- People fear idle bots for existing. The real bill is often one query waking many windows (see group 6).

### Fix

- Start with one catch-all plus files. Do not open windows for the feeling of a team.
- Shared context = files / board / skills / handoff text — not a shared conversation.

---

## 3. Cross-window tax

### Problem

- Switching models or tools mid-task.
- Dumping work into the wrong window and stretching.
- Fanning one query to several bots.

### Why

- Each tool or window has its own memory. A switch costs a re-brief.
- Parallel agents on one tightly coupled writing or decision chain carry **implicit decisions**; merges fight.

### Situation

- Jumping from tool A to tool B mid-job, or @-mentioning several bots for the same ask.
- Public posts often warn that bouncing the same task between models forces a context re-brief.

### Impact

- Re-brief time and tokens. Parallel decisions disagree. Rejected paths reappear.

### Fix

- Keep one job in one window until you have a clear reason to hand off.
- Fan out only for truly independent research. Keep writing / decision chains single-threaded.
- When you must switch: a short handoff (this task + done-when + constraints + prior decisions), not "just continue."

---

## 4. No single source of truth

### Problem

- Rejected ideas return.
- The latest draft is split across chats.

### Why

- Summaries often say "what we want now" and skip "tried, rejected, and why."
- Without one canonical draft file, each window edits its own copy.

### Situation

- After a long project, a new chat suggests a direction you already killed.
- People invent `AGENTS.md`, `HANDOFF.md`, `PROJECT_CONTEXT.md`, Obsidian context folders, or Projects with uploaded docs for the same reason.

### Impact

- Rework. Style and decisions bounce. Nobody knows which file is current.

### Fix

- On the progress page, log **tried but rejected, and why**.
- Keep **one** canonical draft file. Other windows read it and cite the path.
- Summaries are not enough. The file is the source of truth.

---

## 5. Handoff extremes

### Problem

- One extreme: "just continue" — too short; the next agent guesses.
- Other extreme: pasting the whole persona every time.

### Why

- Identity and this-task context get mixed.
- Durable identity belongs in a stable profile. This task needs a short, complete handoff.

### Situation

- Handoffs are either one word or thousands of persona lines.
- File patterns (`AGENTS.md` + `HANDOFF.md`, `PROJECT_CONTEXT.md`) show the same lesson: write the durable bits once; pass the job, not the whole person.

### Impact

- Too short → guesswork and redo.
- Too long → the real task drowns; tokens burn on identity paste.

### Fix

- Handoff = **this task + done-when + constraints + prior decisions**.
- Keep durable identity in a stable profile / standing-job file. Do not re-paste it every turn.
- Never only "continue." Never restate the whole persona for every job.

---

## 6. New specialist too early / one giant prompt

### Problem

- No skills / progressive disclosure; every rule stuffed into one giant prompt.
- Opening a dedicated bot after a one-off.
- Myth that idle bots cost by merely existing; missing that fan-out and re-teaching are the real cost.

### Why

- Copying an org chart into a bot list.
- Using "how many bots exist" as the main cost metric.

### Situation

- One trial → new specialist. Or one catch-all with conflicting rules and too many tools.
- Outside advice to "not create so many bots" is often about fuzzy jobs and re-teaching every time — not about merging a Soft CoS fleet whose standing jobs already live in profiles.

### Impact

- Half-built specialists, or one fat agent whose instructions fight.
- One query wakes many agents — that is what burns. Idle does **not** cost by merely existing.

### Fix

- **Catch-all + skills first.** Write repeatable steps as skills; load them on demand (progressive disclosure).
- New specialist only when the job is **clear and frequent** enough that teaching cost pays back.
- Idle does not cost by merely existing. Broadcasting one query, and re-teaching, do.
- Recurring desks with conflicting instructions stay split. Do not force-merge them.

---

## Article-safe line

Most pains are chat-only-era. Groups 1, 3, 4, 5 are general. Groups 2 and part of 6 are how Grok Bot actually works.

Safe line to keep: the pain is well documented in the chat-only era; Grok Bot's useful difference is a shared computer plus files — if you actually write the work out of the chat.

---

## Related

- [Why a Markdown Vault](03-why-a-markdown-vault.md)
- [How to Learn AI](02-learning-ai.md)
- [How to Talk to AI](01-talking-to-ai.md)
- [Soft Chief of Staff](12-soft-cos.md)
- [Fleet board, empty wake, PROOF](13-fleet-board-empty-wake-proof.md)
- [Mac-first vault](14-mac-first-obsidian-iparag.md)
- [File-Driven Workflow](35-file-driven-workflow.md)
- [When to fold skills into one loop (practice)](36-subagent-orchestration.md)
- [Resources and credits](15-resources.md)

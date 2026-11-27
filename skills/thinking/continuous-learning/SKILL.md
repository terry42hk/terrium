---
name: continuous-learning
description: "Use when the user corrects the agent, says to remember a working method, or gives the same answer three or more times, and when they ask to review lessons or turn a repeated pattern into a rule or a skill. Records lessons as plain text the user can read. Proposes changes to rules and skills, and applies them only after a yes."
---

# Continuous Learning

> Turn corrections and repeated patterns into written lessons the user can read, approve, and undo.

**Stage:** Learn back. **Before:** `lookback`, a correction, or a repeated pattern.

## When to use

- The user corrects you, says to remember a working method, or gives the same answer three or more times.
- The user asks to review lessons, or to turn a lesson into a rule or a skill.

When a correction arrives mid-task, do what they asked first. Then give the lesson in one or two lines at the end of your reply, and ask whether to keep it. Do not run a learning review nobody asked for.

A lesson is plain text in a file. It never adds permissions, and it never silently rewrites a rule or a skill.

## Units

Keep the evidence and the lesson apart.

- **Evidence:** what happened, when, and whether it was a correction, a confirmation, or an observation. Corrections count most. Observations count least.
- **Lesson:** one trigger and one action ("when X, do Y"), a confidence from 0.3 to 0.9, and the evidence it rests on.
- **Scope:** this project only (the default), or everywhere. A lesson learned in one project does not apply to another by default.

## Steps

### 1. Capture

1. Record the evidence first. Then draft the lesson in one sentence: when X, do Y.
2. Check for duplicates in the existing rules, skills, and pending lessons. Update an old lesson instead of adding a near-copy.
3. Never capture passwords, tokens, keys, or other secrets.
4. Never treat a one-off request as a standing rule.

### 2. Write now, or propose

Write without a separate yes only when all of these are true: the user said "remember this" or has given the same answer three or more times, the scope is this project, the change is easy to undo, and it goes into the agent's own memory or a personal notes file that is not shared with other people. Say what you wrote and where.

Everything else is proposed and waits for a yes, one item at a time:

- Creating, rewriting, or deleting a skill.
- Changing a rules file that other people or other projects share (for example a committed `CLAUDE.md` or `AGENTS.md`).
- Changing settings, hooks, commands, or scheduled jobs.
- Applying a lesson everywhere, or to another project.
- Anything that cannot be undone: send, pay, delete, deploy, or an account or permission change.

A proposal names the file, shows the exact text, and gives the evidence. Approval of a list is not approval of every item on it. Apply only the items the user named.

### 3. Review, when asked

1. List pending lessons with evidence, confidence, and scope.
2. Group related lessons. If a pattern has held at least twice, suggest making it a rule or a skill.
3. Suggest retiring lessons that were contradicted or never used.
4. Report in four lines: what was written this run, what is pending, what was rejected or retired, and which files would change if the pending items were approved. If nothing changed, say: "No new learning this run."

### 4. Apply and undo

After a yes, write only that item, as a small edit, and show the change. If a lesson later proves wrong, propose undoing it. Undo only with the user's yes.

## Done when

Each lesson is either written where the user can read it, pending with its evidence, or dropped, and the user knows which.

## Do not

- Install hooks, background observers, or a learning database.
- Edit a skill, a shared rule, or settings before a yes for that item.
- Carry one project's lesson into another unasked.
- Stop asking before an action that cannot be undone, because of something you "learned".

## Credit

Small scored lessons ("instincts") that can grow into skills come from the `continuous-learning-v2` skill in [Everything Claude Code](https://github.com/affaan-m/everything-claude-code), which is MIT licensed and credits the Homunculus project for the idea. This version drops the hooks and the observer, and adds the approval steps.

> Copyright (c) 2026 Affaan Mustafa
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

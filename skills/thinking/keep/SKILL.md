---
name: keep
description: "Use when something is worth keeping beyond this conversation: the person says remember this, corrects how the AI works, repeats the same instruction, or has an insight about their work or thinking. Decides where it belongs (machine note, standing rule or skill, project file, or a knowledge note) and drafts it; only 記住 / remember this is written straight away. Triggers: 記住, 記低, 下次唔好, 以後都要, 呢個insight, 值得記, 'remember this', 'from now on', 'note this down', 'save this insight', 'lesson learned'. Not for: finding the lessons in finished work (lookback)."
---

# Keep 沉澱

Put what is worth keeping in the one place where it will be found and used. A lesson in the wrong place is a lesson lost.

## Signals

- "記住", "remember this", "from now on", "下次唔好".
- A correction of how the AI works, or the same instruction given a third time.
- An insight that changes how the person thinks, decides, or builds.
- A lesson picked from a `lookback`.

## Light move

Put one line at the end of the reply, after the work they asked for: "Worth keeping as <kind> in <place>?" Do not stop the task to ask it.

Exception: "記住" or "remember this" is already a yes, but only for one `CLAUDE.local.md` bullet. Anything bigger is still proposed.

## Where it goes

Pick the narrowest place that works.

| Kind | Place | Rule |
|---|---|---|
| A working preference on this machine | The agent's local memory file (Claude Code: `CLAUDE.local.md`), under the right heading | "記住" or "remember this" is the yes. Write one short bullet, and say what you wrote. If a bullet already covers it, update that bullet instead of adding a near-duplicate. |
| A standing rule for every session | The always-on rules (`CLAUDE.md`, `AGENTS.md`, or `.agents/rules/`) | Show the exact text and the evidence. Wait for a yes. |
| A fix to how a thinking move works | `.agents/skills/<name>/SKILL.md` | Show the diff. Wait for a yes. |
| A lesson for one project only | that project's own files | Propose it. Do not spread it to other projects. |
| The person's own insight | A knowledge note draft, handed back in chat | It must pass the 「所以呢」 test (below). The person files it; this skill never does. |

## Full run: knowledge note

1. **The 「所以呢」 (so what?) test.** Keep the note only if it changes how they think, decide, or build. Signs that it passes:
   - it connects two ideas;
   - it applies an idea to their own situation;
   - it names a pattern seen across their projects;
   - it changes a decision.

   A restated quote or general wisdom fails the test. Say so, and suggest leaving it with its source.
2. **Title.** A statement of their own conclusion, in the form *domain — concept — conclusion*.
3. **Body.** One idea, in one to three short paragraphs: the insight, their evidence, and what it changes. Use their own language. Keep facts exact, and mark gaps `TBC`. Use no emoji.
4. **Frontmatter.** `title`, `created`, `modified`, and `tags`: `type/knowledge`, `status/active`, `topic/…`. Mark each tag as existing or proposed.
5. **Links.** Link only to notes whose exact titles appeared in this session. Otherwise write the plain name and mark it `TBC`.
6. **Hand-back.** After a yes, return the approved draft as one block to copy, with up to five filing lines under it.

## Stop

Return the draft or the proposed text and wait. After a yes, write only that one item and show what changed. Do not commit, file, or sync.

## Never

- Never store secrets.
- Never write under `~/.claude`, `~/.gemini`, or any other global agent folder.
- Never treat a one-off request as a standing rule.
- Never file into the person's own notes vault or a published repo from here. Hand the draft back; they file it.
- Never edit a rule, skill, or setting before a yes for that exact item. A list approved as a group is not a yes for each item.
- A remembered lesson grants no new permission.

## References

Builds on the v1 `knowledge-capture` and `continuous-learning`. The v1 `continuous-learning` was adapted from the `continuous-learning-v2` skill in Everything Claude Code (MIT, Copyright (c) 2026 Affaan Mustafa). Atomic notes follow Niklas Luhmann's Zettelkasten idea.

# Thinking skills (v2)

Nine skills for thinking with an AI agent before, during and after a piece of work. Each one is a short playbook in a `SKILL.md` file. An optional router file tells the agent which one to reach for, and how much.

This is version 2 (December 2026). It replaces the nine v1 skills first published here on 2026-11-28. The v1 files stay readable at [this permanent link](https://github.com/terry42hk/terrium/tree/08061378b2f1de7449638785a29b517e3b241a96/skills/thinking). The table at the end maps old names to new ones, so posts that name a v1 skill still lead somewhere.

## Four stages

One question tells you where you are: **what do I hold right now?**

| I hold… | Stage | Skills |
|---|---|---|
| A feeling I cannot name, or a direction with fuzzy edges | **Get clear** | frame, scope |
| Options still open, or a chosen plan not yet committed | **Decide** | decide, stress-test |
| A settled task to hand to an AI or a person, or output to check before I rely on it | **Do it** | deepen, handoff, verify |
| Finished work, or a lesson worth keeping | **Learn back** | lookback, keep |

You do not have to walk all four. Start at the stage that matches what you hold.

## The nine skills

| Skill | Stage | Use it when you hold… | What it does |
|---|---|---|---|
| [frame](frame/) | Get clear | a problem you cannot name yet | Names the problem, gives the words experts use for it, rewrites your description in them |
| [scope](scope/) | Get clear | a direction with fuzzy edges, or something new to build | Settles goal, in and out, facts, unknowns and done-when; for a new build, extends into a short design |
| [decide](decide/) | Decide | two or more options, "should I", "which first", a negotiation | Lays out the real choice, tests it from up to three angles, checks for bias, recommends; you decide |
| [stress-test](stress-test/) | Decide | a chosen plan, not yet committed; always before a one-way door | Assumes the plan failed, ranks how, says what to change before you commit |
| [deepen](deepen/) | Do it | a settled task about to go to an AI | Makes the request deeper, not bigger, and adds a done-when line |
| [handoff](handoff/) | Do it | work in progress that must move to a person, a new chat or another model | Writes a handover a stranger could start from without asking |
| [verify](verify/) | Do it | a claim, number or AI output you are about to rely on | Tags each key claim by how well it is backed and checks the ones that matter |
| [lookback](lookback/) | Learn back | finished work | Compares plan with result and keeps at most three lessons, as "when X, do Y" |
| [keep](keep/) | Learn back | an insight, a correction or a lesson | Decides where it belongs and drafts it there; only "remember this" is written straight away |

Each skill works on its own. Where one names another, that is a pointer to the usual next step, not a requirement.

## Light move and full run

Every skill has two sizes.

- **Light move:** two to four lines at the top of a normal answer. For example, `decide` names the real choice, the biggest trade-off, one bias to check and a leaning. Then the agent answers as usual.
- **Full run:** the whole playbook, when you ask for it or type the skill name.

Most skills stop and wait at the end. They hand back a brief, a recommendation or a draft, and leave the decision and the next step to you. That is on purpose.

## The router (optional)

`thinking-router.md` is an always-on rule. Before any answer bigger than a quick fact, the agent asks itself two silent questions:

1. **What does the person hold right now?** That picks the skill.
2. **What does being wrong cost?** Low: just answer. Medium: do the skill's light move, answer, then offer the full run in one line.

It also has one hard check first: **is this a one-way door?** Sending to an outside party, paying, signing, deploying to production, publishing, deleting with no backup. If yes, the agent runs `stress-test` in full before helping, then waits.

Without the router, the skills still work when you call them by name.

## Install

### Claude Code
Copy each skill folder into `~/.claude/skills/` (all projects) or `<project>/.claude/skills/` (one project). Copy the nine skill folders themselves, not the `thinking` folder that holds them.

```sh
# from inside this folder
for d in */; do cp -R "${d%/}" ~/.claude/skills/; done
```

Then type `/frame`, `/stress-test` and so on. If you already have a skill with the same name, rename one folder and its `name` line first.

For the router, copy `thinking-router.md` to `<project>/.claude/rules/thinking.md`, or paste it into your `CLAUDE.md`.

### Other agents
Agents that load Agent Skills from a folder (for example Antigravity, Codex, Gemini CLI) read `<project>/.agents/skills/<name>/SKILL.md`. Copy the skill folders there. For Antigravity, copy the router to `<project>/.agents/rules/thinking.md`; its `trigger: always_on` line makes it load every time.

The router points at `.agents/skills/<name>/SKILL.md` "or the skill of that name", so it works with either layout.

Copy real files rather than symlinks: some agents skip symlinked skills and rules.

No skills folder at all? Paste one `SKILL.md` into the chat and ask the agent to follow it.

### Language
Triggers include Cantonese phrases (for example 我應唔應該, 交接, 復盤) next to English ones. The router tells the agent to reply in your language.

## From v1 to v2

| v1 (2026-11-28, [permanent link](https://github.com/terry42hk/terrium/tree/08061378b2f1de7449638785a29b517e3b241a96/skills/thinking)) | v2 | What changed |
|---|---|---|
| reframe | frame | Renamed |
| shape, brainstorming | scope | Merged; brainstorming's design step is now scope's "new build" branch, and its Challenge Mode moved to stress-test |
| council | decide | Renamed; question sets kept |
| premortem | stress-test | Renamed; steps kept, plus a cut-and-prove step and the one-way-door rule |
| sharpen | deepen | Renamed; wording rewritten |
| lookback | lookback | Kept |
| knowledge-capture, continuous-learning | keep | Merged; one skill decides where a lesson or insight belongs |
| (none) | handoff | New |
| (none) | verify | New |

v1 had four stages too (Get clear, Decide, Do it, Learn back). v2 keeps the stage names and places the two new skills, `handoff` and `verify`, in Do it.

## Credits

The four-stage map, the stage question and the router are the author's own. The methods come from these sources; each `SKILL.md` lists its own under "References".

| Skill | Source of the method |
|---|---|
| frame, deepen | Built on v1 `reframe` and `sharpen`, which stayed close to [pstack](https://github.com/backnotprop/pstack) (a mirror of [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)). MIT, Copyright (c) 2026 Lauren Tan. v2 wording is rewritten |
| scope | Ideas, no text, from the `brainstorming` skill in [Superpowers](https://github.com/obra/superpowers). MIT, Copyright (c) 2025 Jesse Vincent. 5 Whys from Toyota; YAGNI from Extreme Programming |
| keep | Built on v1 `continuous-learning`, adapted from `continuous-learning-v2` in [Everything Claude Code](https://github.com/affaan-m/ECC). MIT, Copyright (c) 2026 Affaan Mustafa. Atomic notes: Niklas Luhmann's Zettelkasten |
| decide | Question sets from Charlie Munger, Peter Drucker, Clayton Christensen, Daniel Kahneman, *Guiguzi* and *The Art of War* |
| stress-test | Gary Klein, ["Performing a Project Premortem"](https://hbr.org/2007/09/performing-a-project-premortem), HBR 2007. "One-way door": Jeff Bezos, Amazon shareholder letters |
| lookback | US Army After Action Review; Annie Duke, *Thinking in Bets* |
| verify, handoff | The author's own, from posts on terryc.dev |

The MIT notice for the material above:

```
MIT License

Copyright (c) 2026 Lauren Tan (pstack: reframe, sharpen)
Copyright (c) 2025 Jesse Vincent (Superpowers: brainstorming)
Copyright (c) 2026 Affaan Mustafa (Everything Claude Code: continuous-learning)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## License

CC-BY-SA 4.0, the same license as the rest of Terrium. Portions adapted from MIT-licensed sources keep their MIT notices in Credits.

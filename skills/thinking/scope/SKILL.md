---
name: scope
description: "Use when the person has a direction but the edges are fuzzy, or wants to build or start something new: a project, site, system, process, campaign, or plan. Settles goal, in and out, facts, unknowns, and done-when; for something new to build, extends into a short design or spec. Triggers: 我想整, 我想做, 幫我諗清楚, 諗下點做, 有個idea, 想開始, 'I want to build', 'help me think this through', 'new project'. Not for: a problem they cannot name yet (frame), picking between known options (decide), a plan already chosen (stress-test)."
---

# Scope 定界

Turn a direction into a brief someone could act on without coming back to ask.
Most wasted work starts with a goal that had no edges.

## Signals

- "I want to …" with no clear finish line.
- A new thing to build, open, launch, or reorganise.
- A request so broad that two people would deliver two different things.

## Light move

At the top of the answer, three lines:

- **Goal:** what they want, and why, in one line.
- **In / out:** what this covers, and what it does not.
- **Unknown:** the one or two gaps that would change the answer, marked `TBC`.

Then answer.

## Full run

**Before writing the brief:**

1. **Read their material first.** Read their own words, notes, files, and earlier decisions. Keep names and numbers exactly.
2. **Find the real need.** Ask "why" until you reach the need behind the request, usually three to five times. If the real need differs from the request, say so before going on.
3. **Size it.** Say the size out loud, so they can correct it:
   - *Question:* can it be done? Answer it as cheaply as possible.
   - *Change:* something small to an existing thing.
   - *New build:* a new thing, or a change to how parts fit together.

   If it is several independent builds, say so and scope the first one only.

   For a new build, list the platform facts it rests on: how a tool loads files, follows links, resolves paths, or caps size. Test the cheapest unverified one with a one-minute probe before designing on top of it.
4. **Ask before assuming.** Ask one question at a time. Give two or three options, with your pick first.

**The brief, in short lines:**

5. Write:
   - Goal: what they want, and why.
   - In and out of scope. Write the out list as plainly as the in list, including ideas already rejected.
   - Locked facts and decisions, with where each comes from.
   - Unknowns, each marked `TBC`. Never invent a fact to fill a gap.
   - Mode: think only, plan only, or may change files. Name what must not be touched.
   - Deliverable: what exactly is handed over, in what form, and where it goes.
   - Done-when: checks someone else can run, not "looks good".

**After the brief:**

6. **Suggestions.** Offer two or three:
   - at least one *breadth* idea: another direction, audience, or format that still serves the goal;
   - at least one *depth* idea: a sharper done-when, a missing constraint, or a better method.

   Label them clearly as not decided.
7. **For a new build only, extend into design:**
   - Two or three approaches, with trade-offs, your pick first. Cut every feature the goal does not need.
   - The design, one section at a time, with a check after each. Cover the parts, how they connect, what can fail, and how it will be tested.
   - When the design is approved, write a spec to the project's `docs/plans/YYYY-MM-DD-<topic>-design.md`. For code, the next step is an implementation plan.

## Stop

Return the brief, or the design, and wait for an OK. Do not start the work or write code before it. A suggestion they have not picked is not a decision. Usual next moves: `decide` if a choice is open, `stress-test` before a hard-to-undo commit, `deepen` when handing the work to an AI.

## References

- Builds on the v1 `shape` and `brainstorming`.
- Ideas, but no text, from the `brainstorming` skill in Superpowers (MIT, Copyright (c) 2025 Jesse Vincent):
  - one question at a time;
  - two or three approaches, with one picked;
  - a design approved section by section;
  - a dated spec file;
  - sizing the work first.
- The 5 Whys comes from Toyota, and YAGNI from Extreme Programming.

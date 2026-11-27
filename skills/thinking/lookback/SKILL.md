---
name: lookback
description: "Use only when the user types /lookback, asks for a lookback or review of finished work, or says yes to the offer. When a substantial piece of work finishes, offer a short lookback in one line and wait. Compares what was planned with what happened and draws at most three lessons ('when X, do Y'). Does not save notes, and does not change skills, rules, or templates."
---

# Lookback

> Compare the plan with what happened, and keep at most three lessons.

**Stage:** Learn back. **Before:** the finished work, with its brief and its result. **Next:** `knowledge-capture` for the user's own insight, `continuous-learning` for how the agent should work. Each only for a lesson the user picks.

## When to use

- The user types `/lookback`, or asks to look back on finished work.
- The work has ended. If it is still running, say so and wait.

This skill finds lessons. It does not keep them. It is not a progress report, and not a search for someone to blame.

## The one-line offer

You may offer this skill when all of these are true:

- The work is finished: the task is done, or the deliverable is shipped.
- The work was substantial: it had a written brief or plan, or it took more than one hand-off, or it ended in a surprise.
- You have not already offered it for this work.

Offer in one line after you report the result, for example: "That is finished. Want a short `/lookback`?" Then wait.

- Only a yes starts it. If they say no or do not answer, drop it for this work.
- Do not begin in the same reply as the offer.
- Do not offer after a small task.

## Steps

### 1. Start from the record

Gather what was written: the brief or plan, the result, and any council summary or premortem page. Work from the record, not from memory. Keep facts, names, and numbers exactly, and mark each gap `TBC`. If there is no written plan, ask the user for one line on what was meant, and wait.

### 2. Compare

1. Set planned against happened, line by line: goal, done-when, time, cost. Mark each as met, partly met, missed, or changed along the way.
2. For each gap and each surprise, including the good ones, ask why until you reach a cause someone could act on next time. Separate a bad decision from bad luck. A good decision can still end badly. Mark each cause as fact or guess.
3. If a premortem was run, say which predicted failures happened and which were missed.

### 3. Draw the lessons

Draft at most three lessons, each as "when X, do Y", with the evidence it rests on. Test each one: would it change what happens next time? If not, drop it. If nothing passes, say no lesson is worth keeping.

For each lesson, suggest where it belongs: how the user thinks or decides, how the agent works, or a fix to a named skill, template, or checklist.

### 4. Write the lookback

Reply in the user's language. Lead with one line on how the work ended against the plan. Then:

- Planned against happened.
- The causes, each marked fact or guess.
- Up to three lessons, each with where it belongs.
- One thing that worked and should be kept.

Keep it short enough to read in one pass.

## Done when

The user has the lookback in chat. Then stop and wait.

## Do not

- Redo or continue the work.
- Save a note, write memory, or change a skill, template, or checklist.
- Treat a lesson the user has not picked as a decision.

## Credit

The comparison (what was planned, what happened, why, what to do next time) follows the after-action review used by the US Army.

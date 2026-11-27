---
name: premortem
description: "Use only when the user types /premortem, asks to stress-test or pre-mortem a plan they have already chosen, or says yes to the offer. When a chosen plan is about to be committed to something hard to undo (spend, sign, launch, deploy, publish, send to outsiders), offer it in one line and wait. Attacks the plan, ranks how it could fail, and says what to change. Does not decide for them, and does not do the task."
---

# Premortem

> Assume the plan has already failed. Work backwards to the most likely reasons, then say what to change.

**Stage:** Decide. **Before:** `council`, if there was a choice to make. **After the work:** `lookback` can compare these failure stories with what happened.

## When to use

- The user types `/premortem`, or asks to stress-test a plan.
- One plan is already chosen. This skill ends in what to change, not in which way to go. If a choice is still open, that is `council`.

Do not start this unasked beyond the one-line offer below. Do not do the underlying task.

## The one-line offer

You may offer this skill when all of these are true:

- A plan is chosen, not still being compared.
- The next move is hard to undo: spending money, signing, launching, deploying, publishing, or sending to an outside party.
- You have not already offered it for this plan.

Offer in one line at the end of your reply, for example: "This is hard to undo once it goes out. Want a `/premortem` first?" Then wait.

- Only a yes starts it. If they say no or do not answer, drop it for this plan.
- Do not begin in the same reply as the offer.
- Do not offer for small work that is easy to undo.
- The offer is not a gate. If they have already said go, do what they asked.

## Steps

### 1. Start from their material

Read the plan in their own words, then the brief, files, and earlier decisions it points to. Keep their facts, names, and numbers exactly. Mark each gap `TBC`. If there is no written plan, say it is too thin to attack and ask for it.

### 2. Attack the plan

1. Restate the plan in three lines: what is being committed, by when, and what success looks like. If there is no test for success, stop and say the brief needs settling first.
2. Assume it failed: "It is three months later, and this did not work." Write five to eight specific stories of how. Not general categories. Cover a wrong belief, a person or company the plan depends on, time and money, how the other side reacts, bad luck, and a slip in doing the work.
3. For each story, say how likely it is, how bad, whether it can be undone, and the earliest sign the user would see. Mark each as fact or guess.
4. List the beliefs the plan rests on that nobody has checked. Say which can be checked cheaply before committing.
5. Rank the stories and pick the top three. For each, propose one change: prevent it, limit the damage, or add a checkpoint with a way out. Or say "accept it", and why.
6. Give one verdict: go, go with changes, check first, or rethink.

### 3. Write one page

Reply in the user's language. Lead with the verdict in one line. Then:

- The plan in three lines.
- The ranked failure stories.
- The unchecked beliefs, and the cheapest check for each.
- The top three changes.
- The warning signs to watch once the work starts.

## Done when

The user has one page that leads with a verdict. Then stop and wait. The verdict is a recommendation.

## Do not

- Decide for the user.
- Edit the plan, run a check, apply a change, or start the work.
- Write a file.
- Invent a fact, figure, date, or name.

## Credit

The premortem method is from Gary Klein, ["Performing a Project Premortem"](https://hbr.org/2007/09/performing-a-project-premortem), Harvard Business Review, September 2007.

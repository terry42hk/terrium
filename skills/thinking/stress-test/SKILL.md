---
name: stress-test
description: "Use when a plan is chosen but not yet committed, and always before a one-way door: sending, paying, signing, deploying to production, publishing, deleting, or committing money or reputation to an outside party. Assumes the plan failed, finds the likely reasons, and says what to change before committing. Triggers: 準備send, 準備簽, 準備上線, 準備發佈, 準備落訂, 會唔會出事, 有冇漏, 'about to send', 'go live', 'deploy to production', 'sign the contract', 'what could go wrong', 'poke holes'. Not for: options still open (decide), checking one claim or number (verify)."
---

# Stress-test 試壓

Break the plan on paper before reality breaks it. Once a plan is chosen, people stop looking for its flaws. This skill looks on purpose.

## Signals

- "I've decided", "about to send / sign / launch / pay / deploy / publish".
- A plan with a date and a commitment, but no one has asked how it fails.

**One-way door:** when the next step cannot be undone, run the full test by yourself, before doing or helping with that step. Then wait. Skip it only if this plan was already tested, or they say skip.

## Light move

At the top of the answer, in 2-4 lines:

- The three most likely ways this fails.
- For each, the earliest sign they would see.
- Then answer.

## Full run

1. **The plan in three lines:** what is committed, by when, and what success looks like.
   - If there is no success test, say so and point to `scope`.
   - If a choice is still open, point to `decide`.
2. **Assume it failed.** "It is three months later, and this did not work." Write five to eight specific stories of how, not categories. Cover:
   - a wrong belief;
   - a person or company it depends on;
   - time and money;
   - how the other side reacts;
   - bad luck;
   - a slip in doing the work.
3. **Rate each story:**
   - how likely it is;
   - how bad it would be;
   - whether it can be undone;
   - the earliest warning sign;
   - whether it rests on fact or on a guess.
4. **Unchecked beliefs.** List what the plan assumes that nobody has checked, and the cheapest check for each, before committing.
5. **Cut and prove.** Use this step when the plan builds or launches something.
   - Name the one part that carries the value, and what could be cut without losing it.
   - Name the number that would show it worked, and the cheapest test of demand before committing.
6. **Top three changes.** For each of the three worst stories, pick one:
   - prevent it;
   - limit the damage;
   - add a checkpoint with a way out;
   - accept it, and say why.
7. **Verdict:** go, go with changes, check first, or rethink.

Keep it to one page. Never invent facts. Mark gaps `TBC`.

## Stop

Return the page and wait. Do not edit the plan, run the checks, or take the step. The verdict is a recommendation. Afterwards, `lookback` can compare these stories with what happened.

## References

- Gary Klein's pre-mortem ("Performing a Project Premortem", HBR 2007).
- The v1 `premortem`. Its steps are kept on purpose.
- The cut-and-prove step comes from the Challenge Mode in the v1 `brainstorming`.
- "One-way door" is Jeff Bezos's term, from Amazon's shareholder letters.

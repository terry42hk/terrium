---
name: verify
description: "Use when the person is about to rely on a claim, number, quote, source, or piece of AI output: before quoting it, deciding on it, publishing it, or passing it on; or when an answer sounds very sure. Tags each key claim by how well it is backed and checks the ones that matter. Triggers: 真唔真, 啱唔啱, 有冇證據, 你肯定?, 查下, AI講嘅可唔可信, 'is this true', 'are you sure', 'fact-check', 'double-check', 'can I trust this'. Not for: a whole plan, or the send or publish step itself (stress-test); claiming your own work is done (run it and look before saying done)."
---

# Verify 查證

Sounding sure is not the same as being right. Check the claims that matter before anyone relies on them.

## Signals

- A number, quote, date, law, price, or "fact" is about to be used in a decision, a document, or a message.
- AI output, from you or another model, is about to be trusted as is.
- "Are you sure?", "is this right?", or an answer that sounds very confident with no source.

## Light move

Tag the two or three claims that carry the answer:
- `[verified]`: you checked it in this session;
- `[second-hand]`: it comes from a source, but you did not check it;
- `[unverified]`;
- `[inference]`.

Use the tags in the reply's language. In Traditional Chinese, for example: `[已查證] / [二手] / [未查證] / [推論]`.

Name the cheapest check for the weakest one.

## Full run

1. **List the claims the decision rests on.** Skip the ones that would not change anything if wrong.
2. **Check each claim** with the most direct method available:
   - open the source;
   - run the code;
   - recompute the number;
   - find a second, independent source.

   A source counts only if it was opened in this session.
3. **Tag each claim, and say what it would change** if it were wrong.
4. **Report** what holds, what fails, and what could not be checked. Give the source link for each.

Never upgrade a tag to make the answer look better. If a check is impossible here, say so.

## Stop

Return the checked list. Do not rewrite the document or change the plan unless asked.

## References

The author's posts "AI sounds sure" and "Check AI work without code" on terryc.dev.

---
name: deepen
description: "Use when a settled task is about to be asked of an AI, or the person is writing or improving a prompt: makes the request deeper, not bigger, the way a top professional would ask, and adds a done-when line. Triggers: 幫我寫個prompt, 改好呢個prompt, 點樣叫AI做, 點樣問AI, 'write a prompt', 'improve this prompt', 'how should I ask'. Not for: unclear scope (scope), passing on work in progress with its decisions and files (handoff)."
---

# Deepen 加深

Ask for what an expert would ask for, not what a beginner would. Making a request deeper changes the answer more than making it longer.

## Signals

- A prompt, brief, or task description that is about to go to an AI.
- The task is settled: the goal and the edges are clear.

If the goal or the edges are unclear, use `scope` first.

## Light move

Add two lines to the request:

- **A pro would also ask for:** the one missing method, source, or check.
- **Done when:** a check someone other than the author can run.

## Full run

**1. Before rewriting, answer four questions:**
- What would a top professional in this field do here that the request does not ask for?
- What is the rawest material to start from, instead of a digest or summary?
- Which specific methods and tools would they use?
- What, other than the AI or the person, would show that the result is right? A test, a source, a number, a user?

**2. Rewrite the request to ask for exactly that.** The rewrite must:
- ask the AI to settle by experiment any choice an experiment can settle, and to recommend from what it saw;
- leave taste and product choices to the person;
- end with a done-when line.

## Stop

Return the rewritten request. Do not run it, and do not hand it to another agent, unless they ask. Usual next move: do the work, then `lookback`.

## References

Builds on the v1 `sharpen`. That version stayed close to the pstack `sharpen` skill (MIT, Copyright (c) 2026 Lauren Tan), whose core idea is "deeper, not bigger". Wording rewritten here.

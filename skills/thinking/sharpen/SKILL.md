---
name: sharpen
description: "Use only when the user types /sharpen or asks to sharpen a prompt for a task they can already name. Makes the task deeper, not bigger, then rewrites the prompt. Do not start it unasked, and do not do the task."
---

# Sharpen

> Make the task deeper, not bigger, then rewrite the prompt.

**Stage:** Do it. **Before:** `shape`, or any settled brief. **After the work:** `lookback`.

## When to use

- The user types `/sharpen`, or asks you to sharpen a prompt.
- They can already name the task, and want a better instruction to hand to an agent.

Do not start this unasked. Do not do the underlying task.

## Steps

### 1. Answer four questions first

1. What would a top professional in this field do here that the user is not asking for?
2. What is the rawest material that professional would start from, instead of what has already been digested?
3. Which specific methods and tools would they use?
4. What, other than you or the user, would show the result is right?

### 2. Rewrite the prompt

Rewrite their prompt to ask for exactly that.

The rewritten prompt must tell the agent to prototype any choice an experiment can settle, and to recommend an option based on what it observed. Leave product or preference choices that no experiment can settle for the user.

## Done when

The user has one rewritten prompt, with the four answers above it. Then stop.

## Do not

- Add new goals. Deeper means better evidence and method for the same task.
- Start the work, unless the user then asks you to run the prompt.

## Credit

Adapted from the `sharpen` skill in [pstack](https://github.com/backnotprop/pstack). pstack is MIT licensed:

> Copyright (c) 2026 Lauren Tan
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

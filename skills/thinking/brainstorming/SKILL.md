---
name: brainstorming
description: "Use when the user asks to brainstorm or design before building, or says yes to using this skill. For starting from zero, or building something new that needs a design. Turns an idea into a clear intent and a design or spec the user can review. Does not implement until they approve."
---

# Brainstorming

> Turn an idea into a design the user has approved, before anything is built.

**Stage:** Get clear. **Before:** `reframe`, if they could not yet name the problem. **Next:** `council` if a go/no-go remains, `premortem` if the design is chosen and hard to undo.

## When to use

- The user asks to brainstorm or design ("brainstorm", "let's design", `/brainstorming`).
- They are starting from zero, or building something new. A designed change to something that already exists also counts.

If they mention a design in passing, ask once whether to use this skill, then wait. If a direction already exists and only the scope is fuzzy, that is `shape`.

## The gate

Do not implement until the user has approved the design you just presented. Until that yes: no production code, no scaffolding, no commit, no deploy, nothing sent.

The amount of ceremony scales with the task. The gate does not. A small change may need two sentences in chat and a yes. Presenting a design and starting work in the same reply is skipping the gate.

## Steps

### 1. Classify the request, and say it out loud

Name the path before the first question, so the user can override it.

- **Spike:** a feasibility question ("can we…", "is it possible…"). The output is an answer, not work you keep. State the question and the probe in two or three sentences, get a nod, investigate cheaply, and report a recommendation. Anything built is throwaway.
- **Bounded:** a well-scoped change to something that exists and can be read now. Ask only the questions that matter, present a short design in chat, and wait for a yes. No spec file.
- **Architectural:** a new project, a new subsystem, or a change to how pieces fit together. Follow every step below, including a written spec.

When in doubt, take the heavier path. If hidden complexity shows up mid-task, stop, say so, and step up. Never step down mid-task.

### 2. Challenge the premise

Ask why, up to five times, before exploring how. If the request is not the root need, restate the need with the user first. If the request bundles several independent pieces, split it and design only the first.

### 3. Read what exists

Read the relevant notes, code, and recent changes before proposing anything.

### 4. Ask one question at a time

Focus on purpose, limits, and how success will be judged. Prefer questions with options the user can pick from.

### 5. Propose and design (architectural path)

Offer two or three approaches with trade-offs. Lead with your recommendation, and cut what is not needed. Present the design in sections sized to their complexity, and check after each one. Cover structure, pieces, data flow, failure cases, and how you would know it worked.

Prefer small units with one purpose and a clear interface. Follow existing patterns.

### 6. Stop and wait

Wait for an explicit yes on the design. On the architectural path, then write a spec: propose the file path first, review it yourself for placeholders, contradictions, and vague wording, and ask the user to review it. Wait again.

## Optional: challenge the design

After the design is agreed, offer this once. If they accept, ask as real questions: is the pain real, what is the one thing to ship, how will they know it worked, and what is the biggest risk and can it be undone. Summarize what survived and what was cut. If the design changed, present it again and wait again.

## Done when

- Spike: a recommendation.
- Bounded: a design approved in chat.
- Architectural: an approved design and a written spec the user has reviewed.

## Do not

- Start this unasked, or treat a passing mention as a yes.
- Implement, scaffold, commit, or deploy before an explicit yes.
- Keep spike code unless the user asks for it in a new request.
- Start an implementation plan on your own after approval. Ask what comes next.

## Credit

Adapted from the `brainstorming` skill in [Superpowers](https://github.com/obra/superpowers), which is MIT licensed. The "ask why five times" step is the 5 Whys method from Toyota.

> Copyright (c) 2025 Jesse Vincent
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

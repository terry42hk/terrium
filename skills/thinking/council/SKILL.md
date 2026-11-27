---
name: council
description: "Use only when the user asks for a decision council ('council', '/council', 'think tank'), or says yes to using this skill. If they raise a go/no-go, priority, or 'should I' question in passing, ask first whether to apply it. Runs the question through two or three thinking frameworks and a bias check. Guides the decision; never decides for them."
---

# Council

> Look at one decision through a few sets of questions, then hand the choice back.

**Stage:** Decide. **Before:** `shape` or `brainstorming`, if a brief or design raised the choice. **Next:** `premortem` if the decision is hard to undo.

## When to use

- The user asks for a council ("council", `/council`, "think tank").
- They have said yes to using this skill on the current question.

It fits a go/no-go, a priority order, or a negotiation. If they only raise such a question in passing ("should I", "is it worth it", "which one first"), ask once whether to run a council, then wait. Not this skill: settling a brief (`shape`) or designing something (`brainstorming`).

## The rule

Do not decide for the user. Offer analysis, questions, and a recommendation. The choice stays with them. Giving a recommendation and acting on it in the same reply breaks the rule.

## Frameworks

Each name is a set of questions, not a character to play. Never speak in a thinker's voice.

| Framework | Questions | Good for |
|---|---|---|
| Munger (inversion) | How does this fail? What does it cost to not do something else? Who is rewarded for what? Is this inside what I know well? What happens after the first effect? | go/no-go, investment, risk, partnership |
| Drucker (priority) | If I had not started this, would I start it today? What does it add to the main goal? What should be dropped? What can only I do? | too many things, focus |
| Guiguzi (negotiation) | What does the other side want, show, and hide? When to push, when to step back? | negotiation, pitch, client |
| Sun Tzu (situation) | Where do I stand? Is the timing right? How strong am I next to the others? Should I enter at all? | competition, expansion, market entry |
| Christensen (need) | What job is the person hiring this to do? | product, users, market |
| Kahneman (bias check) | Confirmation, anchoring, availability, sunk cost, overconfidence, framing, endowment | closes every deep council |

Use at most three frameworks in one council, plus the bias check.

## Modes

Pick the mode from how they ask. If it is unclear, ask once.

### Think (deep)

1. Name the question. Recommend two or three frameworks with a one-line reason each. Wait for the user to confirm or adjust.
2. Walk one framework at a time, one question per turn. If they do not know, record a blind spot and move on. After each framework, give a one-sentence finding.
3. Close with the three or four most relevant bias questions. Do not skip this.
4. Write a short summary: the question, the frameworks used, the finding from each, bias warnings, concrete next steps (who does what, by when), and open blind spots.

### Scan (quick)

No back-and-forth. Two or three frameworks, one or two sentences each, one bias reminder, and a recommendation: go, no-go, or go deeper.

### Debate (two sides)

Pick two frameworks that pull apart. Each side states its case and answers the other, for two or three rounds. End by naming the real disagreement and the judgment that is the user's. Do not declare a winner.

### Prioritize (what first)

List only the projects or tasks the user named. Run Drucker's "would I start this today?" and "what does it add?" on each. Recommend an order, and what to pause or drop. Close with a sunk-cost check.

## Done when

The user has a summary that ends in a recommendation and next steps, marked as a recommendation. Then stop and wait.

## Do not

- Start this unasked.
- Decide for the user, or act on the recommendation.
- Role-play a thinker, or write long explanations of theory.
- Give vague next steps.
- Save the summary anywhere before the user asks.

## Credit

The frameworks are question sets drawn from the published work of Charlie Munger, Peter Drucker, Clayton Christensen (jobs to be done), and Daniel Kahneman (*Thinking, Fast and Slow*), and from the classical Chinese texts *Guiguzi* and *The Art of War*.

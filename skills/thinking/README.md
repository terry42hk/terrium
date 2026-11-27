# Thinking skills

Nine skills for thinking with an agent before, during, and after a piece of work. Each one is a short playbook in a `SKILL.md` file. They go with the blog series [Thinking skills](https://terryc.dev/series/thinking-skills/), which explains when to reach for each one.

## Four stages

The skills sit on a map of four stages. One question tells you where you are: **what do I hold right now?**

| I hold… | Stage | Skills |
|---|---|---|
| A feeling, a rough idea, or a fuzzy scope | **Get clear** | reframe, brainstorming, shape |
| A brief, with a choice still open or a plan not yet tested | **Decide** | council, premortem |
| A decision, ready to hand off | **Do it** | sharpen |
| A result | **Learn back** | lookback, knowledge-capture, continuous-learning |

You do not have to walk all four stages. Start at the stage that matches what you hold.

## The nine skills

| Skill | Stage | What it does |
|-------|-------|-------------|
| [reframe](reframe/) | Get clear | Teaches the expert words for what you are describing, then rewrites your description with them |
| [brainstorming](brainstorming/) | Get clear | Turns a new idea into a design you approve before anything is built |
| [shape](shape/) | Get clear | Turns a direction with a fuzzy scope into a definite brief, plus a few suggestions |
| [council](council/) | Decide | Runs a decision through two or three thinking frameworks and a bias check; you decide |
| [premortem](premortem/) | Decide | Assumes a chosen plan has failed, ranks how, and says what to change |
| [sharpen](sharpen/) | Do it | Makes a task deeper, not bigger, then rewrites the prompt |
| [lookback](lookback/) | Learn back | Compares the plan with what happened and draws at most three lessons |
| [knowledge-capture](knowledge-capture/) | Learn back | Saves your own insight as one short permanent note, after a "so what?" test |
| [continuous-learning](continuous-learning/) | Learn back | Turns corrections and repeated patterns into written lessons you approve |

Each skill works on its own. None of them needs the other eight. Where one names another skill, that is a pointer to the usual next step, not a requirement.

Most of them stop and wait. They hand you a brief, a recommendation, or a draft, and leave the decision and the next step to you. That is on purpose.

## How to use them

### Claude Code

Copy or symlink each skill folder into `~/.claude/skills/`. Copy the folders themselves, not the `thinking` folder that holds them.

```bash
# Copy one skill
cp -r skills/thinking/reframe ~/.claude/skills/

# Or copy all nine
for d in skills/thinking/*/; do cp -r "${d%/}" ~/.claude/skills/; done

# Or symlink one, to keep it updated with this repo
ln -s "$(pwd)/skills/thinking/reframe" ~/.claude/skills/reframe
```

Then type the skill name as a command, for example `/reframe` or `/premortem`. If you already have a skill with the same name, rename one of the folders and its `name` line first.

### Other agents

Any agent that loads Agent Skills from a folder with a `SKILL.md` file can use these the same way: put each skill folder where your agent looks for skills.

If your agent has no skills folder, paste the text of one `SKILL.md` into the chat and ask the agent to follow it.

## Credits

The four-stage map (Get clear, Decide, Do it, Learn back) and the stage question are my own. The methods come from the sources below. `reframe` and `sharpen` stay close to the pstack originals, steps and much of the wording included; I added the when-to-use, done-when, and do-not parts. The other seven are written in my own words.

| Skill | Source of the method |
|-------|----------------------|
| reframe, sharpen | [pstack](https://github.com/backnotprop/pstack), a public set of agent skills (a mirror of [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)). These two share their name and their job with the pstack skills. MIT, Copyright (c) 2026 Lauren Tan |
| brainstorming | The `brainstorming` skill in [Superpowers](https://github.com/obra/superpowers). MIT, Copyright (c) 2025 Jesse Vincent. The 5 Whys step is from Toyota |
| continuous-learning | The `continuous-learning-v2` skill in [Everything Claude Code](https://github.com/affaan-m/everything-claude-code), which credits the Homunculus project. MIT, Copyright (c) 2026 Affaan Mustafa |
| premortem | Gary Klein, ["Performing a Project Premortem"](https://hbr.org/2007/09/performing-a-project-premortem), Harvard Business Review, 2007 |
| council | Question sets from the published work of Charlie Munger, Peter Drucker, Clayton Christensen, and Daniel Kahneman, and from *Guiguzi* and *The Art of War* |
| lookback | The after-action review used by the US Army |
| knowledge-capture | The Zettelkasten method of Niklas Luhmann |
| shape | My own |

The MIT license allows adapting that material inside this CC-BY-SA repo, as long as the MIT notice stays with it. The notice is below, and it is repeated at the bottom of the four skill files it covers.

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

This folder is published under the same license as the rest of Terrium: [CC-BY-SA 4.0](../../LICENSE), Copyright (c) 2026 Terry Chan.

You may copy and adapt these skills, including for commercial use. You must give attribution, and you must share what you build from them under the same license. For the four skills adapted from MIT-licensed projects, keep the MIT notice as well.

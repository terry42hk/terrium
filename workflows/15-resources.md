# 15. Resources and Credits

Fleet path, last note. [Super-agent vs Soft CoS](20-super-agent-vs-soft-cos.md) is optional, after this set.

Places to read next, limited to sources this repo already uses or to pages checked for this update. If a title below has no URL, this repo never stored one, and none is guessed here.

Honest takes match the style of [Curated Skills](../skills/curated.md) and [Tools](../tools/README.md).

---

## Contents

- [In this repo](#in-this-repo)
- [Talking to an agent](#talking-to-an-agent)
- [Claude Code](#claude-code)
- [Practice already cited here](#practice-already-cited-here)
- [PARA and the vault skeleton](#para-and-the-vault-skeleton)
- [Skills and tools](#skills-and-tools)
- [Super-agent design](#super-agent-design)
- [Credits](#credits)

---

## In this repo

Start with notes 01–03 if you are about to ask an agent for work. Start with 10–15 if you are here for many desks. Start with the course if you are here to learn Claude Code. The numbers match the [workflows index](README.md).

| Read | Why |
|:---|:---|
| [01. How to talk to AI](01-talking-to-ai.md) | What you want, what finished looks like, what not to touch, and how you know it worked. |
| [02. How to learn AI](02-learning-ai.md) | A real pain first, then the page that names the wall. A vault for what you keep. |
| [03. Why a Markdown vault](03-why-a-markdown-vault.md) | Chat is short-term. The folder is the memory you can search, correct, and hand to the next model. |
| [10. Fleet Architecture](10-architecture.md) | The routing picture and the board loop, in one place. |
| [11. Principles](11-principles.md) | The checklist to follow when you copy the pattern. |
| [12. Soft Chief of Staff](12-soft-cos.md) | One job, anti-jobs, one-line redirect, one GM door. |
| [13. Fleet board, empty wake, PROOF](13-fleet-board-empty-wake-proof.md) | Start, finish, block, silence, and the four fields. |
| [14. Mac-first vault](14-mac-first-obsidian-iparag.md) | Public folder roles and the sync pattern. |
| [Claude Code Concepts](../claude-code-concepts/) | Twelve lessons. Left as they were. |
| [Glossary](../claude-code-concepts/glossary.md) | Short definitions for the course. |
| [Friend starter](../tools/friend-starter.md) | How a starter should present. The pack itself is not in this repo. |
| [20. Super-agent vs Soft CoS](20-super-agent-vs-soft-cos.md) | DeepSeek's Super-agent essay set next to this fleet. |

---

## Talking to an agent

Sources behind the four questions on [How to talk to AI](01-talking-to-ai.md).

| Source | Why it is listed |
|:---|:---|
| [Crash Course Linguistics #6: Pragmatics](https://www.youtube.com/watch?v=MPwpk-YgvjQ) | A short video on why requests hide in implicature, and why you say the four things out loud. |

---

## Claude Code

The course in this repo is the narrative. The product docs are the vendor's.

| Source | Why it is listed |
|:---|:---|
| [Claude Code overview](https://code.claude.com/docs/en/overview) | Current docs home for the product the course teaches. |
| [Hooks](https://code.claude.com/docs/en/hooks) | Reference behind [Hook Patterns](31-hooks-patterns.md). The older `docs.anthropic.com` hooks URL used in that guide redirects here. |
| [Skills](https://code.claude.com/docs/en/skills) | Reference behind [Curated Skills](../skills/curated.md). The older docs URL redirects here. |
| [Advisor strategy](https://claude.com/blog/the-advisor-strategy) | Linked from the glossary. The blog path redirects to Anthropic's current article. |

Hooks and skills in daily use are still the workflow guides in this repo. The docs above are where a command-level detail belongs when a guide intentionally stays at the concept.

---

## Practice already cited here

These shaped the file and context habits the fleet board sits on. They are already linked from [File-Driven Workflow](35-file-driven-workflow.md) unless noted.

| Source | What I use it for |
|:---|:---|
| [Martin Fowler — Context Anchoring](https://martinfowler.com/articles/reduce-friction-ai/context-anchoring.html) | Put stable context in files the agent can re-read, instead of hoping the chat remembers. |
| [Martin Fowler — Context Engineering for Coding Agents](https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html) | The wider argument for designing what the agent sees. |
| [Visual Studio Magazine — In Agentic AI, It's All About the Markdown](https://visualstudiomagazine.com/articles/2026/02/24/in-agentic-ai-its-all-about-the-markdown.aspx) | Already cited from File-Driven Workflow. Markdown is the durable format; the fleet board is one use of that idea. |
| [Cursor Forum — PROJECT_JOURNAL](https://forum.cursor.com/t/the-project-journal-ai-context-retention-for-complex-projects/140281) | A journal file as memory across sessions. The fleet board is the same instinct, with stricter verbs. |

**"My chief of staff, Claude Code"** is listed by title in [Tools → Reference Reading](../tools/README.md). This repo never stored a URL for it, so none is added here. That piece is about parallel subagents inside one Claude Code session. [Soft CoS](12-soft-cos.md) is separate one-job desks, a router, and a board.

**"I Stopped Collecting Skills. Started Wiring Them Into Loops"** and **"10 Patterns from Claude Code's Source"** are the same kind of entry: titles already in the tools note, no URL kept here, so no URL added.

---

## PARA and the vault skeleton

| Source | Why it is listed |
|:---|:---|
| [The PARA Method — Forte Labs](https://fortelabs.com/blog/para/) | Tiago Forte's write-up of Projects, Areas, Resources, and Archives. |
| [The PARA Method — Building a Second Brain](https://buildingasecondbrain.com/para) | The short public overview of the same method. |

[Mac-first vault](14-mac-first-obsidian-iparag.md) borrows those four roles, then adds Inbox, Knowledge, and Daily. Area in that skeleton is PARA's Areas. The extension is ours; the four-folder idea is Forte's.

---

## Skills and tools

Community skills and standalone tools already have honest notes. Extending them with a second copy would drift.

- [Curated Skills](../skills/curated.md) — collections I have actually used, including Anthropic's skill patterns and the verification-before-completion habit that sits next to PROOF.
- [Tools](../tools/README.md) — extraction, skill frameworks, Chinese text, knowledge tools.
- [Friend starter](../tools/friend-starter.md) — presentation only, for a BOT Creator desk staging something a friend can import later.

PROOF's "evidence before a victory lap" has a cousin in the curated **verification-before-completion** skill: run the check, then claim done. PROOF tells a human which four fields to read. The skill tells an agent to show the command output. They stack. Neither one replaces [Verification](37-verification-workflow.md) inside a coding session.

---

## Super-agent design

The compare page summarizes these. Both URLs were checked for this update. No further DeepSeek URL is guessed here.

| Source | Why it is listed |
|:---|:---|
| [Exploring Super-agent Design (English translation)](https://offloop.org/learn/exploring-deepseek-super-agent-design) | Full English translation of the DeepSeek Harness team's architecture essay. |
| [Super-agent 设计探索 (Chinese reprint)](https://blog.eimoon.com/p/deepseek-super-agent-design/) | Chinese reprint of the same essay. |

[Super-agent vs Soft CoS](20-super-agent-vs-soft-cos.md) is this repo's reading of that essay against the Soft CoS pages. The essay stays under its authors' terms.

---

## Credits

- **Terry Chan**, [Terrium](https://github.com/terry42hk/terrium). The fleet pages in this update are practice notes in the same repo, under [CC-BY-SA 4.0](../LICENSE). Attribute Terry Chan / Terrium when you share or adapt them, and keep the same license on the adaptation.
- **Anthropic**, for Claude Code and the public docs linked above. The twelve-lesson course is this repo's explanation of that product. It is not an official manual, and this update does not change the lessons.
- **Tiago Forte**, for PARA, linked above. IPARAG in this repo is a public skeleton built on that method, not a Forte Labs product.
- **DeepSeek Harness team**, for the Super-agent essay linked above. Yujia Qiao wrote it with the team. The English page is a translation and the Chinese page is a reprint. [Super-agent vs Soft CoS](20-super-agent-vs-soft-cos.md) is this repo's comparison, under the same CC-BY-SA terms as the other fleet pages.
- **The authors already named** in [Curated Skills](../skills/curated.md) and [Tools](../tools/README.md): 李继刚, Anthropic's published skill patterns, the Humanizer lineage (nicekate, blader, hardikpandya), Paul Bakaus, and the tool authors in the tools tables. Their entries stay the source of those recommendations.
- **Friends running desks**, including on Grok Bot. These pages teach the routing and board pattern in public. Product behavior stays in each product's own docs. The friend-starter note describes what a folder presents on arrival.

Private vault notes, live rosters, and unpublished personal setup packs are not sources for this list. They stayed off the public repo on purpose.

---

## Related

- [How to Talk to AI](01-talking-to-ai.md)
- [How to Learn AI](02-learning-ai.md)
- [Why a Markdown Vault](03-why-a-markdown-vault.md)
- [Principles](11-principles.md)
- [Fleet Architecture](10-architecture.md)
- [Super-agent vs Soft CoS](20-super-agent-vs-soft-cos.md)
- [Curated Skills](../skills/curated.md)
- [Tools](../tools/README.md)

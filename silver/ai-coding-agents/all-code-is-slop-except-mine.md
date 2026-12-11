---
doc_id: all-code-is-slop-except-mine
title: "All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI"
bronze: "bronze/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.md"
bronze_sha1: 00699c313aa2
source_url: https://www.youtube.com/watch?v=O_zcc6Xl12g&t=12s
doc_type: transcript
topic: ai-coding-agents
topics_secondary: []
language: en
indexed: 2026-11-25
---

# All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI

Transcript of a talk by Lauren Tan (poteto) on the AI Engineer channel (published 2026-11-15) about how the Grok Bot team scales AI coding agents: an inverse trust pyramid, enforceable architecture and lint rules instead of comments, runtime and formal verification, and the result of 11,000 pull requests in a month with about 0.5% reverted. The transcript spells the product name several ways (Grokbot, Graph Bot, Gulp bot, Grabot, Growth Bot); slides are not in the clip.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Transcript | L12-33 | prose | Text before the heading: video description (11,000 PRs in one month, revert rate around 0.5%, TLA+ and Lean, Cursor agents and pstack), three speaker links (x.com/poteto, github.com/poteto, cursor/plugins pstack) and nine timestamps; the heading itself has no content. | [[trusted-agent-environment#Bài nói và diễn giả]] |
| s2 | Transcript › Turning slop into gold | L34-63 | prose | The speaker shipped 3,000 pull requests in one month; thesis that the engineer's job is keeping or improving quality while massively raising productivity; a software factory is about (not blind) trust in the agent's environment; it took six months to get there. | [[trusted-agent-environment#Luận điểm - đầu tư vào niềm tin]] |
| s3 | Transcript › The trust pyramid and codebase quality | L64-103 | prose | Inverse pyramid: two deterministic layers (API design, architecture, refactoring, lint rules, type systems, compilers, tests), then runtime and formal verification, then a little prose (rules, skills, agents.md). Codebase as the agent's largest input and as a garden: 3 PRs to review in 2024 versus about 300 today, and weeds (workarounds, deprecated code, tech debt) that agents copy. | [[trusted-agent-environment#Tháp niềm tin]] |
| s4 | Transcript › Dune and enforceable architecture | L104-133 | prose | Dune, a client framework likened to Next.js for Electron apps, with many constraints and lint rules; useEffect banned in product code; `Electron renderer` and `Electron main` top-level directories with cross imports banned by a dependency graph analyzer and lint rules. | [[trusted-agent-environment#Kiến trúc cưỡng chế được (Dune)]] |
| s5 | Transcript › Replacing comments with lint rules | L134-167 | prose | Agents use Markdown and comments to justify not doing the right thing; in Cursor, imperative timers (setTimeout, requestAnimationFrame, requestIdleCallback) spread and caused garbage collection and jank; 99% of comments banned; lint rules with helpful error messages; every correction becomes a deterministic check until agents can merge most of their own PRs. | [[trusted-agent-environment#Thay comment bằng lint rule]] |
| s6 | Transcript › Runtime verification and feature maps | L168-183 | prose | Code review shrinks to looking at verification artifacts (videos, screenshots, diagrams, formal verification); runtime verification with debugging tools such as Chrome DevTools protocol; feature map as a site map of features from the user's view; custom reusable CLIs in skills. | [[trusted-agent-environment#Runtime verification và feature map]] |
| s7 | Transcript › Formal verification and UI testing | L184-203 | prose | TLA+ model checking for major user flows (notifications across devices and platforms), Lean for algorithms (custom virtualization library, flickering and jittering), property-based UI testing with Bombadil; bugs found already, still experimental and not a silver bullet. | [[trusted-agent-environment#Formal verification và property-based testing]] |
| s8 | Transcript › Spending tokens on verification | L204-229 | prose | Cindy's tweet: untrusted agents six months earlier, 70% of daily tokens on verification now; known techniques once prohibitively expensive made cheap by agents; the state chart skill in pstack for visualizing state machines. | [[trusted-agent-environment#Dồn token cho verification]] |
| s9 | Transcript › 11,000 PRs and a 0.5% revert rate | L230-251 | prose | Team numbers: 11,000 PRs to production last month, a new stable client version about once a day, about 227 contributors in October, reverts steady at about half a percent; startup, typing, opening and switching chats are faster than at launch although the app is still Electron. | [[trusted-agent-environment#Kết quả]] |
| s10 | Transcript › Foundations before software factories | L252-276 | prose | Advice: fix the codebase first (lint rule, then clean up old patterns) and make verification strong, since automating a loop that produces slop produces more slop; then Grok Bot as outer loop (connectors, routines, cloud agents, projects) with the example of fuzzing every release, opening fix PRs and auto-merging them. | [[trusted-agent-environment#Nền móng trước software factory]] |

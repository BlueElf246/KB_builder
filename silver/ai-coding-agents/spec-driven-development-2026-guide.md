---
doc_id: spec-driven-development-2026-guide
title: "Spec-Driven Development (SDD): The Definitive 2026 Guide"
bronze: "bronze/Spec-Driven Development (SDD) The Definitive 2026 Guide.md"
bronze_sha1: fa38af0343bb
source_url: https://www.thebcms.com/blog/spec-driven-development/
doc_type: article
topic: ai-coding-agents
topics_secondary: []
language: en
indexed: 2026-11-25
---

# Spec-Driven Development (SDD): The Definitive 2026 Guide

BCMS blog guide by Momčilo Popov (published 2026-05-11) on spec-driven development: definition, comparison with vibe coding, TDD and BDD, the four-phase loop, EARS notation, eight tools, workflows for Claude Code, GitHub Copilot and Cursor, pitfalls, best practices and FAQ. The clip lost some command blocks and the body of the worked example.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | TL;DR - Spec-driven development in 60 seconds | L12-26 | prose | Opening paragraphs before the heading define SDD (executable, version-controlled spec as single source of truth), date it to 2025 as a response to vibe coding and list the tools that shipped a flavor; six TL;DR bullets: spec as artifact, why now, 4 phases, tools, EARS, ~3–10× higher first-pass success (early adopter reports). | [[spec-driven-development#Tóm tắt nhanh]] |
| s2 | What is spec-driven development? | L27-40 | prose | Spec as primary executable artifact and code as regenerable output; four properties (versioned in `specs/` or `.specify/`, source of truth, structured, executable by an agent) and the contrast with a requirements Word doc whose spec rots within a sprint. | [[spec-driven-development#Định nghĩa]] |
| s3 | What is spec-driven development? › Spec-driven development definition (short version) | L41-44 | prose | One-sentence definition: versioned, structured specifications, not code, are the source of truth; code is generated or maintained against them by humans and agents. | [[spec-driven-development#Định nghĩa]] |
| s4 | Why spec-driven development matters in 2026 | L45-54 | prose | Three failure modes of LLM coding agents (intent drift, context decay, unverifiable output) that a precise spec fixes; the phrase "the spec is the prompt". | [[spec-driven-development#Vì sao SDD quan trọng]] |
| s5 | Why spec-driven development matters in 2026 › The data | L55-60 | prose | GitHub: roughly an order of magnitude fewer "regenerate from scratch" cycles with Spec Kit; AWS Kiro: 40-hour features in under 8 hours of human time; DeepLearning.AI short course in late 2025 (Sandeep Dinesh). | [[spec-driven-development#Vì sao SDD quan trọng]] |
| s6 | Spec-driven development vs vibe coding | L61-77 | table, prose | Vibe coding (term popularized by Andrej Karpathy, early 2025) vs SDD on source of truth, best use, failure mode, reviewability, agent autonomy, onboarding; the two are not enemies, production systems need a spec layer. | [[spec-driven-development#SDD và vibe coding]] |
| s7 | Spec-driven development vs TDD vs BDD | L78-97 | table, prose | Comparison on canonical artifact, order of operations, executor and focus; SDD subsumes parts of BDD and still produces tests, generated from the spec. Followed by an image of the four phases as gears. | [[spec-driven-development#SDD, TDD và BDD]] |
| s8 | How spec-driven development works: the 4 phases | L98-101 | prose | States that Spec Kit, Kiro, OpenSpec and BMAD converge on the same four-phase loop under different names. | [[spec-driven-development#Vòng lặp 4 pha]] |
| s9 | The 4 phases › Phase 1 - Specify (the "what" and "why") | L102-113 | prose | Spec contents: user stories, EARS acceptance criteria, functional and non-functional requirements, out-of-scope notes; slowest and most important phase, repaid 10× downstream. | [[spec-driven-development#Vòng lặp 4 pha]] |
| s10 | The 4 phases › Phase 2 - Plan (the "how") | L114-125 | prose | Technical plan: architecture and rationale, data model, API contracts, libraries constrained by the constitution, migration strategy; output is `plan.md` committed beside the spec. | [[spec-driven-development#Vòng lặp 4 pha]] |
| s11 | The 4 phases › Phase 3 - Tasks (the "in what order") | L126-136 | prose | Atomic, independently shippable tasks, each with one objective, inputs, outputs and an acceptance check; a list a junior engineer could execute. | [[spec-driven-development#Vòng lặp 4 pha]] |
| s12 | The 4 phases › Phase 4 - Implement (the "go") | L137-142 | prose | Agent works through tasks with a verification step per task, iterating bounded by the spec; humans review at every phase boundary. | [[spec-driven-development#Vòng lặp 4 pha]] |
| s13 | EARS notation: writing specs AI agents actually follow | L143-163 | prose | EARS (Alistair Mavin and colleagues, Rolls-Royce, 2009): five patterns (ubiquitous, event-driven, state-driven, unwanted behavior, optional features) with login/sync examples; the constitution as a list of ubiquitous EARS statements. | [[spec-driven-development#EARS notation]] |
| s14 | The top spec-driven development tools in 2026 | L164-167 | prose | Intro to the tool review: landscape exploded between July 2025 (Spec Kit announcement) and early 2026. | [[sdd-tools-and-workflows#Các công cụ SDD]] |
| s15 | Tools › 1. GitHub Spec Kit | L168-177 | prose | Reference implementation open-sourced September 2025: `specify` CLI, prompts and templates for 8 coding tools, model-agnostic, 8 slash commands, no vendor lock-in. | [[sdd-tools-and-workflows#Các công cụ SDD]] |
| s16 | Tools › 2. AWS Kiro | L178-186 | prose | Agentic IDE (VS Code fork) with spec, plan, tasks and code in one workspace; Hooks run test, lint and security scan after every agent action; best for AWS/serverless teams; less portable. | [[sdd-tools-and-workflows#Các công cụ SDD]] |
| s17 | Tools › 3. Claude Code with cc-sdd | L187-194 | prose | SDD skills (`/sdd:specify`, `/sdd:plan`, etc.) since late 2025, for solo developers and small teams; pairs with Spec Kit. | [[sdd-tools-and-workflows#Các công cụ SDD]] |
| s18 | Tools › 4. Cursor (Plan Mode + AGENTS.md) | L195-203 | prose | Read-only Plan Mode plus `AGENTS.md` as constitution; Spec Kit and OpenSpec work via MCP; IDE-first, maximum flexibility. | [[sdd-tools-and-workflows#Các công cụ SDD]] |
| s19 | Tools › 5. OpenSpec | L204-210 | prose | Lightweight framework-agnostic CLI plus spec format (Markdown + YAML frontmatter), no vendor toolchain. | [[sdd-tools-and-workflows#Các công cụ SDD]] |
| s20 | Tools › 6. BMAD-METHOD | L211-217 | prose | Community conventions and prompt packs that predate and influenced Spec Kit; emphasis on the constitution and multi-agent role-play (Architect, PM, QA, Dev). | [[sdd-tools-and-workflows#Các công cụ SDD]] |
| s21 | Tools › 7. Tessl | L218-224 | prose | Commercial platform for enterprise compliance: audit trails, regulated-industry templates, CI integration; fintech, healthtech. | [[sdd-tools-and-workflows#Các công cụ SDD]] |
| s22 | Tools › 8. Google Antigravity | L225-230 | prose | Late-2025 desktop IDE with an "agent first" model where every action originates from a spec; for deeply autonomous agents. | [[sdd-tools-and-workflows#Các công cụ SDD]] |
| s23 | Tools › Choosing a tool: the 30-second rubric | L231-242 | prose | Rubric by situation: Claude Code, Cursor, AWS, Copilot in VS Code, compliance, no lock-in; followed by an image of the same rubric. | [[sdd-tools-and-workflows#Chọn công cụ]] |
| s24 | Spec-driven development with Claude Code (step-by-step) | L243-246 | prose | Intro: canonical workflow with Claude Code and GitHub Spec Kit, lowest friction in early 2026. | [[sdd-tools-and-workflows#Quy trình với Claude Code]] |
| s25 | Claude Code › Step 1 - Initialize | L247-254 | code:shell, prose | `uvx ... specify init my-project --ai claude` scaffolds `.specify/` with `memory/constitution.md`, `templates/`, `scripts/`. | [[sdd-tools-and-workflows#Quy trình với Claude Code]] |
| s26 | Claude Code › Step 2 - Write the constitution | L255-262 | prose | `/constitution`: Claude interviews about project-wide rules and writes `.specify/memory/constitution.md`. | [[sdd-tools-and-workflows#Quy trình với Claude Code]] |
| s27 | Claude Code › Step 3 - Specify the feature | L263-266 | prose | Produces `specs/001-magic-link-auth/spec.md` with user stories, EARS criteria, out-of-scope notes for review; the command itself is missing from the clip. | [[sdd-tools-and-workflows#Quy trình với Claude Code]] |
| s28 | Claude Code › Step 4 - Clarify | L267-272 | prose | `/clarify`: targeted questions on ambiguity (single-use magic links, rate limit by email or IP); answers update the spec. | [[sdd-tools-and-workflows#Quy trình với Claude Code]] |
| s29 | Claude Code › Step 5 - Plan | L273-278 | prose | `/plan` produces `plan.md` (architecture, data model, libraries); review, edit or re-run. | [[sdd-tools-and-workflows#Quy trình với Claude Code]] |
| s30 | Claude Code › Step 6 - Tasks | L279-284 | prose | `/tasks` breaks the plan into a numbered checklist of independently shippable tasks. | [[sdd-tools-and-workflows#Quy trình với Claude Code]] |
| s31 | Claude Code › Step 7 - Implement | L285-292 | prose | `/implement` executes tasks, runs tests after each, commits in logical chunks; whole loop takes 2–6 hours of human time for a non-trivial feature. | [[sdd-tools-and-workflows#Quy trình với Claude Code]] |
| s32 | Spec-driven development with GitHub Copilot | L293-304 | prose, code:shell | Same path with `--ai copilot` and slash commands in the VS Code chat panel; Spec Kit as least opinionated, interoperable layer. The VS Code commands are missing from the clip. | [[sdd-tools-and-workflows#Quy trình với GitHub Copilot]] |
| s33 | Spec-driven development in Cursor | L305-314 | prose | Three paths: Plan Mode + `AGENTS.md`, Spec Kit via MCP, OpenSpec (`openspec.yaml`); inline diff UX speeds up review against a spec. | [[sdd-tools-and-workflows#Quy trình với Cursor]] |
| s34 | A real spec-driven development example | L315-318 | prose | Introduces the example: adding "Save for later" to an e-commerce site. | [[sdd-tools-and-workflows#Ví dụ Save for later]] |
| s35 | Example › The spec (excerpt) | L319-320 | (empty) | Heading only; the excerpt is not in the clip. | skip: heading rỗng, nội dung không có trong bản clip |
| s36 | Example › The plan (excerpt) | L321-322 | (empty) | Heading only; the excerpt is not in the clip. | skip: heading rỗng, nội dung không có trong bản clip |
| s37 | Example › The tasks | L323-324 | (empty) | Heading only; the task list is not in the clip. | skip: heading rỗng, nội dung không có trong bản clip |
| s38 | Example › The result | L325-328 | prose | Single PR with ~8 commits, green tests and a diff readable in 15 minutes because the reviewer already saw the spec. | [[sdd-tools-and-workflows#Ví dụ Save for later]] |
| s39 | Common pitfalls (and how to avoid them) | L329-337 | prose | Six pitfalls: over-specification, under-specification, skipping the constitution, immutable spec, no human checkpoints, specs in Notion with code in Git. | [[spec-driven-development#Lỗi thường gặp]] |
| s40 | Best practices for spec-driven development in 2026 | L338-350 | prose | Ten practices: one spec directory per feature, constitution first, EARS, phase reviews, 1–3 page specs, out-of-scope notes, citing specs in commits, `/clarify`, `/checklist`, durable docs. | [[spec-driven-development#Best practices]] |
| s41 | Is spec-driven development the future of software engineering? | L351-360 | prose | "Yes for some software, no for everything": default for production code within 24 months, vibe coding for throwaway work; an extra spec hour saves three days of agent thrash and three weeks of review. | [[spec-driven-development#Tương lai của SDD]] |
| s42 | Spec-driven development FAQ | L361-362 | (sub-sections only) | Groups nine questions: SDD in AI, vs TDD, vs waterfall, origin, EARS, constitution, existing projects, best tool, vibe coding. | skip: heading chỉ gom các câu FAQ con (s43-s51) |
| s43 | FAQ › What is spec-driven development in AI? | L363-366 | prose | Writing a structured, versioned spec before invoking an agent, replacing ad-hoc prompting with Spec → Plan → Tasks → Implement. | [[spec-driven-development#Định nghĩa]] |
| s44 | FAQ › What is the difference between SDD and TDD? | L367-370 | prose | TDD's primary artifact is a failing unit test; SDD's is the spec, is broader and agent-executable; most SDD workflows still output TDD-style tests. | [[spec-driven-development#SDD, TDD và BDD]] |
| s45 | FAQ › Is spec-driven development the same as waterfall? | L371-374 | prose | No: waterfall locks the spec for months; SDD edits a living, versioned spec in the same repo and PRs. | [[spec-driven-development#SDD và waterfall]] |
| s46 | FAQ › Who created spec-driven development? | L375-378 | prose | No single inventor: Spec Kit (September 2025), Kiro (July 2025), BMAD-METHOD, intent-based programming; EARS by Alistair Mavin (2009); Martin Fowler's "Exploring Gen AI" articles gave vocabulary. | [[spec-driven-development#Nguồn gốc]] |
| s47 | FAQ › What is EARS notation? | L379-382 | prose | Five sentence patterns; every major SDD tool uses EARS or a near-clone because people and LLMs can parse and verify it. | [[spec-driven-development#EARS notation]] |
| s48 | FAQ › What is the "constitution" in spec-driven development? | L383-386 | prose | Project-level rules document (language, framework, testing, accessibility, security, dependency policy) as ubiquitous EARS statements in `AGENTS.md` or `.specify/memory/constitution.md`. | [[spec-driven-development#Constitution]] |
| s49 | FAQ › Can I use spec-driven development on an existing project? | L387-390 | prose | Yes: write a constitution from existing conventions (one hour), use SDD for new features, backfill specs for high-value areas. | [[spec-driven-development#Áp dụng cho dự án có sẵn]] |
| s50 | FAQ › What is the best tool for spec-driven development? | L391-394 | prose | No single best: Spec Kit most portable, Kiro most integrated, cc-sdd lowest-friction terminal, Cursor IDE-first, Tessl for regulated industries. | [[sdd-tools-and-workflows#Chọn công cụ]] |
| s51 | FAQ › Does spec-driven development replace vibe coding? | L395-400 | prose | No, complementary: vibe-code a spike, distill it into a spec, then spec-drive the production version. | [[spec-driven-development#SDD và vibe coding]] |
| s52 | Where to go next | L401-406 | prose | Suggested next step: spend 30 minutes writing one small feature as a Spec Kit-style spec with EARS criteria and run it through Claude Code or Cursor; links to other BCMS guides. | [[spec-driven-development#Bước tiếp theo]] |
| s53 | Try BCMS free | L407-412 | prose | 14-day free trial advertisement for BCMS. | skip: quảng cáo |
| s54 | Try BCMS free (repeated) | L413-417 | prose | Second BCMS headless CMS advertisement. | skip: quảng cáo |

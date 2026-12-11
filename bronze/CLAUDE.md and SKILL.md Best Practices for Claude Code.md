---
title: "CLAUDE.md and SKILL.md Best Practices for Claude Code"
source: "https://medium.com/@emjovi/claude-md-and-skill-md-best-practices-for-claude-code-d0d08dee439f"
author:
  - "[[Emiliano Viada]]"
published: 2026-05-19
created: 2026-12-08
description: "AI-assisted development has already become part of the modern software engineering workflow. But the difference between a useful AI coding a"
tags:
  - "clippings"
---
## A practical guide to using CLAUDE.md and SKILL.md to give Claude Code better context, clearer rules, and reusable engineering workflows.

AI-assisted development has already become part of the modern software engineering workflow. But the difference between a useful AI coding assistant and a frustrating one often comes down to a simple question:

**Did we give it the right context?**

When a new developer joins a project, we usually give them onboarding notes, architecture decisions, coding conventions, setup commands, and warnings about common mistakes.

Claude Code needs something similar.

In Claude Code, two of the most useful files for that job are:

```hs
CLAUDE.md
SKILL.md
```

They may look like simple Markdown files, but used properly, they become part of your engineering workflow.

`CLAUDE.md` gives Claude persistent project context: how the project works, what conventions to follow, what commands to run, and what mistakes to avoid.

`SKILL.md` defines reusable workflows: how to review code, generate release notes, write tests, document APIs, or perform any repeatable engineering task.

The key is not writing more instructions.

The key is writing the right instructions in the right place.

![[raw/attachments/328578873a660345b4fb2fd38264f8a0_MD5.webp]]
[Source](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*y5ySFtzIWgQ4IBoXCSjIJA.png)

## CLAUDE.md: Your Project Memory

`CLAUDE.md` should work like a lightweight onboarding document for Claude Code.

According to Anthropic’s documentation, project memory lives in `./CLAUDE.md` and is intended for team-shared instructions such as project architecture, coding standards, and common workflows.

A good `CLAUDE.md` answers questions like:

```hs
What does this project do?
How do I run it?
How do I test it?
What architecture patterns should I follow?
What should I never change without permission?
```

For example:

```hs
# Project Context

This is a SaaS web application built with Vue 3, Quasar, ExpressJS, MongoDB, and serverless APIs.

## Common Commands

Install dependencies:
pnpm install

Run locally:
pnpm dev

Run tests:
pnpm test

Run lint:
pnpm lint

## Architecture Rules

- Controllers handle request and response only.
- Business logic belongs in services.
- Database access must go through repositories.
- Validate all external input.
- Do not edit generated files.
```

This is the kind of context Claude should not have to rediscover every session.

## What to Put in CLAUDE.md

The best `CLAUDE.md` files are short, specific, and practical.

Anthropic recommends being specific, organizing memories with clear headings, and reviewing them periodically as the project evolves.

In my experience, these are the most valuable sections:

```hs
Project overview
Tech stack
Common commands
Architecture rules
Coding conventions
Testing instructions
Security rules
Known gotchas
```

A useful rule is:

> Put in `CLAUDE.md` what Claude should remember in almost every session.

Do not turn it into a huge documentation dump. Avoid long API docs, old decisions, changelogs, and obvious information Claude can already infer from the codebase.

A small, accurate `CLAUDE.md` is much more useful than a large, noisy one.

## Add Karpathy-Inspired Behavioral Rules

Andrej Karpathy highlights a very important problem: AI coding agents often fail in predictable ways. They make assumptions, over-engineer solutions, modify unrelated files, and declare success too early.

A practical way to reduce those issues is to add a short behavior section near the top of your `CLAUDE.md`.

Here are the four Karpathy-inspired rules I would include:

```hs
## AI Coding Behavior Rules

1. Think before coding.
   Before making changes, understand the request, inspect the relevant code, identify assumptions, and ask a clarifying question when the goal is ambiguous.

2. Simplicity first.
   Implement the smallest solution that solves the problem. Avoid unnecessary abstractions, extra features, or over-engineered patterns.

3. Make surgical changes.
   Modify only the files and code required for the task. Do not refactor, reformat, rename, or “improve” unrelated code unless explicitly asked.

4. Verify the result.
   Define what success means, run the relevant checks when possible, and clearly report what was changed, tested, and not tested.
```

These rules are powerful because they address the most common failure modes of AI-assisted coding.

They tell Claude not just what the project is, but how it should behave while working inside the project.

That distinction matters.

## SKILL.md: Reusable Workflows

If `CLAUDE.md` is project memory, `SKILL.md` is a reusable workflow.

A Skill is useful when you want Claude to perform the same task consistently, such as:

```hs
Reviewing a pull request
Generating API documentation
Writing test cases
Creating release notes
Reviewing database migrations
Preparing a commit message
```

Claude Skills use a `SKILL.md` file with YAML frontmatter and Markdown instructions. The description is important because Claude uses it to decide when the Skill should be used.

## Get Emiliano Viada’s stories in your inbox

Join Medium for free to get updates from this writer.

A simple Skill might look like this:

```hs
---
name: review-changes
description: Review uncommitted git changes, identify risks, suggest tests, and generate a conventional commit message.
---

# Review Changes

Use this skill when reviewing local changes before a commit or pull request.

## Workflow

1. Run `git status`.
2. Run `git diff HEAD`.
3. Summarize the main changes.
4. Identify risks or regressions.
5. Suggest tests to run or add.
6. Generate a conventional commit message.

## Output Format

### Summary
Briefly describe what changed.

### Risks
List potential risks.

### Tests
Recommend tests.

### Commit Message
Suggest one conventional commit message.
```

This keeps repeatable work out of `CLAUDE.md`.

That is important because `CLAUDE.md` should stay focused on global project context, not detailed workflows.

## CLAUDE.md vs SKILL.md

A simple way to decide where something belongs:

```hs
Use CLAUDE.md for:
- Project context
- Architecture rules
- Common commands
- Coding standards
- Security constraints
- Known project gotchas
- General AI behavior rules

Use SKILL.md for:
- Code review workflows
- Release note generation
- API documentation
- Test generation
- Migration review
- PR descriptions
- Repeatable task-specific processes
```

If Claude should know it all the time, put it in `CLAUDE.md`.

If Claude only needs it for a specific workflow, make it a Skill.

## Use Supporting Files for Complex Skills

A Skill does not need to contain everything in one file.

Anthropic’s Skill documentation supports optional files such as templates, scripts, examples, and references that Claude can load when needed.

For example:

```hs
.claude/
  skills/
    write-pr-description/
      SKILL.md
      templates/
        pull-request-template.md
      examples/
        good-pr-description.md
```

This is useful because examples improve consistency.

If you want Claude to write pull request descriptions in a specific style, show it what a good one looks like.

If you want Claude to validate output, include a script.

A good engineering principle applies here:

> Let Claude handle judgment.  
> Let scripts handle deterministic validation.

## Recommended Project Structure

For a serious project, I like this structure:

```hs
project-root/
  CLAUDE.md

  .claude/
    skills/
      review-changes/
        SKILL.md

      write-pr-description/
        SKILL.md
        templates/
          pull-request-template.md

      generate-api-docs/
        SKILL.md
        examples/
          endpoint-example.md
```

This gives you a clean separation between:

```hs
Project memory
Behavior rules
Reusable workflows
Templates and examples
```

It is simple enough for a solo developer and structured enough for a team.

## Maintain These Files Like Code

`CLAUDE.md` and `SKILL.md` should not be written once and forgotten.

Update `CLAUDE.md` when:

```hs
Claude repeats the same mistake
A command changes
A new convention becomes standard
The architecture changes
A teammate would need the same context
```

Update Skills when:

```hs
A workflow changes
Claude skips an important step
The output format needs improvement
A new example would improve quality
A validation script can replace manual checking
```

Treat these files as living engineering assets.

Because they are.

## Final Thoughts

Claude Code becomes much more useful when we stop treating it like a chatbot and start treating it like a development tool that needs proper context.

`CLAUDE.md` helps Claude understand the project.

`SKILL.md` helps Claude execute repeatable workflows.

Together, they reduce repeated explanations, improve consistency, and help AI-assisted development feel more like working with a disciplined teammate.

The best setup is not the longest one.

The best setup is:

```hs
Short enough to stay relevant
Specific enough to guide behavior
Structured enough to scale
Practical enough to use every day
```

Use `CLAUDE.md` for project memory and behavior rules.

Use `SKILL.md` for focused workflows.

Keep both maintained.

Because in modern software engineering, productivity is no longer just about writing code faster.

It is also about giving your AI coding assistant the right context to help you build better software.
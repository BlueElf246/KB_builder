---
title: "Spec Kit CLI 1.4.5.dev0 - init check 2026-11-25"
source: "https://github.com/github/spec-kit"
created: 2026-11-25
description: "Terminal output of the specify CLI on Windows: --ai rejected, --integration claude tested, installed skills."
tags:
  - "cli-output"
---
Output of the `specify` CLI (commit `f61648db96b5ac5eb65a54577865dafc2c830a7c`, `specify --version` = `specify 1.4.5.dev0`), run on Windows on 2026-11-25. Long paths and box borders trimmed.

## The --ai option is rejected

```
> uvx --from git+https://github.com/github/spec-kit.git specify init my-project --ai claude
Usage: specify init [OPTIONS] [project_name]
Try 'specify init --help' for help.
Error: No such option: --ai
```

## specify init options (from --help)

Without `--integration`: you choose the coding agent interactively, or it defaults to Copilot in non-interactive sessions (no TTY, or `--non-interactive`).

Examples listed by `--help` include `specify init my-project --integration claude   # Claude installs skills by default`, `specify init --here --integration gemini`, `specify init --here --integration codex --integration-options="--skills"` and `specify init my-project --integration copilot --extension git`.

```
┌─ Options ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ --script                      <str>        Script type to use: sh, ps, or py                                                                                │
│ --ignore-agent-tools          <bool>       Skip checks for coding agent tools like Claude Code                                                              │
│ --here                        <bool>       Initialize project in the current directory instead of creating a new one                                        │
│ --force                       <bool>       Force merge/overwrite when using --here (skip confirmation)                                                      │
│ --allow-symlinks              <bool>       Persist permission for contained symlinks in migrated FileHelper operations (default: deny).                     │
│ --non-interactive             <bool>       Never prompt. Use documented defaults for unspecified selections and fail instead of hanging when a choice has   │
│                                            no safe default. Required for agent harnesses that allocate a PTY but cannot send arrow-key input.               │
│ --preset                      <str>        Install a preset during initialization (by preset ID)                                                            │
│ --integration                 <str>        AI coding agent integration to use (e.g. --integration copilot). See 'specify check' for available integrations. │
│ --integration-options         <str>        Options for the integration (e.g. --integration-options="--commands-dir .myagent/cmds")                          │
│ --extension                   <list[str]>  Install an extension during initialization (bundled name, local path, or HTTPS URL). Repeatable.                 │
│ --trust-extension-urls        <bool>       Pre-authorize installing extensions from external URLs without the interactive trust prompt (required for        │
│                                            non-interactive URL installs).                                                                                   │
│ --trust-integration           <bool>       Authorize executing a reviewed external integration package without prompting.                                   │
│ --help                        <bool>       Show this message and exit.                                                                                      │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

## Tested run with --integration claude

Run in a throwaway folder; exit code 0.

```
> uvx --from git+https://github.com/github/spec-kit.git@f61648db96b5ac5eb65a54577865dafc2c830a7c specify init my-project --integration claude --script ps --non-interactive
Selected coding agent integration: claude
Selected script type: ps
Initialize Specify Project
  Check required tools (ok)
  Select coding agent integration (claude)
  Select script type (ps)
  Install integration (Claude Code)
  Install shared infrastructure (scripts (ps) + templates)
  Constitution setup (copied from template)
  Install bundled workflow (speckit installed)
  Finalize (project ready)
Project ready.
```

Created: `.claude/skills/speckit-*/SKILL.md` (9 skills), `.specify/memory/constitution.md`, `.specify/scripts/powershell/`, `.specify/templates/` (checklist, constitution, plan, spec, tasks), `.specify/workflows/`, `.specify/integrations/`, `.specify/init-options.json`.

## Installed skills

Next steps printed by the CLI:

- /speckit-constitution - Establish project principles
- /speckit-specify - Create baseline specification
- /speckit-plan - Create implementation plan
- /speckit-tasks - Generate actionable tasks
- /speckit-implement - Execute implementation
- /speckit-converge - Assess the codebase and append remaining work as tasks

Optional skills:

- /speckit-clarify - Ask structured questions to de-risk ambiguous areas before planning (run before /speckit-plan if used)
- /speckit-analyze - Cross-artifact consistency & alignment report (after /speckit-tasks, before /speckit-implement)
- /speckit-checklist - Generate quality checklists to validate requirements completeness, clarity, and consistency (after /speckit-plan)

## Agent folder security notice

"Some agents may store credentials, auth tokens, or other identifying and private artifacts in the agent folder within your project. Consider adding .claude/ (or parts of it) to .gitignore to prevent accidental credential leakage."

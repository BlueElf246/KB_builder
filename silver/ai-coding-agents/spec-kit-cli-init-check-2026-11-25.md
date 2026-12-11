---
doc_id: spec-kit-cli-init-check-2026-11-25
title: "Spec Kit CLI 1.4.5.dev0 - init check 2026-11-25"
bronze: "bronze/Spec Kit CLI 1.4.5.dev0 - init check 2026-11-25.md"
bronze_sha1: 9c53f232b6e6
source_url: https://github.com/github/spec-kit
doc_type: note
topic: ai-coding-agents
topics_secondary: []
language: en
indexed: 2026-11-25
---

# Spec Kit CLI 1.4.5.dev0 - init check 2026-11-25

Terminal output showing that `specify init` no longer accepts `--ai`, the options it has now, a tested run with `--integration claude` and the skills it installs.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | The --ai option is rejected | L9-19 | prose, code:shell | Preamble gives the commit and version (`specify 1.4.5.dev0`, Windows, 2026-11-25); `specify init my-project --ai claude` fails with "No such option: --ai". | [[sdd-tools-and-workflows#Cập nhật Spec Kit 1.4.5]] |
| s2 | specify init options (from --help) | L20-45 | prose, code:text | Default agent behavior without `--integration` (interactive choice, Copilot when non-interactive), `--help` examples for claude, gemini, codex and copilot, and the full option table (`--script`, `--here`, `--force`, `--non-interactive`, `--preset`, `--integration`, `--extension`, ...). | [[sdd-tools-and-workflows#Cập nhật Spec Kit 1.4.5]] |
| s3 | Tested run with --integration claude | L46-67 | prose, code:shell | Run of `specify init my-project --integration claude --script ps --non-interactive` with exit code 0 and "Project ready", and the files created under `.claude/skills` and `.specify`. | [[sdd-tools-and-workflows#Cập nhật Spec Kit 1.4.5]] |
| s4 | Installed skills | L68-84 | prose | Six main skills (`/speckit-constitution`, `-specify`, `-plan`, `-tasks`, `-implement`, `-converge`) and three optional ones (`-clarify`, `-analyze`, `-checklist`) with when to run them. | [[sdd-tools-and-workflows#Cập nhật Spec Kit 1.4.5]] |
| s5 | Agent folder security notice | L85-87 | prose | CLI warning that the agent folder may hold credentials; suggests adding `.claude/` or parts of it to `.gitignore`. | [[sdd-tools-and-workflows#Cập nhật Spec Kit 1.4.5]] |

# gambas-dev

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-blue)](https://agentskills.io)

An Agent Skill for building Gambas BASIC projects headlessly from the command line — no IDE, no GUI automation, no proprietary tooling.

## What it does

Teaches an AI agent to create, edit, compile, run and debug Gambas projects using direct file edits plus the standard CLI tools (`gbc3` / `gba3` / `gbx3` / `gbi3`). It covers:

- `.project` / `.form` / `.class` / `.module` file formats
- Headless compile, archive and run, with structured error diagnostics
- Adding forms, controls and layout by editing `.form` text
- Gambas syntax cheat sheet and VB/VBA migration traps
- Links to the official wiki (including Chinese `?l=zh` pages) and an on-demand page fetcher
- Version compatibility and component declaration gotchas
- From-scratch install runbooks: full IDE and compiler-only/headless (incl. UOS pinned-repo setup)

## Install

```bash
npx skills add woeoio/gambas-dev --skill gambas-dev
```

Or with the SkillHub CLI (China mirror):

```bash
skillhub install @woeoio/gambas-dev
```

## Requirements

The target machine needs `gambas3-devel` and `gambas3-runtime` installed (Debian/Ubuntu/UOS). Note: the package is `gambas3-devel`, NOT `gambas3-dev-tools`. The skill itself is plain Markdown + Python scripts — no binaries, no network dependency at runtime.

## Contact

Author: woeoio — email: 215879458@qq.com

Questions, bug reports, or feature requests about this skill are welcome.

## License

MIT

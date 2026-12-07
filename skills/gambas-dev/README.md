# gambas-dev

A skill for AI agents to develop Gambas BASIC projects headlessly — create and edit `.project` / `.form` / `.class` files, compile with `gbc3`, run with `gbx3`, diagnose compiler errors, and automate the full edit-build-run-fix loop without the GUI IDE.

## Why this exists

Gambas project files are plain text and its compiler is a command-line tool. An agent can do nearly everything the IDE does by editing files and calling `gbc3` / `gba3` / `gbx3` / `gbi3`. This skill encodes the file formats, CLI flags, component rules, and error patterns that are otherwise easy to get wrong.

## What it covers

- Environment detection (`gambas3-devel`, `gbc3 -V`)
- From-scratch installation runbooks: full IDE (`install-full-ide.md`) and compiler-only/headless (`install-toolchain-only.md`), including UOS pinned-repo setup
- `.project` fields, `Component=` declarations (one per line), version compatibility
- `.form` grammar, controls, `MoveScaled`, companion `.class` event handlers
- Gambas vs VB/VBA syntax differences
- Compiler diagnostic format and fixes for common errors
- Scripts: `gambas_doctor.py`, `compile_report.py`, `form_probe.py`

## Install

- **WorkBuddy / SkillHub**: install `gambas-dev` from the skill marketplace, or import `gambas-dev.zip`.
- **Claude Code / Cursor / Codex**: copy this directory into `~/.claude/skills/gambas-dev/` (or the equivalent skills path) so `SKILL.md` is auto-discovered, or run `npx skills add <owner>/<repo> --skill gambas-dev`.

## Requirements

The target machine needs Gambas CLI tools:

```bash
sudo apt install gambas3-devel gambas3-runtime
```

The GUI IDE is not required. Components are installed as `gambas3-gb-*` packages. For UOS / a distro without gambas in its repo, or for installing the full IDE, see the runbooks in `references/install-*.md`.

## Contact

Author: woeoio — email: 215879458@qq.com

Questions, bug reports, or feature requests about this skill are welcome.

## License

MIT

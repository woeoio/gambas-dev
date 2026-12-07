---
name: gambas-dev
slug: gambas-dev
displayName: Gambas 开发
description: "Create, edit, compile, run and debug Gambas BASIC projects headlessly from the command line. Use when working with Gambas projects (.project, .form, .class, .module), invoking gbc3/gba3/gbx3/gbi3, adding forms and controls, diagnosing compiler errors, or automating Gambas builds without the IDE."
version: 1.0.2
author: woeoio
email: 215879458@qq.com
agent_created: true
display_name: Gambas 开发
display_name_en: Gambas Development
summary: 无头创建、编辑、编译、运行和调试 Gambas BASIC 项目，注册 gbc3 等 CLI 工具、编辑窗体控件、诊断编译错误，并给出官方文档速查。
description_zh: 无头创建、编辑、编译、运行和调试 Gambas BASIC 项目；处理 .project/.form/.class 文件、调用 gbc3/gba3/gbx3、新增窗体与控件、诊断编译错误。
description_en: Create, edit, compile, run and debug Gambas BASIC projects headlessly with gbc3/gba3/gbx3, edit .project/.form/.class files, add forms and controls, and diagnose compiler errors.
license: MIT
tags: [gambas, basic, linux, compiler, gbc3, ide-automation, form-design, headless]
homepage: https://github.com/woeoio/gambas-dev
---

# Gambas Development

Gambas is a BASIC dialect and RAD environment on Linux. An AI agent can do nearly all development without the GUI IDE: project files are plain text, and the compiler/runner are command-line tools. Prefer direct file edits plus CLI over GUI automation.

## When to use

- Creating or modifying a Gambas project (`.project`, `.src/*.class`, `.form`, `.module`).
- Compiling, archiving, running, or introspecting a Gambas project from a terminal.
- Adding a form, adding controls, or adjusting control layout by editing `.form` text.
- Reading compiler diagnostics and fixing errors.
- Setting up Gambas components or matching a project to an installed compiler version.

## Environment check

Before any real work, confirm the toolchain. On Debian/Ubuntu the compiler tools live in **`gambas3-devel`** (compiler/archiver/informer) and the interpreter in `gambas3-runtime`. Note: the package is `gambas3-devel`, NOT `gambas3-dev-tools` (which does not exist):

```bash
gbc3 -V     # compiler; prints version like 3.18.0
gbx3 -V     # interpreter
gba3 -V     # archiver
gbi3 -V     # component informer
```

If a tool is missing, install `gambas3-devel gambas3-runtime` — do not assume the IDE is needed. Run `python scripts/gambas_doctor.py` for a combined report of tool availability and versions. To install from scratch (full IDE, headless toolchain, or UOS pinned-repo setup), load `references/install-full-ide.md` or `references/install-toolchain-only.md` and follow the executable steps.

## Core workflow

1. **Locate the project root** — the directory containing `.project`. All sources are under `.src/`.
2. **Read before editing** — inspect `.project` for `Version=`, `Startup=`, and `Component=` lines; inspect the relevant `.form`/`.class`.
3. **Edit files directly** — use the formats and rules in `references/project-format.md`, `references/form-format.md`, `references/gambas-language.md`.
4. **Compile headlessly** from the project root:
   ```bash
   gbc3 -a -t -g
   ```
   `-a` compiles all, `-t` handles translations, `-g` includes debug info. Add `-w` to surface warnings, `-q` to suppress success output, `-p` for two-pass checking when available.
5. **Run** with `gbx3 .` (project directory) or archive with `gba3 -o app.gambas` then run the archive.
6. **On error**, read `references/error-diagnostics.md`, fix the reported file and line, and recompile. Always verify with a fresh compile after edits.
7. **Never claim success without a passing `gbc3` run** — a syntactically plausible `.form` or `.class` is not proof of correctness.

## Critical rules

- **Component dependencies are one per line in `.project`: `Component=gb.net.curl`.** `Requires=gb.net.curl,gb.util.web` is ignored by the compiler and produces `Unknown identifier` errors. See `references/project-format.md`.
- **Match `Version=` in `.project` to the installed compiler.** A `3.22.99` project fails on a `3.18.0` toolchain; lower it when targeting older systems.
- **`.form` and `.class` are separate files** with the same base name. A form's event handlers live in the matching `.class` (e.g. `FMain.form` + `FMain.class`).
- **Controls are private by default.** Set `ControlPublic=1` in `.project` or declare public access if code outside the form must reach them.
- **GUI manipulation is out of scope.** Do not attempt to click or script the IDE; edit text files and use CLI tools instead. This is both more reliable and sufficient for the full edit-build-run-fix loop.

## References

Load the relevant reference only when needed:

- `references/install-full-ide.md` — executable runbook to install the complete Gambas 3 IDE from scratch: standard Debian/Ubuntu, UOS with pinned Debian repo, OBS for newer versions, desktop session vars, smoke test.
- `references/install-toolchain-only.md` — executable runbook for a headless/CI compiler-only install (`gambas3-devel` + `gambas3-runtime`), UOS pinned-repo recipe, source build fallback, version verification.
- `references/cli-reference.md` — exact flags for `gbc3` / `gba3` / `gbx3` / `gbi3`, and the build/run/introspect recipes.
- `references/project-format.md` — `.project` fields, component declarations, version compatibility, source layout.
- `references/form-format.md` — `.form` grammar, control blocks, geometry scaling, property syntax, how to add a control.
- `references/gambas-language.md` — offline syntax cheat sheet: datatypes, declarations, control flow, operators, events, error handling, I/O, VB/VBA migration traps.
- `references/error-diagnostics.md` — diagnostic format, frequent errors and their fixes, a debug checklist.
- `references/official-docs.md` — official Gambas wiki URLs (language/component/dev indexes, high-value pages, Chinese `?l=zh` translations) and the on-demand lookup workflow. Load this when a keyword's exact semantics or a component API is needed.

## Scripts

- `scripts/gambas_doctor.py` — report tool availability, versions, and installed runtime path.
- `scripts/compile_report.py` — run `gbc3` and emit a structured JSON report of errors/warnings with file and line, for programmatic fixing.
- `scripts/form_probe.py` — validate a `.form` file's brace balance and list its controls/properties; optionally call `gbc3 -F` to show the generated code.
- `scripts/fetch_official_doc.py` — fetch an official wiki page as plain text (e.g. `python scripts/fetch_official_doc.py lang/type --lang zh`). Use for topics outside the bundled references; verify conclusions with a real compile.

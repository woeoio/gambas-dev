# Gambas project format

A Gambas project is a **directory** containing a `.project` file plus a `.src/` subdirectory. Every source file in `.src/` belongs to the project; there is no separate manifest listing files.

## Layout

```
MyProject/
├── .project
├── .src/
│   ├── FMain.form          form definition (text)
│   ├── FMain.class         code behind FMain.form
│   ├── Utils.module        module
│   └── CThing.class        plain class
├── app.gambas              generated archive (optional)
└── .gambas/                compiler output directory
```

The compiler writes bytecode into `.gambas/` (not `.o` files). This directory is generated and should not be hand-edited.

## `.project` file

Plain text, INI-like. Verified example from the official source tree:

```
# Gambas Project File 3.0
Title=Array of Controls
Startup=FMain
Icon=phone.png
Version=3.20.99
VersionFile=1
Component=gb.image
Component=gb.gui
Component=gb.form
Description="Example how to use an array of controls"
Authors="Matti (math.eber@t-online.de)"
TabSize=2
Translate=1
Language=de
ControlPublic=1
SourcePath=/home/mathias/Basic
Packager=1
```

Common fields:

| Field | Meaning |
| --- | --- |
| `Title=` | project display name |
| `Startup=` | class/form used as the entry point |
| `Version=` | Gambas version the project targets |
| `VersionFile=1` | maintain a version file |
| `Component=` | component dependency, **one per line** |
| `Startup=`, `Icon=`, `Description=`, `Authors=` | metadata |
| `TabSize=`, `Translate=`, `Language=` | editor/i18n settings |
| `ControlPublic=1` | makes form controls public |
| `SourcePath=` | optional original author's path; safe to drop |
| `Packager=1` | marks the project as packageable |

### Component dependencies — the #1 pitfall

Write one `Component=` line per dependency:

```
Component=gb.net
Component=gb.net.curl
Component=gb.util.web
```

**`Requires=gb.net.curl,gb.util.web` is silently ignored by `gbc3`** and leads to `Unknown identifier: HttpClient` style errors. Never use `Requires=`.

A component's key in `Component=` matches the `.component` file name, e.g. `gb.net.curl`. On Debian the containing package is `gambas3-gb-net-curl`.

### Version compatibility

`Version=` should match the compiler that will build the project. A project authored against `3.22.99` (development source) fails under a `3.18.0` (Debian bookworm / UOS stable) toolchain. When targeting an older system, lower `Version=` to `3.18.0` and avoid syntax or components introduced later. Always check `gbc3 -V` on the target first.

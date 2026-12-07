# Gambas CLI reference

All commands run from the **project root** (the directory containing `.project`). Source files live under `.src/`.

## Toolchain packages

On Debian/Ubuntu/UOS:

```bash
sudo apt install gambas3-devel gambas3-runtime
```

Note: the compiler package is `gambas3-devel` (contains `gbc3` / `gba3` / `gbi3`); `gambas3-dev-tools` does not exist. For UOS or a distro without gambas in its repo, follow `references/install-toolchain-only.md` (pinned Debian repo).

The IDE (`gambas3-ide`) is **not** required for headless development. Component packages are named `gambas3-gb-*` (e.g. `gambas3-gb-net-curl` provides `gb.net.curl`). A component package installs its shared library into `/usr/lib/gambas3/` and its `.info`/`.list` into `/usr/share/gambas3/info/`.

## gbc3 — compiler

```
gbc3 [options] [<project directory>]
```

Key options (verified against Debian manpage for gambas3-devel):

| Option | Meaning |
| --- | --- |
| `-a, --all` | compile all source files |
| `-b, --bytecode-version N` | force a bytecode version |
| `-d, --output-desc` | output class description files for the IDE |
| `-e, --translate-errors` | display translatable error messages |
| `-F, --form <file>` | convert a form file into code and print it (great for verifying form semantics) |
| `-g, --debug` | add debug information |
| `-j, --jobs N` | background jobs, default = CPU cores |
| `-n, --default-namespace NS` | default namespace for exported classes |
| `-p, --two-pass` | two-pass compilation, detects more errors (newer 3.x) |
| `-q, --quiet` | print nothing on success |
| `-t, --translate` | output translation files, compile them if needed |
| `-v, --verbose` | verbose output |
| `-w, --warnings` | display warnings |
| `-x, --exec` | define `Exec` preprocessor constant |
| `-f check-prefix` | warn on variable prefix mismatch (with `-w`) |
| `-f public-control` | form controls public by default |
| `-f public-module` | module symbols public by default |

Version caveat: option sets differ across releases. `-p` exists in 3.16.90/master and in current Debian unstable but is absent in some 3.19 builds; `-m` (public-module) appears in older 3.19 packages instead of `-f public-module`. Check `gbc3 --help` on the target machine before using version-specific flags. The safe universal set is `-a -t -g`.

## gba3 — archiver

```bash
gba3 -o app.gambas
```

Bundles the compiled project into a single executable archive (a script with a `gbx3` shebang). Run it directly:

```bash
./app.gambas
```

## gbx3 — interpreter

```bash
gbx3 .                 # run the project in the current directory
gbx3 path/to/project   # run another project directory
```

`gbr3` is the symlink alias for `gbx3` and must be on `PATH` for executables to work.

## gbi3 — introspection

```bash
gbi3 -V
gbi3 --help
```

Dumps class/property metadata; useful when the exact property name or signature of a control is uncertain.

## Standard build recipes

Compile only:

```bash
gbc3 -a -t -g -q
```

Strict compile with warnings and two-pass (if supported):

```bash
gbc3 -a -t -g -w -f check-prefix -p
```

Compile and archive:

```bash
gbc3 -a -t -g && gba3 -o app.gambas
```

Run from source:

```bash
gbx3 .
```

Verify a form's generated code without compiling the whole project:

```bash
gbc3 -F .src/FMain.form
```

## IDE vs CLI equivalence

The IDE's "compile" action invokes the same `gbc3` binary with flags such as `-e -g -t -p -m -j1 -w`. Headless compilation is therefore equivalent, not a reduced path.

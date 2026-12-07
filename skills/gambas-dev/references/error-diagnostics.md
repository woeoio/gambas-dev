# Error diagnostics and debugging

## Diagnostic format

`gbc3` writes compiler errors and warnings to **stderr**, typically in the form:

```
FMain.class:12: Unknown identifier: HttpClient
```

i.e. `<source file>:<line>: <message>`. Parse file and line first, then read the message. `scripts/compile_report.py` captures stderr and emits structured JSON with file/line/message so fixes can be applied programmatically.

Run with `-w` to include warnings; use `-e` for translatable message text.

## Frequent errors

### `Unknown identifier: <Name>`

Almost always a **missing component declaration**, not a missing source file.

- Check `.project` for a corresponding `Component=<key>` line.
- `HttpClient` / `FtpClient` require `Component=gb.net.curl`.
- `JSON.Encode` requires `Component=gb.util.web`.
- Never write `Requires=...`; it is ignored. Use one `Component=` per line.
- Confirm the component package is installed (`dpkg -l | grep gambas3-gb-...`).

### Compile failure after moving between machines

`Version=` in `.project` is too new for the installed compiler (e.g. `3.22.99` project under `3.18.0`). Lower `Version=` to match `gbc3 -V` on the target, and avoid newer syntax/components.

### `Unknown identifier:` on a form control

- The control name in `.class` does not match a `{ Name Class }` block in the companion `.form`, or
- the control is private and referenced from another class. Set `ControlPublic=1` in `.project` or expose via a public accessor.

### Form file does not compile / behaves oddly

- Verify brace balance and unique control names with `scripts/form_probe.py`.
- Inspect the derived code with `gbc3 -F .src/FMain.form`.
- Ensure the `.class` companion exists for the form.

### Runtime error with no compile error

- Run with `gbx3 .` from the project root to get the runtime stack trace.
- Ensure `Startup=` in `.project` points to the intended class/form.
- Check that required components are present at runtime, not only at compile time.

## Debug checklist

1. `gbc3 -V` — confirm compiler version; align `Version=`.
2. `python scripts/gambas_doctor.py` — confirm toolchain and components.
3. `gbc3 -a -t -g -w` — compile with warnings, capture all output.
4. Fix errors from top to bottom; one missing component can cascade into many `Unknown identifier` errors.
5. `gbc3 -F` on suspect forms; `scripts/form_probe.py` for structure.
6. `gbx3 .` — run from project root.
7. Re-run a clean compile after every edit; never report success without it.

#!/usr/bin/env python3
"""Report Gambas toolchain availability and versions.

Usage: python gambas_doctor.py
"""

import shutil
import subprocess

TOOLS = ["gbc3", "gbx3", "gbr3", "gba3", "gbi3"]


def version_of(name):
    path = shutil.which(name)
    if not path:
        return "MISSING", path
    try:
        result = subprocess.run(
            [name, "-V"], capture_output=True, text=True, timeout=10
        )
        out = (result.stdout + result.stderr).strip().splitlines()
        return (out[0] if out else "no version output"), path
    except Exception as exc:  # noqa: BLE001
        return f"error: {exc}", path


def main():
    print("Gambas toolchain")
    for name in TOOLS:
        version, path = version_of(name)
        print(f"  {name:6} {version}")
        if path:
            print(f"         {path}")

    missing = [name for name in TOOLS if shutil.which(name) is None]
    if missing:
        print("\nMissing tools:", ", ".join(missing))
        print("On Debian/Ubuntu/UOS: sudo apt install gambas3-dev-tools gambas3-runtime")
    else:
        print("\nAll core tools present.")


if __name__ == "__main__":
    main()

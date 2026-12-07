#!/usr/bin/env python3
"""Validate a Gambas .form file and list its controls.

Usage: python form_probe.py <path-to.form> [--code]

With --code, also run `gbc3 -F <form>` to print the generated code.
"""

import argparse
import re
import shutil
import subprocess
import sys

BLOCK = re.compile(r"^\s*\{\s*(\w+)\s+(\w+)\s*$")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("form")
    parser.add_argument("--code", action="store_true")
    args = parser.parse_args()

    try:
        text = open(args.form, encoding="utf-8").read()
    except OSError as exc:
        print(f"Cannot read form: {exc}", file=sys.stderr)
        sys.exit(2)

    opens = 0
    controls = []
    for lineno, raw in enumerate(text.splitlines(), 1):
        stripped = raw.strip()
        if stripped.startswith("{") and not stripped.endswith("}"):
            opens += 1
        if stripped == "}":
            opens -= 1
            if opens < 0:
                print(f"Unmatched closing brace at line {lineno}", file=sys.stderr)
                sys.exit(1)
        match = BLOCK.match(raw)
        if match:
            controls.append((match.group(1), match.group(2), lineno))

    if opens != 0:
        print(f"Unbalanced braces: {opens} unclosed block(s)", file=sys.stderr)
        sys.exit(1)

    print(f"Form OK: {len(controls)} control block(s)")
    for name, cls, lineno in controls:
        print(f"  line {lineno:4}: {name} ({cls})")

    names = [name for name, _, _ in controls]
    dupes = sorted({n for n in names if names.count(n) > 1 and n != "Form"})
    if dupes:
        print("Duplicate control names: " + ", ".join(dupes), file=sys.stderr)
        sys.exit(1)

    if args.code:
        if not shutil.which("gbc3"):
            print("gbc3 not found; cannot show generated code", file=sys.stderr)
            sys.exit(2)
        result = subprocess.run(
            ["gbc3", "-F", args.form], capture_output=True, text=True, timeout=60
        )
        print("\n--- generated code ---")
        print((result.stdout + result.stderr).strip())
        sys.exit(result.returncode)


if __name__ == "__main__":
    main()

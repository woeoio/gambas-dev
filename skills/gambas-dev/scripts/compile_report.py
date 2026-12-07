#!/usr/bin/env python3
"""Run gbc3 in a project and emit a structured JSON build report.

Usage: python compile_report.py <project-dir> [--flags "-a -t -g -w"]

Prints one JSON object to stdout. Exit code: 0 success, 1 compile failed,
2 tool missing.
"""

import argparse
import json
import re
import shlex
import shutil
import subprocess
import sys

DIAG = re.compile(r"^(?P<file>[^\s:]+\.(?:class|form|module)):(?P<line>\d+):\s*(?P<msg>.*)$")


def parse_diagnostics(text):
    items = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        match = DIAG.match(line)
        if match:
            items.append(
                {
                    "file": match.group("file"),
                    "line": int(match.group("line")),
                    "message": match.group("msg"),
                    "raw": line,
                }
            )
        else:
            items.append({"file": None, "line": None, "message": line, "raw": line})
    return items


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("project")
    parser.add_argument("--flags", default="-a -t -g -w")
    args = parser.parse_args()

    if not shutil.which("gbc3"):
        print(json.dumps({"ok": False, "error": "gbc3 not found on PATH"}))
        sys.exit(2)

    cmd = ["gbc3"] + shlex.split(args.flags)
    result = subprocess.run(
        cmd, cwd=args.project, capture_output=True, text=True, timeout=300
    )
    combined = (result.stdout + "\n" + result.stderr).strip()
    diags = parse_diagnostics(combined)

    report = {
        "ok": result.returncode == 0,
        "returncode": result.returncode,
        "command": " ".join(cmd),
        "project": args.project,
        "diagnostics": diags,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(0 if result.returncode == 0 else 1)


if __name__ == "__main__":
    main()

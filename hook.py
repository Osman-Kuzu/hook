#!/usr/bin/env python3
"""Refuse a commit when hush finds a secret in the staged files."""
import os
import subprocess
import sys
from pathlib import Path

HOOK = """#!/bin/sh
# installed by hook.py
cd "$(dirname "$0")/../.." || exit 2
files=$(git diff --cached --name-only --diff-filter=ACM)
[ -z "$files" ] && exit 0
python hook.py check $files
"""


def hush_path():
    env = os.environ.get("HUSH_PY")
    if env:
        return env
    candidate = Path(__file__).resolve().parent.parent / "hush" / "hush.py"
    if candidate.is_file():
        return str(candidate)
    return "hush.py"


def check(paths):
    if not paths:
        print("hook: no files")
        return 0
    cmd = ["python", hush_path(), *paths]
    proc = subprocess.run(cmd)
    if proc.returncode == 1:
        print("hook: refused, hush redacted a secret", file=sys.stderr)
        return 1
    return proc.returncode


def install():
    git = Path(".git")
    if not git.is_dir():
        print("hook: .git not found", file=sys.stderr)
        return 2
    dest = git / "hooks" / "pre-commit"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(HOOK, encoding="utf-8", newline="\n")
    print("hook: wrote .git/hooks/pre-commit")
    return 0


def main(argv):
    if len(argv) < 2 or argv[1] not in ("install", "check"):
        print("usage: python hook.py install | python hook.py check <file>...", file=sys.stderr)
        return 2
    if argv[1] == "install":
        return install()
    return check(argv[2:])


if __name__ == "__main__":
    sys.exit(main(sys.argv))

#!/usr/bin/env python3
"""Generate or check the Claude Code copies of the canonical skill files."""
import argparse
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / ".agents/skills"
CLAUDE = ROOT / ".claude/skills"


def files(root):
    return {
        p.relative_to(root): p.read_bytes()
        for p in root.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts and not p.name.startswith(".")
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    expected = {p.name: p for p in CANONICAL.iterdir() if (p / "SKILL.md").is_file()}
    actual = {p.name: p for p in CLAUDE.iterdir()} if CLAUDE.is_dir() else {}
    extras = sorted(set(actual) - set(expected))
    if extras:
        parser.exit(1, "Claude skill paths without a canonical source: " + ", ".join(extras) + "\n")
    stale = []
    for name, source in sorted(expected.items()):
        target = CLAUDE / name
        if not target.is_symlink() and target.is_dir() and files(target) == files(source):
            continue
        stale.append(name)
        if args.check:
            continue
        if target.is_symlink():
            target.unlink()
        elif target.is_dir():
            shutil.rmtree(target)
        elif target.exists():
            target.unlink()  # a symlink checked out as a text file on Windows
        target.mkdir(parents=True)
        for path, body in files(source).items():
            out = target / path
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(body)
    if stale and args.check:
        print("Regenerate Claude skill files: " + ", ".join(stale), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

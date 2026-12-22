#!/usr/bin/env python3
"""Tell GitHub which episodes to make: prints  episodes=["E02-concorde"]

ASKED (from "Run workflow") wins. Otherwise: every episode whose script or storyboard
changed in this push, compared with BEFORE (the commit before the push).
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

EPISODES = Path(__file__).resolve().parent.parent.parent / "episodes"
MADE_FROM = {"script.txt", "story.json", "short.json", "pronunciations.json"}


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)


def main():
    asked = os.environ.get("ASKED", "").strip()
    if asked:
        names = {asked}
    else:
        before = os.environ.get("BEFORE", "")
        if not re.fullmatch(r"[0-9a-f]{40}", before) or git("cat-file", "-e", before).returncode:
            before = "HEAD~1"
        diff = git("diff", "--name-only", before, "HEAD", "--", "episodes")
        if diff.returncode:
            sys.exit(f"STOP: couldn't compare commits: {diff.stderr.strip()}")
        parts = [Path(line).parts for line in diff.stdout.splitlines()]
        names = {p[1] for p in parts if len(p) > 2 and p[-1] in MADE_FROM}
    good = sorted(n for n in names if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", n)
                  and not n.startswith("_") and (EPISODES / n / "script.txt").exists())
    if asked and not good:
        known = ", ".join(sorted(p.parent.name for p in EPISODES.glob("*/script.txt")))
        sys.exit(f"STOP: no episode called {asked}. Known: {known}")
    print("episodes=" + json.dumps(good))


if __name__ == "__main__":
    main()

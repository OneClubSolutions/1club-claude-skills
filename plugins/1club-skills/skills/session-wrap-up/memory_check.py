#!/usr/bin/env python3
"""Check Claude Code memory folders for notes nobody will read again.

Free and local. For every ~/.claude/projects/*/memory folder it reports:
  - notes with no line in MEMORY.md (orphans)
  - MEMORY.md lines pointing to a note that no longer exists
  - MEMORY.md files that are getting too long to load well

  python3 memory_check.py                  all folders
  python3 memory_check.py --company shop
  python3 memory_check.py --max-lines 180
"""
import argparse
import re
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--company", default="")
    ap.add_argument("--max-lines", type=int, default=180)
    ap.add_argument("--root", default=str(Path.home() / ".claude" / "projects"))
    args = ap.parse_args()

    problems = 0
    for mem in sorted(Path(args.root).glob("*/memory")):
        label = mem.parent.name
        if args.company and args.company.lower() not in label.lower():
            continue
        index = mem / "MEMORY.md"
        text = index.read_text(errors="replace") if index.exists() else ""
        # hub files (hand-over lists) also count as an index
        hubs = "".join(p.read_text(errors="replace") for p in mem.glob("handoffs*.md"))
        both = text + hubs
        notes = {p.name for p in mem.glob("*.md")} - {"MEMORY.md"}
        # a note counts as indexed when its file name (or name without .md) appears in the index or a hub
        orphans = sorted(n for n in notes
                         if n not in both and n[:-3] not in both and not n.startswith("handoffs"))
        missing = sorted(x for x in re.findall(r"\(([^)\s/]+\.md)\)", text) if x not in notes)
        lines = text.count("\n")
        if not (orphans or missing or lines > args.max_lines):
            continue
        print(f"\n== {label} ==  ({len(notes)} notes, MEMORY.md {lines} lines)")
        if lines > args.max_lines:
            print(f"  MEMORY.md is over {args.max_lines} lines: merge or retire finished work")
        for n in orphans:
            print(f"  no line in MEMORY.md: {n}")
        for n in missing:
            print(f"  line points to a missing note: {n}")
        problems += len(orphans) + len(missing) + (lines > args.max_lines)
    print(f"\n{problems} things to fix." if problems else "All memory folders are tidy.")


if __name__ == "__main__":
    main()

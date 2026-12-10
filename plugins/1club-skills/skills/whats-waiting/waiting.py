#!/usr/bin/env python3
"""List lines in Claude Code memory notes that look like open items.

Free and local: reads ~/.claude/projects/*/memory/*.md, prints the lines that
mention something waiting, unsent, pending or open, grouped by project folder,
newest note first. It only finds candidates; a person or Claude still has to
drop the ones that were finished later.

  python3 waiting.py                 notes changed in the last 30 days
  python3 waiting.py --days 7
  python3 waiting.py --all
  python3 waiting.py --company shop
"""
import argparse
import re
import time
from pathlib import Path

PATTERNS = re.compile(
    r"waiting (on|for)|waits (on|for)|his step|her step|their step|your step|"
    r"not sent|not yet sent|not posted|not scheduled|not merged|not published|"
    r"\bopen:|still open|\bpending\b|needs? (his|her|their|your) (yes|ok|okay|answer|login|password)|"
    r"ready to (merge|send|post|publish)|to do:|\btodo\b|not done|unanswered|no reply",
    re.I,
)
DONE = re.compile(r"\b(done|sent|fixed|live|merged|cancelled|canceled|closed|resolved|superseded)\b", re.I)
SECRETISH = re.compile(r"(sk-|key[-_ ]?[:=]|token[-_ ]?[:=]|password[-_ ]?[:=])\S+", re.I)


def company(folder: str) -> str:
    """Turn a project folder name like -Users-me-Documents-Shop into 'Shop'."""
    home = str(Path.home()).replace("/", "-")
    name = folder[len(home):] if folder.startswith(home) else folder
    name = name.lstrip("-")
    if name.startswith("Documents-"):
        name = name[len("Documents-"):]
    return name.replace("-", " ").strip() or "home"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--company", default="")
    ap.add_argument("--root", default=str(Path.home() / ".claude" / "projects"))
    ap.add_argument("--max", type=int, default=6, help="lines per note")
    args = ap.parse_args()

    cutoff = 0 if args.all else time.time() - args.days * 86400
    groups: dict[str, list] = {}
    for note in Path(args.root).glob("*/memory/*.md"):
        if note.name == "MEMORY.md":
            continue
        who = company(note.parent.parent.name)
        if args.company and args.company.lower() not in who.lower():
            continue
        mtime = note.stat().st_mtime
        if mtime < cutoff:
            continue
        hits = []
        try:
            text = note.read_text(errors="replace")
        except OSError:
            continue
        for raw in re.split(r"(?<=[.!?])\s+|\n", text):
            line = raw.strip(" -*>#\t")
            if len(line) < 12 or not PATTERNS.search(line):
                continue
            line = SECRETISH.sub("[hidden]", line)
            mark = "?" if DONE.search(line) else " "
            hits.append(f"  {mark} {line[:220]}")
            if len(hits) >= args.max:
                break
        if hits:
            groups.setdefault(who, []).append((mtime, note.name, hits))

    total = 0
    for who in sorted(groups):
        print(f"\n== {who} ==")
        for mtime, name, hits in sorted(groups[who], reverse=True):
            print(f"{time.strftime('%d %b', time.localtime(mtime))}  {name}")
            for h in hits:
                print(h)
                total += 1
    print(f"\n{total} candidate lines in {sum(len(v) for v in groups.values())} notes. "
          "'?' = the same line also says done/sent/live, so check before listing it.")


if __name__ == "__main__":
    main()

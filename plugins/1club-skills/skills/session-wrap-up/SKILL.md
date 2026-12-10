---
name: session-wrap-up
description: Close a job properly: save what changed to Claude Code memory (rewrite, don't append), fix the index line, clean up loose ends, and report in a few lines. Use for "wrap up", "save this", "we're done", or before starting a new chat.
---

# Wrap up a job

One job per chat. A chat that ends without a note is work the next chat has to find again.

1. **What changed?** List: what is live now, what was decided, what is waiting on someone, links worth keeping. If nothing changed, say so and skip to step 6.
2. **Right place.** A fact goes in the memory of the project it is about, even if this chat ran in another folder. If it cannot go there, leave a pointer line there.
3. **Rewrite, don't append.** Open the topic note and rewrite its current state with today's date. No diary. Remove what is no longer true. Never write keys or passwords into a note.
4. **Index line.** Every note has one line in `MEMORY.md` (title, link, the hook that matters now). Fix the existing line instead of adding a second. Keep the index short: merge or retire finished work first.
5. **Rule changed?** Fix the old wording where it lives. Never leave two rules that disagree.
6. **Check nothing is orphaned:** `python3 memory_check.py` (next to this file; free, local) lists notes with no index line and index lines pointing nowhere.
7. **Loose ends.** Close any headless browser you started, stop preview servers, switch off connectors you switched on for this job.
8. **Report, short:** what is done and checked, what waits on the owner (one line each), and "start the next job in a new chat". Link first if there is a page to open.

---
Part of the free [1Club skills pack](https://1club.ca/skills/) · [source on GitHub](https://github.com/OneClubSolutions/1club-claude-skills)

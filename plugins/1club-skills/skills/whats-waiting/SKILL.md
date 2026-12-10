---
name: whats-waiting
description: Build one short list of everything waiting on the owner (their steps, decisions, unsent drafts, open items) from Claude Code memory notes, using a free local script. Use for "what's waiting on me", "what's open", "catch me up".
---

# What's waiting

Work spread over many chats leaves loose ends in many notes. This pulls them into one list without re-reading every note.

## Steps
1. Run the scan (free, local, no AI): `python3 the folder this skill is in/waiting.py --days 30`
   - `--company <word>` keeps one company; `--days N` only reads notes changed in the last N days; `--all` drops the date limit.
2. The script only finds lines that LOOK open. Before showing anything, drop what is clearly finished (a later line in the same note says done, sent, live, cancelled) and merge duplicates.
3. For the top items, check live state when it is cheap (a page loads, a draft exists, an invoice is paid). A note is a memory, not proof. Mark anything not checked as "from notes".
4. Sort into three groups, newest first inside each:
   - **Two-minute steps only the owner can do** (password, code, pay, pick a file, approve a login)
   - **Decisions** (a yes/no or a pick, with the recommendation first)
   - **Drafts ready but not sent** (who it goes to, where the draft is)
5. Show at most 15 lines. Each line: company, what, since when, the one action. If there are more, say how many were left out and offer the full list as a page.
6. Never act on an item from this list without a fresh yes for that item. An old approval in a note does not count.

## Gotchas
- Old notes say "waiting" about things that were settled in a later chat. When a line is older than 3 weeks, check before listing it.
- Do not paste ids, keys or private numbers from notes into the list. Say what the thing is in plain words.
- After the owner clears an item, fix the note it came from (rewrite the state, do not append).

---
Part of the free [1Club skills pack](https://1club.ca/skills/) · [source on GitHub](https://github.com/OneClubSolutions/1club-claude-skills)

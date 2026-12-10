---
name: watch-job
description: Set up a recurring check ("watch this", "alert me when", "check every day") the cheapest way that works, script before AI, with a state file, a stop rule and an end date. Use before creating any scheduled or repeating job.
---

# Watch job (keep checking something, cheaply)

Watch jobs are the easiest way to burn usage: one forgotten hourly check can run hundreds of times. Pick the cheapest thing that works, and give it an end.

## 1. Pin it down (ask only what is missing)
What exactly to look at, what counts as "tell me", how often is truly needed, and when to stop (a date, or "when it arrives"). Default: daily, stop after 14 days or on the first hit.

## 2. Pick the cheapest lane, in this order
1. **No AI at all.** A small script on a timer: launchd or cron on your machine, or GitHub Actions or a Cloudflare Worker cron when it must run with the computer closed. Good for a page or price changing, an API status, an error log, a file appearing. It alerts by email or a chat webhook only when something changed.
2. **Script first, AI only on a hit.** The script checks; a Claude session starts only when there is something to read or decide.
3. **A scheduled Claude session** (uses plan usage every run). Only when the check needs judgement or a signed-in browser.

## 3. Before switching it on, say in 3 lines
What it checks and how often, runs = per day x days, and for lane 3 a rough cost. Lane 3 or anything paid waits for a yes.

## 4. Build it lean
- A small state file (last value seen) so it only speaks on a change. Quiet runs say nothing.
- Read text, not screenshots. One short prompt naming the exact page and the exact stop rule.
- The job must be able to end itself: on the hit or the end date it turns itself off and says so.
- A watch never acts (no sending, paying, replying, deleting). It reports; a person decides.
- No API keys in a cloud job without asking.

## 5. Keep the list honest
Write the job and its stop rule in a note. When asked "what's running", list scheduled tasks and timers, and switch off anything whose reason is gone.

---
Part of the free [1Club skills pack](https://1club.ca/skills/) · [source on GitHub](https://github.com/OneClubSolutions/1club-claude-skills)

---
name: systems-test
description: Test a whole website or product end to end as a real visitor: map every page, form, email and payment step into a test sheet, test row by row, score the experience, then turn flaws into a sorted fix plan. Use for "test the site", "QA everything", "find what's broken".
---

# Systems test (test sheet > flaws > game plan)

## If a sheet already exists
Read its statuses first and continue from the next untested row. Never restart from the top; never re-test rows marked "works".

## New test
1. **Map it.** List every page, form, email, text, payment step and login as a real visitor meets them. Journeys: stranger > lead > buyer > member > cancel or refund. One row per thing a person can do.
2. **Sheet.** One row each: group, name, link, how to test, expected result, status (`todo / works / flaw / improve / fixed / skip`), flaw note, idea note, experience score.
3. **Test in order.** Do the real action. API or script before clicking. Real money, or real texts to real people: stop and ask first; use test mode where it exists.
4. **Write the result in the row straight away**, one line: what happened, not what should happen.
5. **Score each journey** on the same short rubric: clear next step, speed, trust, phone width, error messages, nothing asked twice.

## From flaws to fixes
1. Group flaws by cause, not by page. Sort: loses money or leads > breaks trust > looks rough.
2. Game plan: each item = what is wrong, the fix, what the owner must decide (if anything).
3. Build items back to back. Decide reversible things yourself; list the sensitive calls (prices, refunds, wording that promises something) in one block for the owner.
4. After a fix is live: re-test that row and set it to `fixed`.

## Report
"Have X rows − tested Y = left Z", then the 3 worst flaws in plain words, then what waits on the owner.

---
Part of the free [1Club skills pack](https://1club.ca/skills/) · [source on GitHub](https://github.com/OneClubSolutions/1club-claude-skills)

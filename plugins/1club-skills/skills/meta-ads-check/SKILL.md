---
name: meta-ads-check
description: Check a Meta (Facebook/Instagram) ad account without changing anything: the settings Meta quietly switches back on, then results per campaign, then one recommendation. Use for "check the ads", "how are the ads doing", "did Meta change my settings".
---

# Meta ads check (settings + results)

**Look and report only.** Any change (budget, pause, audience, creative, a switch) needs a yes for that change.

## 0. Right account first
Open Ads Manager in the browser where the owner is signed in and confirm the account name on screen before reading anything. People with several ad accounts lose money in the wrong one.

## 1. Settings Meta re-ticks by itself (check every ad set and ad)
- Advantage+ audience, "use as a suggestion" switched back on.
- "Allow limited spending to excluded placements".
- Multi-advertiser ads.
- Music and AI "enhancements" added to the creative.
- Placements: boxes ticked again that the plan had removed.
- A stray "Unpublished edits" draft sitting on a campaign.
- The account's own rules (for example "no prices in ads").

Gotcha: in the campaigns table the on/off switch sits right beside the tick box. Never click near it; read rows as text.

## 2. Results
- Use one saved column preset every time. Per campaign: spent, results, cost per result, link clicks, CTR, frequency.
- Say which currency the account bills in, and convert if the owner thinks in another one.
- Do not judge an ad before 24 hours of delivery or before it has left review.
- Analytics visits "from Meta" include Meta's own crawler. Trust Ads Manager clicks and real leads in the CRM, not raw sessions.

## 3. Report (short)
Line 1: settings clean, or the list of what flipped and where. Then 3 to 5 lines of numbers ("spent X, got Y leads = Z each"). Then one recommendation, and what needs a yes.

## Daily repeat
Do not start a scheduled check unasked. If one is wanted, give it an end date (see the `watch-job` skill).

---
Part of the free [1Club skills pack](https://1club.ca/skills/) · [source on GitHub](https://github.com/OneClubSolutions/1club-claude-skills)

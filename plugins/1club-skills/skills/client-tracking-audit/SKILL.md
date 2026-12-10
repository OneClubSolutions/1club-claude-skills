---
name: client-tracking-audit
description: Audit a client's ads and lead tracking read-only (Google Ads, GA4, Tag Manager, Meta, forms, CRM), report the leaks in plain words with money figures, then fix only what is approved. Use for "audit this client", "check their tracking", "where do their leads come from".
---

# Client ads + tracking audit

Order is always: **look, report, then change only what is approved.**

## 1. Access (ask the client once, as one list)
Analytics, Tag Manager, Google Ads, Search Console, Business Profile, Meta Business (ad account + pixel), the website login if forms need hidden fields, and the CRM.

## 2. Look, strictly read-only
Check these every time; they are the findings that keep turning up:
- Conversions counted "Every" instead of "One" in Google Ads (inflates leads).
- No UTM, gclid or fbclid saved with the lead, so nobody knows which ad paid.
- Money going to search terms that can never buy (list the worst with the spend).
- Phone and email clicks not tracked. Thank-you page indexable or missing.
- Pixel or tag firing twice, or on the wrong page. Forms that never reach the CRM.

Send one real test enquiry and follow it end to end (with an OK first if it lands in the client's inbox).

## 3. Report
- A notes file plus a short page for the owner.
- Client presentation: SHORT, plain, non-technical, no selling. About 9 slides: what was checked, what works, what leaks (with the money figure), what to fix, what they will see after.

## 4. Fix, only after a clear yes, one account at a time
- Tags named `<your company> - <what it does>` (lead-source capture, phone click, email click, lead event).
- Hidden "lead source" fields on every form; thank-you page noindex.
- Conversion count Every > One.
- Publish, send a test enquiry, confirm the lead shows its source. Write down every change with the date.

## 5. After
A simple lead dashboard the client can open (leads by source, by week). Save in the client's notes: access given, findings, what changed, what waits on them.

---
Part of the free [1Club skills pack](https://1club.ca/skills/) · [source on GitHub](https://github.com/OneClubSolutions/1club-claude-skills)

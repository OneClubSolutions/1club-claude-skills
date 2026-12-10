# 1Club skills for Claude Code

Eighteen working skills for people who run a business with [Claude Code](https://claude.com/claude-code). Each one is a short recipe Claude follows when you ask for that kind of job: the steps in order, and the mistakes already paid for so you do not pay for them again.

Made by [1Club](https://1club.ca), AI business solutions. Browse them with examples at **[1club.ca/skills](https://1club.ca/skills/)**.

## Install

**As a plugin (all 18 at once).** In Claude Code:

```
/plugin marketplace add OneClubSolutions/1club-claude-skills
/plugin install 1club-skills@1club
```

**Or copy just the ones you want** into your own skills folder:

```bash
git clone https://github.com/OneClubSolutions/1club-claude-skills.git
cp -R 1club-claude-skills/plugins/1club-skills/skills/watch-job ~/.claude/skills/
```

Then just ask in plain words. Claude picks the skill from what you say.

## The skills

### Client work

| Skill | What it does | Say something like |
|---|---|---|
| [`client-site-redesign`](plugins/1club-skills/skills/client-site-redesign/SKILL.md) | Redesign a client's website the safe way: show 2-3 looks as pictures first, capture the old site, keep every address and true fact, build static pages, preview on a noindex address, go live only on a clear yes. | redesign this website, rebuild their site |
| [`client-tracking-audit`](plugins/1club-skills/skills/client-tracking-audit/SKILL.md) | Audit a client's ads and lead tracking read-only (Google Ads, GA4, Tag Manager, Meta, forms, CRM), report the leaks in plain words with money figures, then fix only what is approved. | audit this client, check their tracking, where do their leads come from |
| [`client-quote`](plugins/1club-skills/skills/client-quote/SKILL.md) | Price client work honestly (live market check, two numbers: sticker and realistic), draft the invoice, protect unpaid work with watermarked copies, and prepare a clean client presentation. | quote this, how much should I charge, invoice |
| [`crm-new-client`](plugins/1club-skills/skills/crm-new-client/SKILL.md) | Set up a new client's HighLevel (GoHighLevel) sub-account in a fixed order: create, snapshot, users, phone, calendar, pipeline, tracking fields, socials, test lead; plus a clean offboarding path. | set up a sub-account, onboard this client, offboard |
| [`brand-deck`](plugins/1club-skills/skills/brand-deck/SKILL.md) | Build a 9-slide brand identity deck (logo, mark, mood, colours, pattern, type, signage, stationery, mockups) and a short "name each slide" reel from it. | brand deck, brand identity presentation, show the rebrand |

### Marketing and content

| Skill | What it does | Say something like |
|---|---|---|
| [`meta-ads-check`](plugins/1club-skills/skills/meta-ads-check/SKILL.md) | Check a Meta (Facebook/Instagram) ad account without changing anything: the settings Meta quietly switches back on, then results per campaign, then one recommendation. | check the ads, how are the ads doing, did Meta change my settings |
| [`post-everywhere`](plugins/1club-skills/skills/post-everywhere/SKILL.md) | Schedule one video or a batch of posts across several social platforms, each by the lane that actually works for it, with a time-zone check and a final count. | schedule these, post this everywhere, queue the reels |
| [`seo-post-batch`](plugins/1club-skills/skills/seo-post-batch/SKILL.md) | Plan, write and publish a batch of problem-led blog posts that answer real search questions, with FAQ markup, tables, related links, sitemap and indexing pings. | write blogs, SEO posts, content batch |
| [`creator-study`](plugins/1club-skills/skills/creator-study/SKILL.md) | Study a creator, channel or competitor: collect their videos, transcribe them free on your own machine, break each one down, and build a playbook page of the patterns that repeat in the winners. | study this creator, break down their videos, what makes them work |
| [`event-launch`](plugins/1club-skills/skills/event-launch/SKILL.md) | Launch a free event or a paid programme by copying the last one: decisions first, then page, form, emails, reminders workflow and the after-event follow-up, with a full test registration before going live. | new event, free class, webinar |
| [`price-change`](plugins/1club-skills/skills/price-change/SKILL.md) | Change a price or start/end an offer in every place it lives (checkout products, forms, website, emails, chat bot answers, ads, invoices) and verify on the live checkout. | change the price, end the early bird, new offer |

### Testing and upkeep

| Skill | What it does | Say something like |
|---|---|---|
| [`systems-test`](plugins/1club-skills/skills/systems-test/SKILL.md) | Test a whole website or product end to end as a real visitor: map every page, form, email and payment step into a test sheet, test row by row, score the experience, then turn flaws into a sorted fix plan. | test the site, QA everything, find what's broken |
| [`watch-job`](plugins/1club-skills/skills/watch-job/SKILL.md) | Set up a recurring check ("watch this", "alert me when", "check every day") the cheapest way that works, script before AI, with a state file, a stop rule and an end date. |  |
| [`whats-waiting`](plugins/1club-skills/skills/whats-waiting/SKILL.md) | Build one short list of everything waiting on the owner (their steps, decisions, unsent drafts, open items) from Claude Code memory notes, using a free local script. | what's waiting on me, what's open, catch me up |
| [`session-wrap-up`](plugins/1club-skills/skills/session-wrap-up/SKILL.md) | Close a job properly: save what changed to Claude Code memory (rewrite, don't append), fix the index line, clean up loose ends, and report in a few lines. | wrap up, save this, we're done |

### Everyday

| Skill | What it does | Say something like |
|---|---|---|
| [`refund-chase`](plugins/1club-skills/skills/refund-chase/SKILL.md) | Chase a refund or complaint to the end: gather the proof, work out the claim in numbers, send it the official way, follow up on dates, and escalate one rung at a time up to a card dispute. | get my money back, they charged me, write a complaint |
| [`listing-hunt`](plugins/1club-skills/skills/listing-hunt/SKILL.md) | Search listing sites for a car, home or other big purchase, build a photo-first shortlist page with prices in the buyer's currency, and prepare haggling numbers from real comparable listings. | find me a car, find a flat, how much should I offer |
| [`certificate-maker`](plugins/1club-skills/skills/certificate-maker/SKILL.md) | Make a student or participant certificate as a print-ready PNG and PDF from an HTML template, with true wording and safe handling of children's names and photos. | certificate, star of the month, certificate of completion |

## How they are written

- **Look first, change second.** Audits and checks are read-only until you approve a change.
- **Your yes for anything that sends, pays, publishes or deletes.** The skills draft; you decide.
- **Cheapest lane first.** A script before an AI session, text before screenshots, an end date on every recurring job.
- **True facts only.** No invented numbers, reviews or deadlines.

Two skills ship a small helper script (plain Python, no installs, nothing leaves your machine): `whats-waiting/waiting.py` and `session-wrap-up/memory_check.py`.

## Make them yours

These are the general versions. They work best once you add your own details: your accounts, your house style, your price sheet, your last launch. Open a `SKILL.md`, add a few lines under the step they belong to, and Claude will follow them.

## Links

- Website: [1club.ca](https://1club.ca)
- This pack, with examples: [1club.ca/skills](https://1club.ca/skills/)
- Guides and free tools: [1club.ca/learn](https://1club.ca/learn/)

## License

MIT. Use them, change them, share them.

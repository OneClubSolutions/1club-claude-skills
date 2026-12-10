---
name: client-site-redesign
description: Redesign a client's website the safe way: show 2-3 looks as pictures first, capture the old site, keep every address and true fact, build static pages, preview on a noindex address, go live only on a clear yes. Use for "redesign this website", "rebuild their site".
---

# Client site redesign

## 0. Before building anything
1. **Looks first, as pictures.** A finished redesign the owner dislikes is a week lost. Make 2 or 3 different looks of the home page as images or quick mock pages, let the client pick, build only the picked one.
2. Never touch the live site or domain until the owner says so. Everything happens on a preview address.

## 1. Capture the old site
- Crawl every page (text, images, addresses, page titles) into a folder kept OUT of git. A huge capture in the repo can choke the host's build.
- Write down every old address. The new site keeps the **same addresses** or gets redirects, so search links do not break.
- **True facts only.** Copy real text, prices, phone numbers, hours, reviews. No invented stats, awards or testimonials. Menus and price lists stay identical unless a change is asked for.

## 2. Build
- One build script that writes the whole site as plain HTML and CSS. Two languages: text as pairs, same slugs under a language folder.
- Media step: modern image formats, compressed video, fonts hosted on the site itself.
- AI pictures only with the client's real photos as style reference, and labelled where they show food or products.
- Embedded CRM forms: no `loading="lazy"` on the iframe (some fail to load).
- The preview carries a noindex header. The thank-you page stays noindex forever.

## 3. Preview and publish
1. Private repo, push to main = deploy (Cloudflare Workers or Pages works well; turn preview builds off if they are not used).
2. Preview on a subdomain, noindex. A brand-new name can be cached by your computer's DNS: test with `curl --resolve` before calling it broken.
3. Video on Safari needs byte-range answers from the server.
4. Verify live with curl (status, and a changed file really changed), then check phone width, right-to-left pages and forms.

## 4. Gotchas already paid for
- Screenshots can draw a hero video over the text: check with page text, not only a picture.
- Gradient text clips the dots of Arabic letters: use solid colour on Arabic headings.
- Unpaid work is shown as watermarked copies only (see `client-quote`).

## 5. Hand over
Link first, 3 to 5 lines on what changed, one line on what waits on the client. Going live on the real domain is always its own yes.

---
Part of the free [1Club skills pack](https://1club.ca/skills/) · [source on GitHub](https://github.com/OneClubSolutions/1club-claude-skills)

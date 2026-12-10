---
name: crm-new-client
description: Set up a new client's HighLevel (GoHighLevel) sub-account in a fixed order: create, snapshot, users, phone, calendar, pipeline, tracking fields, socials, test lead; plus a clean offboarding path. Use for "set up a sub-account", "onboard this client", "offboard".
---

# New client in the CRM

## Order (each step checked before the next)
1. **Facts first:** business name as on their papers, address, phone, website, time zone, currency, who gets logins. Wrong country or currency shows up later on invoices.
2. **Create the sub-account.** The API cannot create one (it answers 401); it is made in the agency screen in the browser: Create Sub-Account > start blank > fill the facts > leave the invite box unticked > Create.
3. **Load the snapshot by API:** `PUT /locations/{id}` with `{"snapshot":{"id":"<snapshot>","override":false}}` using the agency key, then confirm the pipeline arrived.
4. **Users:** create them inside that sub-account only. To lock a non-paying account, remove its users; to unlock, create them again with a new password.
5. **Phone and texting:** number, business registration for texting (A2P brand, then campaign), caller name. Approval takes days; start it on day one.
6. **Calendar, pipeline, forms:** one booking calendar tested with a real booking; pipeline stages in the client's own words; forms carry hidden fields for lead source, campaign and click id.
7. **Connect Facebook, Instagram and Google** in the browser (builder and connection screens have no API). This is usually the client's or owner's login step.
8. **Test lead end to end:** form > contact > pipeline > text and email > calendar. Delete the test contact after.
9. **Hand-over:** login link, what is switched on, what waits on them. Plain words, no ids.

## Rules
- Ask before any change inside an existing client's account.
- Build workflows as drafts; publish after a yes.
- Offboarding: export their contacts, remove users, and if they want their own account, point them to your affiliate sign-up link.

---
Part of the free [1Club skills pack](https://1club.ca/skills/) · [source on GitHub](https://github.com/OneClubSolutions/1club-claude-skills)

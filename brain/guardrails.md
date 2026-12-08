---
title: "Guardrails: what never goes into our content"
updated: "2026-12-04"
---

# Guardrails

Each rule has its reason, so you can apply it to cases it doesn't name. If a draft breaks one, fix the draft before it goes to Google Drive. The repo's check script (`python3 tools/check.py`) catches many of these, but not all, so read the draft against this list too.

## Never in our content

1. **No prices, fees, budgets or discounts for AIxGrowth.** The live site shows no prices, by choice: a price before the reader has seen the value anchors them on cost. Cost articles may quote market ranges from named, linked outside sources only.
2. **No guarantees or refund promises.** They are part of a sales conversation, not of public content.
3. **No client or company names,** and no detail that would identify a client (industry plus city plus size, for example). Proof uses the unnamed client results in [proof.md](proof.md). Named companies appear only if Pallav asks for it in a specific piece.
4. **No invented proof.** No made-up client stories, quotes, numbers, case studies or "a client of ours…". A clearly labeled hypothetical is fine ("Picture a 300-person SaaS company…").
5. **No internal information:** revenue, deal sizes, margins, salaries, pipeline, leads, how many clients we have, partner terms, team size, internal processes or tools beyond what the site shows, and anything about hiring.
6. **No partner programs or partner names.** Do not mention the workshops' partner platforms, their programs or their brands, and never use the word "AIQ". The site names them once on the homepage; our content leaves them out because they belong to other businesses' brands.
7. **Write as AIxGrowth, in Pallav's first person.** Do not name or describe any other company the founders are connected to. If a piece needs to say who builds the systems, say "our team".
8. **Pallav's bio is used word for word or not at all.** It is in [company.md](company.md). No other credentials, titles or numbers about him.
9. **No professional advice** (legal, tax, investment, medical). Keep accounting, law and finance pieces about how the work runs. Pieces that are templates for policy or governance (for example an AI acceptable use policy) need a lawyer's review, which Pallav arranges before publishing.
10. **No statistics without a traceable original source,** and no "studies show". No recycled numbers you cannot trace to the original study ("95% of AI pilots fail").
11. **No India-specific material.** We write for US readers: US examples, US spelling, US currency, US laws and institutions.
12. **No old positioning.** Do not reuse service claims or numbers from the five 2026 university posts, and do not describe AIxGrowth as an agency, a marketing partner or a voicebot builder.
13. **No unpublished frameworks.** Use only what is published or in [point-of-view.md](point-of-view.md).
14. **No banned words.** The list is in [voice/banned-words.md](voice/banned-words.md).

## Never in this repo

- **No drafts.** Finished drafts go to Google Drive only. A draft in the repo becomes part of every person's copy forever.
- **No keys, passwords or tokens,** and no `.env` files. Connectors in the Claude app handle access.
- **No personal data** about anyone (emails, phone numbers, LinkedIn exports, lead lists).
- **No client documents or call notes.**

## Before anything leaves Google Drive

Nothing gets published, posted, emailed or shared outside the Drafts folder by Claude. Pallav reviews every draft and publishes it himself.

## Sources

- Pallav's content-scope instructions, 4 Dec 2026 (no internal financial data, US only, public client stories only, no partner or sister-company material).
- Live site price check, 4 Dec 2026.
- Pallav's SEO article standards, 20 Nov 2026, and the content plan rules, 18 Nov 2026.

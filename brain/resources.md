---
title: "Resources: live aixgrowth.ai pages to link, and how to link them"
updated: "2026-12-04"
---

# Resources to link

Every page below was checked live on 4 Dec 2026. Link only to pages that are live. Before you hand over a draft, open every aixgrowth.ai link once to confirm it still loads (see the link check in the blog system).

The site's main address is **https://aixgrowth.ai** (no "www"). "www.aixgrowth.ai" redirects there, so always write links without "www".

## The call to action link (every blog post ends with it)

Link text in articles: **Book a free 30-minute strategy call** (Pallav's wording for articles; the site's own button says "Book a Strategy Call"). The link opens the booking pop-up on the homepage:

```
https://aixgrowth.ai/?utm_source=blog&utm_medium=organic&utm_campaign=<article_slug_with_underscores>&utm_content=end_cta#book
```

- `<article_slug_with_underscores>` is the article's slug with hyphens turned into underscores: `ai-roi` becomes `ai_roi`.
- Keep `#book` at the very end. It is what opens the booking pop-up (checked in the site's code on 4 Dec 2026). It works only on the homepage address, so never add `#book` to another page's link.
- Never link the call to action to /contact. That page shows an older generic form.

## Free resources (link one to three per article, where each helps most)

| Resource | URL | What the reader gets |
|---|---|---|
| AI Systems Playbooks | https://aixgrowth.ai/ai-systems | 20 open-source playbooks for the AI systems every company should build first, each a free PDF, no sign-up |
| The Manual Work Map | https://aixgrowth.ai/ai-use-cases | 51 manual tasks teams do every week, each with the AI system that handles it |
| Leader OS (12-min video) | https://aixgrowth.ai/ai-leader-os | Pallav's own AI operating system: morning brief, meeting prep, drafts for his approval |
| AI-Native System Demo (13-min video) | https://aixgrowth.ai/ai-native-system-demo | A company that runs on AI, from the inside: Company Brain, live connections, memory |

### The 20 playbooks (link the one that matches the point you are making)

Each page: `https://aixgrowth.ai/ai-systems/<slug>`. Each PDF: `https://aixgrowth.ai/ai-systems/pdf/<slug>.pdf`.

| # | Playbook | Slug | Team |
|---|---|---|---|
| 01 | Company Brain | company-brain | Start here |
| 02 | Meeting-to-Action | meeting-to-action | Every team |
| 03 | Instant Customer Answers | instant-customer-answers | Every team |
| 04 | Static Ad Creative System | static-ad-creative-system | Marketing |
| 05 | Content Engine | content-engine | Marketing |
| 06 | Competitor Watch | competitor-watch | Marketing |
| 07 | Campaign Performance Report | campaign-performance-report | Marketing |
| 08 | Speed-to-Lead Responder | speed-to-lead-responder | Sales |
| 09 | Account Research & Outreach | account-research-outreach | Sales |
| 10 | CRM Autopilot | crm-autopilot | Sales |
| 11 | Proposal Builder | proposal-builder | Sales |
| 12 | Pipeline Review Prep | pipeline-review-prep | Sales |
| 13 | Automated Morning Brief | automated-morning-brief | Leaders |
| 14 | Weekly Business Review | weekly-business-review | Leaders |
| 15 | Board & Investor Update | board-investor-update | Leaders |
| 16 | Sales-to-Delivery Handoff | sales-to-delivery-handoff | Ops, finance and HR |
| 17 | Invoice & Collections Chaser | invoice-collections-chaser | Ops, finance and HR |
| 18 | Candidate Shortlist System | candidate-shortlist | Ops, finance and HR |
| 19 | Contract Risk Review | contract-risk-review | Ops, finance and HR |
| 20 | New-Hire Onboarding | new-hire-onboarding | Ops, finance and HR |

Each playbook page covers: the problem, how the system works, the tools it runs on, build time (2–3 days, 1–2 weeks or 2–4 weeks), "No-code" or "Low-code", three ways to build it, guardrails, what to measure and where a person signs off (19 of the 20; the Automated Morning Brief has no sign-off step). The playbooks' sample company data is fictional and labeled so; never quote it as a real result.

## Published blog posts (for internal links)

| Title | URL | Category |
|---|---|---|
| Why AI productivity gains are not showing up in revenue | https://aixgrowth.ai/blog/why-ai-productivity-gains-are-not-showing-up-in-revenue | AI Transformation |
| How to Turn Your Knowledge Base Into an Operating System | https://aixgrowth.ai/blog/your-knowledge-base-is-not-your-operating-system | AI Transformation |
| Use AI to spot what your marketing team is missing | https://aixgrowth.ai/blog/use-ai-to-spot-what-your-marketing-team-is-missing | AI Marketing |
| Turn Your Copy Edits Into Rules for Better AI Writing | https://aixgrowth.ai/blog/your-edits-are-better-training-data | AI Content Systems |

The five older posts (Feb–Apr 2026, category "University Marketing") are about university marketing and predate the current positioning. Link to one only from a higher-ed piece that Pallav assigned.

New posts go live over time. Check https://aixgrowth.ai/blog for the current list before adding internal links.

## UTM rules (every aixgrowth.ai link carries them)

**In a blog post:**

```
?utm_source=blog&utm_medium=organic&utm_campaign=<article_slug_with_underscores>&utm_content=<section>_<resource>
```

- `<section>` is a short name for where the link sits (`intro`, `step3`, `faq`, `end_cta`).
- `<resource>` is a short name for the page (`playbooks`, `manual_work_map`, `leader_os`, `demo`, `company_brain_playbook`).
- Example: `https://aixgrowth.ai/ai-use-cases?utm_source=blog&utm_medium=organic&utm_campaign=ai_roi&utm_content=step2_manual_work_map`
- If the link has a `#` part, the UTM tags go before the `#`.

**In a LinkedIn post or its first comment:**

```
?utm_source=linkedin&utm_medium=post&utm_campaign=<article-slug or short-post-topic>
```

## Link rules

- **Anchor text says what the reader gets:** "51 manual tasks every team does that AI can now take over", never "click here" or "this page".
- **Outside links go to the original source** (the study, the official docs), never to a blog that quotes it.
- **Do not link to the competitor page that searchers are looking for.** Name it if it helps, but keep the reader on our page.
- **Never link to unpublished pages**, drafts or Google Docs.
- **No links to the workshops' partner pages** (see [guardrails.md](guardrails.md)).

## Sources

- Live pages and PDFs on https://aixgrowth.ai, checked on 4 Dec 2026: all 20 playbook pages and PDFs load, the blog shows 9 posts.
- Booking link: on 4 Dec 2026 the live homepage opened its booking pop-up when the address ended in `#book`.
- UTM format: Pallav's SEO article standards (20 Nov 2026) and his LinkedIn post links.

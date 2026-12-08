---
title: "Research: the briefs, and how to build one when there is none"
updated: "2026-12-04"
---

# Research

## What's here

- **[briefs/](briefs/):** 19 research briefs, one per open article in pillars 1, 4 and 5 (see [brain/seo-map.md](../../../brain/seo-map.md)). Each covers the keywords and their search volumes, how hard page one looks, the competing pages and every section they cover, how to beat them, a recommended title, format, length and outline, and the open questions for Pallav. Built from Google US results on 20 Nov 2026.
- **[people-also-ask.md](people-also-ask.md):** every question Google showed in its "People also ask" box, and every related search, for the 110 keywords behind those three pillars. Use these for FAQ sections and question-style H2s.

Briefs for 1.8, 4.4, 4.7 and 4.8 are not here because Pallav is writing those articles himself. Each brief opens with a short box of later decisions that override it: read that first.

## Before you use a brief

A brief is a snapshot from 20 Nov 2026. Google's page one changes, so step 1 of the blog system re-checks it:

1. The person (not Claude) opens Google US results for the primary keyword in a private (incognito) window and pastes the top 10 URLs into the chat. Claude's own web search is not Google US page one, so it can't do this step: `https://www.google.com/search?q=<keyword with + between words>&gl=us&hl=en&pws=0`. The `gl=us` part shows US results even from outside the US.
2. Compare the top 10 with the brief's list. Note any new page in the top 5, and any page that dropped out.
3. If a new page is in the top 5, have Claude read it and add its sections to the outline's coverage map.

If Google shows a "confirm you're not a robot" check, solve it yourself; Claude never does.

## When there is no brief (pillars 2 and 3)

Build a lighter brief with the same headings as the existing ones, so Pallav can review it the same way:

1. **Page one:** the person runs the Google US search above for the primary keyword and the two main supporting keywords, and pastes the top 10 URLs for each into the chat. Claude can't do this step itself: its web search is not Google US page one, so never use it as a stand-in.
2. **Teardown:** Claude reads the top 5 pages for the primary keyword (web fetch) and lists every section, question, table and example, marking what is weak, outdated, unsourced or missing.
3. **People also ask:** copy the "People also ask" questions from the Google page into the chat (open a few to load more).
4. **Search volumes:** leave them out. Write "volume: not checked" in the brief. Pallav adds volumes from his own keyword tools. Never invent or estimate one.
5. **Our angle:** what only AIxGrowth can add: one of the 20 playbooks, Pallav's own system, a usable template or a clear framework from [brain/point-of-view.md](../../../brain/point-of-view.md). If there is none, stop and tell Pallav before writing.
6. Save the brief as a Google Doc in `Content/Drafts/Blog`, named `<n.n> <slug> – brief`, so it travels with the outline for Pallav's approval. Do not add it to this repo; Pallav moves finished briefs here himself.

## Rules for any research

- Every statistic you plan to use: open the original source and link to it. If you cannot open the original, drop the number.
- Record the date you checked each source.
- Never quote a competitor's page at length. Summarize in your own words.

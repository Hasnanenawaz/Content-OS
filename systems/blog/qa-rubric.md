---
title: "QA rubric: the check every article draft passes before Pallav sees it"
updated: "2026-11-23"
---


# QA rubric — pre-flight gate

Every draft is scored against every check below **before it is saved to Google Drive**. Any fail → redraft the failing part and score again. Pallav only ever sees a draft that passes all checks. Score honestly — a passed rubric that still draws the same edit twice means the rubric has a gap: patch the rubric (see growth rule), don't add pipeline stages.

**Read order before drafting:** [pallav-voice.md](../../brain/voice/pallav-voice.md) (§1 universal rules + §6 engagement mechanics) → [signs-of-ai-writing.md](../../brain/voice/signs-of-ai-writing.md) → [editing-lessons.md](editing-lessons.md) → [standards.md](standards.md). Newest evidence overrides older on conflict.

## The checks

**1. Voice** — every sentence passes the pallav-voice.md §1 universal rules; read the full draft aloud, not a sample — would Pallav say each sentence?

**2. Anti-AI pass** — run `python3 tools/check.py <draft.md> --keyword "<primary keyword>"` first: fix every [FIX] item, and judge every [REVIEW] item (fix it unless it is clearly allowed, and say why in the Notes for Pallav); zero patterns from signs-of-ai-writing.md; no banned words/constructions; no symmetrical "it's not X, it's Y" tics; no em dashes at all (check 19); no AI-cadence lists of three.

**3. The one idea** — the article delivers exactly the brief's one idea; nothing drifts into a second thesis; every section serves it.

**4. POV is load-bearing** — Pallav's proof/story from the brief carries the argument (it's the evidence, not a decoration); the article could not have been written without it.

**5. Useful · Actionable · Non-obvious** — the 3 non-negotiables; a reader can do something after reading; the take isn't the obvious one.

**6. The AI connection (mandatory)** — the piece is directly about AI, or carries a concrete section on how AI changes the topic — with a real example or demo, never a vague gesture.

**7. Opening earns the read** — first 2 lines lead with the result, tension, or claim; zero throat-clearing ("In today's fast-paced world…" and all cousins are automatic fails).

**8. Structure fits the length** — section word budgets are guides, not limits. Go over them whenever a clearer sentence needs more words, and never compress a line to hit a count. The whole article stays under the brief's ceiling. H2s are plain labels, cleverness lives in body lines; no padding sections; each section earns its place. *(Revised 2026-11-20: the old ±15% target made drafts compress sentences until they were ambiguous.)*

**9. Evidence everywhere** — every claim has a proof, number, example, or named source; no "studies show"; no invented statistics.

**10. One CTA** — exactly one, matching the brief, arrived at naturally.

**11. Editing-lessons compliance** — re-read [editing-lessons.md](editing-lessons.md) top to bottom against the finished draft; every active rule holds.

**12. Grammar before punch** — every sentence parses as standard English. No wordplay that trades grammar for compression: no adverbs or function words used as nouns ("the drafts stay at almost"), no poetic inversions ("captured never"), no elided complements that leave a verb hanging ("having never let it"). Fragments are allowed only when idiomatic and deliberate ("Fix, publish, forget.") — never as a compression trick mid-argument. This check runs as a separate strict-copyeditor pass over every sentence, after the style pass, because the style pass reads clever lines as intentional. *(Added 2026-08-01 from Pallav's correction on calibration article 1.)*

**13. One proof per point** — once a concrete example, number or operating detail has established the point, move to the conclusion or next step. Delete any second illustration, restatement or explanatory contrast that makes the same argument again. The target length is a ceiling, not a quota. *(Promoted 2026-08-04 after recurring across `your-edits-are-better-training-data` and `why-a-faster-team-doesnt-make-a-faster-company`.)*

**14. No engineered takeaway lines** — after a paragraph or example has landed, do not add a compressed aphorism that restates its meaning. Delete dramatic setup fragments and copywriter-style takeaway lines unless they add a new fact or decision. *(Promoted 2026-08-04 after recurring across `your-edits-are-better-training-data` and `why-a-faster-team-doesnt-make-a-faster-company`.)*

**15. One home per idea** — every key idea (a timing promise, a rule, a definition, a role, a number) is explained in full in exactly one section. Everywhere else it is only named, or left out. An emphasis request from Pallav ("make sure the reader sees X") means one or two strong placements, never repetition across sections. Per-section labels ("What's live", "By the end of this stage") appear only when they add something the paragraph above didn't say. Allowed repeats: the summary box, tables that consolidate (the roadmap), the one answer-first sentence under a question H2, and FAQ answers (read on their own by Google and AI engines). Check with the outline's idea map and check.py's repetition report. *(Added 2026-11-20 after Pallav found the 30-day promise in seven sections of the 1.8 playbook.)*

**16. Precise references** — read every sentence as a stranger would. Each noun says exactly what it refers to ("training results", not "the result"; "an evaluation date", not "a date"), and a rule states its real scope instead of a narrower example ("nothing gets sent out or published", not "nothing reaches a customer"). If a sentence only makes sense because the writer knows the context, rewrite it. *(Added 2026-11-20 from Pallav's three edits to the 1.8 draft.)*

**17. Easy to read on a phone** — most readers are on a phone, some on a desktop. Anything with several parts that each need a sentence (steps, a loop, scoring questions, examples, rules, outcomes) goes in a bulleted or numbered list. Steps and loops are numbered. A short list of short items stays inside the sentence ("a weekly report, proposal drafts, meeting follow-ups and replies to new leads"). Paragraphs stay short: about 60 words or four sentences at most, so no paragraph looks like a block of text on a phone. Split a longer one at a natural sentence break into two or three paragraphs. check.py flags paragraphs that look like hidden lists. *(Added 2026-11-20 from Pallav's 1.8 edits.)* Options, roles and triggers go in bullets or one-line lists, one sentence each, never a table; sub-bullets stop at 3–4. *(Extended 2026-11-23 from 4.7 + 1.8.)*

**18. Contextual links to our own resources** — link one to three aixgrowth.ai resources (playbooks, the Manual Work Map, demo pages), each placed where it helps most, with descriptive anchor text that names what the reader gets ("51 manual tasks every team does that AI can now take over"). Every aixgrowth.ai link carries UTM tags: `utm_source=blog&utm_medium=organic&utm_campaign=<article_slug_with_underscores>&utm_content=<section>_<resource>`. Never link to unpublished pages. *(Added 2026-11-20 from Pallav's 1.8 edits.)* Pallav's own GitHub repos and YouTube demos count too: link or embed each right at the claim it proves. *(Extended 2026-11-23 from 4.7 + 1.8.)*

**19. En dash as the connector** — where a sentence joins a setup to its payoff or adds a closing point, use " – " instead of a colon or a hard full stop. En dash only, never an em dash. *(Promoted 2026-11-20: the lesson recurred in `your-edits-are-better-training-data` and `ai-transformation-playbook`.)*

**20. Plain names for mechanisms** — every system part, rule or step the article names uses words a newcomer already knows, and the first mention says why it exists. If a mechanism has an internal name, introduce the plain version first. *(Promoted 2026-11-21: the lesson recurred in `use-ai-to-spot-what-your-marketing-team-is-missing` and `ai-email-marketing`.)*

**21. Literal wording** — no idiom or image the reader has to translate into a plain fact ("goes quiet", "sat waiting between them", "without the handoffs"). Fail if a sentence would need a second read to know what literally happens. *(Promoted 2026-11-23: 4.7 + 1.8.)*

**22. Mechanisms as plain steps** — any process the article explains (a check, a fallback, a test) is written as steps in order, one action per sentence, with who does each. Fail on a compressed line like "the line comes out until I confirm it". *(Promoted 2026-11-23: 4.7, 3+ times.)*

**23. Every rule carries its reason** — each rule, choice or recommendation states why in the same sentence or the next. Fail on a bare instruction or a reason the reader has to infer ("Each broadcast waits for me anyway"). *(Promoted 2026-11-23: 4.7 + 1.8.)*

## Growth rule

A confirmed editing-lesson that recurs (2+ articles) is promoted to a numbered check here, phrased as a testable pass/fail. Log the promotion in editing-lessons.md (mark the lesson `→ promoted to rubric #N`). Checks that stop earning their keep (never catch anything for ~20 articles after the voice canon absorbs them) get retired at consolidation.

## Sources

Ported from Pallav's QA rubric (updated 23 Nov 2026). Only the file paths and the check command changed.

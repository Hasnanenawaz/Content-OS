---
title: "Editing lessons: confirmed patterns from Pallav's article edits"
updated: "2026-12-04"
---


# Editing lessons

> **How to use:** read this file before every draft, after the voice rules. These are corrections taken from Pallav's real edits, the most current signal on how he wants articles written. Check every active lesson again at rubric check 11 before you save the draft. On conflict, these lessons win over the voice file and the standards (newest evidence wins).
>
> **How lessons get added:** only Pallav approves a lesson. After he edits one of your drafts, follow step 9 in [README.md](README.md): Claude compares his edited version with the frozen first version and proposes lessons, and you send them to him as a pull request. Nothing lands here without his approval.
>
> **Entry format:** date · article slug · category · the pattern in one line · evidence (before → after from the actual diff).
>
> **Categories:** Voice & word choice · Openings & closings · Structure & length · Evidence & proof · Cuts (what he deletes) · Never do.
>
> **Lifecycle:** recurs 2+ articles → promote to a [qa-rubric.md](qa-rubric.md) check (mark `→ promoted to rubric #N`). Proves out across 3+ articles → graduate into [pallav-voice.md](../../brain/voice/pallav-voice.md) and remove from here. Consolidate every ~10 articles: merge duplicates, retire one-offs.

---

## Active lessons

- **2026-11-23 · ai-email-marketing + ai-transformation-playbook · Voice & word choice** — Write literally: no idiom or image the reader has to translate into a plain fact. Evidence: "a proposal goes quiet" → "a proposal gets no reply for a week"; "Each step used to have its own owner, and the campaign sat waiting between them… without the handoffs" → "Each step used to need a different person. Now AI can do the work in all seven." → promoted to rubric #21

- **2026-11-23 · ai-email-marketing · Voice & word choice** — Call an event by its plain name and give its context on first mention, never shorthand the reader has to decode. Evidence: "no-show email" (never said whose or for what) → "the email that goes out when someone books a demo and then doesn't turn up", and "Demo no-show" → "Demo missed" everywhere.

- **2026-11-23 · ai-email-marketing · Voice & word choice** — Explain a mechanism as plain steps in order, one action per sentence. Evidence: "If it can't find one, the line comes out until I confirm it" → "If it can't find one, it removes the line and asks me to check it. The line gets added back only after I confirm it."; "With a list our size, two subject lines give a result I can read clearly" → "Half the list gets one subject line and half gets the other. Because the email itself is the same, any difference in clicks comes from the subject line." → promoted to rubric #22

- **2026-11-23 · ai-email-marketing + ai-transformation-playbook · Evidence & proof** — Give every rule or choice its reason in the same sentence or the next. Evidence: "Each broadcast waits for me anyway" → "A broadcast goes out when I decide to send it. A trigger can fire at any hour… so it needs a tool that's always on and watching."; 1.8: "Run the month-3 and month-6 reviews" gained "These are the points where the plan changes direction… need the CEO's authority." → promoted to rubric #23

- **2026-11-23 · ai-email-marketing + ai-transformation-playbook · Evidence & proof** — Link or embed Pallav's own assets right at the claim they prove: his GitHub repos, his YouTube demos, his pages. Evidence: added the Zero AI Slop GitHub link at the banned-phrases sentence; the Company Brain demo became a YouTube embed after the Company Brain paragraph in 4.7 (1.8 had only a text link). → promoted to rubric #18 (extended)

- **2026-11-23 · ai-email-marketing + ai-transformation-playbook · Structure & length** — Put options, roles and triggers in bullets or one-line lists, one sentence each, not tables; cap sub-bullets at 3–4 and let counts be uneven. Evidence: 1.8's roles table → five "Sponsor (usually the CEO): …" bullets; 4.7's six-column trigger table → a 10-item "event – email" list; tool kind 4 trimmed to four sub-points. → promoted to rubric #17 (extended)

- **2026-11-23 · ai-email-marketing · Structure & length** — Headings name the exact thing the section delivers, with digits for counts. Evidence: "Mistakes that became rules" → "6 problems you'll hit when AI runs your email, and how I fixed them"; "Can you schedule the send?" → "Can you schedule the email campaigns with Claude?"; "Track pipeline, clicks and opens" → "Track the metrics that matter – clicks, replies and bookings".

- **2026-11-23 · ai-email-marketing · Openings & closings** — The "what you'll be able to do" box sells the read: 3 bullets, each opening with a bold imperative promise. Evidence: four flat bullets starting "See where AI helps…", "Pick the first emails…" → "**Hand AI almost every step of email marketing**…", "**Steal the exact system I use…**", "**Switch on your first automated emails**…".

- **2026-11-23 · ai-email-marketing · Structure & length** — In a system article, give the reader a copy-paste prompt that hands the build to their own AI, placed right after the section that introduces the system. Evidence: added the "Skip ahead: give this guide to your AI" box with a one-paragraph prompt after "From there, you can shape every part of it…".

- **2026-11-21 · ai-email-marketing · Voice & word choice** — Name every mechanism in words the reader already knows, and say why it exists the first time it appears. Evidence: "One word that only I know … That word is my launch word" → "One security word that only I know … That's why I have a security word – a password without which an email campaign can't be started, not even by mistake." *(Recurs with the 2026-08-01 plain-system-names lesson → promoted to rubric #20.)*

- **2026-11-21 · ai-email-marketing · Openings & closings** — Keep the hook free of context and qualifiers, and give the detail later. Evidence: a hook that said which program each campaign was for → the same hook with that qualifier cut ("Claude plans each campaign, rebuilds the list…").

- **2026-11-21 · ai-email-marketing · Openings & closings** — Name the reader's likely worry as a question in their own words, then answer it straight away. Evidence: added "And if you're wondering, what if this system triggers the email by mistake? That's why I have a security word…"

- **2026-11-21 · ai-email-marketing · Voice & word choice** — Say the concrete action, not an abstract one, and name the AI where it is the subject. Evidence: "the three moments a person should own" → "the three moments that should always be under human approval"; "now runs through one system" → "now runs through one AI system."

- **2026-11-21 · ai-email-marketing · Structure & length** — Show a set of options as bullets with two or three named tools each and uneven sub-bullets, not a table with the same labels on every row. Evidence: the four-row "kind of tool / what it does / who it suits / where a person approves" table → four bullet groups naming Gemini in Gmail and Copilot in Outlook, HubSpot, Mailchimp and Klaviyo, Apollo, Outreach and lemlist, and Claude with a CRM and Postmark (Pallav's instruction, 21 Nov).

- **2026-11-21 · ai-email-marketing · Never do** — Never describe the approach the article recommends as harder to set up than the alternatives when it isn't. Say in one line what setting it up actually takes. Evidence: "It takes more work to set up than a platform" → "it's simpler to start than it sounds. Give Claude access to your CRM and a Postmark API key, tell it what you want, and it builds the system with you" (Pallav's instruction, 21 Nov).

- **2026-11-21 · ai-email-marketing · Structure & length** — Open every main section with what changed and why it matters to the reader, and cut filler qualifiers. Evidence: "Every email campaign goes through the same seven steps, whoever runs it. AI can do most of the work in each one." → "Each step used to have its own owner, and the campaign sat waiting between them. Now AI can do the work in all seven, one after another, without the handoffs." (Pallav's instruction, 21 Nov).

- **2026-11-20 · ai-transformation-playbook · Voice & word choice** — Every verb gets its object, so no sentence leaves the reader to fill in what is being done. Evidence: "learning how while doing their day jobs" → "learning how to build them while doing their day jobs". (Pallav's edit, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Voice & word choice** — Describe a resource by what the reader can do with it. Evidence: "it shows the AI system behind each task" → "it also shows the AI systems to automate each one of them". (Pallav's edit, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Voice & word choice** — Name the exact behaviour, not a vague one. Evidence: "whether your people do the work the new way" → "whether your people adopt the new way of working with AI systems". (Pallav's edit, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Voice & word choice** — State the key claims with conviction and stakes, within the banned-words list. Evidence: "That's why training is a stage of its own." → "That's why team AI training matters more than any AI tool you buy." (Pallav's edit, then his pick of the wording, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Voice & word choice** — Name the skill or idea behind a point, and keep Pallav's own capitalisation for his named ideas. Don't "correct" it to standard style. Evidence: "…seeing them work together, end to end." → "…end to end – and that requires System Thinking." (Pallav's edit; he declined the change to "systems thinking", confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Evidence & proof** — Pallav's numbers are the source of truth. When he corrects a figure in his edit of your draft, keep his figure in that article, even if the site says something different, and don't propose fixing the site. In a new draft, use the numbers in [brain/proof.md](../../brain/proof.md); only Pallav introduces a different one. Evidence: proposal time "3–4 hours" → "5–6 hours" (the homepage tile says 3–4); Company Brain build "two to four weeks" → "two to three weeks" (the playbook page says 2–4). (Pallav, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Structure & length** — Headings say what the section is, with the keyword where it fits naturally. Evidence: "Your first 30 days" → "Your AI transformation checklist for the first 30 days". (Pallav's correction, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Openings & closings** — The closing call to action is a short pitch, never a throwaway line. In 3–5 lines it says what AIxGrowth does (we help mid-sized companies become AI-native: map the work, build the first workflows, train every team, set up the Company Brain), then links "Book a free 30-minute strategy call" to the homepage booking pop-up, using the link in [brain/resources.md](../../brain/resources.md) (`https://aixgrowth.ai/?…#book`, no www). Never link it to /contact. Evidence: "If you'd like a second pair of eyes on your first 30 days, book a strategy call…" → the four-line pitch; /contact link → homepage #book. (Pallav's correction, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Voice & word choice** — Concrete beats coined. Use plain words instead of made-up phrases, and concrete times instead of stage labels. Evidence: "a human yes" → "a human approval"; "in the Run and Scale stage" → "by the 6th month"; "where to build next" → "what to build next". (Pallav's edits, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Voice & word choice** — Use the industry term when it names exactly what you mean, because senior readers use these terms every day and notice them. Never add obscure jargon to sound expert. Evidence: "Everyone sees only what they could already open in your tools" → "**Role-based access control:** each person sees only the information their role allows"; "Every answer shows where it came from" → "**Source citations:** every answer links to the document or record it came from". (Pallav's correction, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Evidence & proof** — Every assertion carries its reason in the same place. If the article says one kind of company can skip a step, it says why, and why the other kind can't. Evidence: "A mid-sized company can start with the knowledge its people already use every day." → added why an enterprise needs a data migration (hundreds of systems, data spread across business units, strict rules on where data can live) and why a mid-sized company doesn't (a handful of core tools it can connect to directly). (Pallav's correction, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Voice & word choice** — Name a source category specifically, so the reader knows what you're referring to. Evidence: "Enterprise guides often start this stage…" → "AI transformation guides written for enterprises often start this stage…". (Pallav's correction, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Structure & length** — Make an unfamiliar mechanism visible when it's first introduced: what it is, where it lives and what it looks like, before any later point refers to it. Evidence: "A single approvals inbox." with no explanation → "one place where every AI output that needs a human yes lands. For most teams, it's a Slack or Teams channel they already check. Each item shows what the AI wants to do… with a quick way to approve, edit or reject it." That way the later stuck reason ("Approvals are spread across different inboxes") makes sense. (Pallav's correction, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Cuts** — Keep a term consistent once it's introduced, and cut any point that depends on a concept the article never introduced. Evidence: "grow them into one Company Brain" → "grow them into full Company Brain" (Stage 2 had introduced the "mini Company Brain"); the "Pages have no owner" stuck reason deleted, since the article never said the brain is made of pages. (Pallav's edits, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Voice & word choice** — Name the business outcome the reader cares about, not an internal label like "the program", "the initiative" or "the project". The reader doesn't know which program you mean. Evidence: "does more for the program than an ambitious project" → "does more for AI adoption than an ambitious project". (Pallav's edit, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Evidence & proof** — In proof lines, state the concrete quantity (how many items, hours or people) instead of a pronoun or a general noun. A real count makes the result land. Evidence: "Now one person makes them in 30–45 minutes" → "Now one person makes 20+ variations in 30–45 minutes". (Pallav's edit, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Voice & word choice** — Write every line the way Pallav would say it aloud to one person: plain, direct, complete sentences, and nothing a reader has to work out. Word budgets per section are guides, not limits. Go over them whenever a clearer sentence needs more words, and never compress a line to fit a count. Evidence: "Step two is to build an in-house AI team." → "…written by Andrew Ng in 2018, and step two in it is to build an in-house AI team."; "Leadership attention and budget won't wait a year. The plan has to put real work on AI within 30 days, so the first review looks at measured results." → "AI is moving fast, and leaders want to see results quickly. They can't wait a year to find out whether it works. The plan should put AI into your team's real work within the first 30 days, so the review at the start of month 2 shows actual results, measured against how the work was done before."; compressed labels ("Live at the end", "Move on when") → "What's live at the end of this stage", "You're ready for the next stage when". (Pallav's correction, chat, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Voice & word choice** — A summary box gets a plain heading that says exactly what it summarises, and every line in it reads clearly on its own, with no clever framing and nothing ambiguous. Evidence: "The playbook in five lines" → "The AI transformation playbook, summarized"; "Prove: get all five running in 30 days." → "Prove: put those five workflows live within 30 days, and measure the time they save."; "Not for you if…" → "This playbook is not for companies that…". (Pallav's correction, chat, confirmed 2026-11-20.)

- **2026-11-20 · ai-transformation-playbook · Structure & length** — Name an outside framework or author once, where it helps the reader, then build the article around Pallav's own method. No section explaining or comparing someone else's framework, and no repeated mentions. Evidence: the H2 "Why Andrew Ng's AI transformation playbook needs a rewrite for mid-sized companies" with its comparison table → "What a mid-sized company needs from an AI transformation playbook", which builds up to the five stages; Ng is kept only in the opening line. (Pallav's correction, chat, confirmed 2026-11-20.)

- **2026-08-04 · why-a-faster-team-doesnt-make-a-faster-company · Voice & word choice** — State the business result plainly instead of using a personified or copywriter-style line. Evidence: "The people doing the work felt faster. The calendar barely noticed." → "The people doing the work felt faster. But the overall outcome still took pretty much the same time."

- **2026-08-01 · your-edits-are-better-training-data · Never do** — Never trade grammar for punch. Compression stops at the boundary of standard English: no adverbs or function words as nouns, no inverted word order, no dangling verbs with elided complements. Idiomatic, deliberate fragments are fine; broken syntax as a compression trick is not. Evidence: "The prompt keeps growing. The drafts stay at almost." → "The prompt keeps growing. The drafts don't get better." (Pallav's correction, chat, confirmed 2026-08-01.) Sibling instances caught in the same sweep: "captured never" → "never captured" · "having never let it" → "having never given it a real chance". `→ promoted to rubric #12`

- **2026-08-01 · your-edits-are-better-training-data · Cuts** — One concrete item beats an escalating list. Rhetorical build-up lists get trimmed to their single best item. Evidence: "another rule, another example, another paragraph of instructions" → "another paragraph of instructions".

- **2026-08-01 · your-edits-are-better-training-data · Voice & word choice** — En dash is the connector. Where a draft joins a setup to its payoff with a colon or a hard period, prefer " – ". Evidence: "in the same loop. The draft comes back" → "in the same loop – AI produces a content draft"; "registered: everything" → "hit me – everything". Confirmed again in `ai-transformation-playbook` (2026-11-20): "the same gap:" → "the same gap –". `→ promoted to rubric #19`

- **2026-08-01 · your-edits-are-better-training-data · Voice & word choice** — Spoken verbs over formal ones. Choose the phrase Pallav would say aloud. Evidence: "before the obvious thing registered" → "hit me"; "compound across" → "repeat across".

- **2026-08-01 · your-edits-are-better-training-data · Cuts** — One proof per point; no second illustration or explanation of an already-made point. Never pad toward a word-count target — the brief's range caps ambition, it is not a quota; if the argument is done short, deliver short. Evidence: the entire "draft ten" paragraph (added for length) deleted. Confirmed again in `why-a-faster-team-doesnt-make-a-faster-company`: after the drafting-and-approval example established the gap, "The employee saves time inside one step. The customer, campaign or financial close still travels through the whole system." was cut and the article moved directly to "This is how individual productivity can rise while company productivity stays flat." `→ promoted to rubric #13`

- **2026-08-01 · your-edits-are-better-training-data · Never do** — No dramatic setup fragments announcing importance, and no engineered takeaway or closing aphorisms after the argument has already landed. Evidence: "Then the part that matters." deleted; "It stays one sharp page. A junk drawer of two hundred rules teaches nothing." deleted. Confirmed again in `why-a-faster-team-doesnt-make-a-faster-company`: "The gain appears in activity before it appears in outcomes." was deleted after the bottleneck example had already made the point. `→ promoted to rubric #14`

- **2026-08-01 · your-edits-are-better-training-data · Structure & length** — No summary section at the end. The article ends after the last substantive section, then a divider, then the closing call to action (its 3–5 line form is the 2026-11-20 lesson above). No moral-of-the-story recap. Evidence: "## The point" section deleted, replaced with "---".

- **2026-08-01 · your-edits-are-better-training-data · Structure & length** — Quoted example sentences stand on their own line, with short one-move paragraphs around them. Evidence: the "An actual example" section restructure.

- **2026-08-01 · your-edits-are-better-training-data · Evidence & proof** — Keep the narrative honest about repetition and effort; don't compress the timeline to make the system sound more magical. Evidence: "It cost one editing session to teach" → "I did that numerous times before I turned it into a rule".

- **2026-08-01 · your-edits-are-better-training-data · Voice & word choice** — "AI slop" is in-vocabulary; prefer concrete outcome verbs ("publish" over "approve"). H2s are plainly descriptive, never clever ("Two rules that make the system better over time" over "keep it honest"). Address the reader with "you can…" in how-to bridges; tool lists include Claude Code, Codex, Cursor. Evidence: "AI output you rewrite and AI output you approve" → "AI slop and AI output you publish"; heading and build-yourself intro rewrites.

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Voice & word choice** — State the operating contrast through concrete actions instead of naming an abstract strategic idea. Let examples establish the thesis. Evidence: "That's the asymmetry I find in almost every stack – heavy on making, empty on noticing" → "They track when an ad starts losing steam, which competitor messages continue running and what keeps stopping buyers from moving forward."

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Voice & word choice** — Use plain system names that explain the job; avoid cute, personified or surveillance-style labels in operator-facing system articles unless Pallav explicitly chooses them. Evidence: "Three watchers I built" → "3 AI early-warning systems for marketing"; "competitor ad-spy" → "Track what competitors are changing." *(→ promoted to rubric #20, 2026-11-21)*

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Structure & length** — When multiple use cases are central to the article's promise, give each one its own section and enough space to become usable. Do not compress the highest-value material into a summary list. Evidence: three bold one-paragraph use cases → three H3 sections with requirements, build instructions, prompts and cadence.

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Structure & length** — A practical system breakdown should leave the reader able to build it. For each central use case, cover what it does, what is required, the source or connector, how it works, what to build, a runnable prompt, useful cadence and the human decision boundary. Applies to system-breakdown, how-to, workflow and build-it-yourself formats, not every article.

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Cuts** — Compress the setup before cutting the usable core. Shorten framing, repeated explanation and obvious setup while protecting instructions, fields, decision logic and prompts. Evidence: the section opening and "What you need" blocks were repeatedly reduced while the build logic, Excel schema and prompts were retained.

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Voice & word choice** — Write for a capable operator. Name what must be connected and link the official setup documentation once, but do not explain routine installation or technical steps that Claude Code, Codex or the reader's AI assistant can handle. Evidence: MCP and connector requirements retained; obvious MCP instructions, terminal commands and Playwright setup details removed.

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Evidence & proof** — Prefer official connectors, MCP servers, APIs, public libraries and their official documentation when recommending access to business data. Mention specialised third-party tools only when the official route cannot do the job. Evidence: the three systems were grounded in MCP, official platform APIs and official public ad libraries.

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Evidence & proof** — Verify a live source before stating which fields, actions or data it provides. Never create capability or field lists from general knowledge. Evidence: the Meta Ad Library was tested before the article named the advertiser, status, date, copy, media, destination and version fields that could be collected.

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Cuts** — Research should control the article's accuracy without forcing every finding into the published prose. Include limitations and test observations only when they change how the reader should build, interpret or use the system. Evidence: the Meta keyword-search test and peripheral limitation commentary were removed while the verified, usable field list remained.

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Structure & length** — Prefer a durable structured output when the system's value depends on comparison over time. Use an Excel sheet, table, database, rules file, context file or decision log instead of a temporary screenshot when the history itself creates value. Evidence: the competitor workflow changed from screenshot-led inspection to `competitor-ad-log.xlsx`, with one row per ad and repeat-run comparison.

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Evidence & proof** — When adapting someone else's system, credit the source, explain the limitation that matters for this use case and show the specific improvement. Evidence: the buy-or-bounce section credits Ole Lehmann, explains why generic simulated archetypes produce generic feedback and replaces them with separate evidence-backed buyer-persona files.

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Evidence & proof** — Do not force personal results into an article or leave proof placeholders when Pallav does not want to disclose results. Use the strongest honest evidence available: verified capability, implementation detail, named source or operating judgment. Evidence: three result placeholders in the first draft were removed; authority came from build logic, verified source fields and the improved persona method.

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Voice & word choice** — Judge article prose and published prompts by different standards. Prose should use Pallav's natural operator voice; prompts should prioritise complete inputs, output structure, boundaries and repeatability even when that requires more technical or repetitive language. Evidence: conversational explanatory prose sits alongside structured copy-paste prompts with explicit missing-data and action limits.

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Structure & length** — After the main examples, move from abstract explanation to practical application. End system-breakdown articles with the components that make the system dependable, how its judgment improves and a realistic first decision to start with. Evidence: "The pattern underneath" and "Why sensing gets skipped" → "What an early-warning system needs", "Improve the judgement over time" and "Start with one decision."

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Cuts** — When an AI workflow is weak, improve its context, comparison, rules and output before adding more tools, agents or stages. Evidence: the finished article ends its substantive guidance with "improve the criteria before adding more parts to it."

- **2026-08-01 · use-ai-to-spot-what-your-marketing-team-is-missing · Voice & word choice** — Short fragments are allowed when they are idiomatic, have a clear referent and create a natural spoken beat. Continue rejecting fragments used only to manufacture drama or announce importance. Evidence: "They watch." was retained in the approved final article; "Then the part that matters" remains a banned dramatic setup fragment.

## Promoted / graduated

*(log of lessons moved into the rubric or the voice canon, with dates — kept so history isn't lost)*

- **2026-11-23:** "Write literally" → rubric #21 · "Mechanisms as plain steps" → rubric #22 · "Every rule carries its reason" → rubric #23 · "Link or embed Pallav's own assets" → extends #18 · "Bullets, not tables; sub-bullets ≤3–4" → extends #17. All from 4.7 + 1.8 (Pallav approved, 23 Nov).

## Sources

Ported from Pallav's editing-lessons file (updated 23 Nov 2026) unchanged, except the instructions at the top. Article slugs in the entries are Pallav's own articles.

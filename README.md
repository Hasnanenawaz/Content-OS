---
title: "SEO blog post system: from topic to a draft in Google Drive"
updated: "2026-12-04"
---

# SEO blog post system

How to write an AIxGrowth SEO article, from picking the topic to a checked draft in Google Drive that Pallav edits and publishes. Claude walks the person through it one step at a time and stops at every gate marked ★.

## The files this system uses

| File | Use it for |
|---|---|
| [../../brain/](../../brain/) | Every fact, offer, proof point, link and rule |
| [standards.md](standards.md) | How Pallav wants SEO articles built |
| [qa-rubric.md](qa-rubric.md) | The 23 checks every draft passes |
| [editing-lessons.md](editing-lessons.md) | Lessons from Pallav's edits; they win on conflict |
| [research/](research/) | Research briefs and "People also ask" questions |
| [templates/](templates/) | The outline and draft templates |
| `tools/check.py` | The mechanical check (run from the repo's top folder) |

## Where work lives

- **While you work:** in the `drafts/<slug>/` folder inside this repo on your laptop. That folder is ignored by git, so nothing in it is ever committed. Never move drafts anywhere else in the repo.
- **When a step is ready for Pallav:** as a Google Doc in the AIxGrowth Google Drive, `Content/Drafts/Blog` (folder ID `1q4V1hl370uopztwblaoj3eyLl3XilTBR`). Save it with the Google Drive connector's create-file tool: `title` = the Doc name, `parentId` = the folder ID, `textContent` = the Markdown, `contentMimeType` = `text/markdown`. Drive turns it into a formatted Google Doc. Claude can't see the formatting, so give the person the link and ask them to open it and check that headings, lists, tables and links came through.

## The steps

### 0. Pick the article

1. Ask the person whether Pallav assigned an article. If he did, use it.
2. If not, list the Docs in `Content/Drafts/Blog` with the Google Drive connector (search inside the folder ID above) and check `drafts/` on this laptop. Take the first **Open** article in [brain/seo-map.md](../../brain/seo-map.md), in the order given there, that has no Doc or folder starting with its number. If `drafts/` already has a folder for an article, ask the person whether to carry on with it.
3. Give the person this Slack message for Pallav, so two people never write the same article: "Hi Pallav, I'm starting <n.n> <title>. I'll share the outline in Drafts/Blog."
4. Create `drafts/<slug>/` (slug = the primary keyword, hyphenated).

### 1. Research

1. Open the brief in [research/briefs/](research/briefs/). If there is none, build one: follow [research/README.md](research/README.md).
2. Re-check Google US page one for the primary keyword (how: [research/README.md](research/README.md)). Note any change since the brief.
3. List the "People also ask" questions for the keyword from the brief and [research/people-also-ask.md](research/people-also-ask.md).
4. Name the unfair advantage: the one thing only AIxGrowth can add (a playbook that shows the working system, Pallav's own setup, a usable template, his framework). If there is none, stop and tell Pallav.

### 2. Article plan

Fill in the top part of [templates/outline.md](templates/outline.md):

- the reader and who it is not for; the one idea; Pallav's angle and the proof from [brain/proof.md](../../brain/proof.md) that carries it
- title options (3), the format, the target length from the brief
- the one to three aixgrowth.ai resources to link and where (from [brain/resources.md](../../brain/resources.md))
- the brief's open questions for Pallav, each with a default answer drawn from the brain, labeled "default"

### 3. Outline

Fill in the rest of [templates/outline.md](templates/outline.md):

- H2 and H3 headings with a word guide for each
- the **coverage map**: every competitor section from the brief marked High, Medium, Low or Skip, with where it goes
- the **idea map**: every key idea with its one home section ([standards.md](standards.md))
- the FAQ questions (about five, real "People also ask" questions only)
- the visuals you propose (described, not made)

### ★ 4. Pallav approves the outline

1. Save the plan and outline as a Google Doc named `<n.n> <slug> – outline` in `Content/Drafts/Blog`.
2. Give the person this Slack message for Pallav, with the Doc link: "Hi Pallav, the outline for <n.n> <title> is ready for your approval: <link>".
3. **Stop.** Do not draft until he approves. When he has commented, read the Doc with its comments (the Google Drive connector's read tool, with comments included) and apply them to `drafts/<slug>/outline.md` first.

### 5. Draft

1. Read, in this order: [brain/voice/pallav-voice.md](../../brain/voice/pallav-voice.md) (§1 and §6), [brain/voice/signs-of-ai-writing.md](../../brain/voice/signs-of-ai-writing.md), [editing-lessons.md](editing-lessons.md), [standards.md](standards.md), then the approved outline.
2. Write `drafts/<slug>/draft.md` from [templates/draft.md](templates/draft.md), against the approved outline, in Pallav's first person.
3. Every fact comes from the brain or from a source you opened and linked. Never invent a number, client, quote or story.

### 6. Check

Run every check and fix every flag before going on. After any fix, run the checks again.

1. **Mechanical check:** from the repo's top folder, run `python3 tools/check.py drafts/<slug>/draft.md --keyword "<primary keyword>"`. Fix every [FIX] item. Look at every [REVIEW] item and fix it unless it is clearly allowed.
2. **QA rubric:** score the draft against all 23 checks in [qa-rubric.md](qa-rubric.md), honestly. Any fail → redraft that part.
3. **Fresh-reader copyedit:** start a separate reviewer (a subagent) that has not seen the drafting. Give it the draft, [qa-rubric.md](qa-rubric.md) checks 12, 16, 21 and 22, and [brain/guardrails.md](../../brain/guardrails.md), and ask it to read every sentence as a strict copyeditor and list anything a stranger would stumble on. Fix what it finds.
4. **Facts and links:** open every link in the draft. Each must load and say what the sentence claims. Check every number against [brain/proof.md](../../brain/proof.md) or its linked source.
5. **Guardrails:** read the draft once against [brain/guardrails.md](../../brain/guardrails.md).

### 7. Save to Google Drive

1. Fill in the "Notes for Pallav" section at the end of the draft: SEO title, meta description, slug, category, links to add once other articles are live, visuals proposed, defaults you used, and the check results (the check.py totals and "23 of 23 rubric checks pass").
2. Save it as a Google Doc named `<n.n> <slug> – draft` in `Content/Drafts/Blog`.
3. Save the same Markdown a second time as `<n.n> <slug> – draft v1 (frozen, do not edit)`. This frozen copy is how the system learns from Pallav's edits in step 9.
4. Keep `drafts/<slug>/draft.md` on your laptop unchanged as the local frozen copy.

### ★ 8. Pallav edits and publishes

Give the person this Slack message for Pallav, with the Doc link: "Hi Pallav, the draft of <n.n> <title> is ready: <link>. Check results are in the Notes for Pallav at the end." He edits it directly in Google Docs and publishes it himself. Claude never publishes, posts or emails anything.

### 9. Learn from Pallav's edits

When Pallav says he has finished editing:

1. Claude reads his edited Doc and the frozen v1 Doc and lists every meaningful change (cuts, rewrites, moves, tone), ignoring typo fixes.
2. Claude turns changes that look like patterns into proposed lessons, in the [editing-lessons.md](editing-lessons.md) entry format, each with a before → after from the actual edit.
3. You read each proposed lesson. Drop any that is a one-off preference.
4. Send the rest to Pallav as a pull request that adds them to [editing-lessons.md](editing-lessons.md) (how: [AGENTS.md](../../AGENTS.md), "Suggesting a change"). Nothing is added until he approves it.

## Notes

- **Time:** an article usually takes several sessions. Pick up where you left off by reading `drafts/<slug>/`.
- **If a step can't be done** (a connector is missing, a source won't open, the brain doesn't answer a question): say so plainly and ask the person. Never work around it with a guess.
- **Unknowns:** in the article plan, an open question the brain can't answer gets a proposed default, labeled "default", which Pallav confirms or changes at the outline gate (step 4). The draft only uses answers he has confirmed.
- **Pages that don't exist yet:** if a brief proposes a tool, page, template or download that isn't live on aixgrowth.ai, don't link it or promise it in the draft. Describe it in the Notes for Pallav.

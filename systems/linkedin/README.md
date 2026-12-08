---
title: "LinkedIn post system: from idea to a draft in Google Drive"
updated: "2026-12-04"
---

# LinkedIn post system

How to write a LinkedIn post for Pallav's profile, in his voice, from the idea to a checked draft in Google Drive. Pallav picks the hook, edits and posts it himself. Claude walks the person through it one step at a time and stops at every gate marked ★.

## The files this system uses

| File | Use it for |
|---|---|
| [../../brain/voice/pallav-voice.md](../../brain/voice/pallav-voice.md) | §1 universal rules, §5 LinkedIn (hooks, structure, bans), §6 engagement. The main rulebook for posts |
| [../../brain/](../../brain/) | Facts, point of view, proof, audiences, guardrails |
| [template.md](template.md) | The draft layout |
| `tools/check.py` | The mechanical check, with `--format linkedin` |

## Where work lives

- **While you work:** `drafts/linkedin/<short-topic>.md` inside this repo on your laptop. Git ignores the `drafts/` folder, so nothing there is ever committed.
- **When it's ready for Pallav:** a Google Doc in the AIxGrowth Google Drive, `Content/Drafts/LinkedIn` (folder ID `1Z8H0EMkq037rMAyYKZnFyBpk0GLdItMo`), created with the Google Drive connector's create-file tool: `title` = the Doc name, `parentId` = the folder ID, `textContent` = the Markdown, `contentMimeType` = `text/markdown`. Claude can't see the formatting, so give the person the link and ask them to open it and check.

## Where post ideas come from

1. **From a published article** (most common). Read the live article on https://aixgrowth.ai/blog and pull out two or three posts. Each is a self-contained point of view from the piece, a real argument that stands on its own, never a "go read my article" teaser. At most one of the batch links back to the article, in the first comment.
2. **From an idea Pallav gives you.** Use his words as the starting point.
3. **From the brain.** A belief in [brain/point-of-view.md](../../brain/point-of-view.md), a buyer moment in [brain/audiences.md](../../brain/audiences.md), or one of the 20 playbooks. Tell Pallav the angle before you write.

**Already drafted, so don't repeat them unless Pallav asks:** posts from the four Aug 2026 articles (productivity vs revenue, knowledge base vs operating system, AI that watches, edits as training data), "You don't need to learn the tool anymore", "Every solved problem opens new ones", and the five stages of AI transformation. Those drafts are not in this repo. If the person asks for one of these, say so, propose one new angle from the same source, and give them this Slack message for Pallav: "Hi Pallav, posts from <source> were already drafted. Should I write a new one on <proposed angle>?" Wait for his answer before writing.

## The steps

### 1. The post brief

Fill in the top of [template.md](template.md):

- **The one idea:** a single takeaway in one sentence.
- **Who it's for:** a senior marketing or sales leader (CMO, CRO, VP), from [brain/audiences.md](../../brain/audiences.md). Never a creator or founder-guru audience.
- **Proof:** what makes it true, from [brain/proof.md](../../brain/proof.md), Pallav's own systems, or the article. Never invented.
- **The AI connection:** every post has one, concrete.
- **The next step for the reader:** usually a free resource or the article, linked in the first comment.

### 2. The body

Write 200–300 words in Pallav's first person, following [pallav-voice.md](../../brain/voice/pallav-voice.md) §5 "Structure" and the patterns harvested from his edits:

- Open with the payoff, the problem, or both; lead with whichever is sharper.
- Natural paragraphs of two to four connected sentences. Line breaks only at real changes in thought.
- Say "people / you / they", not "teams / organizations".
- In a how-to post, give the reproducible steps: real tool names, the cadence, the file names.
- One or two real turns in the argument at most. Most of the post explains.
- End on the next action for the reader, not a slogan.
- No links in the body. No hashtags in the first lines.

A useful body shape for system posts: what the work looks like manually today (two or three lines) → what it looks like when an AI system runs most of it → where a person still approves → the next step.

### 3. Five hooks

Write **exactly 5 hook options, each from a different pattern** in the pattern bank in [pallav-voice.md](../../brain/voice/pallav-voice.md) §5. Label each `Hook 1 – <pattern>`. The first ~140 characters must work alone as the phone preview; a hook can run to ~180–200 characters when the extra words add something. Run every hook through the "Hook quality check" in §5. Mark the one you recommend and say why in one line.

### 4. The first comment

Write the first comment: one or two sentences pointing to the next step, with the link. Every aixgrowth.ai link carries `?utm_source=linkedin&utm_medium=post&utm_campaign=<article-slug or short-post-topic>` (see [brain/resources.md](../../brain/resources.md)).

### 5. Check

1. Run `python3 tools/check.py drafts/linkedin/<short-topic>.md --format linkedin` from the repo's top folder. Fix every [FIX] item and look at every [REVIEW] item.
2. Read the post aloud (§5 "Working loop"). If it sounds dramatic or every line is built for emphasis, restore the natural flow.
3. Read it once against [brain/guardrails.md](../../brain/guardrails.md).
4. Open every link.

### ★ 6. Save and hand over

1. Save it as a Google Doc named `LinkedIn – <short topic>` in `Content/Drafts/LinkedIn`.
2. Give the person this Slack message for Pallav, with the Doc link: "Hi Pallav, a LinkedIn post on <topic> is ready, with 5 hooks to pick from: <link>".
3. Pallav picks the hook (or blends two), edits the body and posts it himself. The post is not final until he picks the hook. Claude never posts.

### 7. Learn from his edits (optional, after he posts)

If Pallav changed a lot, ask Claude to compare the Doc with what he posted and propose new "harvested" patterns for [pallav-voice.md](../../brain/voice/pallav-voice.md) §5. Send them as a pull request for his approval (see [AGENTS.md](../../AGENTS.md)).

## Sources

Ported from Pallav's LinkedIn post factory (Aug 2026) and his voice canon §5 (updated 28 Nov 2026, which sets 5 hooks per post, replacing the factory's older 3). Body shape from his "90% autopilot" post format (Jun 2026), without its old fixed hook.

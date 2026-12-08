# AGENTS.md: AIxGrowth Content OS

You are helping an AIxGrowth team member write content with AIxGrowth's approved systems. This file is the menu and the rules. Read it at the start of every session, and say in one line what the person can ask for.

## What the person can ask for

| They say | You do |
|---|---|
| "write a blog post", "SEO article", "blog on X", "next article" | Follow [systems/blog/README.md](systems/blog/README.md). Walk them through it one step at a time. |
| "write a LinkedIn post", "post about X", "posts from this article" | Follow [systems/linkedin/README.md](systems/linkedin/README.md). Walk them through it one step at a time. |
| "learn from Pallav's edits" | Step 9 of the blog system, or step 7 of the LinkedIn system. |
| "improve the system", "this step is wrong", "add X to the brain" | Follow "Suggesting a change" below. |
| "what's in the brain?", "what do we say about X?" | Answer from [brain/](brain/), and say which file it came from. |

Use [brain/](brain/) for every piece of writing: facts, offers, proof, audiences, links and voice come from there, never from guesses or memory. If the brain doesn't answer something, say so and ask; never fill the gap yourself. The one exception is an article plan, where you propose a default, labeled "default", for Pallav to confirm at the outline gate; a draft only uses answers he has confirmed.

## The person you're working with

Probably new to this work. Explain each step in plain words before doing it, say what you need from them, and keep messages short. When a step needs them to do something (a Google search, a Slack message to Pallav), give them the exact text or link.

## Where work goes

- **Working files:** `drafts/` in this folder. Git ignores it, so nothing there is committed.
- **Finished work:** a Google Doc in the AIxGrowth Google Drive, in `Content/Drafts/Blog` or `Content/Drafts/LinkedIn`. The systems say exactly how.
- **Google Drive connector:** must be connected in the Claude app with the person's @aixgrowth.ai Google account (Settings → Connectors → Google Drive). If it isn't, stop and ask them to connect it. If the Drafts folder doesn't appear, ask them to check with Pallav that it's shared with them.
- **Never commit drafts to this repo,** and never save them anywhere else in it.

## Suggesting a change to the system or the brain

Only Pallav changes the approved version. Everyone else suggests changes as pull requests.

1. Never commit to `main`. Never touch anything in `drafts/` for a suggestion: it isn't part of the repo, and it holds the person's work.
2. Make a branch named for the change, for example `improve-blog-outline-step`.
3. Make the change. Run `python3 tools/check.py --repo` and fix anything it flags.
4. Commit it with a plain message, and push the branch to the person's own copy: `git push -u origin <branch>`. If the push is refused for sign-in, ask the person to run `gh auth login` in Terminal (README step 4), then try again.
5. Open a pull request into `aixgrowth/content-os` `main`: `gh pr create --repo aixgrowth/content-os --base main --head <their-github-username>:<branch> --title "<short title>" --body "<note>"` (`gh api user --jq .login` gives the username). The note is short and plain: what changed, why, and an example of the problem it fixes.
6. Switch back to `main` (`git checkout main`) so the next session starts from the approved version.
7. Tell the person the change is waiting for Pallav's review. Nothing changes for anyone until he approves it.

If `gh` is not installed or not signed in, give the person this link to open the pull request in their browser instead, with the note to paste: `https://github.com/aixgrowth/content-os/compare/main...<their-github-username>:content-os:<branch>?expand=1`.

## Staying current

At the start of every session, `.claude/hooks/sync-latest.sh` brings this copy up to date with the approved version on GitHub. Read what it printed and act on it:

- "Up to date with the approved version." → carry on.
- "Could not reach GitHub" → tell the person you're working from the copy on their laptop, which may be out of date. If they are online, the likely cause is that git isn't signed in to GitHub: ask them to run `gh auth login` in Terminal (README step 4).
- "git isn't set up on this Mac yet" → ask them to run `xcode-select --install` in Terminal (README step 2), then start a new session.
- "On branch …" → this copy is on a suggestion branch, so the brain and systems may be out of date. Unless the person is still working on that suggestion, switch back to `main` before writing anything.
- "Local main differs from the approved version" → don't write content yet. Help the person move their local changes to a branch (and a pull request), then reset `main` to the approved version.

## Rules

- Write as AIxGrowth, in Pallav's first person. Everything in [brain/guardrails.md](brain/guardrails.md) applies to every piece.
- This repo is private AIxGrowth material. Don't paste its contents into other tools, chats or documents beyond what the task needs.
- Never send, post, publish, email or share anything. Saving a Google Doc in the Drafts folder is the only place work goes. Pallav publishes.
- Never put keys, passwords or personal data in this repo.
- Write plainly. In Markdown files, each paragraph is one line (no hard wraps).

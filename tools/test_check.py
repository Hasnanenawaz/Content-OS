#!/usr/bin/env python3
"""Self-test for tools/check.py. Run: python3 tools/test_check.py

Each case writes a small draft to a temporary folder, runs check.py on it, and confirms
the flags that must (or must not) appear. Exit code 0 means every case passed.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECK = HERE / "check.py"

CTA = "https://aixgrowth.ai/?utm_source=blog&utm_medium=organic&utm_campaign=ai_roi&utm_content=end_cta#book"

GOOD_BLOG = f"""# AI ROI: how to build a business case your CFO will accept

This guide is for operating leaders at US companies with $10M to $100M in revenue. AI ROI starts with one workflow and a baseline you set in week one. It is not for teams that have no repeat work to measure yet.

## Set the baseline first

Measure how long the work takes today. Then measure it again after the new workflow has run for 30 days.

Map every step between the request and the finished result. For each step, write down:
- How long someone actively works on it
- How long it waits before anyone picks it up again
- Who owns it and who receives it next
- Which system or spreadsheet the work happens in
- What input is needed before the step can start
- What usually goes wrong and how often it happens

The [51 manual tasks every team does that AI can now take over](https://aixgrowth.ai/ai-use-cases?utm_source=blog&utm_medium=organic&utm_campaign=ai_roi&utm_content=baseline_manual_work_map) are a good place to find the first one.

## Frequently asked questions

### How long does it take to see a return?

Most teams can see time saved within the first month, measured against the baseline.

## Start with one workflow

We train your team and build AI systems that run inside your business.

[Book a free 30-minute strategy call]({CTA})

## Notes for Pallav

- In India this costs ₹5 lakh. (Notes are not checked, so this must not be flagged.)
"""

BAD_BLOG = """# What is AI ROI

In today's fast-paced world, companies must leverage AI to close the gap — and AIQ helps.

Our partner Inc42 runs workshops. Prices start at ₹2 lakh, with a money-back promise.

We help you organise your programme. Read [our playbooks](https://www.aixgrowth.ai/ai-systems) or [talk to us](https://aixgrowth.ai/contact).
"""

GOOD_LINKEDIN = """# LinkedIn – AI that watches

## Hooks

Hook 1 – Recognizable specificity: A sales team can have 14 AI tools and still build every proposal from scratch.

Hook 2 – Contradiction / tension: Your team can get faster with AI while the function stays exactly the same.

Hook 3 – Concrete scene: The demo worked perfectly. Two weeks later, the team was back to the spreadsheet.

Hook 4 – Contrarian reframe: The best place to start an AI roadmap may be the work people keep doing manually.

Hook 5 – Framework / map: Every AI pilot should answer three questions: who owns it, what changed and how the result is measured.

**Recommended:** Hook 1, because it is the most concrete.

## Body

""" + ("Some of the most useful AI systems I have built for marketing create nothing at all. They watch the ad account every morning and tell me which creative stopped working. " * 9) + """

## First comment

The full system is in this playbook: https://aixgrowth.ai/ai-systems/competitor-watch?utm_source=linkedin&utm_medium=post&utm_campaign=ai_that_watches
"""

BAD_LINKEDIN = """# LinkedIn – bad

## Hooks

Hook 1 – Identity mirror: #AI Excited to share what we built.

Hook 2 – Open loop: Here's the truth nobody tells you.

## Body

Read it here https://aixgrowth.ai/blog/x and leverage it.
"""


def run(text, *args):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "draft.md"
        p.write_text(text)
        out = subprocess.run([sys.executable, str(CHECK), str(p), *args], capture_output=True, text=True)
        return out.returncode, out.stdout


def section_count(out, title):
    for line in out.splitlines():
        if title in line and line.startswith("## ["):
            tail = line.rsplit(":", 1)[1].strip()
            return 0 if tail == "none" else int(tail)
    raise AssertionError(f"section not found: {title}")


def main():
    failures = []

    def expect(name, cond):
        print(("PASS " if cond else "FAIL ") + name)
        if not cond:
            failures.append(name)

    code, out = run(GOOD_BLOG, "--keyword", "ai roi")
    expect("good blog draft has no hard flags", code == 0)
    expect("good blog: CTA link found", section_count(out, "Closing call-to-action link") == 0)
    expect("good blog: a list after a sentence is not a long paragraph", section_count(out, "Long paragraphs to split") == 0)
    expect("good blog: notes section is not checked", "₹" not in out.split("Guardrails")[1].split("##")[0])

    code, out = run(BAD_BLOG, "--keyword", "ai roi")
    expect("bad blog draft fails", code == 1)
    expect("bad blog: banned words caught", "leverage" in out)
    expect("bad blog: 'close the gap' caught", "close the gap" in out)
    expect("bad blog: em dash caught", section_count(out, "Em dashes") == 1)
    expect("bad blog: AIQ caught", "never use 'AIQ'" in out)
    expect("bad blog: partner name caught", "partner name" in out)
    expect("bad blog: rupees caught", "Indian currency" in out)
    expect("bad blog: refund promise caught", "refund promises in content" in out)
    expect("bad blog: www link caught", "no www" in out)
    expect("bad blog: /contact link caught", "never /contact" in out)
    expect("bad blog: missing UTM caught", section_count(out, "without UTM tags") >= 1)
    expect("bad blog: missing CTA caught", section_count(out, "Closing call-to-action link") == 1)
    expect("bad blog: UK spelling caught", "organise" in out and "programme" in out)
    expect("bad blog: keyword missing caught", section_count(out, "Keyword in the first 100 words") == 1)

    code, out = run(GOOD_LINKEDIN, "--format", "linkedin")
    expect("good LinkedIn draft has no hard flags", code == 0)
    expect("good LinkedIn: 5 hooks counted", section_count(out, "Exactly 5 hook options") == 0)

    code, out = run(BAD_LINKEDIN, "--format", "linkedin")
    expect("bad LinkedIn draft fails", code == 1)
    expect("bad LinkedIn: hook count caught", section_count(out, "Exactly 5 hook options") == 1)
    expect("bad LinkedIn: link in body caught", section_count(out, "Links inside the post body") == 1)
    expect("bad LinkedIn: hashtag in hook caught", section_count(out, "Hashtags in the hook") == 1)

    out = subprocess.run([sys.executable, str(CHECK), "--repo"], capture_output=True, text=True)
    expect("repo safety scan is clean", out.returncode == 0)
    if out.returncode:
        print(out.stdout)

    print(f"\n{len(failures)} failed" if failures else "\nAll checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

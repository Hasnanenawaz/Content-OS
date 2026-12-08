#!/usr/bin/env python3
"""check.py: the mechanical check for every draft, and the safety scan for this repo.

Check a blog draft (run it before the QA rubric, and again after every fix):

    python3 tools/check.py drafts/ai-roi/draft.md --keyword "ai roi"

Check a LinkedIn draft:

    python3 tools/check.py drafts/linkedin/agents-post.md --format linkedin

Scan the repo itself for things that must never be committed (runs on every pull request):

    python3 tools/check.py --repo

It reports, it never edits. Exit code 0 means no hard flags; 1 means at least one hard flag
(something that must be fixed). "Review" items are worth a look but may be fine in context.

Ported from Pallav's copy-check (20 Nov 2026), with guardrail, spelling, LinkedIn and repo checks added.
"""
import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
BANNED_FILE = REPO / "brain/voice/banned-words.md"

APPROVED_BIO = (
    "Pallav has spent over a decade scaling growth for 25+ tech companies globally and built an edtech "
    "brand that trained thousands of startup founders and senior leaders. He now helps enterprises drive AI "
    "transformation that improves productivity, accelerates growth, and delivers measurable business results. "
    "He combines his operator's experience with firsthand insights from interviewing 100+ top business leaders, "
    "including the founders of Paytm, Zoho, Zerodha, and Razorpay."
)

PHRASES = [
    "in today's fast", "in today's digital", "in today's world", "in today's ever", "in a world where", "it's worth noting", "it is important to note",
    "when it comes to", "at the end of the day", "let's dive", "buckle up",
    "more than ever", "the world of", "stands as a testament", "plays a crucial role",
    "rich tapestry", "rest assured", "look no further", "pulling ahead", "racing ahead",
    "where ai pays off", "pays off first", "by hand", "a working room",
    "close the gap", "closes the gap", "closing the gap",
    "in conclusion", "in summary,", "ultimately,", "here's the thing", "here's the kicker",
    "and that changes everything", "imagine a world", "picture this", "have you ever wondered",
    "studies show", "experts agree", "research suggests", "as we all know",
    "excited to share", "thrilled to", "let that sink in", "here's the truth",
]
SOFT_PHRASES = ["that's where", "this is where", "getting ahead", "pays back"]
FILLERS_SOFT = ["you know", "okay", "essentially", "actually", "i think", "probably", "of course", "all of that"]
FILLERS = [
    "right?", "you know", "okay", "basically", "essentially", "pretty much", "actually",
    "literally", "let's say", "i think", "i would say", "probably", "of course",
    "to be very honest", "very, very", "and things like that", "or something like that",
    "all of that", "make sense?",
]
VAGUE = [r"\bthe result\b(?! of)", r"\ba date\b", r"\bthe thing\b", r"\bthis stuff\b",
         r"\bthe (program|initiative|project)\b"]
STOP = set("the a an and or of to in on for with is are be it its this that you your we our they their as at by from can will".split())

# Guardrails (brain/guardrails.md). HARD = must be fixed. REVIEW = check it is allowed in context.
HARD_TERMS = {
    r"\bAIQ\b": "never use 'AIQ'",
    r"\bInc\s?42\b": "partner name: leave it out",
    r"\bEconomic Times\b|\bET AI HQ\b|\bET AI\b": "partner name: leave it out",
    r"\bEPYC\b": "write as AIxGrowth only",
    r"₹|\bINR\b|\bRs\.?\s?\d|\blakhs?\b|\bcrores?\b": "Indian currency: we write for US readers",
    r"\bAixGrowth\b|\bAI x Growth\b|\bAIXGrowth\b": "spell it AIxGrowth",
    r"\bmoney[- ]back\b|\bfee back\b|\bor your money\b": "no guarantees or refund promises in content",
    r"https?://www\.aixgrowth\.ai": "use https://aixgrowth.ai (no www)",
    r"aixgrowth\.ai/contact": "the call to action links to the #book link, never /contact",
}
REVIEW_TERMS = {
    r"\$\s?\d[\d,.]*\s?(k|K|M|million|thousand)?": "dollar amount: never an AIxGrowth price; outside numbers need a linked source",
    r"\b(price|pricing|priced|fees?|per month|/month|per seat|retainer|discount)\b": "money words: no AIxGrowth prices or fees",
    r"\bIndia(n)?\b|\bNew Delhi\b|\bBengaluru\b|\bBangalore\b|\bMumbai\b|\bGST\b": "India-specific: we write for US readers",
    r"\bKeshav\b|\bMayank\b|\bHasnane\b": "team members other than Pallav: only if Pallav asked",
    r"\b(Dell|Accel|Aamir Khan|Matrix Partners|Cleartrip|upGrad|HealthKart|Masters' Union|GoKwik|TISS|Nova Benefits|Xoxoday|3one4|Stride Ventures|Kraftshala|Unbox Robotics|SMFG|Simplify Home)\b": "a name from our logo wall or testimonials: no client names unless Pallav asked",
    r"\b(our|a|one of our) (client|customer)s?\b|\b(clients?|customers?) of ours\b": "client mention: proof only from brain/proof.md, never a new story",
    r"\bguarantee(d|s)?\b": "no guarantees or refund promises about our work",
    r"\brefund(s|ed)?\b|\bdon'?t pay\b": "no refund promises about our work",
    r"\b275\b|\bformer [A-Z]\w+ (partner|executive|consultant)": "credentials about Pallav come only from his approved bio",
    r"\(\d{3}\)\s?\d{3}-\d{4}|\b\d{3}[-.]\d{3}[-.]\d{4}\b": "a phone number",
    r"\bBCG\b": "10-20-70 is Pallav's own framework: no outside attribution",
}
UK_SPELLINGS = [
    "organise", "organised", "organising", "organisation", "organisations", "recognise", "recognised",
    "analyse", "analysed", "analysing", "optimise", "optimised", "optimising", "prioritise", "prioritised",
    "summarise", "summarised", "standardise", "personalise", "personalised", "personalisation",
    "colour", "behaviour", "behaviours", "favour", "favourite", "centre", "centres", "programme",
    "programmes", "judgement", "enrolment", "enrol", "catalogue", "licence", "modelling", "travelling",
    "cancelled", "labelled", "fulfil", "realise", "realised", "customise", "customised", "minimise",
    "maximise", "utilise", "labour", "emphasise", "finalise", "categorise", "specialise", "defence", "practise", "whilst", "amongst", "learnt",
]


def banned_words():
    try:
        text = BANNED_FILE.read_text()
        sec = text.split("## 1.")[1].split("## 2.")[0]
        line = [l for l in sec.splitlines() if "·" in l][0]
        return [w.strip().lower() for w in line.split("·") if w.strip()]
    except Exception:
        print("WARNING: could not read the banned-words list at brain/voice/banned-words.md")
        return []


def clean(md):
    if md.startswith("---"):
        md = md.split("---", 2)[2]
    md = re.sub(r"\[(VIDEO|IMAGE|LINK|VISUAL)[^\]]*\]", " ", md)
    md = re.sub(r"\]\([^)]*\)", "]", md)
    md = re.sub(r"<[^>]+>", " ", md)
    return md


def split_notes(md):
    """Everything under a '## Notes for Pallav' heading is working notes, not published copy."""
    m = re.search(r"^## Notes for Pallav.*$", md, re.M | re.I)
    return (md[:m.start()], md[m.start():]) if m else (md, "")


LIST_LINE = re.compile(r"^\s*([-*+] |\d+[.)] |\||>|#)")


def prose_paragraphs(md):
    """Paragraphs of running prose: list items, tables, quotes and headings are left out,
    even when a list starts on the line right after a sentence."""
    for block in re.split(r"\n\s*\n", md):
        lines = [l.strip() for l in block.splitlines() if l.strip() and not LIST_LINE.match(l)]
        if lines:
            yield " ".join(lines)


def sections(md):
    out, name, buf = [], "Opening", []
    for line in md.splitlines():
        if re.match(r"^#{2,3} ", line):
            out.append((name, "\n".join(buf)))
            name, buf = line.lstrip("# ").strip(), []
        else:
            buf.append(line)
    out.append((name, "\n".join(buf)))
    return out


def words(t):
    return re.findall(r"[a-z0-9$%][a-z0-9'’$%-]*", t.lower())


class Report:
    def __init__(self):
        self.hard = 0
        self.review = 0

    def add(self, title, items, hard=True):
        tag = "FIX" if hard else "REVIEW"
        print(f"\n## [{tag}] {title}: {'none' if not items else len(items)}")
        for i in items:
            print(f"  - {i}")
        if hard:
            self.hard += len(items)
        else:
            self.review += len(items)


def snippet(text, m, width=40):
    s = text[max(0, m.start() - width):m.end() + width].replace("\n", " ")
    return "…" + s.strip() + "…"


def guardrail_checks(r, text):
    hard = []
    for pat, why in HARD_TERMS.items():
        for m in re.finditer(pat, text, 0 if "AixGrowth" in pat else re.I):
            hard.append(f"{why}: {snippet(text, m)}")
    r.add("Guardrails (brain/guardrails.md)", hard)
    rev = []
    masked = re.sub(r"\$10M\s*(–|-|to)\s*\$100M|\$65M\+", lambda m: "x" * len(m.group(0)), text)
    for pat, why in REVIEW_TERMS.items():
        for m in re.finditer(pat, masked, re.I):
            rev.append(f"{why}: {snippet(text, m)}")
    r.add("Guardrail items to review", rev, hard=False)
    low = text.lower()
    r.add("UK spellings (use US spelling)",
          [w for w in UK_SPELLINGS if re.search(r"\b" + w + r"\b", low)])
    if "pallav has spent" in low:
        flat = re.sub(r"\s+", " ", text)
        r.add("Pallav's bio is not word for word", [] if APPROVED_BIO in flat else
              ["the bio differs from the approved bio in brain/company.md"])


def style_checks(r, md, soft_fillers=False):
    low = md.lower()
    bw = banned_words()
    hit = lambda w: re.search(r"(?<![a-z])" + re.escape(w.split(" (")[0]) + r"(?![a-z])", low)
    r.add("Banned words", [w for w in bw if " (" not in w and hit(w)])
    r.add("Banned words allowed only in one sense (check the note)", [w for w in bw if " (" in w and hit(w)], hard=False)
    r.add("Banned phrases", [p for p in PHRASES if re.search(r"(?<![a-z])" + re.escape(p) + r"(?![a-z])", low)])
    r.add("Phrases to check (often AI tics)", [p for p in SOFT_PHRASES if re.search(r"(?<![a-z])" + re.escape(p) + r"(?![a-z])", low)], hard=False)
    own = len(re.findall(r"\b(your|their|our) own work\b", low))
    r.add("'own work' used more than once", [f"{own} times"] if own > 1 else [])
    fh = lambda f: re.search(r"(?<![a-z])" + re.escape(f) + r"(?![a-z])", low)
    r.add("Spoken fillers", [f for f in FILLERS if f not in FILLERS_SOFT and fh(f)], hard=not soft_fillers)
    r.add("Possible fillers (fine when Pallav would say it)", [f for f in FILLERS_SOFT if fh(f)], hard=False)
    r.add("Em dashes (use an en dash – with spaces)", ["—"] * md.count("—"))
    r.add("'So' as a sentence opener", re.findall(r"(?:^|[.!?]\s+)(So,? (?!many\b|much\b|far\b|few\b|often\b)[^.]{0,40})", md, re.M))
    r.add("'not just … but' shapes", re.findall(r"[^.]*\bnot just\b[^.]*\.", md))
    r.add("Vague references (check 16; may be fine in context)",
          [m.group(0) + " … " + md[m.end():m.end() + 40].split("\n")[0] for v in VAGUE for m in re.finditer(v, md, re.I)],
          hard=False)


def link_checks(r, raw, fmt):
    links = re.findall(r"\]\((https?://[^)\s]+)\)", raw) + re.findall(r"(?<![(\[])(https?://aixgrowth\.ai[^\s)>\]]*)", raw)
    ours = [u for u in links if re.match(r"https?://(www\.)?aixgrowth\.ai", u)]
    r.add("aixgrowth.ai links without UTM tags", sorted({u for u in ours if "utm_" not in u}))
    bad_order = sorted({u for u in ours if "#" in u and "utm_" in u.split("#", 1)[1]})
    r.add("UTM tags after the # (they must come before it)", bad_order)
    r.add("aixgrowth.ai links without https", sorted({u for u in ours if u.startswith("http://")}))
    camps = {m for u in ours for m in re.findall(r"utm_campaign=([^&#]+)", u)}
    r.add("More than one utm_campaign value (use the article's one slug)", sorted(camps) if len(camps) > 1 else [], hard=False)
    if fmt == "blog":
        cta = [u for u in ours if u.split("?")[0].rstrip("/") == "https://aixgrowth.ai" and u.endswith("#book")
               and "utm_content=end_cta" in u and "utm_source=blog" in u]
        r.add("Closing call-to-action link (https://aixgrowth.ai/?utm_source=blog…&utm_content=end_cta#book)",
              [] if cta else ["missing or malformed: see brain/resources.md"])
        bad_src = sorted({u for u in ours if "utm_" in u and "utm_source=blog" not in u})
        r.add("Blog links whose UTM source is not 'blog'", bad_src)
    print(f"\nLinks found: {len(links)} ({len(ours)} to aixgrowth.ai). Open every one before saving the draft.")


def blog(r, raw, keyword, ngram):
    body, _notes = split_notes(raw)
    md = clean(body)
    print(f"Words (published part, no placeholders): {len(words(md))}")
    if keyword:
        first = " ".join(words(re.sub(r'^#.*\n', '', md.strip(), count=1))[:100])
        r.add("Keyword in the first 100 words", [] if keyword.lower() in first else [f'"{keyword}" not found'])
    style_checks(r, md)
    guardrail_checks(r, body)
    link_checks(r, body, "blog")

    cands = []
    for p1 in prose_paragraphs(md):
        if p1.count("?") >= 3 or (re.search(r"\bFirst\b", p1) and re.search(r"\b(Second|Then|Next|Finally)\b", p1)):
            cands.append(p1[:90] + "…")
    r.add("Paragraphs that may read better as a list (check 17)", cands, hard=False)
    longp = []
    for p1 in prose_paragraphs(md):
        nw = len(p1.split())
        ns = len(re.findall(r"[.!?](?:\s|$)", p1))
        if nw > 60 or (ns > 4 and nw > 40):
            longp.append(f"{nw} words, {ns} sentences: " + p1[:80] + "…")
    r.add("Long paragraphs to split (check 17: max ~60 words or 4 sentences)", longp)

    seen = defaultdict(set)
    in_faq = False
    for name, sec in sections(md):
        if "faq" in name.lower() or "frequently asked" in name.lower():
            in_faq = True
        if in_faq:
            continue
        sec = "\n".join(l for l in sec.splitlines() if not l.lstrip().startswith((">", "|")))
        sec = re.sub(r"\*\*[^*]+\*\*", " ", sec)
        w = words(sec)
        for i in range(len(w) - ngram + 1):
            g = w[i:i + ngram]
            if sum(t in STOP for t in g) >= ngram - 1:
                continue
            seen[" ".join(g)].add(name)
    rep = sorted(((g, s) for g, s in seen.items() if len(s) >= 2), key=lambda x: -len(x[1]))
    merged, last = [], None
    for g, s in rep:
        key = tuple(sorted(s))
        if last and key == last[1] and g.split()[:-1] == last[0].split()[1:]:
            last = (last[0] + " " + g.split()[-1], key)
            merged[-1] = last
        else:
            last = (g, key)
            merged.append(last)
    r.add(f"Repeated {ngram}-word phrases across sections (check 15: give each idea one home)",
          [f'"{g}" → {", ".join(s)}' for g, s in merged[:40]], hard=False)


def linkedin(r, raw):
    body, _notes = split_notes(raw)
    secs = {n.lower(): t for n, t in sections(clean(body))}
    hooks_txt = next((t for n, t in secs.items() if n.startswith("hook")), "")
    post_txt = next((t for n, t in secs.items() if n.startswith("body") or n.startswith("post")), "")
    comment_txt = next((t for n, t in secs.items() if "comment" in n), "")
    hooks_txt = "\n".join(l for l in hooks_txt.splitlines() if not l.strip().lower().startswith(("**recommended", "recommended")))
    hooks = [h.strip() for h in re.split(r"^\s*(?:\d+[.)]|[-*])\s+|^\s*Hook \d+[^:\n]*:\s*", hooks_txt, flags=re.M) if h.strip()]
    hooks = [re.sub(r"^\*\*[^*]+\*\*\s*", "", h) for h in hooks]
    r.add("Exactly 5 hook options", [] if len(hooks) == 5 else [f"found {len(hooks)} under the '## Hooks' heading"])
    for i, h in enumerate(hooks, 1):
        n = len(re.sub(r"\s+", " ", h))
        print(f"  Hook {i}: {n} characters" + ("  ← over ~200, trim" if n > 210 else ""))
    nw = len(words(post_txt))
    print(f"\nBody: {nw} words (default 200–300)")
    r.add("Body length", [] if 150 <= nw <= 350 else [f"{nw} words: aim for 200–300 unless Pallav asked otherwise"], hard=False)
    r.add("Links inside the post body (put them in the first comment)", re.findall(r"https?://\S+", post_txt))
    r.add("Hashtags in the hook", re.findall(r"#\w+", hooks_txt))
    all_copy = "\n".join([hooks_txt, post_txt, comment_txt])
    style_checks(r, all_copy, soft_fillers=True)
    guardrail_checks(r, all_copy)
    if comment_txt:
        ours = re.findall(r"https?://aixgrowth\.ai\S*", comment_txt)
        r.add("First-comment links without utm_source=linkedin", [u for u in ours if "utm_source=linkedin" not in u])


REPO_RULES = {
    r"₹|\blakhs?\b|\bcrores?\b": "Indian currency or amounts",
    r"(?i)\bAIQ\b|\bInc\s?42\b|\bEPYC\b|\bEconomic Times\b|\bET AI\b": "partner or sister-company name",
    r"/Users/|Master Knowledge Base|Inc42-AIQ/|(?<![\w-])studio/|(?<![\w-])clients/|(?<![\w-])ET/|00-inbox|(?i:master[- ]knowledge[- ]base)|seo-articles/|aixgrowth/decisions|(?i:signal[- ]desk)": "a path or system from Pallav's private files",
    r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*\S{8,}": "a key, token or password",
    r"\b(sk|pk|ghp|gho|xox[abp])[-_][A-Za-z0-9]{16,}": "something that looks like a key",
    r"\+?\b91[ -]?\d{5}[ -]?\d{5}\b|\(\d{3}\)\s?\d{3}-\d{4}|\b\d{3}[-.]\d{3}[-.]\d{4}\b": "a phone number",
    r"(?i)\b(revenue|profit|partner) split\b|\bsplit \d{2}/\d{2}\b|\bour (price|fee|fees|rate) (is|was)\b": "internal money terms",
    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}": "an email address other than pallav@aixgrowth.ai",
    r"\b(revenue|margin|salary|salaries|invoice|deal size|deal value|pipeline value|MRR|ARR)\b.{0,40}\$\s?\d": "internal money figure",
}
# Files allowed to contain some of these words, and why.
REPO_ALLOW = {
    "tools/check.py": "holds the patterns themselves",
    "tools/test_check.py": "test drafts that must trip the checks",
    "brain/voice/signs-of-ai-writing.md": "Wikipedia text with unrelated examples",
    "systems/blog/research/": "public Google research with competitor examples",
    "brain/guardrails.md": "names what must never appear",
}


def repo_scan():
    r = Report()
    hits = []
    allowed_emails = {"pallav@aixgrowth.ai", "noreply@anthropic.com"}
    import subprocess
    try:  # files git tracks or would add: ignored files (drafts/, .env) stay on the laptop and are not the repo's
        out = subprocess.run(["git", "-C", str(REPO), "ls-files", "--cached", "--others", "--exclude-standard"],
                             capture_output=True, text=True, check=True).stdout
        files = [REPO / f for f in out.splitlines() if f]
    except Exception:
        files = [p for p in REPO.rglob("*") if ".git/" not in str(p) and not str(p.relative_to(REPO)).startswith("drafts/")]
    for p in sorted(files):
        if not p.is_file() or ".git/" in str(p):
            continue
        rel = str(p.relative_to(REPO))
        try:
            p.read_text()
        except Exception:
            continue
        if rel.startswith("drafts/"):
            hits.append(f"{rel}: drafts never go in the repo (Google Drive only)")
            continue
        skip = next((k for k in REPO_ALLOW if rel == k or rel.startswith(k)), None)
        text = p.read_text(errors="ignore")
        for pat, why in REPO_RULES.items():
            if skip and why not in {"a key, token or password", "something that looks like a key", "a phone number"}:
                continue
            for m in re.finditer(pat, text):
                if why.startswith("an email") and m.group(0).lower() in allowed_emails:
                    continue
                line = text.count("\n", 0, m.start()) + 1
                hits.append(f"{rel}:{line}: {why}: {snippet(text, m, 30)}")
    for p in files:
        if p.is_file() and (p.name.startswith(".env") or p.suffix in {".pem", ".key"}):
            hits.append(f"{p.relative_to(REPO)}: secrets file")
    r.add("Repo safety scan", hits)
    print(f"\nTotal: {r.hard} to fix")
    return 1 if r.hard else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("draft", nargs="?")
    ap.add_argument("--keyword", help="the article's primary keyword")
    ap.add_argument("--format", choices=["blog", "linkedin"], default="blog")
    ap.add_argument("--ngram", type=int, default=5)
    ap.add_argument("--repo", action="store_true", help="scan this repo instead of a draft")
    a = ap.parse_args()
    if a.repo:
        return repo_scan()
    if not a.draft:
        ap.error("give a draft file, or --repo")
    raw = Path(a.draft).read_text()
    print(f"# check · {a.draft} · {a.format}")
    r = Report()
    if a.format == "blog":
        blog(r, raw, a.keyword, a.ngram)
    else:
        linkedin(r, raw)
    print(f"\nTotal: {r.hard} to fix, {r.review} to review")
    return 1 if r.hard else 0


if __name__ == "__main__":
    sys.exit(main())

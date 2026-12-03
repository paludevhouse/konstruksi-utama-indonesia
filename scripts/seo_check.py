#!/usr/bin/env python3
"""SEO/GEO guardrails for the static KUI site. No dependencies.

Fails (exit 1) on errors; prints warnings for softer issues.
Run: python3 scripts/seo_check.py
"""
import json, os, re, sys, xml.etree.ElementTree as ET
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.konstruksiutamaindonesia.com"
PAGES = {"index.html": "/", "lokasi.html": "/lokasi"}
# Core intents every run must keep covered on the homepage (see seo/keywords.md).
REQUIRED_PHRASES = ["kontraktor surabaya", "vendor kontraktor", "cut and fill", "konstruksi baja", "rekomendasi kontraktor surabaya"]

errors, warnings = [], []
err = lambda m: errors.append(m)
warn = lambda m: warnings.append(m)


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""; self.meta = {}; self.links = []; self.h1 = 0
        self.ld = []; self.imgs = []; self.refs = []; self.summaries = []
        self.text = []; self._in = None; self._buf = ""

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "title": self._in, self._buf = "title", ""
        elif tag == "meta":
            k = a.get("name") or a.get("property")
            if k: self.meta[k] = a.get("content", "")
        elif tag == "link":
            self.links.append(a)
            if a.get("href"): self.refs.append(a["href"])
        elif tag == "h1": self.h1 += 1
        elif tag == "script" and a.get("type") == "application/ld+json": self._in, self._buf = "ld", ""
        elif tag == "summary": self._in, self._buf = "summary", ""
        elif tag == "img":
            self.imgs.append(a)
            if a.get("src"): self.refs.append(a["src"])
        elif tag == "script" and a.get("src"): self.refs.append(a["src"])

    def handle_endtag(self, tag):
        if self._in == "title" and tag == "title": self.title = self._buf.strip(); self._in = None
        elif self._in == "ld" and tag == "script": self.ld.append(self._buf); self._in = None
        elif self._in == "summary" and tag == "summary": self.summaries.append(" ".join(self._buf.split())); self._in = None

    def handle_data(self, d):
        if self._in: self._buf += d
        else: self.text.append(d)


def walk(node):
    if isinstance(node, dict):
        yield node
        for v in node.values(): yield from walk(v)
    elif isinstance(node, list):
        for v in node: yield from walk(v)


def digits(s): return re.sub(r"\D", "", s)


all_phones = {}
for fname, path in PAGES.items():
    fp = os.path.join(ROOT, fname)
    p = Page(); p.feed(open(fp, encoding="utf-8").read())
    tag = f"[{fname}]"

    if not 30 <= len(p.title) <= 65: warn(f"{tag} title is {len(p.title)} chars (aim 30-65): {p.title!r}")
    desc = p.meta.get("description", "")
    if not desc: err(f"{tag} missing meta description")
    elif not 70 <= len(desc) <= 170: warn(f"{tag} description is {len(desc)} chars (aim 70-170)")
    if p.h1 != 1: err(f"{tag} expected exactly one <h1>, found {p.h1}")
    canon = [l.get("href") for l in p.links if l.get("rel") == "canonical"]
    if canon != [SITE + path]: err(f"{tag} canonical should be {SITE + path}, got {canon}")
    for k in ("og:title", "og:description", "og:image", "twitter:card"):
        if not p.meta.get(k): err(f"{tag} missing {k}")

    for img in p.imgs:
        if not img.get("alt"): err(f"{tag} <img src={img.get('src')}> has no alt text")

    for ref in p.refs:
        if ref.startswith(("http", "//", "data:", "mailto:", "tel:", "#")): continue
        local = ref.split("?")[0].split("#")[0].lstrip("/")
        if local and not os.path.exists(os.path.join(ROOT, local)): err(f"{tag} broken local reference: {ref}")

    faq_questions = []
    for i, block in enumerate(p.ld):
        try: data = json.loads(block)
        except json.JSONDecodeError as e:
            err(f"{tag} JSON-LD block {i + 1} is invalid: {e}"); continue
        for node in walk(data):
            if node.get("@type") == "Question": faq_questions.append(node.get("name", ""))
            if "telephone" in node: all_phones.setdefault(digits(node["telephone"]), set()).add(fname)

    missing = [q for q in faq_questions if q not in p.summaries]
    if missing: err(f"{tag} FAQ schema questions not visible on page: {missing}")

    if fname == "index.html":
        body = " ".join(" ".join(p.text).lower().split()) + " " + " ".join(p.summaries).lower()
        for phrase in REQUIRED_PHRASES:
            if phrase not in body: err(f"{tag} core keyword phrase no longer visible: {phrase!r}")

# Every schema phone number must also appear in llms.txt (AI engines read it).
llms = digits(open(os.path.join(ROOT, "llms.txt"), encoding="utf-8").read())
for ph in all_phones:
    local = "0" + ph[2:] if ph.startswith("62") else ph
    if ph not in llms and ph[2:] not in llms: err(f"[llms.txt] phone {ph} from schema is missing")

# Sitemap must list exactly the canonical pages.
ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
locs = sorted(e.text for e in ET.parse(os.path.join(ROOT, "sitemap.xml")).getroot().findall("s:url/s:loc", ns))
if locs != sorted(SITE + p for p in PAGES.values()): err(f"[sitemap.xml] URLs {locs} do not match pages {list(PAGES.values())}")
if "Sitemap: " + SITE + "/sitemap.xml" not in open(os.path.join(ROOT, "robots.txt")).read(): err("[robots.txt] missing Sitemap line")

for w in warnings: print("WARN ", w)
for e in errors: print("ERROR", e)
print(f"\nSEO check: {len(errors)} error(s), {len(warnings)} warning(s)")
sys.exit(1 if errors else 0)

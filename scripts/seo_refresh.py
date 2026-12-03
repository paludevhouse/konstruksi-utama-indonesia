#!/usr/bin/env python3
"""Keep discovery signals fresh.

1. Set each sitemap <lastmod> to the last git commit date of the page that
   produces it (HTML, plus shared CSS/JS/llms.txt that change what is served).
2. With --ping, notify IndexNow (Bing, Yandex, Seznam, Naver...) of the URLs.
   Google no longer accepts sitemap pings; it reads sitemap.xml + lastmod.

Run: python3 scripts/seo_refresh.py [--ping]
"""
import glob, json, os, re, subprocess, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.konstruksiutamaindonesia.com"
HOST = "www.konstruksiutamaindonesia.com"
PAGES = {"/": ["index.html"], "/lokasi": ["lokasi.html"]}
SHARED = ["styles.css", "script.js", "llms.txt"]


def last_commit_date(files):
    out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", *files],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    return out


sitemap_path = os.path.join(ROOT, "sitemap.xml")
xml = open(sitemap_path, encoding="utf-8").read()
for path, files in PAGES.items():
    date = last_commit_date(files + SHARED)
    if not date:
        continue
    loc = re.escape(f"<loc>{SITE}{path}</loc>")
    xml, n = re.subn(rf"({loc}\s*<lastmod>)[^<]*(</lastmod>)", rf"\g<1>{date}\g<2>", xml)
    if n != 1:
        sys.exit(f"could not find sitemap entry for {path}")
    print(f"{path}: lastmod {date}")
open(sitemap_path, "w", encoding="utf-8").write(xml)

if "--ping" in sys.argv:
    keys = [os.path.basename(p)[:-4] for p in glob.glob(os.path.join(ROOT, "*.txt"))
            if re.fullmatch(r"[0-9a-f]{32}", os.path.basename(p)[:-4])]
    if not keys:
        sys.exit("no IndexNow key file (<32 hex chars>.txt) in repo root")
    body = json.dumps({"host": HOST, "key": keys[0], "keyLocation": f"{SITE}/{keys[0]}.txt",
                       "urlList": [SITE + p for p in PAGES]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("IndexNow:", r.status)
    except urllib.error.HTTPError as e:
        # 403 = key file not live yet (first deploy); 422 = URL/host mismatch.
        print("IndexNow HTTP", e.code, e.read()[:200])

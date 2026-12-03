# KUI keyword and AI-query map

Source of truth for SEO/GEO edits to this site (by people or AI agents).
Update the **Research log** at the bottom after each keyword review; change the tables only with evidence.
`scripts/seo_check.py` enforces the core phrases below, and the SEO workflows run it on every push.

## How people search now

1. **Classic Google search**: short local phrases ("kontraktor surabaya", "jasa cut and fill surabaya").
2. **AI answers** (Google AI Overviews / AI Mode, Gemini, ChatGPT, Perplexity): full questions such as
   "rekomendasi kontraktor surabaya yang terpercaya". These engines quote short, factual passages and
   cross-check them against structured data, llms.txt, and the Google Business Profile.
3. **Google Maps / local pack**: "kontraktor terdekat", "kontraktor di surabaya barat". Driven mostly by the
   Google Business Profile (category, reviews, photos), not by the website alone.

## Intent clusters (Bahasa Indonesia)

| Cluster | Target phrases | Where it is answered |
|---|---|---|
| Core local | kontraktor surabaya, jasa kontraktor surabaya, perusahaan konstruksi surabaya, general contractor surabaya | `<title>`, H1 eyebrow, hero lead, Organization schema |
| Procurement / B2B | vendor kontraktor surabaya, kontraktor untuk developer, kontraktor proyek pemerintah jawa timur | meta description, hero lead, FAQ "vendor kontraktor" |
| AI recommendation | rekomendasi kontraktor surabaya, kontraktor surabaya terpercaya, kontraktor terbaik di surabaya, daftar kontraktor surabaya | FAQ "Rekomendasi kontraktor Surabaya…", llms.txt "Questions this website answers" |
| Buyer guidance (AI loves to cite) | cara memilih kontraktor, tips memilih vendor konstruksi, legalitas kontraktor | FAQ "Apa yang perlu diperhatikan…" |
| Civil | kontraktor sipil surabaya, pekerjaan sipil, pondasi, drainase | Services: Pekerjaan Sipil |
| Steel / warehouse | kontraktor baja surabaya, kontraktor gudang surabaya, konstruksi baja gudang | Services: Konstruksi Baja & Gudang, FAQ gudang |
| Land | jasa cut and fill surabaya, pematangan lahan, urug tanah | Services: Cut & Fill Lahan |
| Infrastructure | kontraktor infrastruktur jawa timur, jalan perumahan, saluran drainase | Services: Infrastruktur Jalan & Drainase |
| Residential estate | kontraktor perumahan surabaya, bangun unit perumahan developer | Projects (MoCA City, Mansion Nine, Dian Istana, SWP Residence) |
| Retail fit-out | kontraktor outlet / cafe / retail | Project: Tomoro Coffee |

Out of scope (do not target, KUI does not advertise these): renovasi rumah pribadi, desain interior,
pengecatan, kontraktor MEP.

## Rules

- Never invent facts: no new certifications (SBU, ISO), project values, dates, reviews, ratings, or "terbaik"/"#1" claims.
- Visible text and JSON-LD must agree; every FAQPage question must be visible on the page.
- Keep titles 30-65 chars and descriptions 70-170 chars; write for people, no keyword stuffing.
- `python3 scripts/seo_check.py` must pass.

## Content gaps (need the owner, not code)

- Google Business Profile: category "Kontraktor umum", all three WhatsApp numbers, photos, and **client reviews**.
  AI and Maps recommendations lean heavily on reviews.
- SBU / LPJK certificate number, if KUI holds one: buyers and AI answers look for it.
- Project photos, year, and location per project; a project-detail page per flagship project.
- Listings on Indonesian directories (Indotrading, LPJK/BPS directory) that link back to the site.

## Research log

- 2026-12-03: Initial map. Web searches show local phrases ("kontraktor surabaya", "jasa kontraktor",
  "kontraktor bangunan") and AI-style questions ("rekomendasi kontraktor surabaya"); no volume data was available
  without a keyword tool. Results are dominated by directories, job boards, and legal articles, so a clear,
  factual company page with FAQ answers has room to rank and be cited.

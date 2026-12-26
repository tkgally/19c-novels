# The Sisters of Torwood: A Novel — May Agnes Fleming (1900)

IA: `sistersoftorwood00flem_1` (Thomas Fisher Rare Book Library, University of Toronto; 332 leaves, 300 ppi, `sistersoftorwood00flem_1_jp2.zip` 145.2 MB).
Eligibility: re-checked 2026-12-26: original English novel (New York: G. W. Dillingham Co., Publishers; copyright 1890 Street and Smith, 1898 G. W. Dillingham Co.; IA date 1900; May Agnes Fleming, 1840–1880, died >70 years ago). Complete readable 300 ppi scan on IA, zero gaps, no free digital reading edition elsewhere, no post-1914 trade/scholarly print edition.

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: HTML visual inspection and `tools/publish.py sisters-of-torwood-fleming`

## Page map
- `p0000` colour card (exclude)
- `p0001` front cover (green/dark embossed cloth with clear readable title and author; used for `images/cover.jpg`) (exclude from text)
- `p0002` Library of the University of Toronto bookplate (exclude)
- `p0003` Internet Archive digitization notice (2020) (exclude)
- `p0004`–`p0007` blank endpapers/flyleaves (exclude)
- `p0008` front publisher ad (`POPULAR NOVELS BY MAY AGNES FLEMING`, G. W. Dillingham Co.) (exclude)
- `p0009` title page (`THE SISTERS OF TORWOOD / A NOVEL / BY MAY AGNES FLEMING / NEW YORK. / G. W. Dillingham Co., Publishers`, small printer/publisher monogram device, no date) (keep)
- `p0010` copyright page (`COPYRIGHT, 1890, BY STREET AND SMITH` / `COPYRIGHT, 1898, BY G. W. DILLINGHAM CO.`, `reading: false`) (keep)
- `p0011` contents (`CONTENTS.` — Chapters I–XXX, pp. 5–313) (keep)
- `p0012` blank verso (exclude)
- `p0013`–`p0324` body text (312 leaves; printed p. 5 unnumbered at top/centered at bottom on `p0013`, then numbered pp. 6–316 on `p0014`–`p0324`, ending `THE END.` on `p0324`) (keep)
- `p0325`–`p0326` rear publisher ads (Celia E. Gardner, Julie P. Smith; G. W. Dillingham Co.) (exclude)
- `p0327`–`p0329` blank leaves (exclude)
- `p0330` back cover (exclude)
- `p0331` colour card (exclude)

To draft: `p0009-p0011,p0013-p0324` (315 leaves).
Excluded: `p0000`–`p0008`, `p0012`, `p0325`–`p0331` (17 leaves).

Scan check: all 9 contact sheets and 14 full-size leaves (`p0001`, `p0008`, `p0009`, `p0010`, `p0011`, `p0013`, `p0023`, `p0066`, `p0122`, `p0178`, `p0234`, `p0290`, `p0321`, `p0324`) plus PIL pixel-extent height scan across all 332 leaves checked 2026-12-26; median size 1134×1800, median body dark span 1520 px; zero odd body dimensions, zero missing/duplicated/clipped/torn pages. Every short-ink leaf corresponds to a chapter ending or blank/front/rear page.

## Decisions
- `images/cover.jpg`: cropped from full-colour front cover `p0001` (embossed title and author are clearly legible). No interior illustrations.
- Publisher advertisements (`p0008`, `p0325`–`p0326`) excluded from transcription and reading editions.
- Small calligraphic device on title page `p0009` left uncropped and its placeholder `[[image:]]` tag removed.
- Drop-head book title above `# Chapter I.` on `p0013` removed.
- Copyright page `p0010` set to `kind: "front", "reading": false, "title": "Copyright"`.
- Verified 24 printed compositor typos on full-size scans and marked `[[corr printed|corrected]]`; kept `peris` (`p0089`, real word) and `jocky` (`p0289`, valid 19th-c. variant) unmarked.
- Reverted 3 Flash inline-markup errors verified on scans (`p0079` `<i>me</i>!`, `p0214` `<i>all</i>`, `p0312` `<i>empressement</i>:”`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-26 | Gemini Pro | 243 direct | 13 batches prepared; 72 pages blocked by recitation filter |
| Fallback | 2026-12-26 | Tesseract + Gemini Pro | 72 | Local OCR (`--psm 4 -l eng`) + 2 JSONL correction chunks, 0 skipped |
| Verify | 2026-12-26 | Gemini Flash | 315 | 13 batches; 18 corrections applied, 0 skipped |
| Judge | 2026-12-26 | Gemini Pro | 11 | 11 spots (`verified`: 8, `draft`: 3) |
| Worddiff | 2026-12-26 | `tools/worddiff.py` | 315 | `djvu=81073 ours=78472 flagged=16` (0 dropped body lines) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-26 | `preflight PASS: sisters-of-torwood-fleming v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 19, verse-joins 1, rare-forms 2, lowercase-after-stop 1, catchwords 1 — tools@3e6102370 2026-12-26` | — | Ready for HTML visual check & publish |

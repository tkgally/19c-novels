# The Fortunes of the Fletchers: A Story of Life in Canada and Australia — Charles H. Eden (1873)

IA: `fortunesoffletch00eden` (Fisher - University of Toronto; 258 leaves, 350 ppi).
Eligibility: re-checked 2026-12-30: complete UofT Fisher scan (`_jp2.zip`, `_scandata.xml`, `_djvu.txt`, 258 leaves), ends cleanly p. 237 “THE END.” + imprint + SPCK ads. Original English novel by Charles Henry Eden (1839–1900), published 1873. No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, or Faded Page; no post-1914 reset print edition found.

## Status
Stage reached: preflight PASS | Next step: verifier review and publication

## Page map
- `p0000`: colour card (hidden in IA)
- `p0001`: front cover (cloth, gilt lettering)
- `p0002`: library bookplate (University of Toronto / Don McLeod)
- `p0003`–`p0005`: blank flyleaves/endpapers
- `p0006`: frontispiece plate (“Strangers Leaving the Ship.”)
- `p0007`: title page
- `p0008`: blank verso (`[[blank]]`)
- `p0009`: Preface (1873, Charles H. Eden)
- `p0010`: blank verso (`[[blank]]`)
- `p0011`–`p0120`: pp. 3–112 (Chapters I–VI)
- `p0121`: blank leaf (`[[blank]]`)
- `p0122`: illustration plate (“Chased by Wolves.”)
- `p0123`–`p0182`: pp. 113–172 (Chapters VII–VIII)
- `p0183`: illustration plate (“The Bushranger.”)
- `p0184`: blank verso (`[[blank]]`)
- `p0185`–`p0249`: pp. 173–237 (Chapters IX–XI; ends “THE END.”)
- `p0250`: printer’s imprint (Jas. Truscott & Son)
- `p0251`–`p0252`: publisher’s advertisements (SPCK)
- `p0253`–`p0255`: blank endpapers
- `p0256`: back cover
- `p0257`: colour card (hidden in IA)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`) and full-size sample (`p0009`, `p0011`, `p0249`, colour `p0001`, `p0006`, `p0007`, `p0122`, `p0183`) checked 2026-12-30; problems: none. Continuous pagination pp. 3–237 with zero jumps; `p0121`–`p0122` and `p0183`–`p0184` are unnumbered plate leaves + blank versos. Hidden leaves per `_scandata.xml`: `[0, 257]`.

## Decisions
- Transcribed leaf range: `p0006`–`p0252` (247 leaves, including blank versos `p0008`, `p0010`, `p0121`, `p0184` marked `[[blank]]`).
- Cover image: `images/cover.jpg` from full-colour front cover `p0001` (636×1000 px, 53 KB). Plates cropped from full-colour leaves: `images/p0006-1.jpg` (frontispiece), `images/p0122-1.jpg`, `images/p0183-1.jpg`. Binder placement notes (“Page 4.”, “Page 112.”, “Page 172.”) omitted from captions.
- Drop-head title repeating the book title above `# Chapter I.` on `p0011` omitted.
- `keep_hyphens`: `["p0093", "p0148"]` (`plant-cane`, `home-made`).
- Printer’s errors confirmed on scans and marked `[[corr]]`: `p0037` `[[corr from.|from]]`, `p0070` `[[corr now.|now.”]]`, `p0137` `[[corr bubble|bubble.]]`, `p0168` `[[corr taient|talent]]`, `p0176` `[[corr their|there]]`, `p0176` `[[corr opportnnity|opportunity]]`, `p0200` `[[corr moré|more]]`.
- Observe-list items confirmed intentional on scans: `p0033` `onder` (dialect), `p0097` `teache` (sugar-boiling vessel), `p0154` unclosed quote (continues onto `p0155`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-30 | Gemini Pro | 8 | Frontispiece, title page, 2 plates, 4 blank versos written directly; `batch-01`/`batch-02` hit recitation filter immediately and fast-bailed |
| Draft (OCR fallback) | 2026-12-30 | Tesseract + Gemini Pro | 239 | Parallel `OMP_THREAD_LIMIT=1` Tesseract + 10 Pro JSONL correction tasks; 239/239 applied, 0 skipped |
| Second pass | 2026-12-30 | Gemini Flash | 246 | 10 batches, 17 corrections applied (6 words, 5 punct, 6 markup), 0 skipped; `p0237` missing `.corr`, visually proofread word-for-word against scan (exact match) |
| Blind judge | 2026-12-30 | Gemini Pro | 11 spots / 11 pages | 6 draft, 5 verified; 2 medium-confidence spots (`p0208`, `p0238`) + `p0138`/`p0215` confirmed on scans |
| Word-stream diff | 2026-12-30 | `worddiff.py` | 247 | `djvu=58007 ours=56456 flagged=69` — all 69 running heads/signatures or bookplate; 0 dropped body words/lines |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: fortunes-of-the-fletchers-eden v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 1, rare-forms 2, serial-commas 1 — tools@b92e3b425 2026-12-30` | — | Published v1 (372nd novel); `epubcheck` 0/0/0, LibreOffice ODT OK; Drive subfolder `1NbkYKwbHdfSpgG-0u02sAvseZtI3cO2r` |

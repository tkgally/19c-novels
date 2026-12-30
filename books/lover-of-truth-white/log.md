# A Lover of Truth — Eliza Orne White (1900)

IA: `loveroftruth00whit` (Boston Public Library; 340 leaves, 360 ppi, Houghton, Mifflin and Company / The Riverside Press, 1900; copyright 1898).
Eligibility: re-checked 2026-12-30: complete IA scan (`_jp2.zip` + `_scandata.xml` + `_djvu.txt`), English novel published 1900 (first copyright 1898), no free digital reading edition on Project Gutenberg / Standard Ebooks / Wikisource / Faded Page / Online Books Page, no reset post-1914 print edition found, pre-1914 public domain rule.

## Status
Status: ready to publish | Stage reached: Stage 4 complete (preflight PASS, worddiff clean, crop checks complete) | Next step: `publisher` to run `publish.py lover-of-truth-white` and `carousel.py add lover-of-truth-white --kind cover`.

## Page map
- `p0000`: colour card (`hidden_leaves`: 0)
- `p0001`: front cover (blue stamped linen; extracted in colour as `images/cover.jpg`, 610×1000)
- `p0002`: inside front cover / Houghton Mifflin Reference Library bookplate (skip)
- `p0003`: front flyleaf with library stamp (skip)
- `p0004`–`p0007`: blank flyleaves (skip)
- `p0008`: publisher’s advertisement (“Books by Eliza Orne White.”) — `advertisements`, JSON only
- `p0009`: title page (`titlepage`) with Riverside Press emblem (`images/p0009-1.jpg`, “Tout ou bien rien”)
- `p0010`: copyright page (verso of title page: “COPYRIGHT, 1898, BY ELIZA ORNE WHITE / ALL RIGHTS RESERVED”)
- `p0011`: dedication (“TO / E. D. H.”)
- `p0012`: blank verso (`[[blank]]`)
- `p0013`–`p0331`: body text, printed pp. 1–319, Chapters I–XXIII:
  - I: `p0013` (p. 1) · II: `p0032` (p. 20) · III: `p0048` (p. 36) · IV: `p0062` (p. 50)
  - V: `p0078` (p. 66) · VI: `p0091` (p. 79) · VII: `p0106` (p. 94) · VIII: `p0119` (p. 107)
  - IX: `p0128` (p. 116) · X: `p0147` (p. 135) · XI: `p0158` (p. 146) · XII: `p0167` (p. 155)
  - XIII: `p0178` (p. 166) · XIV: `p0194` (p. 182) · XV: `p0206` (p. 194) · XVI: `p0227` (p. 215)
  - XVII: `p0236` (p. 224) · XVIII: `p0252` (p. 240) · XIX: `p0275` (p. 263) · XX: `p0286` (p. 274)
  - XXI: `p0293` (p. 281) · XXII: `p0304` (p. 292) · XXIII: `p0311` (p. 299)
- `p0332`: colophon (“The Riverside Press / CAMBRIDGE, MASSACHUSETTS, U. S. A. / ELECTROTYPED AND PRINTED BY / H. O. HOUGHTON AND CO.”) — `back`, JSON only
- `p0333`–`p0336`: blank endpapers (skip)
- `p0337`: inside back cover with BPL barcode (skip)
- `p0338`: back cover (skip)
- `p0339`: colour card (`hidden_leaves`: 339)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and 11 full-size leaves checked 2026-12-30; problems: none. Very crisp, straight, clean Boston Public Library scan. Zero numeric gaps in `_scandata.xml`.

## Decisions
- Front cover `p0001` is sharp and readable in colour -> `images/cover.jpg` and carousel kind `cover`.
- Riverside Press device on `p0009` cropped cleanly as `images/p0009-1.jpg` (ornament).
- Google Drive cache uploaded to per-book subfolder `1ap49FQt9lqXxirXvg8vB4c4SJ2161Lou` (7 parts, 54.9 MB).
- Recitation filter triggered during direct Pro drafting after 20 pages (`p0008`–`p0017`, `p0083`–`p0092`). Remaining 305 leaves (`p0018`–`p0082`, `p0093`–`p0332`) routed cleanly through `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 4 Pro JSONL correction helpers, 0 blocks). Documented in `notes_on_text`.
- Only 1 skipped fallback patch (`p0249`: `I’ve” —` -> `I’ve”—`), fixed manually after inspecting scan.
- Unjudged inline markup edits checked on scans: reverted false italic `<i>littérateur</i>` on `p0123`; kept roman `grippe` on `p0236`.
- All 9 blind-judge spots checked on magnified crops: fixed 5 false punctuation marks caused by specks/scratches (`p0114` `herself who`, `p0128` `we should not` & `approved of`, `p0144` `as he never will`, `p0222` `Elsie may`, `p0258` `telegram. She`, `p0282` `conscience, but`); kept `became` (`p0264`), `to-morrow` (`p0187`), `to-night` (`p0196`).
- Preflight observe lists checked on crops: marked printed misprint `[[corr handerchief|handkerchief]]` on `p0197` (same page prints `handkerchief` later); confirmed `tête-à-tête` on `p0283`; added `keep_hyphens` for `p0086` (`self-defense`) and `p0127` (`twenty-five`).
- `worddiff.py` against IA `_djvu.txt`: `djvu=72591 ours=70502 flagged=18` — all 18 flagged items are running heads (`a lover of truth`) or front/back cover OCR noise; zero dropped lines or sentences.
- Contractions printed with a space (`need n't`, `did n't`, `I 'm`) closed up by `normalize.py` per `notes/style.md`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 | 2026-12-30 | main | 340 leaves | IA fetch, prep, contact sheets, Drive cache, cover & device crops |
| Draft (direct) | 2026-12-30 | Pro (`lt-draft-1/2`) | 20 | `p0008`–`p0017`, `p0083`–`p0092`; bailed on recitation blocks |
| Draft (fallback) | 2026-12-30 | Tesseract + Pro (`lt-fb-1..4`) | 305 | `p0018`–`p0082`, `p0093`–`p0332`; 0 blocks, 1 skipped patch fixed |
| Verify | 2026-12-30 | Flash (`lt-ver-1..8`, `gemini-3.8-flash-tiered`) | 325 | 14 corrections applied, 0 skipped, 0 length outliers |
| Judge | 2026-12-30 | Pro (`lt-judge`) | 9 (10 spots) | draft 2 / verified 8; all checked on crops |
| Preflight | 2026-12-30 | main | 325 | PASS (`0 to fix, 0 waived`), epubcheck 0/0/0, ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: lover-of-truth-white v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, accents 1, serial-commas 4 — tools@06acaf2ee 2026-12-30` | — | Ready to publish |

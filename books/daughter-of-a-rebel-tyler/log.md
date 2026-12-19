# The Daughter of a Rebel — G. Vere Tyler (1913)

IA: `daughterofrebeln00tyleiala` (University of California Libraries; 344 leaves, `p0001`–`p0340` and `p0342`–`p0345`; `p0000` and `p0341` absent in `_jp2.zip` and `scandata.xml`).
Eligibility: re-checked 2026-12-19: complete 400 ppi University of California Libraries scan on IA with `_jp2.zip`; original English novel published in 1913 by Duffield & Company, New York; no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or A Celebration of Women Writers; no post-1914 reset print edition (only modern POD facsimile reprints: Kessinger, Palala Press, Forgotten Books / Classic Reprint); pre-1914 author rule met.

## Status
Stage reached: Stage 4 & Stage 5 prep complete (`preflight.py` PASS: 0 to fix, 0 waived) | Next step: `@coordinator` publication (`publish.py`, `carousel.py`, `metrics.md`, commit & push).

## Page map
- `p0001`: front cover (olive-green cloth with black-framed title panel: *THE DAUGHTER OF A REBEL / G. VERE TYLER*) — extracted as `images/cover.jpg` (663×1000)
- `p0002`: inside front cover (blank)
- `p0003`–`p0004`: front flyleaf (pencil marks on `p0003`, blank verso `p0004`)
- `p0005`: title page (*THE DAUGHTER OF A REBEL / A NOVEL / BY / G. VERE TYLER / [Duffield & Co. device] / NEW YORK / DUFFIELD & COMPANY / 1913*) — publisher’s device extracted as `images/p0005-1.jpg` (318×458)
- `p0006`: copyright page (*COPYRIGHT, 1913 / BY DUFFIELD & COMPANY*)
- `p0007`: dedication (*TO MY MOTHER / THE SWEETEST VIRGINIAN OF THEM ALL*, library stamp `2138502` at bottom)
- `p0008`: blank (verso of dedication)
- `p0009`–`p0010`: `CONTENTS` (Book I Ch. I–XXIX, Book II Ch. I–XVIII, Book III Ch. I–IV)
- `p0011`: half-title `BOOK I`
- `p0012`: blank (verso of `BOOK I`)
- `p0013`–`p0195`: Book I, Chapters I–XXIX (printed pp. 1–183; continuous, 0 gaps)
- `p0196`: blank (unnumbered p. 184)
- `p0197`: half-title `BOOK II` (unnumbered p. 185)
- `p0198`: blank (unnumbered p. 186)
- `p0199`–`p0306`: Book II, Chapters I–XVIII (printed pp. 187–294; continuous, 0 gaps)
- `p0307`: half-title `BOOK III` (unnumbered p. 295)
- `p0308`: blank (unnumbered p. 296)
- `p0309`–`p0335`: Book III, Chapters I–IV (printed pp. 297–323; ends cleanly with `THE END` on p. 323)
- `p0336`–`p0340`: blank rear endpapers, library barcode slip (`p0339`), inside/outside back cover (`p0340`)
- `p0342`–`p0345`: IA color/white calibration cards (`addToAccessFormats: false` in `scandata.xml`)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and 14 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0009`, `p0010`, `p0013`, `p0060`, `p0120`, `p0197`, `p0199`, `p0250`, `p0309`, `p0335`) visually inspected 2026-12-19, plus full-book pixel-extent height/width scan across all 344 prepared leaves (`1126–1194 × 1800` px; all 33 short body pages confirmed as normal chapter endings, part half-titles, or internal blank versos); `_page_numbers.json` verified continuous pp. 3–323 with 0 gaps. Problems: none.

## Decisions
- `source.hidden_leaves`: `[0, 342, 343, 344, 345]` (`p0000` is absent in `_jp2.zip`/`scandata.xml`, so including `0` aligns `p0001`→`n0`, `p0005`→`n4`, `p0013`→`n12`, `p0335`→`n334` with IA BookReader; `342`–`345` are hidden calibration cards).
- Cover: front cloth cover (`p0001`) has clearly legible title and author, used for `images/cover.jpg`.
- Title-page publisher’s device (`FIDE ET LITERIS / D & Co` tree emblem on `p0005`) cropped in greyscale as `images/p0005-1.jpg` and referenced as `[[image:p0005-1.jpg]]` in `pages/p0005.txt`. No interior illustrations or chapter ornaments.
- Draft range: `p0005-p0335` (331 leaves, 14 batches of 25), covering title page through `THE END` including internal blank versos (`p0008`, `p0012`, `p0196`, `p0198`, `p0308`).
- Stage 4 scan-crop audit:
  - Judge spots: `p0315` confirmed wrong-sort `cld` on 3× zoom crop → `[[corr cld|old]]`; `p0321` scan prints single opening quote `“` (judge erred choosing `““`) → fixed to `“what`.
  - Unjudged Flash edits: `p0119` joined flush-left continuation line `“Come here, Page.”` into paragraph 1 per scan; `p0124` roman `Did`, `p0131` `M<sc>arse</sc> D<sc>ave</sc>!`, `p0212` `<i>What?</i>` all confirmed right on scans.
  - Structure & front matter: removed `# Contents` running head on `p0010`, drop-head titles on `p0013`, `p0199`, `p0309`, added missing `[[cont]]` on `p0046`, matched uniform capitals on `p0007` dedication.
  - Printer’s errors marked with `[[corr]]` (5 total, all verified on scans/3× crops): `p0107` (`foundaton`→`foundation`), `p0177` (`hands.`→`hands,`), `p0213` (`emanciated`→`emaciated`), `p0224` (`sympathetically.” I`→`sympathetically. “I`), `p0315` (`cld`→`old`).
  - Remaining preflight `look` items verified on scans: `slat-bonnet` (`p0131`), `’scaped` (`p0133`), `jined` (`p0148`), `en He` (`p0086`, `p0141`, `p0148`), and page-break hyphen joins (`discouraged`, `rearrange`, `paralyzing`) all intentional/correct.
  - Full-volume `worddiff.py` vs `_djvu.txt`: 85,133 words, 22 flagged items — all running heads or title-page OCR noise, 0 dropped lines/sentences.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, inspect, Drive cache, crops, batch prep) | 2026-12-19 | — | p0001–p0345 (344 leaves) | Drive folder `17tJh8hBy7CCDlvlcX-YYhbqA2ONLVw8q` (13 parts); draft batches 1–14 prepared for `p0005-p0335` |
| Stage 2 (draft) | 2026-12-19 | Gemini Pro | p0005–p0335 (331 leaves) | 25 direct Pro (`p0005`–`p0029`) + 306 `ocr_fallback.py` (Tesseract + Gemini Pro JSONL corrections, `p0030`–`p0335`) |
| Stage 3 (verify + blind judge) | 2026-12-19 | Gemini Flash + Pro | p0005–p0335 (331 leaves) | 6 Flash edits; 2 blind Pro judge spots (`p0315`, `p0321`) |
| Stage 4–5 (spot-reads, worddiff, preflight) | 2026-12-19 | — | p0005–p0335 (331 leaves) | 5 `[[corr]]` marked; `worddiff.py` 0 dropped lines; `preflight.py` PASS (0 to fix, 0 waived) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-19 | `preflight PASS: daughter-of-a-rebel-tyler v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, rare-forms 3, serial-commas 1, missing-stop 3 — tools@2db5a931b 2026-12-19` | — | Ready for publication |

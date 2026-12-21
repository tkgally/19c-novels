# The Harvest of Love: A Story for the Home Circle — Minnie S. Davis (1860)

IA: `harvestoflovesto00davi` (University of Illinois Urbana-Champaign; 272 leaves, 500 ppi).
Eligibility: re-checked 2026-12-21 (from `data/queue.json` check 2026-12-19): complete UIUC scan with `_jp2.zip`, continuous pp. (7), 8–256 with 0 gaps; original English novel published 1860 (Boston: A. Tompkins, copyright 1859; Minnie S. Davis, 1835–1927); no free digital reading edition; no post-1914 trade/scholarly print edition.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, HTML visually inspected) | Next step: Stage 5 publication (`publish.py`, `carousel.py add`, `metrics.md`).

## Page map
- `p0000`: colour card (IA hidden)
- `p0001`: front cover (blind-stamped cloth, no readable title)
- `p0002`: front pastedown (Universalist Sabbath School Library rules, St. Johnsbury Center, Vt.; UIUC stamp)
- `p0003`: front free endpaper (manuscript date “1860” and owner name)
- `p0004`: blank leaf (UIUC bookplate)
- `p0005`–`p0007`: blank flyleaves / verso of frontispiece
- `p0008`: engraved frontispiece (rotated 90° CCW in scan; “Callcott Pᵗ”, “H. W. Smith Sc”, “HAPPY NOOKE.”)
- `p0009`–`p0010`: tissue guard (recto and verso; IA hidden)
- `p0011`: title page (*The Harvest of Love. A Story for the Home Circle. By Minnie S. Davis, Author of “Marion Lester.” Boston: Published by A. Tompkins, 38 & 40 Cornhill. 1860.*)
- `p0012`: copyright (1859, A. Tompkins) and stereotyper imprint (Hobart and Robbins, Boston)
- `p0013`–`p0014`: Preface (pp. iii–iv, signed Minnie S. Davis, Bethel, May, 1859)
- `p0015`–`p0016`: Contents (pp. v–vi, Chapters I–XXIX)
- `p0017`–`p0266`: body text, Chapters I–XXIX (printed pp. (7), 8–256; `leaf = printed_page + 10`)
  - Ch. I (`p0017`, p. 7) · Ch. II (`p0024`, p. 14) · Ch. III (`p0035`, p. 25) · Ch. IV (`p0043`, p. 33) · Ch. V (`p0051`, p. 41) · Ch. VI (`p0061`, p. 51) · Ch. VII (`p0072`, p. 62) · Ch. VIII (`p0083`, p. 73) · Ch. IX (`p0086`, p. 76) · Ch. X (`p0096`, p. 86) · Ch. XI (`p0114`, p. 104) · Ch. XII (`p0133`, p. 123) · Ch. XIII (`p0141`, p. 131) · Ch. XIV (`p0154`, p. 144) · Ch. XV (`p0159`, p. 149) · Ch. XVI (`p0174`, p. 164) · Ch. XVII (`p0180`, p. 170) · Ch. XVIII (`p0195`, p. 185) · Ch. XIX (`p0201`, p. 191) · Ch. XX (`p0207`, p. 197) · Ch. XXI (`p0211`, p. 201) · Ch. XXII (`p0220`, p. 210) · Ch. XXIII (`p0227`, p. 217) · Ch. XXIV (`p0233`, p. 223) · Ch. XXV (`p0239`, p. 229) · Ch. XXVI (`p0248`, p. 238) · Ch. XXVII (`p0253`, p. 243) · Ch. XXVIII (`p0260`, p. 250) · Ch. XXIX (`p0264`, p. 254; ends cleanly on `p0266`, p. 256)
- `p0267`–`p0269`: blank rear endpapers
- `p0270`: rear pastedown (UIUC barcode)
- `p0271`: colour card (IA hidden)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), automated pagination and text-height extent checks across `p0017`–`p0266`, and 14 full-size leaves (`p0008`, `p0011`, `p0012`, `p0013`, `p0015`, `p0017`, `p0051`, `p0083`, `p0114`, `p0154`, `p0180`, `p0211`, `p0239`, `p0266`) inspected 2026-12-21; problems: none (0 missing, duplicated, clipped, or torn text pages; crisp 500 ppi print).

## Decisions
- Front cover (`p0001`) is blind-stamped cloth with no readable title, so `images/cover.jpg` (609×1000 px) is cropped from the colour title page (`p0011`); `carousel` kind: `title`.
- Frontispiece (`p0008`, “HAPPY NOOKE.”) is rotated 270° CCW (upright) and cropped as `images/p0008-1.jpg` (1000×788 px), referenced via `frontispiece: "p0008-1"`. No other illustrations or ornaments appear in the volume.
- `source.hidden_leaves`: `[0, 9, 10, 271]` matching IA `leaves.json` (colour cards and frontispiece tissue guard).
- `keep_hyphens`: `["p0092", "p0179", "p0212"]` (`dressing-table`, `well-timed`, `drawing-room`).
- Recitation fallback: 19 leaves (`p0061`–`p0079`) drafted via `tools/ocr_fallback.py` (local Tesseract + Gemini Pro JSONL corrections, 0 skipped patches), noted in `notes_on_text`.
- Judge & Stage 4 spot-checks on full-size scans: confirmed `p0077` `school-teacher`, `p0078` paragraph continuation before `“Dear Mina, are you sick?”`, `p0174` roman `Miss Fay`, front matter (`p0008`, `p0011`–`p0017`), verse epigraphs (`p0024`, `p0201`), and letter (`p0233`).
- Marked 5 scan-verified original printer’s errors with `[[corr]]`: `p0093` (`to to`→`to`), `p0094` (`to to`→`to`), `p0123` (page-break dittography `a `→``), `p0134` (`to to`→`to`), and `p0249` (stray closing quote `”`→`` after `too!`).
- `worddiff.py` completeness check against IA `_djvu.txt`: 0 dropped lines or sentences (all 65 flagged items were running heads, contents leader dots, frontispiece noise, or library stamps).
- Built HTML into `/tmp/novels/harvest-of-love-davis/html_check` and verified `index.html`, `01.html` (Title Page + frontispiece), `02.html` (Preface), `03.html` (Chapter I), and `31.html` (Chapter XXIX).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1. Fetch, prep, scan check, Drive cache | 2026-12-21 | — | 272 | 9 Drive parts (`1NDzboouxeIIqxw0Jr2Kn70uv8O6KIDUH`); 0 defects |
| 2. Draft | 2026-12-21 | Gemini Pro | 257 (`p0008`, `p0011`–`p0266`) | 238 direct + 19 `ocr_fallback.py` (`p0061`–`p0079`, 0 skipped patches) |
| 3. Verify & blind judge | 2026-12-21 | Gemini Flash / Pro | 257 | 6 Flash corrections (0 skipped); 3/3 judged verified |
| 4. Structure, spot-reads, preflight | 2026-12-21 | — | 257 | 69,377 words; 5 `[[corr]]`; `worddiff.py` 0 drops; `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: harvest-of-love-davis v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, quote-balance 2, accents 1, missing-stop 1 — tools@0646e5a12 2026-12-21` | — | Ready to publish |

# One of Two: A Novel — James Hain Friswell (1884)

Slug: `one-of-two-friswell`
IA: `oneoftwonovel00fris` (458 leaves, 1 vol., New Edition, London: Chatto and Windus, Piccadilly, 1884)

## Status
Stage 1 (scan verification & Drive cache) complete; draft batches prepared (`413` pages: `p0007,p0009-p0420`). Waiting for book 1 Pro wave to finish before launching book 2 Pro wave.

## Leaf / page map
- `p0000`: Color card (skip)
- `p0001`: Illustrated front board (`One of Two / By Hain Friswell / Chatto & Windus, Piccadilly.`) — used as `images/cover.jpg`
- `p0002`–`p0006`: Front advertisements (skip)
- `p0007`: Title page (`ONE OF TWO / A NOVEL / BY / HAIN FRISWELL / [ornament] / A NEW EDITION / London / CHATTO AND WINDUS, PICCADILLY / 1884`) — note pencil scribbles over title area, fully legible
- `p0008`: Printer imprint verso (`Ballantyne Press / [All rights reserved.]` + pencil bio note) (skip)
- `p0009`–`p0010`: Preface (pp. [v]–vi)
- `p0011`–`p0012`: Contents (pp. [vii]–viii)
- `p0013`–`p0420`: Body text, Chapter I–Chapter LVI, pp. [1]–408 (`p0420` ends `THE END.` + Ballantyne Press colophon)
- `p0421`–`p0456`: Chatto & Windus publisher's catalog + back advertisements (skip)
- `p0457`: Color card / spine (skip)

Total pages to transcribe: **413** (`p0007`, `p0009`–`p0420`).

## Scan completeness check
- Inspected all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`) and full-size leaves `p0007`, `p0008`, `p0013`, `p0420`.
- `_scandata.xml`: 458 leaves, zero internal Delete leaves (only `p0000` and `p0457` Color Cards). Only gap is `(421, 409, 422, 2)` where Chatto & Windus publisher's catalog begins.
- Clean 19th-century typography, crisp scan. Note minor margin wear on `p0420` (`thei` for `their`).

## Stage 2–4 verification & preflight
- **Pro draft + `ocr_fallback.py`:** 68 direct Pro pages + 345 `ocr_fallback.py` Pro JSONL pages (`22` skipped patches on apply, cleaned up in Flash verify + `p0073` manual join).
- **Flash second pass (`Model: "flash"`):** 413/413 verified, 466 corrections applied (`words: 7, markup: 388, punctuation: 71`), 1 skipped (`p0073`, fixed manually), 0 length outliers.
- **Blind Pro judge (`Model: "pro"`):** 78 spots on 50 pages (`verified: 73, draft: 5`), 6 items in `judge/report.txt`.
- **Images:** `images/cover.jpg` (Chatto & Windus pictorial board `p0001`), `images/p0007-1.jpg` (title-page floral vignette), `images/p0116-1.jpg` (warrant royal coat of arms, tightly cropped & visually verified).
- **Preflight fixes:** changed `p0009` to `kind: "preface"`, added blank verso `p0008.txt`, removed drop-head title on `p0013`, removed mid-page `[[cont]]` after `<verse>` on `p0167`/`p0168`/`p0171`/`p0401`, restored page-top `[[cont]]` on `p0167`/`p0171`/`p0401`.
- **`worddiff.py` vs IA `_djvu.txt`:** `djvu=177002 ours=155383 flagged=71` — all flagged items are front/back ads, running heads, or title-page OCR noise; 0 dropped lines or words.
- **Preflight stamp:** `preflight PASS: one-of-two-friswell v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, joins 3, quote-balance 25, contents 4, accents 8, rare-forms 6, serial-commas 1, missing-stop 4, lowercase-after-stop 8, catchwords 2 — tools@9b077acc7 2026-12-25`

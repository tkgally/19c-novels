# The House at High Bridge: A Novel — Edgar Fawcett (1886)

Slug: `house-at-high-bridge-fawcett`
IA: `houseathighbridg00fawc` (410 leaves) — Boston Public Library, Boston: Ticknor and Company, 1886 (Second Edition)

## Status
Stage reached: Stage 4 complete (`preflight PASS`, `0 to fix`, ready for publication) | Next step: Stage 5 (`publish.py`, carousel, metrics/sessions, commit & push).

## Leaf / page map
- `p0000`–`p0006`: Color card, stamped brown cloth front cover (`p0001`, used as `images/cover.jpg`), blank flyleaves, bookplate, IA card (skip)
- `p0007`: Title page (with Ticknor & Company publisher’s monogram device cropped as `images/p0007-1.jpg`)
- `p0008`: Copyright verso (`COPYRIGHT, 1886, BY TICKNOR & COMPANY.`, JSON only)
- `p0009`–`p0399`: Body text, printed pp. [5]–395 (Chapters I–XVIII; `p0009` begins Chapter I)
- `p0400`–`p0409`: Blank endpapers, barcode, color card (skip)

Total pages transcribed: **393** (`p0007`, `p0008`, `p0009`–`p0399`), **90,219 words** in reading editions.

## Scan completeness check
- Inspected all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`).
- `_scandata.xml`: 0 internal Delete leaves (only color cards `p0000` and `p0409` hidden), 0 page number gaps (printed pp. 5–404 mapped continuously).
- Clean 1886 Ticknor and Company typography; crisp Boston Public Library scan.

## Verification & Stage 4 notes
- **Draft & verification:** 62 pages drafted directly by Gemini Pro and 331 pages via `ocr_fallback.py` (Tesseract + Gemini Pro JSONL corrections against scan); full Gemini Flash letter-by-letter second pass (24 edits); blind Gemini Pro spot judging (4 spots on 4 pages, all 4 verified).
- **Magnified scan-crop checks:**
  - Judge medium-confidence spots (2): `p0042` (`indulgence, and` — restored comma after confirming worn comma head on crop, not period); `p0068` (`stopped yet,” he said.` — confirmed comma tail on crop).
  - Unjudged `[[cont]]` (1): `p0101` confirmed unindented flush-left top line (`[[cont]]` kept).
  - Unjudged inline markup (13): `p0140`, `p0218`, `p0243`, `p0252`, `p0253`, `p0280`, `p0301` (×2), `p0354` confirmed as verified; `p0312` (`<i>mon cher!</i>`), `p0318` (`<i>all!</i>`), `p0361` (`<i>now!</i>`), `p0371` (`<i>Suppose!</i>`) restored italic `!` inside `<i>…</i>` to match scan.
  - Front matter & special pages: `p0007` (title page + cropped `images/p0007-1.jpg` monogram verified), `p0008` (copyright verso), `p0009` (removed drop-head title `THE HOUSE AT HIGH BRIDGE.` above `# I.`), `p0340` (Chapter XV letter with `[[right]]` signature verified).
  - `worddiff.py`: `djvu=95676 ours=92539 flagged=74` — all 74 flagged spans are running headers (`THE HOUSE AT HIGH BRIDGE.`) or cover/IA stamp noise; zero dropped lines or sentences.
  - `preflight.py` `observe` lists checked on crops: `rare-forms` (`p0014` `clement`, `p0195` `bushed`, `p0216` `necessiated` — intentional malapropism by Mrs. Coulter) all verified as printed; `quote-balance` and full-page checks yielded 6 confirmed printer’s errors marked with `[[corr]]`:
    - `p0126`: `[[corr Everbody|Everybody]]`
    - `p0252`: `[[corr and|“and]]`
    - `p0282`: `[[corr ”|’]]`
    - `p0317`: `[[corr ’|”]]`
    - `p0373`: `[[corr So|“So]]`
    - `p0398`: `[[corr ’|,]]`
  - **Waivers (4):** 4 `spacing` waivers in `book.json` for Ticknor and Company’s house-style two-dot ellipses (` . .`) printed immediately before `”` or `?”` on `p0231`, `p0286`, `p0297`, and `p0311` (all 4 confirmed on magnified crops).
  - **Rendered HTML check:** Compiled JSON and rendered HTML (20 divisions: Title Page, Copyright [JSON only], Chapters I–XVIII) verified cleanly.

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-25 | `preflight PASS: house-at-high-bridge-fawcett v1 — 0 to fix, 4 waived; to look at: hyphen-joins 6, quote-balance 1, accents 1, rare-forms 3, serial-commas 2, catchwords 1 — tools@df1bef18c 2026-12-25` | — | Stage 4 complete; 90,219 words; 6 `[[corr]]`; 4 `spacing` waivers; carousel kind `cover` |

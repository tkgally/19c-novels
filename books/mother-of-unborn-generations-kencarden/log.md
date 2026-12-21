# A Mother of Unborn Generations — Stuart Kencarden (1912)

IA: `motherofunbornge00kenc` (The Library of Congress; 250 leaves, 300 ppi).
Eligibility: re-checked 2026-12-21: original English novel by Stuart Kencarden, published in 1912 by Broadway Publishing Company, New York. No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page; no post-1914 print edition (only the 1912 edition on HathiTrust/Open Library).

## Status
Stage reached: Stage 4 PASS (`preflight PASS: mother-of-unborn-generations-kencarden v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, rare-forms 1, serial-commas 5, missing-stop 3 — tools@99f1202ce 2026-12-21`) | Next step: Stage 5 publication.

## Page map
- `p0000` colour card
- `p0001` front cover ("A MOTHER OF UNBORN GENERATIONS / STUART KENCARDEN") — used for `images/cover.jpg` (645×1000)
- `p0002` pastedown with Library of Congress bookplate
- `p0003`–`p0004` blank front endpapers
- `p0005` title page (bordered, with Broadway Publishing Company monogram)
- `p0006` copyright page ("Copyright, 1912, BY STUART KENCARDEN", LoC call number & copyright stamp; JSON only)
- `p0007`–`p0025` PROLOGUE (printed pp. `i`–`xix`, 19 pages)
- `p0026` blank verso
- `p0027`–`p0240` novel text, Chapters I–XXIII (printed pp. 1–214, continuous, ending `[THE END.]` on p. 214):
  - Ch. I `p0027` (p. 1), Ch. II `p0037` (p. 11), Ch. III `p0044` (p. 18), Ch. IV `p0056` (p. 30), Ch. V `p0064` (p. 38), Ch. VI `p0071` (p. 45), Ch. VII `p0080` (p. 54), Ch. VIII `p0090` (p. 64), Ch. IX `p0098` (p. 72), Ch. X `p0109` (p. 83), Ch. XI `p0120` (p. 94), Ch. XII `p0126` (p. 100), Ch. XIII `p0132` (p. 106), Ch. XIV `p0143` (p. 117), Ch. XV `p0148` (p. 122), Ch. XVI `p0154` (p. 128), Ch. XVII `p0165` (p. 139), Ch. XVIII `p0173` (p. 147), Ch. XIX `p0183` (p. 157), Ch. XX `p0189` (p. 163), Ch. XXI `p0208` (p. 182), Ch. XXII `p0226` (p. 200), Ch. XXIII `p0234` (p. 208)–`p0240` (p. 214).
- `p0241`–`p0242` Broadway Publishing Co.’s Newest Books (advertisements, 2 pp., omitted)
- `p0243`–`p0247` blank endpapers (`p0246` stamped `MAY 31 1912`)
- `p0248` back board with LoC barcode
- `p0249` back colour card

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), PIL ink-extent height scan across all 233 text leaves (`p0007`–`p0240`, uniform 1129×1800, only `p0026` blank verso), and 14 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0025`, `p0027`, `p0060`, `p0089`, `p0120`, `p0150`, `p0183`, `p0210`, `p0234`, `p0240`) checked 2026-12-21; problems: none.

## Decisions
- Transcription range: `p0005`–`p0240` (236 leaves: title page, copyright page, Prologue pp. `i`–`xix`, blank verso `p0026`, Chapters I–XXIII pp. 1–214). Publisher’s advertisements (`p0241`–`p0242`) omitted.
- Recitation fallback: Direct Pro drafting hit an automated output filter across multiple batches after completing `p0005`–`p0009`. The remaining 230 text leaves (`p0010`–`p0025`, `p0027`–`p0240`) were drafted via `tools/ocr_fallback.py` (local `tesseract` + 8 parallel Gemini Pro JSONL correction batches, 0 skipped patches), with `p0026` recorded as `[[blank]]`.
- Cover image: front cover (`p0001`, full-size colour, 645×1000) shows crisp, clearly readable maroon-and-gilt title and author lettering. No interior illustrations. Publisher’s monogram on title page (`p0005`) and drop-head title above Chapter I (`p0027`) omitted.
- Judge & scan-crop review: Fixed 2 judge false positives on scan (`p0019` `without` had a broken-top `t`, not `wi.hout`; `p0042` `[[cont]]And if there` had a faint furniture mark at top-left, not an opening quote). Confirmed `keep_hyphens: ["p0046", "p0110"]` (`road-bed`, `reception-room`). Marked 16 verified printer’s errors (`p0040` `rejoiner`→`rejoinder`, `p0041` `me`→`we`, `p0050` `”`→`“`, `p0054` `‘`→`“`, `p0061` `countenace`→`countenance`, `p0062` `conscoius`→`conscious`, `p0082` `publication?`→`publication?”`, `p0083` `conection`→`connection`, `p0085` `objectious`→`objections`, `p0106` `earch`→`earth`, `p0122` `process`→`process.`, `p0136` `The`→`“The`, `p0156` `back,`→`back,”`, `p0212` `’`→`”`, `p0219` `me.`→`me,` and `villianous`→`villainous`). Kept intentional `contused` (`p0038`) and reverential `He`/`His` (`p0078`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct + fallback) | 2026-12-21 | Gemini Pro + Tesseract fallback | 236 (`p0005`–`p0240`) | 5 direct Pro (`p0005`–`p0009`), 1 blank (`p0026`), 230 via `ocr_fallback.py` in 8 Pro batches (0 skipped) |
| Verify | 2026-12-21 | Gemini Flash | 236 (`p0005`–`p0240`) | 10 batches + 2-page catchup (`p0040`–`p0041`), 8 corrections applied, 0 skipped; 2 unjudged edits (`p0042` `[[cont]]`, `p0064` `<sc>`) confirmed on scan |
| Judge | 2026-12-21 | Gemini Pro | 7 spots on 6 pages | 4 verified, 3 draft; all 5 `judge/report.txt` items checked on scan (2 fixed: `p0019`, `p0042`) |
| Worddiff | 2026-12-21 | `worddiff.py` | 236 vs `_djvu.txt` | 66,733 tokens (66,117 reading words), 0 dropped lines/words (all 29 flags are running headers/endpaper/ads) |
| Preflight | 2026-12-21 | `preflight.py` | 236 (26 divs, 25 reading) | `PASS`, 0 to fix, 0 waived, epubcheck 0/0/0, LibreOffice ODT OK; rendered HTML verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: mother-of-unborn-generations-kencarden v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, rare-forms 1, serial-commas 5, missing-stop 3 — tools@99f1202ce 2026-12-21` | — | First publication (16 `[[corr]]` printer’s errors; 230 fallback leaves). |

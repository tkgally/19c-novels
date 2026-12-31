# Isidra — Willis Steell (1888 / title page printed 1883)

IA: `isidra00stee` (Boston Public Library; 282 leaves, 360 ppi).
Eligibility: re-checked 2026-12-30: complete, readable scan (`_jp2.zip` 104.2 MB + `_scandata.xml`, Boston: Ticknor and Company, copyright 1888; title page printed `1883` — see Decisions below). Verified complete through final paragraph on p. 271 (“Isidra fell upon the ground, face downward.”) and printer’s imprint (“PRESSWORK BY ROCKWELL AND CHURCHILL.”). No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or quoted-phrase web search. No post-1914 reset print edition (1888 Ticknor & Co.; 1970 Wright American Fiction microfilm only). English novel, pre-1914.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, ready to publish) | Next step: `@coordinator` runs `publish.py isidra-steell`.

## Page map
- `p0000` colour card (`addToAccessFormats="false"`, hidden)
- `p0001` front cover (green cloth, gilt Ticknor & Co. emblem, “ISIDRA / WILLIS · STEELL”) — cropped to `images/cover.jpg`
- `p0002` blank endpaper
- `p0003` Houghton Mifflin Co. Archive Collection stamp (skip)
- `p0004` blank verso
- `p0005` half-title (“ISIDRA”)
- `p0006` blank verso (`[[blank]]`)
- `p0007` title page (“ISIDRA / BY / WILLIS STEELL / [Ticknor & Co. device] / BOSTON / TICKNOR AND COMPANY / 211 Tremont Street / 1883” — device cropped to `images/p0007-1.jpg`; year marked `[[corr 1883|1888]]`)
- `p0008` copyright page (“COPYRIGHT, 1888, / BY TICKNOR AND COMPANY. / All Rights Reserved. / ELECTROTYPED BY / C. J. PETERS & SON, BOSTON.”)
- `p0009` dedication (printed p. 5; “To the Mexican Mining Syndicate…”)
- `p0010` blank verso (`[[blank]]`)
- `p0011` contents (printed p. 7; Chapters I–XI)
- `p0012` blank verso (`[[blank]]`)
- `p0013`–`p0035` Chapter I, “Señor Querraro.” (pp. 9–31)
- `p0036`–`p0056` Chapter II, “The Man.” (pp. 32–52)
- `p0057`–`p0084` Chapter III, “In Morelia.” (pp. 53–80)
- `p0085`–`p0101` Chapter IV, “At the Palace.” (pp. 81–97)
- `p0102`–`p0128` Chapter V, “A Woman’s ‘No.’” (pp. 98–124)
- `p0129`–`p0150` Chapter VI, “The Alameda.” (pp. 125–146)
- `p0151`–`p0180` Chapter VII, “A Mexican Fiesta.” (pp. 147–176)
- `p0181`–`p0205` Chapter VIII, “The March.” (pp. 177–201)
- `p0206`–`p0226` Chapter IX, “The Battle.” (pp. 202–222)
- `p0227`–`p0246` Chapter X, “In the Hacienda.” (pp. 223–242)
- `p0247`–`p0275` Chapter XI, “Isidra.” (pp. 243–271; ends with italic Rockwell and Churchill presswork line)
- `p0276`–`p0278` blank endpapers
- `p0279` barcode sticker (`3 9999 09938 933 8`)
- `p0280` back cover (blank)
- `p0281` colour card (`addToAccessFormats="false"`, hidden)

Scan check: all 8 contact sheets and full-size samples (`p0001`, `p0003`, `p0007`, `p0008`, `p0009`, `p0011`, `p0013`, `p0060`, `p0120`, `p0180`, `p0240`, `p0275`) checked 2026-12-30; problems: none (zero page-number gaps in `scandata.xml` from p. 9 to p. 275; clean, sharp scans throughout).

## Decisions
- **Title-page date discrepancy (`1883` vs. `1888`):** 3× pixel zoom of `p0007` confirms the last digit is genuinely a **typeset `3`** (`1883`), not a broken `8`, whereas `p0008` prints `COPYRIGHT, 1888, BY TICKNOR AND COMPANY.` (Ticknor moved to 211 Tremont St. in 1885; Steell b. 1866). Marked `[[corr 1883|1888]]` on `p0007.txt` and explained in `book.json` `notes_on_text`. Note for `@coordinator`: `book.json` still holds `"year": 1883` matching `data/queue.json`/IA metadata — adjust if desired before publishing.
- **Cover & title-page device:** `p0001` (olive-green cloth cover with gilt Ticknor & Co. emblem) cropped at `0.04,0.00,1.00,1.00 --max 1000` → `images/cover.jpg` (590×1000). Title-page monogram cropped at `0.31,0.47,0.61,0.65 --gray --max 600` → `images/p0007-1.jpg` (598×600).
- **OCR fallback:** Because direct Pro drafting hit consecutive recitation blocks, 249 pages (`p0008`, `p0013`–`p0032`, `p0048`–`p0275`) were drafted via local `tesseract --psm 6 -l eng` + Gemini Pro JSONL corrections (`0` skipped patches). Named in `book.json` `notes_on_text` and recorded in `draft/fallback.json`.
- **Judge & scan checks:**
  - `p0111`: scan prints `com-` / `fronted` → marked `[[corr comfronted|confronted]]`.
  - `p0127`: scan prints `traitor cr patriot.` → marked `[[corr cr|or]]`.
  - `p0181`: restored `C<sc>aptain</sc> d’A<sc>myot</sc>` (full-cap `A`).
  - `p0275`: restored `<i>PRESSWORK BY ROCKWELL AND CHURCHILL.</i>`.
  - `p0034`: `‘Querida mia! Querida mia!’` confirmed roman.
  - `p0013`: removed repeated drop-head `[[center]] ISIDRA.` above `# Chapter I.`.
  - `p0253`: added `"keep_hyphens": ["p0253"]` for `one-half`.
  - `padre` (`p0131`, `p0254`) vs. `pádre` (`p0019`, `p0031`, `p0032`, `p0036`): verified inconsistent in print; preserved as printed.
- **Hidden leaves:** `[0, 281]` only (IA `_scandata.xml` `addToAccessFormats="false"` colour cards). Internal blank versos (`p0006`, `p0010`, `p0012`) are `[[blank]]` page files.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch + prep + Drive upload | 2026-12-30 | — | 282 leaves | 7 zip parts uploaded to Drive folder `1ATYIi28t3NPXF3BI8l0zHaGcE_8LGQot` |
| Direct draft (partial) | 2026-12-30 | Gemini Pro | 19 | `p0005`, `p0007`, `p0009`, `p0011`, `p0033`–`p0047`; remaining pages hit recitation blocks |
| OCR fallback + corrections | 2026-12-30 | Tesseract + Gemini Pro | 249 | 13 batches, 0 skipped patches (`draft/fallback.json`) |
| Second pass verify | 2026-12-30 | Gemini Flash | 268 | 11 batches, 7 corrections applied, 0 skipped |
| Blind judge | 2026-12-30 | Gemini Pro | 2 spots / 2 pp. | `p0111` (`comfronted`), `p0127` (`cr`), both verified on zoomed crops |
| `worddiff.py` | 2026-12-30 | — | all | 6 flags, all `_djvu.txt` noise/hyphen artifacts; 0 dropped lines |
| `preflight.py` | 2026-12-31 | — | 271 | `PASS` — 0 to fix, 0 waived; `epubcheck` 0/0/0; LibreOffice ODT `ok` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-31 | `preflight PASS: isidra-steell v1 — 0 to fix, 0 waived; to look at: hyphen-joins 10, accents 1, serial-commas 1, missing-stop 1 — tools@d04a83616 2026-12-31` | — | Ready to publish |

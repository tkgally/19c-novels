# Betty Standish: A Romance — A. J. Anderson (1913)

IA: `bettystandishrom00ande` (Library of Congress; 358 leaves, `hidden_leaves` `[0, 357]`).
Eligibility: re-checked 2026-12-28: original English novel published in 1913 (New York: Dodd, Mead and Company, 1913; published in Britain as *The Last of the Traceys*). Complete 300 ppi LC scan (`_jp2.zip`, zero pagination gaps, zero internal hidden leaves). Checked under both titles: no free digital reading edition elsewhere and no post-1914 print edition. Published before 1914 (Rule 5 satisfied).

## Status
Stage reached: Stage 4 (preflight PASS, worddiff clean, ready for verifier) | Next step: Verifier approval & publish

## Page map
- `p0000`: Color Card (`hidden`, `addToAccessFormats="false"`)
- `p0001`: Front cover (sage grey cloth, gilt title *Betty Standish / A·J·Anderson*; cropped to `images/cover.jpg`)
- `p0002`: Front pastedown with LC call number / copyright stamp (`PZ3 / A5452B / Copy 2`)
- `p0003`–`p0004`: Blank endpapers
- `p0005`: Half-title (`BETTY STANDISH`)
- `p0006`: `BY THE SAME AUTHOR` list (3 titles)
- `p0007`: Title page (`BETTY STANDISH / A Romance / BY / A. J. ANDERSON / NEW YORK / DODD, MEAD AND COMPANY / 1913`; publisher’s device cropped to `images/p0007-1.jpg`)
- `p0008`: Copyright page (`COPYRIGHT, 1913, BY / DODD, MEAD AND COMPANY / Under title "The Last of the Traceys"`)
- `p0009`: Dedication (`TO MY COUSIN / G. E. W.`)
- `p0010`: Blank verso
- `p0011`: Contents (`vii`, Chapters I–XXI)
- `p0012`: Contents cont. (`viii`, Chapters XXII–XXXII)
- `p0013`: Half-title (`BETTY STANDISH`)
- `p0014`: Blank verso
- `p0015`–`p0349`: Text, printed pp. `[1]`–`335` (Chapters I–XXXII; `p0127` / p. 113 includes line drawing cropped to `images/p0127-1.jpg`; `p0349` / p. 335 ends with `THE END`)
- `p0350`–`p0355`: Blank endpapers (`p0354` has LC date stamp `MAR 22 1913`)
- `p0356`: Back cover (LC barcode)
- `p0357`: Color Card (`hidden`, `addToAccessFormats="false"`)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and 12 full-size leaves (`p0001`, `p0006`, `p0007`, `p0008`, `p0011`, `p0012`, `p0015`, `p0056`, `p0127`, `p0157`, `p0228`, `p0301`, `p0349`) checked 2026-12-28; problems: none (zero missing, duplicated, torn, clipped, or obscured leaves).

## Decisions
- Front cover `p0001` is clearly legible in gilt lettering -> used for `images/cover.jpg`.
- Title-page publisher’s device on `p0007` cropped to `images/p0007-1.jpg` and listed in `book.json` `ornaments`.
- Hand-drawn sketch on `p0127` (p. 113, “Back of House / Johannes Tracey fecit A.D. 1908.”) cropped to `images/p0127-1.jpg` (renamed from `sketch-p0127.jpg` to match compiler convention).
- Transcribed range for text/front matter: `p0005`–`p0349` (345 leaves, with `p0010` and `p0014` blank versos marked `[[blank]]`).
- Unjudged inline markup changes checked on scans: reverted Flash italic removals on `p0048` (`<i>sake</i>`), `p0111` (`<i>aa!!!</i>`, also fixed `shewed`→`showed`), and `p0319` (`<i>sake</i>`); kept Flash removals on `p0234` and `p0249` (roman on scans); kept `[[cont]]` on `p0243` and no space after dash on `p0052`.
- Judge report spots checked on scans: `p0129` (`horse-breaking ... Foxhounds`), `p0168` (`billet—rakish`).
- Preflight `look` items checked on scans: `p0035` (`glorie`), `p0063` (`tans`), `p0107` (`gardenin’`), `p0152` (`packin’`), and quote-balance anomalies (`p0067`, `p0090`, `p0098`, `p0131`, `p0184`, `p0255`) are all printed as transcribed.
- `p0048` mid-page `[[cont]]` removed; `p0006` unused decorative rule placeholder removed.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-28 | Gemini Pro | `p0005`–`p0014` (10) | Front matter drafted directly |
| Draft (OCR fallback) | 2026-12-28 | Tesseract + Gemini Pro | `p0015`–`p0349` (335) | Recitation filter block; 335 `.corr` files, 0 warnings after disambiguating 6 patches |
| Verify (2nd pass) | 2026-12-28 | Gemini Flash (`gemini-3.8-flash-tiered`) | `p0005`–`p0349` (345) | 14 batches, 89 corrections applied, 0 skipped |
| Blind judge | 2026-12-29 | Gemini Pro (`gemini-helium-medium`) | 23 pages (24 spots) | `verified`: 20, `draft`: 3, `neither`: 1; 0 low-sure |
| Worddiff | 2026-12-29 | `tools/worddiff.py` | All (345) | `djvu=69595`, `ours=68010`, `flagged=7` (endpaper + running heads only, 0 dropped lines) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: betty-standish-anderson v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 6, contents 1, verse-joins 2, accents 1, rare-forms 4, catchwords 1 — tools@778c890a6 2026-12-29` | — | Initial release candidate; epubcheck 0/0/0, ODT ok |

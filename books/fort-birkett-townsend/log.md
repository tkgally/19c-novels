# Fort Birkett: A Story of Mountain Adventure — Edward W. Townsend (1903)

IA: `fortbirkettstory00townrich` (University of California Libraries; 304 leaves in `_scandata.xml`, `imagecount: 302`, 500 ppi).
Eligibility: checked 2026-12-30: complete readable UC Libraries scan with `_jp2.zip`, `_scandata.xml`, `_djvu.txt`; original English novel published in 1903 (New York: W. J. Ritchie); illustrated by Albert Levering (1869–1929).

## Status
Stage reached: Preflight PASS; handed off to `@verifier` | Next step: QA verification and publication

## Page map
- `p0000`: deleted blank leaf (`addToAccessFormats="false"`)
- `p0001`: front cover (cloth, gold lettering “FORT BIRKETT” / “EDWARD W. TOWNSEND”, silhouette of Albert Levering frontispiece) → `images/cover.jpg`
- `p0002`: UC Library bookplate pastedown
- `p0003`–`p0004`: blank flyleaves
- `p0005`: half-title (“FORT BIRKETT”)
- `p0006`: IA/Microsoft digitization notice (`[[blank]]` page file)
- `p0007`: blank verso (`[[blank]]` page file)
- `p0008`: frontispiece illustration (“Indian Sam hears pursuers.”, signed Albert Levering) → `images/p0008-1.jpg`
- `p0009`: title page (with handwritten owner note and UC perforated stamp; small printer’s floral ornament omitted)
- `p0010`: copyright page / Other Works by the same Author
- `p0011`: dedication (“To … My Brother, George Townsend …”)
- `p0012`: blank verso (`[[blank]]` page file)
- `p0013`–`p0014`: Contents (printed pp. vii–viii; Chapters I–XXIII)
- `p0015`–`p0291`: novel text, printed pp. 1–277 (Chapters I–XXIII, ending “THE END.” on p. 277)
- `p0292`–`p0296`: blank endpapers
- `p0297`: rear pastedown with library stamp `M27114`
- `p0298`: back cover
- `p0299`: deleted blank leaf (`addToAccessFormats="false"`)
- `p0300`–`p0303`: color and white cards (`addToAccessFormats="false"`)

`hidden_leaves` (strictly from IA `_scandata.xml` `addToAccessFormats="false"`): `[0, 299, 300, 301, 302, 303]`.
Google Drive cache folder: `1z3oaaSJO0kGrc38pBeXuywPl1c9ph3VA` (8/8 zip parts uploaded).

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`) and 13 full-size leaves (`p0001`, `p0008`, `p0009`, `p0010`, `p0011`, `p0013`, `p0014`, `p0015`, `p0060`, `p0120`, `p0180`, `p0240`, `p0291`) inspected 2026-12-30, plus PIL ink-height scan across all body leaves (`p0015`–`p0291`); zero missing, duplicated, torn, clipped, or obscured text pages.

## Decisions
- Front cover `p0001` has a clearly readable title and author name, so it is used for `images/cover.jpg` (recommended carousel kind: `cover`).
- Frontispiece `p0008` is the only illustration in the volume (`images/p0008-1.jpg`), referenced in `book.json` as `"frontispiece": "p0008-1"`.
- Drop-head title `FORT BIRKETT` on `p0015` above `# Chapter I` omitted.
- Unjudged inline-markup edits verified on scans: `p0010` `(<i>All rights reserved</i>)` kept (roman parens outside italics); `p0102` erroneous Flash italic removals reverted to `<i>tons of gold!</i>` and `<i>Tons of gold! Tons of gold!</i>`.
- Low/medium-confidence judge spots verified on scans: `p0030` stray printer mark above `All` omitted and paragraph kept continuous (`journey. All went out`); `p0232` smudge after `and` omitted (`gorge; and that`); `p0277` fleck above `e` in `assisted` omitted (`I hev assisted,”`).
- Rare forms checked on scans: `p0134` `praticed` → `[[corr praticed|practiced]]`; `p0277` `affirightedly` → `[[corr affirightedly|affrightedly]]`; `p0164` `smarty`, `p0174` `horsely`/`loped`, and `p0229` `tamping` confirmed intentional and left as printed.
- Two hundred eighty-three transcribed pages (plus 4 `[[blank]]`/frontispiece leaves = 287 page files total). 193 pages drafted via `ocr_fallback.py` (`p0037`, `p0065`–`p0083`, `p0105`, `p0118`–`p0120`, `p0123`–`p0291`) after direct drafting hit recitation blocks (`p0037`, `p0065`, `p0105`, `p0118`–`p0120`, `p0123`–`p0124`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-30 | `gemini-helium-medium` | 90 | `batch-01` (25), `batch-02` (24), `batch-03` (6), `batch-04` (24), `batch-05` (11); 8 recitation blocks logged |
| Draft (OCR fallback) | 2026-12-30 | Tesseract + `gemini-helium-medium` JSONL | 193 | `p0037`, `p0065`–`p0083`, `p0105`, `p0118`–`p0120`, `p0123`–`p0291`; 0 skipped patches |
| Second pass (verify) | 2026-12-30 | `gemini-3.8-flash-tiered` | 283 | 25 corrections applied, 0 skipped, 0 length outliers |
| Blind judge | 2026-12-30 | `gemini-helium-medium` | 20 (21 spots) | `verified`: 13, `draft`: 7, `neither`: 1; `p0030` stray mark removed |
| Worddiff | 2026-12-30 | `worddiff.py` vs IA `_djvu.txt` | 283 | `djvu=43786 ours=42513 flagged=7` (only cover/notice/running-headers/stamp; 0 dropped lines) |
| Preflight | 2026-12-30 | `preflight.py` | 287 | `PASS` (0 to fix, 0 waived; W3C `epubcheck` 0/0/0, LibreOffice ODT OK) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: fort-birkett-townsend v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, rare-forms 4, serial-commas 1 — tools@9483ee11f 2026-12-30` | — | First publication candidate |

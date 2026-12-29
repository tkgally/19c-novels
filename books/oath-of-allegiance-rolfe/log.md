# The Oath of Allegiance: A Tale of the Times of Philip the Second — Ann Rolfe (1847)

IA: `oathofallegiance01rolf` (Vol. I, 338 leaves, `p0000`–`p0337`), `oathofallegiance02rolf` (Vol. II, 356 leaves, `p1000`–`p1355`) — University of Illinois Urbana-Champaign, 694 leaves total.
Eligibility: re-checked 2026-12-28 per `data/queue.json`: original English historical novel (London: Saunders and Otley, 1847, 2 vols., Mrs. Ann Rolfe); complete readable 500 ppi UIUC scans with `_jp2.zip` for both volumes; no free digital reading edition elsewhere; no post-1914 print edition (POD reprints only); pre-1914 satisfies Rule 5.

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: verifier review and publish.

## Page map
**Volume I (`oathofallegiance01rolf`, offset 0, 338 leaves, `hidden_leaves`: `[0, 102, 103, 333, 334, 335, 336, 337]`):**
- `p0000`: hidden (Delete)
- `p0001`: front cover (blind-stamped green cloth, no readable title)
- `p0002`: UIUC library bookplate (`823 R635o v. 1`)
- `p0003`: blank
- `p0004`: flyleaf with pencil annotations
- `p0005`–`p0006`: blank
- `p0007`: Volume I title page (`kind: "titlepage"`) — cropped as `images/cover.jpg`
- `p0008`: blank (verso of title page -> `[[blank]]`)
- `p0009`–`p0010`: Preface (pp. [iii]–iv)
- `p0011`–`p0101`: body text pp. [1]–91 (Ch. I–V)
- `p0102`–`p0103`: hidden (Delete — duplicate/re-shoot pair verified continuous between p. 91 `vast pos-` and p. 92 `sessions tilled`)
- `p0104`–`p0328`: body text pp. 92–316 (Ch. V–XIII; ends `END OF VOL. I.` + T. C. Savill colophon)
- `p0329`–`p0331`: blank endpapers
- `p0332`: back cover / barcode
- `p0333`–`p0337`: hidden (Delete, Color Card × 2, White Card × 2)

**Volume II (`oathofallegiance02rolf`, offset 1000, 356 leaves, `hidden_leaves`: `[0, 351, 352, 353, 354, 355]`):**
- `p1000`: hidden (Delete)
- `p1001`: front cover (blind-stamped green cloth)
- `p1002`: UIUC library bookplate (`823 R635o v. 2`)
- `p1003`–`p1004`: blank
- `p1005`: half-title `THE OATH OF ALLEGIANCE.` (`reading: false`)
- `p1006`–`p1007`: blank (`[[blank]]`)
- `p1008`: frontispiece engraving (`Don Antonio presented to Queen Elizabeth by Lord Leicester.`) — cropped as `images/p1008-1.jpg` (`reading: true`)
- `p1009`: Volume II title page (`reading: false`)
- `p1010`: blank (verso of title page -> `[[blank]]`)
- `p1011`–`p1344`: body text pp. [1]–334 (Ch. I–XIV; ends `THE END.` + T. C. Savill colophon)
- `p1345`–`p1349`: blank endpapers
- `p1350`: back cover / barcode
- `p1351`–`p1355`: hidden (Delete, Color Card × 2, White Card × 2)

Scan check: all 18 contact sheets and full-size sample (`p0001`, `p0007`, `p0009`, `p0011`, `p1008`, `p1009`, `p1127`, `p1344`) inspected 2026-12-28; problems: none (crisp Victorian type, zero missing/torn/clipped/obscured pages).

## Decisions
- `images/cover.jpg` is cropped from Volume I title page (`p0007`) because the blind-stamped cloth cover (`p0001`) has no readable title. Carousel kind: `title`.
- `images/p1008-1.jpg` (renamed from `vol2-frontispiece.jpg` to match `compile_book.py` image naming) is cropped from `p1008` and placed in the `Volume II` part with `reading: true`.
- Both IA volumes confirmed in correct order by title pages (`VOL. I.` on `p0007`, `VOL. II.` on `p1009`).
- `source.hidden_leaves` / `source.items[*].hidden_leaves` strictly match IA `_scandata.xml` `addToAccessFormats="false"` leaves only (Vol. I `[0, 102, 103, 333, 334, 335, 336, 337]`; Vol. II `[0, 351, 352, 353, 354, 355]`).
- Drop-head titles (`THE OATH OF ALLEGIANCE.`) removed from `p0011` and `p1011`.
- Blank leaves `p1006` and `p1007` added as `[[page ?]]\n\n[[blank]]\n` after verifying both scans blank.
- Five unmistakable printer's errors verified on magnified crops and marked `[[corr printed|corrected]]`:
  - `p0140` (Vol. I p. 128): `[[corr distraced|distracted]]`
  - `p0283` (Vol. I p. 271): `[[corr crosing|crossing]]`
  - `p0301` (Vol. I p. 289): `[[corr severai|several]]`
  - `p1285` (Vol. II p. 275): `[[corr daugther|daughter]]`
  - `p1303` (Vol. II p. 293): `[[corr deelared|declared]]`
- Verifier/judge false positives fixed from magnified crops: `p0217` (`unquestionably`), `p1069` (`presence`), `p1104` (`obedience`, stray ink speck), `p1253` (`and`), `p1274` (`only a few weeks`, stray ink speck), `p1284` (`Don Fernando`, stray smudge/risen space).
- Misprinted folio on `p1227` (Vol. II p. 217 printed as `219`) verified on scan and noted in `notes_on_text`.
- `p1161` (Vol. II p. 151) mock-Elizabethan letter from Queen Elizabeth to Philip II preserved verbatim as printed.
- `[[cont]]` removals on `p1200` and `p1255` verified on scan (both clearly indented new paragraphs).
- `worddiff.py` checked against IA `_djvu.txt` for both volumes: Vol. I `djvu=66962 ours=64225 flagged=30`, Vol. II `djvu=71792 ours=68720 flagged=38` — 0 dropped lines or paragraphs (all flags are running heads, signatures, library stamps, or frontispiece OCR noise).
- Recitation blocks / OCR fallback: 0 pages across all 658 drafted leaves.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1. Fetch & prep | 2026-12-28 | — | 694 leaves | UIUC scans, contact sheets, Drive cache, cover & frontispiece crops |
| 2. Draft | 2026-12-28 | gemini-pro | 658 | 0 recitation blocks, 0 missing; `normalize.py`: 252 files changed |
| 3. Verify | 2026-12-29 | gemini-3.8-flash-tiered | 658 | 27 batches via 4 parallel helpers; 24 corrections applied, 0 skipped |
| 3. Judge | 2026-12-29 | gemini-pro | 19 spots | 7 draft, 12 verified; 11 flagged for crop check, 7 crop fixes applied |
| 4. Worddiff & preflight | 2026-12-29 | — | 660 | `epubcheck` 0/0/0, ODT ok, 0 dropped lines, `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-29 | `preflight PASS: oath-of-allegiance-rolfe v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, folios 2, quote-balance 14, verse-joins 1, accents 3, rare-forms 12 — tools@0fdefd197 2026-12-29` | — | Ready for verifier review |

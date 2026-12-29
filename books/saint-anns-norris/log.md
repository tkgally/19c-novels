# Saint Ann’s: A Novel — W. E. Norris (1894)

IA: `saintannsnovel01norr` (Vol. I; 256 leaves), `saintannsnovel02norr` (Vol. II; 294 leaves). Contributor: University of Illinois Urbana-Champaign. Printer: Billing and Sons, Printers, Guildford.
Eligibility: re-checked 2026-12-29: original English novel first published in 1894 (London: Chatto & Windus, 2 vols., first ed.; W. E. Norris, 1847–1925). Complete 500 ppi UIUC scans of both volumes with `_jp2.zip`. No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or A Celebration of Women Writers. Web search confirms only British Library Historical Print Editions / POD scan reprints post-1914 (no trade/scholarly print edition). Author died >70 years ago (Rule 5 met).

## Status
Stage reached: Preflight PASS (`0 to fix, 0 waived`), ready for independent verification | Next step: `@verifier` check and `@coordinator` publish

## Page map
- Volume I (`saintannsnovel01norr`, offset `0`, 256 leaves, `hidden_leaves: [0, 251, 252, 253, 254, 255]`):
  - `p0000` hidden Delete
  - `p0001` dark outer cover · `p0002` UIUC bookplate · `p0003`–`p0004` blank flyleaves
  - `p0005` half-title · `p0006` New Library Novels advertisement · `p0007` title page (`VOL. I.`, Chatto & Windus, 1894) · `p0008` blank verso · `p0009` Contents of Vol. I (Ch. I–XII) · `p0010` IA stamp (blank verso)
  - `p0011`–`p0245` novel text, pp. [1]–235 (`END OF VOL I.` + Billing and Sons colophon)
  - `p0246`–`p0249` blank flyleaves · `p0250` barcode inside back cover · `p0251`–`p0255` hidden Delete / colour & white cards
- Volume II (`saintannsnovel02norr`, offset `1000`, 294 leaves, `hidden_leaves: [0, 20, 21, 289, 290, 291, 292, 293]`):
  - `p1000` hidden Delete
  - `p1001` dark outer cover · `p1002` UIUC bookplate · `p1003`–`p1004` blank flyleaves
  - `p1005` half-title · `p1006` New Library Novels advertisement · `p1007` title page (`VOL. II.`, Chatto & Windus, 1894) · `p1008` blank verso · `p1009` Contents of Vol. II (Ch. XIII–XXIV) · `p1010` IA stamp (blank verso)
  - `p1011`–`p1019` novel text, pp. [1]–9
  - `p1020`–`p1021` hidden Delete (re-shot duplicate pair of pp. 8–9)
  - `p1022`–`p1249` novel text, pp. 10–237 (`THE END.` + Billing and Sons colophon)
  - `p1250`–`p1252` blank leaves · `p1253`–`p1284` 32-page Chatto & Windus catalogue (omitted) · `p1285`–`p1287` blank leaves · `p1288` barcode inside back cover · `p1289`–`p1293` hidden Delete / colour & white cards

Transcribed ranges (480 pages total): `p0005-p0007,p0009,p0011-p0245,p1005-p1007,p1009,p1011-p1019,p1022-p1249`.
Scan check: all 14 contact sheets (`sheet-01.jpg`–`sheet-14.jpg`) and 12 full-size leaves (`p0006`, `p0007`, `p0009`, `p0011`, `p0129`, `p0245`, `p1005`, `p1007`, `p1009`, `p1011`, `p1150`, `p1249`) plus image dimensions across all 550 leaves checked 2026-12-29; problems: none. Clear, complete 500 ppi scans; exact volume order confirmed on title pages; no missing, duplicated (outside hidden re-shot pair `p1020`–`p1021`), clipped, or torn pages. No body illustrations or ornaments.

## Decisions
- Outer board (`p0001`) is blank/dark, so `images/cover.jpg` is cropped from full-colour Volume I title page `p0007` (619×1000 px).
- Separate 32-page trailing Chatto & Windus catalogue in Vol. II (`p1253`–`p1284`) is omitted from transcription and noted in `omitted_from_reading` (matching `baffled-conspirators-norris`).
- Vol. I and Vol. II title pages, half-titles, and front ads use `"reading": false` for Vol. II; `parts` group Vol. I (Ch. I–XII) and Vol. II (Ch. XIII–XXIV) while keeping printed chapter numbers.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-29 | Pro | 3 (`p0005`–`p0007`) | Recitation blocks on `p0009`, `p0011`, `p0032`–`p0037`; switched remaining 477 pages to `ocr_fallback.py` |
| Draft (fallback) | 2026-12-29 | Tesseract + Pro JSONL | 477 (`p0009`, `p0011`–`p0245`, `p1005`–`p1007`, `p1009`, `p1011`–`p1019`, `p1022`–`p1249`) | 14 chunks; fixed 3 skipped patches (`p0122`, `p1134`, `p1218`) and re-applied with 0 skipped patches; `check-draft` 480/480 complete |
| Verify (second pass) | 2026-12-29 | Flash | 480 | 46 edits applied, 0 skipped; 20 spots on 9 pages prepared for blind Pro judge; pre-checked unjudged `p0121` (correct), `p1006` (correct), `p1235` (reverted `<i>now</i>` to roman `now`) |
| Judge (blind A/B) | 2026-12-29 | Pro | 9 pages (20 spots) | `{'verified': 8, 'draft': 12}`; kept `p1009` contents table cleanly; inspected `p0087` (`overdone`), `p0132` (`clear-headed`), `p0218` (`Allons——bon!`, `[[corr abominably.|abominably,]]`), `p1007` (faintly inked `L` in `BLUNDER`), `p1199` (`[[corr oniy|only]]`) |
| Scan & worddiff checks | 2026-12-29 | — | 480 + 4 blank | `worddiff.py` v1 (18 flags) & v2 (13 flags): 0 dropped body lines/sentences (all flags are running heads, library stamps, IA notices, signatures, or omitted trailing Chatto catalogue). Marked 4 verified `[[corr]]` typos (`p0045`, `p0091`, `p0218`, `p1199`); kept Devonshire dialect (`stape`, `’ounds` on `p0069`) unmarked. Cropped `p0007-1.jpg` Chatto & Windus device (copied to `p1007-1.jpg`). |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: saint-anns-norris v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, folios 1, openings 1, accents 2, rare-forms 2 — tools@dabd5665d 2026-12-29` | — | Initial submission for independent verification |

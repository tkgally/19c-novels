# Father Jonathan, or, The Scottish Converts: A Catholic Tale — John W. McDermott (1853)

IA: `fatherjonathanor00mcde` (The Library of Congress; 302 leaves, 300 ppi, scribe10.capitolhill.archive.org).
Eligibility: re-checked 2026-12-29: original English novel (Philadelphia: H. & C. M’Grath, 1853, 1 vol., copyright 1852). Complete LC scan with `_jp2.zip` and `_scandata.xml` (302 leaves, `hidden_leaves` `[0, 301]`). Printed text runs continuously from p. [1] (`p0007`) to p. 285 (`p0291`, ending cleanly at `FINIS.`), 0 gaps. No free digital reading edition found; no post-1914 print edition; pre-1914 satisfies Rule 5.

## Status
Stage reached: Preflight PASS, ready for independent verification | Next step: `@verifier` review, then publish

## Page map
- `p0000` colour card (`addToAccessFormats="false"`, hidden)
- `p0001` plain rebound LC front cover (untitled; not transcribed)
- `p0002` LC bookplate / stamp
- `p0003`–`p0006` blank front endpapers
- `p0007` title page (p. [1]) — also used for `images/cover.jpg` (541×1000, 39 KB)
- `p0008` copyright verso (1852; King & Baird, Printers) (p. [2])
- `p0009` dedication to Rt. Rev. Alexander Smith, D.D., dated Philadelphia, Nov. 29, 1852 (p. [3])
- `p0010` epigraph poem (“Truth refulgent, a dazzling lustre sheds,”) (p. [4])
- `p0011`–`p0013` Preface (pp. [5]–7)
- `p0014` blank verso (`[[page ?]]` + `[[blank]]`, p. [8])
- `p0015`–`p0291` body text, Chapter I (p. [9]) through `FINIS.` (p. 285). Formula: `printed_page = leaf_num - 6` (note: IA `_scandata.xml` labels `p0015` as `9` and runs sequentially, mislabeling blank endpapers `p0292`–`p0299` as `286`–`293`).
- `p0292`–`p0299` blank rear endpapers (not transcribed)
- `p0300` rear pastedown / LC barcode
- `p0301` colour card (`addToAccessFormats="false"`, hidden)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), PIL dimension/extent scan (all body leaves 952–1000 × 1800 px, `med_dy=1800`, 0 short/torn outliers), and 14+ full-size leaves (`p0007`–`p0015`, `p0050`, `p0100`, `p0150`, `p0200`, `p0250`, `p0291`, `p0292`, `p0293`, `p0299`) checked 2026-12-29; problems: none. Very crisp, clean typography. No illustrations or ornaments.

## Decisions
- `source.hidden_leaves`: `[0, 301]` (strictly IA `_scandata.xml` `addToAccessFormats="false"` leaves).
- `images/cover.jpg`: full title page `p0007` because the rebound LC cover `p0001` has no title. Suggested carousel kind: `title`.
- `p0014`: internal blank verso between Preface and Chapter I, entered as `[[page ?]]` + `[[blank]]`.
- Drive cache: 9 parts uploaded to folder `father-jonathan-mcdermott` (`1RPGBi2MLWT9_x7oQN9NtM23i_LDTTEfV`).
- `[[corr]]` printer’s errors (17 total, all confirmed on magnified crops): `p0048` `dotrine|doctrine`, `p0059` `Geschiuhte|Geschichte`, `p0070` `ʎou|You` (turned capital `Y`), `p0071` `bridgroom|bridegroom`, `p0076` `preesnce|presence`, `p0092` `hrough|through`, `p0093` `madc|made`, `p0100` `aud|and`, `p0145` `delightfnl|delightful`, `p0161` `powerfnl|powerful`, `p0185` `heigth|height`, `p0211` `preconcieved|preconceived`, `p0229` `abhorent|abhorrent`, `p0234` `nccessity|necessity`, `p0247` `knecs|knees`, `p0251` `variou sand|various and`, `p0266` `satifaction|satisfaction`.
- Kept unmarked after magnified crop check: `p0010` `’lumes` (poetic aphaeresis), `p0059` `th. 111.` (German *Theil*), `p0059` `tolerate it,”` (broken-tailed comma, not period), `p0106` `recognitio` (Latin), `p0249` `thou are` (printed verse grammar), `p0259` `childre` (dialect).
- Fixed after crop check: `p0070` removed false `<i>least</i>` (confirmed roman on crop); `p0159` removed misplaced mid-page `[[cont]]` after `</verse>`; `p0250` removed `[[cont]]` before new stanza `3.`; `p0219` removed stray `’` after `Roman catholic church.”` (faint show-through speck on crop).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-29 | Gemini Pro | 284 (+1 blank `p0014`) | 12 batches, **0 recitation blocks**, 0 fallback pages; `check-draft: 285/285 complete`; `normalize.py` changed 136 files |
| Verify | 2026-12-29 | Gemini Flash | 285 | 12 batches, 8 corrections applied, 0 skipped, 0 length outliers, 1 unjudged markup edit (`p0070` `<i>least</i>` -> roman, confirmed on crop) |
| Judge | 2026-12-29 | Gemini Pro (blind) | 7 spots / 7 pages | `{'verified': 6, 'draft': 1}`; `p0059` broken comma & `p0219` stray speck verified on magnified crops |
| Crop checks & worddiff | 2026-12-29 | Manual + `crop_spot.py` | 21 crops + full vol | 17 `[[corr]]` applied; `worddiff (p0): djvu=84377 ours=81825 flagged=2` (only LC bookplate before `p0007` and back-endpaper OCR noise after `p0291`; **0 dropped body lines**) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-29 | `preflight PASS: father-jonathan-mcdermott v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 29, misprints 1, rare-forms 3, serial-commas 1, missing-stop 9, lowercase-after-stop 27 — tools@96c2e841a 2026-12-29` | — | EPUBCheck 0/0/0; LibreOffice ODT OK |

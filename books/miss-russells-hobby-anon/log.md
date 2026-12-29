# Miss Russell’s Hobby: A Novel — Anonymous (1865)

IA: `missrussellshobb01lond` (Vol. I, 294 leaves), `missrussellshobb02lond` (Vol. II, 326 leaves) (University of Illinois Urbana-Champaign; 620 leaves total).
Eligibility: re-checked 2026-12-29 against `data/queue.json` (checked 2026-12-28) and confirmed on title pages (`p0007`, `p1007`): original English novel published anonymously in 1865 (London and Cambridge: Macmillan and Co., 2 vols., first edition); no free digital reading edition; no post-1914 trade/scholarly print edition; pre-1914 satisfies Rule 5.

## Status
Stage reached: Preflight PASS (0 to fix, 0 waived) | Next step: Independent verification by `@verifier` and publication by `@coordinator`.

## Page map
### Volume I (`missrussellshobb01lond`, offset `0`, `p0000`–`p0293`)
- `p0000` Delete (hidden in `_scandata.xml`)
- `p0001` plain front cover
- `p0002`–`p0004` pastedown, library bookplate (`823 M6913 v.1`), blank, IA digitization card
- `p0005` half-title (`MISS RUSSELL’S HOBBY.`) — transcribed, `front`, `reading: false`
- `p0006` blank verso (skipped)
- `p0007` title page (`VOL. I.`, 1865) — transcribed, `titlepage` (also used for `images/cover.jpg`)
- `p0008` blank verso (skipped)
- `p0009`–`p0011` Contents (pp. v–vii) — transcribed, `contents`
- `p0012` blank verso (skipped)
- `p0013`–`p0113` body pp. 1–101
- `p0114`–`p0115` Delete (hidden in `_scandata.xml`)
- `p0116`–`p0159` body pp. 102–145
- `p0160`–`p0161` Delete (hidden in `_scandata.xml`)
- `p0162`–`p0163` body pp. 146–147
- `p0164`–`p0165` Delete (hidden in `_scandata.xml`)
- `p0166`–`p0193` body pp. 148–175
- `p0194`–`p0195` Delete (hidden in `_scandata.xml`)
- `p0196`–`p0273` body pp. 176–253
- `p0274`–`p0275` Delete (hidden in `_scandata.xml`)
- `p0276`–`p0279` body pp. 254–257
- `p0280`–`p0281` Delete (hidden in `_scandata.xml`)
- `p0282`–`p0283` body pp. 258–259 (`END OF VOL. I.` + R. Clay, Son, and Taylor colophon)
- `p0284`–`p0288` blanks / endpapers / rear cover (skipped)
- `p0289`–`p0293` Delete + color/white cards (hidden in `_scandata.xml`)

### Volume II (`missrussellshobb02lond`, offset `1000`, `p1000`–`p1325`)
- `p1000` Delete (hidden in `_scandata.xml`)
- `p1001` plain front cover
- `p1002`–`p1004` pastedown, library bookplate (`823 M6913 v.2`), blank, IA digitization card
- `p1005` half-title (`MISS RUSSELL’S HOBBY.`) — transcribed, `front`, `reading: false`
- `p1006` blank verso (skipped)
- `p1007` title page (`VOL. II.`, 1865) — transcribed, `front`, `reading: false`
- `p1008` blank verso (skipped)
- `p1009`–`p1012` Contents (pp. v–viii) — transcribed, `contents`, `reading: false`
- `p1013`–`p1017` body pp. 1–5
- `p1018`–`p1019` Delete (hidden in `_scandata.xml`)
- `p1020`–`p1291` body pp. 6–277
- `p1292`–`p1293` Delete (hidden in `_scandata.xml`)
- `p1294`–`p1314` body pp. 278–298 (`THE END.` + R. Clay, Son, and Taylor colophon)
- `p1315`–`p1316` publisher’s advertisements (`LIST OF NEW NOVELS.`, `NEW WORKS.`) — transcribed, `advertisements`
- `p1317`–`p1320` blanks / endpapers / rear cover (skipped)
- `p1321`–`p1325` Delete + color/white cards (hidden in `_scandata.xml`)

Transcribed ranges (570 leaves): `p0005,p0007,p0009-p0011,p0013-p0113,p0116-p0159,p0162-p0163,p0166-p0193,p0196-p0273,p0276-p0279,p0282-p0283,p1005,p1007,p1009-p1017,p1020-p1291,p1294-p1316`.

Scan check: all 16 contact sheets (`sheet-01.jpg`–`sheet-16.jpg`) and 16 full-size leaves (`p0005`, `p0007`, `p0009`, `p0013`, `p0113`, `p0116`, `p0193`, `p0196`, `p0283`, `p1005`, `p1007`, `p1013`, `p1017`, `p1020`, `p1314`, `p1315`) checked 2026-12-29; all page numbers verified continuous with zero gaps; all image heights uniform at 1800 px (widths 1108–1200 px); problems: none.

## Decisions
- Plain cloth front cover has no readable title; `images/cover.jpg` cropped from full-size Vol. I title page (`p0007`, 659×1000 px).
- No illustrations or decorative head-/tail-pieces in either volume.
- `source.hidden_leaves` and `source.items[*].hidden_leaves` contain strictly IA `_scandata.xml` `addToAccessFormats="false"` leaves.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch & prep | 2026-12-29 | — | 620 | Both volumes 500 ppi UIUC scans, 16 contact sheets inspected, 0 defects |
| Draft | 2026-12-29 | Pro | 570 | 23 batches, 0 recitation blocks, 0 missing; `normalize.py` changed 306 files |
| Verify | 2026-12-29 | Flash | 570 | 23 batches (+3 re-run `p0068`–`p0070`); 25 corrections applied, 0 skipped |
| Judge | 2026-12-29 | Pro | 14 | 16 blind A/B spots: 9 verified, 7 draft |
| Scan check | 2026-12-29 | — | 23 | Checked `judge/report.txt`, 6 unjudged markup edits + `p1034` `[[cont]]`, 5 verso leaves (`p0006`, `p0008`, `p0012`, `p1006`, `p1008`), `rare-forms`, `lowercase-after-stop`, `italic-brackets`. Added `[[page ?]]` + R. Clay imprints on `p0008`/`p1008` and `[[blank]]` on `p0006`/`p0012`/`p1006`; fixed `[<i>…</i>]` on `p0007`/`p1007`; restored `<i>quite</i>`/`<i>courage</i>` on `p1130`; removed bogus italics + fixed `London.` on `p1316`; removed rising-space `]` on `p1227`, speck `.` on `p1272`, double dash on `p1080`, `smali`→`small` on `p1265`; marked 7 `[[corr]]` misprints (`p0026`, `p0218`, `p0243`, `p1068`, `p1105`, `p1199`, `p1205`). |
| Worddiff | 2026-12-29 | — | 575 | Vol. I: `djvu=74158 ours=73015 flagged=26`; Vol. II: `djvu=86010 ours=84494 flagged=38` — 0 dropped body lines or sentences (only running heads, signatures, library stamps, and title-page versos). |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: miss-russells-hobby-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, folios 1, quote-balance 11, accents 3, rare-forms 4, serial-commas 2, missing-stop 3, lowercase-after-stop 1, catchwords 3 — tools@86e2a211c 2026-12-29` | — | Removed drop-head titles on `p0013`/`p1013` per `@verifier`; ready for `[verified]`. |

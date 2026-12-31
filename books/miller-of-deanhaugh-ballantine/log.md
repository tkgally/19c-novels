# The Miller of Deanhaugh — James Ballantine (1844)

IA: `millerofdeanhaug00ball` (Harry Ransom Center / University of Texas at Austin, Wolff Collection WOLFF 221; 354 leaves).
Eligibility: re-checked 2026-12-31: original English/Scots novel published in 1844 (Edinburgh: John Menzies, 61 Prince’s Street; London: D. Bogue, Fleet Street; 1 vol., 312 pp., illustrated by Alex. A. Ritchie). Not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page. Confirmed 1869 Seton & Mackenzie edition and modern POD reprints (HardPress, Forgotten Books, Kessinger), no real post-1914 print edition. Author James Ballantine (1806–1877).

## Status
Stage reached: Stage 4 complete (`preflight.py PASS`, ready for `publish.py`) | Next step: `@coordinator` to publish.

## Page map
- `p0000` — Colour card (`addToAccessFormats="false"`, in `source.hidden_leaves`)
- `p0001` — Front cover (marbled board, no readable title)
- `p0002` — Front endpaper (pencil notes)
- `p0003`–`p0004` — Blank flyleaves
- `p0005` — Internet Archive digitization notice (2025)
- `p0006` — Blank verso
- `p0007` — Title page (`kind: "titlepage"`, used for `images/cover.jpg`; bears 1862 presentation inscription from author to Baron de Bunes, K.H.)
- `p0008` — Printer’s imprint verso (`MACPHERSON & SYME, PRINTERS, 31 EAST ROSE LANE.`)
- `p0009`–`p0012` — Introductory Address (pp. [1]–4; `p0009-1.jpg` illustrated headpiece + Scots gloss footnotes; `p0012-1.jpg` engraved signature)
- `p0013`–`p0346` — Novel body (pp. 5–312, Chapters I–XX, closing epithalamium on pp. 311–312 with `p0345-1.jpg` engraved signature and `p0346-1.jpg` tailpiece), including 12 inline woodcut vignette initials (`p0047-1.jpg`, `p0057-1.jpg`, `p0061-1.jpg`, `p0090-1.jpg`, `p0113-1.jpg`, `p0139-1.jpg`, `p0165-1.jpg`, `p0191-1.jpg`, `p0217-1.jpg`, `p0243-1.jpg`, `p0269-1.jpg`, `p0295-1.jpg`) and 13 inserted full-page Alex. A. Ritchie plates with 13 blank reverses:
  - `p0021` (blank) + `p0022` (`p0022-1.jpg`: Waldie’s Smithy)
  - `p0053` (blank) + `p0054` (`p0054-1.jpg`: City Guard House)
  - `p0071` (blank) + `p0072` (`p0072-1.jpg`: The Cauldwell Ball)
  - `p0101` (blank) + `p0102` (`p0102-1.jpg`: Active Sympathy)
  - `p0123` (blank) + `p0124` (`p0124-1.jpg`: Family Discord)
  - `p0157` (blank) + `p0158` (`p0158-1.jpg`: Unexpected Visitors)
  - `p0189` (`p0189-1.jpg`: Colinton Churchyard) + `p0190` (blank)
  - `p0207` (blank) + `p0208` (`p0208-1.jpg`: Colinton Dell)
  - `p0237` (blank) + `p0238` (`p0238-1.jpg`: The Widow’s Appeal)
  - `p0265` (blank) + `p0266` (`p0266-1.jpg`: Twopenny Tam Arrested)
  - `p0275` (blank) + `p0276` (`p0276-1.jpg`: Philip Lauder in Jail)
  - `p0331` (`p0331-1.jpg`: The Sheriff Court) + `p0332` (blank)
  - `p0343` (blank) + `p0344` (`p0344-1.jpg`: Marriage Festival)
- `p0347`–`p0350` — Blank flyleaves
- `p0351` — Rear endpaper
- `p0352` — Back cover (marbled board)
- `p0353` — Colour card (`addToAccessFormats="false"`, in `source.hidden_leaves`)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), zoomed 26-leaf plate check sheet (`plates-check.jpg`), dimension outlier scan, and sample full-size leaves checked 2026-12-31; problems: none.

## Decisions
- `images/cover.jpg` uses title page `p0007` (outer cover `p0001` is untitled marbled board).
- `source.hidden_leaves` is strictly `[0, 353]` (IA `_scandata.xml` `addToAccessFormats="false"` color cards only).
- 13 blank plate reverses added as `[[page ?]]` + `[[blank]]`; `p0008.txt` holds the printer’s colophon verso.
- 30 images in `images/`: `cover.jpg`, 13 full-page Alex. A. Ritchie plates (`pNNNN-1.jpg`), and 16 inline woodcuts/signatures/headpiece/tailpiece (`pNNNN-1.jpg`), all visually verified.
- Google Drive cache uploaded to folder `1HEZh2GdKoaqCn3PlpQFFvx4NWjxdHicU` (11 parts, 81.1 MB).
- Scan-verified `[[corr]]` fixes marked (16 total): `p0010` (`uuvarnished`), `p0015` (`tbis`), `p0017` (`’`→`,`), `p0030` (`nnexpected`), `p0037` (`.`→`,`), `p0041` (`exeeedingly`), `p0065` (`speeehes`), `p0081` (`Bnt`), `p0105` (`np`→`up`, `hushand`), `p0253` (`hnmble`), `p0264` (`unsucessful`), `p0273` (`aud`), `p0292` (`neighbonr`), `p0309` (`aswer`), `p0330` (`aud`), `p0333` (`npon`). Stray ink mark removed on `p0214` (`“Ha, ha!”`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-31 | Gemini Pro | 313 | 13 batches, 0 recitation blocks |
| Verify | 2026-12-31 | Gemini Flash | 313 | 23 corrections applied, 0 skipped (`p0294` re-run: `NONE`) |
| Judge | 2026-12-31 | Gemini Pro | 18 | 19 spots: `{'verified': 15, 'draft': 4}`; 7 report items + 2 markup edits + misprints/rare-forms verified on full-size scans |
| Completeness | 2026-12-31 | word-count vs `_djvu.txt` | 313 | `ours=79,970` vs `djvu=81,037` (4+ char words); delta is running heads & `_djvu.txt` hyphen splits |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-31 | `preflight PASS: miller-of-deanhaugh-ballantine v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 47, verse-joins 19, rare-forms 21, serial-commas 3, catchwords 1 — tools@b273d77cd 2026-12-31` | — | Ready for `publish.py` |

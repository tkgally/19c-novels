# At Home — Mrs. C. D. Burdett (1828)

IA: `athomenovel01burd` (318 leaves), `athomenovel02burd` (320 leaves), `athomenovel03burd` (378 leaves); University of Illinois Urbana-Champaign; 1016 leaves total.
Eligibility: re-checked 2026-12-29: English novel published anonymously in 1828 (“By the Author of English Fashionables Abroad”; Catherine Dorothea Burdett, 1784–1861), London: Henry Colburn, printed by A. J. Valpy, 3 vols. Complete 500 ppi UIUC scans with `_jp2.zip` for all three volumes. No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, or Faded Page; no post-1914 trade print edition found.

## Status
Stage reached: Preflight PASS (ready for independent `@verifier` check) | Next step: `@verifier` verification, then publish.

## Page map
- Volume I (`athomenovel01burd`, offset `0`, 318 leaves `p0000`–`p0317`):
  - `p0000` hidden (`Delete`) · `p0001`–`p0004` blank/library plate/endpapers
  - `p0005` half-title · `p0006` printer’s imprint · `p0007` title page (`VOL. I.`) · `p0008` blank verso (`[[blank]]`)
  - `p0009`–`p0308` text, pp. [1]–300 (`p0009` drop-head `ENGLISH FASHIONABLES / AT HOME.` omitted / Chapter I; `p0308` p. 300 `END OF VOL. I.` + imprint)
  - `p0309`–`p0312` endpapers & UIUC slip · `p0313`–`p0317` hidden (`Delete` + colour cards)
  - `hidden_leaves`: `[0, 313, 314, 315, 316, 317]`
- Volume II (`athomenovel02burd`, offset `1000`, 320 leaves `p1000`–`p1319`):
  - `p1000` hidden (`Delete`) · `p1001`–`p1004` blank/library plate/endpapers
  - `p1005` half-title · `p1006` printer’s imprint · `p1007` title page (`VOL. II.`) · `p1008` blank verso (`[[blank]]`)
  - `p1009`–`p1305` text, pp. [1]–297 · `p1306`–`p1307` hidden `Delete` pair (hands turning pages; text runs continuously from `p1305` “…and then” to `p1308` “turning round…”) · `p1308`–`p1310` text, pp. 298–300 (`END OF VOL. II.` + imprint)
  - `p1311`–`p1314` endpapers & UIUC slip · `p1315`–`p1319` hidden (`Delete` + colour cards)
  - `hidden_leaves`: `[0, 306, 307, 315, 316, 317, 318, 319]`
- Volume III (`athomenovel03burd`, offset `2000`, 378 leaves `p2000`–`p2377`):
  - `p2000` hidden (`Delete`) · `p2001`–`p2004` blank/library plate/endpapers
  - `p2005` half-title · `p2006` printer’s imprint · `p2007` title page (`VOL. III.`) · `p2008` IA digitization stamp verso (`[[blank]]`)
  - `p2009`–`p2367` text, pp. [1]–359 (`p2009` Chapter I; `p2367` p. 359 `THE END.` + imprint)
  - `p2368`–`p2372` endpapers & UIUC slip · `p2373`–`p2377` hidden (`Delete` + colour cards)
  - `hidden_leaves`: `[0, 373, 374, 375, 376, 377]`

Scan check: all 26 contact sheets and 13 full-size leaves (`p0005`, `p0007`, `p0009`, `p0077`, `p0308`, `p1007`, `p1009`, `p1305`, `p1308`, `p1310`, `p2007`, `p2009`, `p2367`) checked 2026-12-29; problems: none. No long `ſ`, no catchwords, no illustrations or decorative ornaments. Printed printer’s signatures (`VOL. I.`, `A`, etc.) and running titles omitted during transcription. Internal `Delete` pair `p1306`–`p1307` verified harmless on full-size scans.

## Decisions
- Outer covers are not scanned; `images/cover.jpg` cropped from full-size colour Vol. I title page `p0007` (box `0.02,0.03,0.93,0.87`, `620×1000`, smudge in lower-right margin trimmed).
- Pencil library call numbers (`823 B89a v.1/2/3`) and side stamps on `p0009`, `p1009`, `p2009` and IA stamp on `p2008` are omitted from transcription.
- Repeated drop-head titles (`ENGLISH FASHIONABLES / AT HOME.`) removed from `p0009`, `p1009`, `p2009`.
- Vol. I p. 50 (`p0058`) is misprinted `52` in the original (kept as printed, noted in `notes_on_text`).
- Vol. III p. 104 (`p2112`) omits the printed `*` footnote ref in the body text; supplied `[[fnref *]]` after `linen board,` (noted in `notes_on_text`).
- Transcribed leaf ranges: `p0005-p0308,p1005-p1305,p1308-p1310,p2005-p2367` (971 leaves).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-29 | Gemini Pro | 971 | 39 batches, 0 missing, 0 refused; `normalize.py` updated 619 files |
| Verify | 2026-12-29 | Gemini Flash | 971 | 39 batches (+2-page gap `p2365`–`p2366`), 26 corrections applied, 0 skipped; `normalize.py` 0 changed |
| Judge | 2026-12-29 | Gemini Pro | 17 | 18 spots (`draft: 6`, `verified: 12`); `normalize.py` 0 changed |
| Scan check | 2026-12-29 | Main session | 16 | Checked 6 unjudged markup/`[[cont]]` edits (reverted `p0119` `!` and `p2224` `<i>`), 3 medium-confidence judge spots (`p0053`, `p1258`, `p2367`), `p0058`/`p0059`, `p0082`, `p0107`, `p0277`, `p0302`, `p1120`, `p2012`, `p2020`, `p2112`, `p2355`; marked 6 `[[corr]]` typos |
| worddiff | 2026-12-29 | `tools/worddiff.py` | 971 | v1 (6 flags, djvu=50289/ours=48650), v2 (4 flags, djvu=51021/ours=49467), v3 (6 flags, djvu=60887/ours=59179); 0 dropped body lines/sentences |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: at-home-burdett v1 — 0 to fix, 0 waived; to look at: hyphen-joins 16, folios 3, quote-balance 24, accents 21, rare-forms 7, serial-commas 2, catchwords 2 — tools@86e2a211c 2026-12-29` | — | Pending `@verifier` |

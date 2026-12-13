# The Empress — George John Bennett (1835)

IA: `empressnovel00benn` (Vol. I, 338 leaves), `empressnovel00benn_0` (Vol. II, 328 leaves) — Harry Ransom Center, University of Texas at Austin; 666 leaves total.
Eligibility: re-checked 2026-12-13: original English historical novel published in 1835 (London: Smith, Elder and Co., 2 vols., first edition; G. J. Bennett, 1800–1879). Complete 360 ppi scans with `_jp2.zip` on IA; no free digital reading edition elsewhere; no post-1914 print edition; pre-1914 public domain.

## Status
Stage reached: Stage 4 (`preflight PASS`, ready for publication) | Next step: Publish (`@coordinator`)

## Page map
- Volume I (`p0000`–`p0337`): `p0000` colour card · `p0001` plain front cover · `p0002` IA digitization stamp · `p0003` title page · `p0004` title verso (printer imprint: “Newby, Printer, 11, Litttle Queen Street.”) · `p0005`–`p0008` Preface (pp. [iii], iv–vi) · `p0009`–`p0331` Volume I text, Chapters I–XVI (pp. [1], 2–323; ends “END OF VOL. I.”) · `p0332` printer colophon · `p0333`–`p0335` blank endpapers (pencil note on `p0334`) · `p0336` plain back cover · `p0337` colour card.
- Volume II (`p1000`–`p1327`): `p1000` colour card · `p1001` plain front cover · `p1002` blank endpaper · `p1003` half-title · `p1004` IA digitization stamp (hidden in `source.items[1].hidden_leaves`) · `p1005` title page · `p1006` title verso · `p1007`–`p1321` Volume II text, Chapters I–XXI (pp. [1], 2–315; ends “FINIS.”) · `p1322` printer colophon · `p1323`–`p1325` blank endpapers · `p1326` plain back cover · `p1327` colour card.
Scan check: all 17 contact sheets, pixel-extent height scan (0 short/narrow leaves out of 666; all 10 short-bottom leaves are normal chapter endings), and 14 full-size leaves (`p0003`, `p0004`, `p0005`, `p0009`, `p0018`, `p0151`, `p0331`, `p1003`, `p1005`, `p1007`, `p1158`, `p1248`, `p1321`, `p1322`) checked 2026-12-13; problems: none.

## Decisions
- Plain cloth covers lack a readable title; `images/cover.jpg` is cropped from the full-colour scan of Volume I’s title page (`p0003`).
- No illustrations or decorative ornaments in either volume.
- 649 text leaves drafted: `p0003`–`p0332` (330 leaves) and `p1003`, `p1005`–`p1322` (319 leaves). Non-text leaves excluded: `p0000`–`p0002`, `p0333`–`p0337`, `p1000`–`p1002`, `p1004`, `p1323`–`p1327`.
- `keep_hyphens`: `["p0198", "p0202", "p1029"]` (`Heaven-deserted`, `blood-hounds`, `sun-parched`).
- 27 unmistakable printer’s errors confirmed on scan images and marked with `[[corr]]`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-13 | `gemini-4-neon-medium` | 649 | 26 batches, 0 recitation blocks; `check-draft` 649/649; `normalize.py` changed 103 files |
| Verify | 2026-12-13 | `gemini-3.8-flash-tiered` | 649 | 103 corrections applied, 0 skipped, 0 length outliers, 0 `[[cont]]` edits; 26 unjudged italic edits checked on scans (24 false Flash edits reverted, 2 kept) |
| Judge | 2026-12-13 | `gemini-4-neon-medium` | 63 | 66 spots (`draft: 47, verified: 19`); all uncertain `judge/report.txt` items checked on scans (3 dust-speck accents fixed on `p0057`, `p0184`, `p1102`) |
| Preflight & QA | 2026-12-13 | — | 649 | All `observe` lists checked on scans (27 `[[corr]]` marked, 2 dust-speck accents + 1 `whele`→`whole` + 4 verse-join `[[cont]]` + 1 mid-page `[[cont]]` fixed); `worddiff.py` on both volumes confirmed 0 dropped lines/sentences; rendered HTML inspected |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-13 | `preflight PASS: empress-bennett v1 — 0 to fix, 0 waived; to look at: hyphen-joins 17, folios 1, verse-joins 1, accents 1, rare-forms 4, serial-commas 2 — tools@966e9ccb4 2026-12-13` | — | ~93,940 words, 2 vols. combined (37 chapters + Preface) |

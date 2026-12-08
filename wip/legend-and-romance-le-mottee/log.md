# Legend and Romance: A Novel — Marianne G. Le Mottée (1893)

IA: `legendromancenov00lemo` (Thomas Fisher Rare Book Library, University of Toronto; 300 leaves, 360 ppi; London: Digby, Long & Co., 1893, “A New Edition”, pictorial yellowback boards `yel 00176`). Drive cache folder (`legend-and-romance-le-mottee`): `1KzJEgFTL94gtsPRtBD1Lb4deGy5b68pM` (6 zip parts, 43.8 MB).
Eligibility: vetted and re-confirmed 2026-12-08 (`data/queue.json`): complete 360 ppi Thomas Fisher / U of T scan with `_jp2.zip`; original English novel published 1893 (1700–1913); no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, Celebration of Women Writers, Online Books Page, or web search; no post-1914 reset print edition; pre-1914 Rule 5 satisfied.

## Status
Stage reached: Stage 2 complete (282/282 Pro draft pages verified & normalized; 12 Flash verify batches prepared) | Next step: Stage 3 Flash second-pass verification (`verify/batches/batch-01.md`..`batch-12.md`).

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: pictorial yellowback front cover (`PRICE TWO SHILLINGS / LEGEND AND ROMANCE / BY MARIANNE G. LE MOTTÉE / DIGBY, LONG & CO., LONDON`) → cropped in full colour as `images/cover.jpg`
- `p0002`: University of Toronto Library bookplate + pencil provenance note
- `p0003`: blank flyleaf
- `p0004`: IA digitization notice leaf
- `p0005`: half-title (`LEGEND AND ROMANCE`)
- `p0006`: boxed publisher’s list (`NEW EDITIONS OF POPULAR NOVELS.`)
- `p0007`: title page (`LEGEND AND ROMANCE / A NOVEL / BY / M. G. LE MOTTÉE / A NEW EDITION / London / DIGBY, LONG & Co., PUBLISHERS / 18 BOUVERIE STREET, FLEET STREET, E.C. / 1893.`)
- `p0008`: blank verso of title page
- `p0009`–`p0011`: `CONTENTS.` (pp. [v]–vii; Parts I–III, Chapters I–XXIII with chapter titles)
- `p0012`: blank verso of Contents (p. [viii])
- `p0013`–`p0159`: **Part I**, Chapters I–XIII, pp. [1]–147 (`END OF PART I.` on `p0159`; `leaf = page + 12` throughout):
  - Ch. I (`p0013`, p. [1]), Ch. II (`p0021`, p. 9), Ch. III (`p0031`, p. [19], unnumbered in print), Ch. IV (`p0040`, p. 28), Ch. V (`p0048`, p. 36), Ch. VI (`p0056`, p. 44), Ch. VII (`p0066`, p. 54), Ch. VIII (`p0078`, p. 66), Ch. IX (`p0091`, p. 79), Ch. X (`p0105`, p. 93), Ch. XI (`p0121`, p. 109), Ch. XII (`p0137`, p. 125), Ch. XIII (`p0151`, p. 139)
- `p0160`: blank verso (p. [148])
- `p0161`–`p0245`: **Part II**, Chapters XIV–XX, pp. 149–233 (`leaf = page + 12` throughout):
  - `PART II.` + Ch. XIV (`p0161`, p. 149), Ch. XV (`p0175`, p. 163), Ch. XVI (`p0187`, p. 175), Ch. XVII (`p0196`, p. 184), Ch. XVIII (`p0204`, p. 192), Ch. XIX (`p0219`, p. 207), Ch. XX (`p0232`, p. 220)
- `p0246`: blank verso (p. [234])
- `p0247`–`p0286`: **Part III**, Chapters XXI–XXIII, pp. 235–274 (`THE END.` + Digby, Long & Co. imprint at foot of `p0286`; `leaf = page + 12` throughout):
  - `PART III.` + Ch. XXI (`p0247`, p. 235), Ch. XXII (`p0262`, p. 250), Ch. XXIII (`p0271`, p. 259)
- `p0287`–`p0294`: Digby, Long & Co. `May 1893.` publisher’s catalogue (pp. [1]–[2], 3–8; note `_scandata.xml` mislabels `p0287`–`p0288` as pp. 275–276 and `p0289`–`p0297` as pp. 3–11, whereas visual inspection confirms the novel ends on `p0286` = p. 274 `THE END.` and the catalogue starts on `p0287`) — excluded from transcription (`--pages 5-286`)
- `p0295`–`p0297`: blank endpapers
- `p0298`: back cover (`DIGBY, LONG & CO.’S NEW NOVELS.`)
- `p0299`: colour card (`hidden_leaves`)

Scan check (2026-12-08): All 8 contact sheets (`sheet-01.jpg`..`sheet-08.jpg`), full-leaf PIL pixel-extent / text-height / edge-clipping scan across all 300 leaves, and 23 full-size leaves (`p0001`, `p0005`–`p0007`, `p0009`–`p0011`, `p0013`, `p0021`, `p0031`, `p0047`, `p0073`, `p0104`, `p0133`, `p0134`, `p0159`, `p0161`, `p0175`, `p0201`, `p0247`, `p0262`, `p0286`, `p0287`) visually verified. Zero missing, duplicated, torn, clipped, or illegible leaves; exact `leaf = page + 12` continuity across all 274 body pages (pp. [1]–274).

## Decisions
- Excluded the trailing 8-page Digby, Long & Co. May 1893 publisher’s catalogue (`p0287`–`p0294`) from `--pages` (`5-286`, 282 leaves), keeping half-title (`p0005`), half-title verso list (`p0006`), title page (`p0007`), Contents (`p0009`–`p0011`), and full text (`p0013`–`p0286`).
- Front yellowback pictorial cover (`p0001`, full colour) cropped as `images/cover.jpg`. No narrative illustrations or standalone head/tailpieces inside the body; repeating 3-line decorative woodcut drop-cap initials on all 23 chapter openings and the drop-head title `LEGEND AND ROMANCE.` + small rule on `p0013` are omitted as ornaments, and the opening word(s) after each drop cap are kept in full capitals as printed (`“TO`, `THE`, `A FEW`, `“<i>EN AVANT!</i>”`, `IT`, `THE`, etc.).
- Parts I–III: `PART I.` appears in Contents only (not printed on `p0013`), while `PART II.` (`p0161`) and `PART III.` (`p0247`) appear above `CHAPTER XIV.` and `CHAPTER XXI.`; Part divisions configured via `parts` / `divisions` during Stage 4.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1 Fetch, inspect, Drive cache, prep | 2026-12-08 | `book3` | 300 leaves (draft range `5-286`, 282 leaves) | 8/8 contact sheets + 23 full leaves + full pixel-extent scan clean; `cover.jpg` cropped & verified; 12 draft batches (`batch-01`..`batch-12`, batch size 25) prepared |
| 2 Draft & normalize | 2026-12-08 | Gemini Pro (`pro`) | 282 (`p0005`–`p0286`) | 282/282 direct Pro, 0 recitation blocks; `normalize.py` updated 169 files; 0 bad folios (verified `p0031` unnumbered in print), 0 `〓`, 0 leftover running heads, all 11 batch boundaries word-for-word continuous; 12 Flash verify batches prepared |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

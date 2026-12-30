# An Open Question: A Novel — James De Mille (1893)

IA: `openquestionnove00demi_1` (Fisher - University of Toronto; 290 leaves).
Supplement: `openquestionnove00demi` (Fisher - University of Toronto, 1873 identical-plate printing; leaves `n69–n70` for missing pp. 48–49 → `p1048–p1049`, and `n173–n174` for missing pp. 132–133 → `p1132–p1133`).
Eligibility: re-checked 2026-12-29: not in `books/` or `wip/`; queued in `data/queue.json` (complete English novel, copyright 1872, first pub. 1873, 1893 D. Appleton and Company edition, no free digital reading edition, no post-1914 reset print edition).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, ready for `@verifier`) | Next step: pre-publication verification by `@verifier`, then publish.

## Page map
- `p0000`: colour card (`hidden_leaves: [0, 289]`)
- `p0001`: front cloth cover (olive green, gold-stamped *AN OPEN QUESTION*; cropped to `images/cover.jpg`)
- `p0002`–`p0007`: endpapers, Robert Brandeis library bookplate, blank, IA scan notice (skipped)
- `p0008`: frontispiece plate by Alfred Fredericks (`images/p0008-1.jpg`, rotated 90° CW upright; caption: *The finding of the treasure.—Page 6.*)
- `p0009`: title page
- `p0010`: copyright verso (1872, D. Appleton & Co.)
- `p0011`: Contents (2 columns, Chapters I–LIV)
- `p0012`: blank verso (`[[blank]]`)
- `p0013`–`p0279`: body text in two-column layout, Chapters I–LIV, ending `THE END.` on `p0279` (printed p. 233), with:
  - 19 full-page inserted plates by Alfred Fredericks (`p0030`, `p0041`, `p0053`, `p0059`, `p0067`, `p0082`, `p0093`, `p0102`, `p0109`, `p0124`, `p0130`, `p0140`, `p0152`, `p0159`, `p0168`, `p0188`, `p0207`, `p0243`, `p0270`), each rotated upright (`--rotate 270 --gray --max 1000`) and paired with a blank verso/recto
  - 1 inline Chi-Rho monogram engraving on `p0017` (`images/p0017-1.jpg`)
  - 2 missing leaves in the 1893 UofT scan supplied from `openquestionnove00demi` (1873): `p1048–p1049` (pp. 48–49) inserted between `p0069` (p. 47) and `p0070` (p. 50), and `p1132–p1133` (pp. 132–133) inserted between `p0171` (p. 131) and `p0172` (p. 134)
- `p0280`: blank verso (`[[blank]]`)
- `p0281`–`p0282`: D. Appleton & Co. publisher advertisements
- `p0283`–`p0288`: blank endpapers and back cover (skipped)
- `p0289`: colour card (`hidden_leaves: [0, 289]`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), dimension outlier scan, 14+ full-size leaves, ALL 229 printed body folios (`folios-1.jpg`, `folios-2.jpg`), `plates_check.jpg` (all 20 plates), `images/cover.jpg`, and `images/p0017-1.jpg` visually checked 2026-12-29.

## Decisions
- Google Drive cache folder: `an-open-question-de-mille` (`1JPZnYLOHqU5su1kScrRPYxetTllKHup3`, 10 parts, 77.9 MB).
- `source.hidden_leaves`: `[0, 289]` (strictly `_scandata.xml` `addToAccessFormats="false"`).
- `source.items` + `source.extra_leaves` + `leaf_order`: wire `p1048–p1049` (pp. 48–49) and `p1132–p1133` (pp. 132–133) from `openquestionnove00demi` directly into the body sequence with accurate IA viewer links (`n=69,70,173,174`).
- `frontispiece`: `"p0008-1"` (placed after the title page in the reading editions; frontispiece leaf marked `reading: false`).
- `keep_hyphens`: `["p0197"]` (`self-absorption`).
- Removed drop-head title `AN OPEN QUESTION.` above `# Chapter I.` on `p0013`.
- Removed bogus Flash-added `<i>…</i>` on 11 roman plate captions and standardized `<pref>N</pref>` across all 20 plate captions.
- Nine confirmed printer’s errors corrected with `[[corr printed|corrected]]`:
  1. `p0023`: `prayimiuintly` → `prayiminintly` (turned `n`)
  2. `p0031`: `way` → `way.` (dropped period)
  3. `p0038`: `furious` → `furious.` (dropped period)
  4. `p0211`: `away.` → `away,` (period for comma)
  5. `p0217`: `Gywn` → `Gwyn` (transposed letters)
  6. `p0246`: `begininng` → `beginning` (transposed letters)
  7. `p0255`: `horrified` → `horrified.` (dropped period)
  8. `p0260`: `this.` → `this,` (period for comma)
  9. `p1133`: `al.` → `all` (dropped `l` / period)
- Also fixed `p0098` (`Tt` → `It`) and `p0276` (`af.` → `af-`) against scan.
- Preserved Irish brogue and non-standard spellings as printed.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-29 | Gemini Pro | 23 | 23 pages drafted before recitation blocks on b01–b03 |
| Draft (fallback) | 2026-12-29 | Tesseract `--psm 3` + Gemini Pro JSONL | 235 | 10 chunks (`task-01.md`–`task-10.md`); 17 skipped patches inspected, 12 applied manually |
| Blank leaves | 2026-12-29 | — | 21 | `[[page ?]]` + `[[blank]]` |
| Verify | 2026-12-29 | Gemini Flash | 279 | 12 batches + 2-page follow-up (`p0137`, `p0138`); 118 corrections applied, 1 skipped (`p0217` fixed manually) |
| Blind judge | 2026-12-29 | Gemini Pro | 56 (62 spots) | 26 draft / 36 verified (55 high, 6 medium, 1 low) |
| Worddiff | 2026-12-29 | `worddiff.py` | 229 (`p0`) | djvu=192989, ours=188769, 82 flagged (all 6 real-looking text flags confirmed present in transcription; remainder running heads / sideways plates) |
| Preflight | 2026-12-30 | `preflight.py` | 279 | `PASS` (0 to fix, 0 waived; epubcheck 0/0/0, ODT ok) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `tools@177202c94 2026-12-30` | — | Ready for `@verifier` |

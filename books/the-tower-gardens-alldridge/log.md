# The Tower Gardens — Lizzie Alldridge (1882)

IA: `towergardensnove00alld` (Vol. I, 260 leaves), `towergardensnove00alld_0` (Vol. II, 260 leaves), `towergardensnove00alld_1` (Vol. III, 272 leaves); Harry Ransom Center, University of Texas at Austin (Wolff Collection, 792 leaves total).
Eligibility: re-checked 2027-01-01 (see `data/queue.json`). Duplicate check passed (0.01% max vs `my-early-adventures-bunbury`).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, ready to publish) | Next step: `tools/publish.py the-tower-gardens-alldridge`.

## Page map

### Volume I (`towergardensnove00alld`, offset 0, `hidden_leaves`: `[0, 259]`)
- `p0000`: colour card (skipped, hidden)
- `p0001`: front cover (green cloth, gilt title/rule — used for `images/cover.jpg`)
- `p0002`–`p0004`: blank / endpapers (skipped)
- `p0005`: half-title (`THE TOWER GARDENS.`)
- `p0006`: publisher ad (`F. V. WHITE & CO.’S Select Novels.`) (skipped, waived)
- `p0007`: Vol. I title page (handwritten presentation inscription: *With Lizzie’s love. Christmas 1882.* — note final `D` of `STRAND` slightly trimmed at right edge)
- `p0008`: printer verso (`LONDON: KELLY & CO. ...`)
- `p0009`: Contents (Chapters I–XV)
- `p0010`: IA stamp (skipped, waived)
- `p0011`–`p0253`: printed pp. 1–243 (ends `END OF VOL. I.`)
- `p0254`–`p0258`: blank / endpapers / back cover (skipped)
- `p0259`: colour card (skipped, hidden)

### Volume II (`towergardensnove00alld_0`, offset 1000, `hidden_leaves`: `[0, 259]`)
- `p1000`: colour card (skipped, hidden)
- `p1001`: front cover (skipped)
- `p1002`–`p1004`: blank / endpapers (skipped)
- `p1005`: half-title
- `p1006`: publisher ad (skipped, waived)
- `p1007`: Vol. II title page
- `p1008`: printer verso
- `p1009`: Contents (Chapters I–XVI)
- `p1010`: IA stamp (skipped, waived)
- `p1011`–`p1251`: printed pp. 1–241 (ends `END OF VOL. II.`)
- `p1252`–`p1258`: blank / endpapers / back cover (skipped)
- `p1259`: colour card (skipped, hidden)

### Volume III (`towergardensnove00alld_1`, offset 2000, `hidden_leaves`: `[0, 271]`)
- `p2000`: colour card (skipped, hidden)
- `p2001`: front cover (skipped)
- `p2002`: blank endpaper (skipped)
- `p2003`: IA stamp (skipped)
- `p2004`: blank (skipped)
- `p2005`: half-title
- `p2006`: publisher ad (skipped, waived)
- `p2007`: Vol. III title page
- `p2008`: printer verso
- `p2009`: Contents (Chapters I–XVII)
- `p2010`: blank (`[[blank]]`)
- `p2011`–`p2259`: printed pp. 1–249 (ends `THE END.`, handwritten *Turn over.* at bottom)
- `p2260`: blank verso (`[[blank]]`)
- `p2261`–`p2263`: Appendix (printed pp. [251]–253, dated November 8th, 1882)
- `p2264`: printer colophon (`LONDON: KELLY & CO. ...`)
- `p2265`–`p2270`: blank / endpapers / back cover (skipped)
- `p2271`: colour card (skipped, hidden)

Scan check: all 20 contact sheets (`sheet-01.jpg`–`sheet-20.jpg`), full-size sample leaves across all 3 volumes (title pages, title versos, contents, Ch. I openings, final pages, Appendix, colophon), and automated leaf-dimension/ink-height scan across all 792 leaves checked 2027-01-01; problems: none (all 792 images 1050–1200 × 1800 px; all 31 shorter-ink leaves are normal contents/stamp/ad/chapter-end pages).

## Decisions
- `images/cover.jpg` cropped from full-size colour Vol. I front cover `p0001.jpg` (`643 × 1000`, gilt title clearly readable).
- `images/p2020-1.jpg` (`600 × 102`, greyscale) cropped from Vol. III p. 10 (`p2020`) for the bell chime musical notation footnote.
- Direct Pro drafting hit recitation blocks on `p0009` and `p0011` (3 pages drafted directly: `p0005`, `p0007`, `p0008`); all remaining 747 pages (`p0009`–`p2264`) were drafted via `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 16 Pro JSONL correction batches).
- Resolved all 5 skipped fallback patches (`p0047`, `p0132`, `p0156`, `p0178`, `p1139`).
- 14 printer’s errors marked `[[corr printed|corrected]]`: `p0034` `antumn`→`autumn`, `p0134` `particulary`→`particularly`, `p1036` `Harbuckie`→`Harbuckle`, `p1043` `thought`→`thought.`, `p1046` `ryhme`→`rhyme`, `p1049` `brethern`→`brethren`, `p1187` `tronble`→`trouble`, `p1217` `discretely`→`discreetly`, `p1222` `undone`→`undone.`, `p1234` `altogther`→`altogether`, `p2076` `probablity`→`probability` & `Curruthers`→`Carruthers`, `p2168` `eye`→`eye.`, `p2178` `secmed`→`seemed`.
- Dialect/nonce words confirmed on scan and kept unmarked: `foring` (`p1113`), `sconing` (`p1248`, cf. `scone` as verb on `p0086`), `yarned` (`p2141`), `yarning` (`p2149`).
- Scan-verified non-typo fixes: `p1079` opening `ARNOLD BIRKETT’S` (full caps), `p1081` `liké`→`like` (ink speck), `p1212` `buglés`→`bugles` (ink speck), `p1161` `stili`→`still`, `p1168` `oe`→`be`, `p2086` `glal`→`glad`, `p1217` `East-Cheap`→`East Cheap`, `p0020` `hand. as`→`hand, as`, `p0027` `now. so`→`now, so`.
- Dropped folio on Vol. III p. 217 (`p2227`) prints `2`; kept as printed and noted in `notes_on_text`.
- Removed repeated drop-head titles on `p0011`, `p1011`, `p2011`; removed stray mid-page `[[cont]]` on `p2039`; added `[[blank]]` file for `p2010`.
- `keep_hyphens`: `["p0046", "p1046"]`.
- `waivers`: 5 (`leaves` for skipped publisher ads `p0006`, `p1006`, `p2006` and IA stamps `p0010`, `p1010`).
- Working leaves cached in Google Drive folder `the-tower-gardens-alldridge` (`1198tnOryzWsHyxy_CzvX-jFJah5K8QdB`, 18 zip parts, 136.3 MB).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 | 2027-01-01 | — | 792 scanned / 750 selected | Fetched, prepped, contact-sheet & pixel-height checked, Drive uploaded, cover cropped, 30 draft batches prepared |
| Draft + Fallback | 2027-01-01 | pro + tesseract | 750 (3 direct, 747 fallback) | 16 Pro JSONL batches; 5 skipped patches resolved; `check-draft` 750/750 complete |
| Verify | 2027-01-01 | flash | 750 | 30 batches; 82 corrections applied, 0 skipped |
| Judge | 2027-01-01 | pro | 39 (42 spots) | `verified: 30, draft: 11, neither: 1`; all 17 report items + rare-forms/accents/stops scan-checked |
| Worddiff | 2027-01-01 | — | 750 | V1 `djvu=51141 ours=49939 flagged=36`, V2 `djvu=50819 ours=49628 flagged=56`, V3 `djvu=53586 ours=52528 flagged=29` (0 dropped lines) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: the-tower-gardens-alldridge v1 — 0 to fix, 5 waived; to look at: hyphen-joins 5, folios 4, quote-balance 22, contents 2, openings 6, rare-forms 5, serial-commas 3, lowercase-after-stop 1, catchwords 5 — tools@b80676f94 2027-01-01` | — | Initial build; `epubcheck` 0/0/0, LibreOffice ODT ok, 14 `[[corr]]` |

# Henry Powers (Banker.): How He Achieved a Fortune, and Married — Richard B. Kimball (1868)

IA: `henrypowersbanke00kimbrich` (University of California Libraries / UC Davis copy; 500 ppi; 352 images, leaf numbers `p0001`–`p0353` with `p0349` absent in the IA archive).
Eligibility: re-checked 2026-12-27 (vetted 2026-12-26 in `data/queue.json`): 1868 original English novel by Richard B. Kimball (1816–1892), complete readable IA `_jp2.zip` scan, no free digital reading edition elsewhere, no post-1914 print edition.

## Status
Stage reached: Published v1 (book #327) | Next step: complete

## Page map
- `p0001`–`p0007`: front board, front endpaper (UC Davis library stamp on `p0002`), blank front flyleaves (excluded)
- `p0008`: publisher’s advertisement facing title page (“POPULAR NOVELS, By Richard B. Kimball.”) (`advertisements`, `reading: false`)
- `p0009`: title page (`titlepage`; Carleton Arabic-style publisher monogram cropped as `images/p0009-1.jpg`; clean crop above bottom UC Davis stamp used for `images/cover.jpg`)
- `p0010`: copyright verso (1868, Southern District of New York)
- `p0011`: dedication (“DEDICATED TO WILLIAM B. SHATTUCK, ESQ.”, signed R. B. K.)
- `p0012`: blank verso
- `p0013`–`p0017`: printed Contents (pp. `[vii]`, `viii`–`xi`, 36 chapters)
- `p0018`: blank verso
- `p0019`–`p0341`: novel text, Chapters I–XXXVI, printed pp. `[13]`–`335` (exact formula: `leaf − 6 = printed page`, zero gaps or duplicates across 323 body pages)
- `p0342`–`p0345`: blank rear flyleaves (excluded)
- `p0346`–`p0348`, `p0350`–`p0353`: library due-date slip, card pocket, back board, color/focus targets (excluded; `p0349` not present in IA archive)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), automated Pillow ink-extent/bbox and Laplacian edge-sharpness scans across all 352 leaves, and 15 full-size leaves (`p0008`, `p0009`, `p0010`, `p0011`, `p0013`, `p0017`, `p0019`, `p0051`, `p0128`, `p0203`, `p0223`, `p0266`, `p0322`, `p0323`, `p0339`, `p0340`, `p0341`) inspected 2026-12-27. Problems: minor camera motion blur on one opening (`p0322`–`p0323`, pp. 316–317); both pages inspected full-size and verified 100% readable; zero missing, torn, clipped, or obscured pages.

## Decisions
- `images/cover.jpg` cropped from color title page `p0009` (plain cloth outer board `p0001` has no readable title); bottom UC Davis library stamp cropped out cleanly. Recommended carousel `--kind title`.
- Carleton publisher monogram on title page cropped as `images/p0009-1.jpg` (ornament).
- Chapter openings use full-cap initial + small capitals (`I<sc>n</sc>`, `I <sc>had</sc>`, `T<sc>he</sc>`, `“A <sc>word</sc>`); chapters XXXI (`p0312`) and XXXII (`p0318`) begin mid-page; all other chapters begin on fresh unnumbered pages (`[[page ?]]`). Printer’s signatures (e.g. `10` on `p0223`) and running heads (`HENRY POWERS, BANKER.`) omitted.
- **Stage 3 Flash markup audit:** All 17 unjudged inline `<i>` edits and 1 `[[cont]]` edit (`p0050`) inspected on magnified scan crops: 16/16 Flash `<i>` removals (`p0016`, `p0093`, `p0096`, `p0099`, `p0139`, `p0148`, `p0154` ×2, `p0238`, `p0242`, `p0248`, `p0251`, `p0256`, `p0272`, `p0273`, `p0291`) and the `p0050` `[[cont]]` removal were false and reverted; only `p0008` `(<i>In press.</i>)` was kept.
- **Stage 3 Judge crop audit:** All 18 judged spots inspected on crops: 3 false Flash/judge overrides from chipped/ink-filled type (`p0151` `honer`→`honor`, `p0155` `tiil`→`till`, `p0173` `nctice`→`notice`) restored to Pro’s correct reading; 4 confirmed printed typos marked `[[corr]]` (`p0069` `made of[[corr ,|.]]”`, `p0091` `[[corr sèe|see]]`, `p0234` `on the spot[[corr ,|.]]`, `p0341` `associations[[corr ,|.]] He`).
- **Stage 4 observe-list, punctuation, & HTML audit:** All `preflight.py` observe items checked on magnified scan crops: `keep_hyphens` set to `["p0183", "p0300"]` (`thirty-four`, `church-going`); `p0008` ad table ditto marks updated from `“` to `”` (clears all 5 `spacing` flags, 0 waivers); 12 more crop-verified printer’s errors marked `[[corr]]` (`p0009` `LIFE,[[corr ’|”]]—`, `p0037` `deserted[[corr |.]]`, `p0133` `Dexterity[[corr .|,]]`, `p0135` `curtly[[corr ,|.]]`, `p0203` `[[corr Antartic|Antarctic]]`, `p0273` `conversation,[[corr ” and| “and]]`, `p0287` `[[corr remaiuing|remaining]]`, `p0288` `remain so[[corr ,|.]]`, `p0290` `<i>salons</i>[[corr |.]]`, `p0291` `money market[[corr |.]]`, `p0292` `[[corr |“]]But`, `p0306` `[[corr |“]]What` — 16 total `[[corr]]`). Staggered 5-dot rows on `p0333`/`p0334`/`p0338` (“mysterious little points”) preserved faithfully. `source.hidden_leaves` set to `[0]` so all IA `/page/nNNN` scan links match BookReader 0-based indices exactly (`p0009`→`n8`, `p0019`→`n18`, `p0341`→`n340`). Full-volume `worddiff.py` confirmed 0 dropped lines/words across 48,359 reading words (49,551 total page-file words; only 3 expected flags: omitted drop-head on `p0019`, `_djvu.txt` blur noise on verified `p0323`, and rear library slip after `p0341`). Title page, copyright, dedication, verse (`p0170`), blockquotes (`p0172`, `p0182`, `p0203`–`p0204`), financial table (`p0223`), blurred opening (`p0322`–`p0323`), and rendered HTML preview visually checked.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-27 | Gemini Pro (`gemini-4-neon-high`) | 334 (`p0008`–`p0341`) | 334/334 direct Pro draft across 14 batches, 0 recitation blocks, `normalize.py` changed 123 files |
| Second pass | 2026-12-27 | Gemini Flash (`gemini-3.8-flash-tiered`) | 334 (`p0008`–`p0341`) | 37 corrections applied, 0 skipped (19 markup, 9 words, 9 punctuation); 17/18 unjudged Flash markup/`[[cont]]` edits reverted after crop inspection |
| Blind judge | 2026-12-27 | Gemini Pro (`gemini-4-neon-high`) | 18 (18 spots) | 14 draft / 4 verified; all 18 spots crop-audited: 3 chipped-type false overrides restored, 4 printed typos marked `[[corr]]` |
| Preflight & spot-reads | 2026-12-27 | Gemini Pro (main) | 334 (48,359 reading words) | `worddiff.py` 0 dropped words; 16 total `[[corr]]`; 0 waivers; `epubcheck` 0 errors/warnings; LibreOffice ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-27 | `preflight PASS: henry-powers-kimball v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 2, contents 36, serial-commas 1 — tools@c7e49c57e 2026-12-27` | — | Verified by `@verifier`; published as book #327; carousel `--kind title` |

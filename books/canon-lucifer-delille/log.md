# Canon Lucifer — John Douglas Delille (1887)

IA: `canonlucifernove00deli` (Fisher - University of Toronto; 378 leaves, 360 ppi).
Eligibility: original English novel published in 1887 (London: Ward and Downey; Second edition, copyright 1887); complete 360 ppi University of Toronto scan with `_jp2.zip`.

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, `worddiff.py` verified, HTML preview inspected) | Next step: READY TO PUBLISH (awaiting `@coordinator`)

## Page map
- `p0000`: colour card (`addToAccessFormats="false"`, `hidden_leaves`)
- `p0001`: pictorial front cover (`CANON LUCIFER / BY / JOHN DOUGLAS DELILLE / WARD AND DOWNEY, LONDON.`) — cropped in colour to `images/cover.jpg`
- `p0002`–`p0004`: front advertisements (Rowland’s Macassar Oil, Ward & Downey’s Cheap Novels, Ward & Downey’s New Books)
- `p0005`: half-title (`CANON LUCIFER.` with handwritten reader note; not included in final `pages/` because its verso `p0006` is a commercial advertisement)
- `p0006`: advertisement (Beetham’s Glycerine and Cucumber)
- `p0007`: title page (`CANON LUCIFER / A Novel on an English Social Aspect / BY / JOHN DOUGLAS DELILLE / ... / SECOND EDITION. / London: WARD AND DOWNEY, 12, YORK STREET, COVENT GARDEN. [All rights reserved.]`)
- `p0008`: copyright notice (`Entered at Washington, according to Act of Congress, in the year 1887. All rights reserved.`)
- `p0009`: dedication (to Sir Morell Mackenzie, M.D., signed J. D. D.)
- `p0010`: blank (`[[blank]]`)
- `p0011`: Preface (signed J. D. D.)
- `p0012`: blank (`[[blank]]`)
- `p0013`–`p0015`: Contents (pp. [ix]–xi; Chapters I–XXVII, pp. 1–334)
- `p0016`: blank (`[[blank]]`)
- `p0017`–`p0370`: novel text, pp. [1]–354 (Chapters I–XXVII; Ch. I–IV end `END OF PROLOGUE.` on p. 40 / `p0056`; Ch. XXVII ends `THE END.` on p. 354 / `p0370`)
- `p0371`: printer’s imprint (`LONDON: GILBERT AND RIVINGTON, LIMITED, ST. JOHN’S HOUSE, CLERKENWELL ROAD, E.C.`)
- `p0372`: blank
- `p0373`–`p0375`: rear publisher’s advertisements
- `p0376`: pictorial/ad rear cover (Dr. Rooke’s English Medicines)
- `p0377`: colour card (`addToAccessFormats="false"`, `hidden_leaves`)

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), 16 full-size leaves (`p0001`, `p0005`, `p0007`, `p0008`, `p0009`, `p0011`, `p0013`, `p0014`, `p0015`, `p0017`, `p0056`, `p0121`, `p0186`, `p0243`, `p0370`, `p0371`), `_scandata.xml` (0 `Delete` leaves, 0 numeric gaps across pp. 2–359, only leaves 0 and 377 marked `addToAccessFormats="false"`), and a PIL pixel-extent height scan across all 378 leaves (widths 1102–1200, height 1800, 0 torn/short/clipped pages; all short-span leaves are normal blank versos, chapter ends, or colophon) checked 2026-12-20; problems: none (minor paper crease at top of `p0186` / p. 170 is fully legible).

## Decisions
- `images/cover.jpg`: cropped from full-colour pictorial front cover (`p0001`, box `0.01,0.002,0.985,0.992`, 634×1000 px, visually verified). No interior illustrations or ornaments.
- Drive cache: 15 zip parts (`pages-001.zip`–`pages-015.zip`) uploaded to per-book subfolder `15KewZR57OrIywI12ZBGIRxY-vNf-CP6M`.
- Final `pages/` span: `p0007`–`p0371` (365 leaves: 362 non-blank + 3 blank versos `p0010`, `p0012`, `p0016`); `p0005` (half-title) was dropped so `p0006` (Beetham’s Glycerine and Cucumber advertisement) stays cleanly outside the transcribed leaf span.
- Unjudged Flash edits + judge report verified on magnified scan crops (`crop_spot.py`):
  - Kept Flash edits on `p0026` (`Two evenings` roman), `p0043` (`Poverty or Priesthood?` roman), and `p0270` (`<i>and you answer`).
  - Reverted erroneous Flash edits on `p0041` (`write` roman under paper crease), `p0131` & `p0132` (`<i>croupier’s</i>` italic `’s`), `p0287` (`<i>? quien sabe</i>`), `p0314` (`(with vixenish indignation)` roman), `p0351` (restored `[[cont]]` on flush-left continuation), and `p0160` (judge `medium` spot: scan prints `“Ther’`, not `“‘Ther’`).
- Structural & typography fixes: removed drop-head running title `CANON LUCIFER.` on `p0017`; removed erroneous `[[cont]]` on `p0207` (follows prose interruption on `p0206`); trimmed trailing space on `p0350`; added `keep_hyphens: ["p0244"]` (`public-houses`, matching `public-house` on `p0181` & `p0228`); kept `Chateau d’If` (`p0128`) and `do It` (`p0238`) as printed after crop checks.
- Confirmed printer’s errors marked `[[corr printed|corrected]]` (6 total, all verified on magnified scan crops): `p0017` `[[corr eccleisastic|ecclesiastic]]`, `p0245` `[[corr ’|”]]`, `p0300` `[[corr ’|”]]`, `p0312` `[[corr briskly,”|briskly,]]`, `p0336` `[[corr stoue|stone]]`, `p0362` `[[corr ‘|“]]`.
- `worddiff.py` against IA `_djvu.txt` confirmed 0 dropped lines/paragraphs across all 354 text pages.
- HTML preview (`build_site.build_book`) inspected: 31 HTML files (`index.html` + 30 reading divisions: Title Page, Dedication, Preface, Chapters I–XXVII); uniform chapter titles, clean cover and IA page links.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, scan check, Drive cache, crops, draft prep) | 2026-12-20 | book-canon | p0000–p0377 (draft 5,7-9,11,13-15,17-371) | Clean 360 ppi Fisher/Toronto scan; 0 defects; 15 Drive parts; 15 draft batches |
| Stage 2 (Pro draft check, normalize, verify prep) | 2026-12-20 | pro + book-canon | 5,7-9,11,13-15,17-371 (363 leaves) | 363/363 complete, 0 missing, 0 refused; 209 normalized; 15 Flash verify batches prepared |
| Stage 3 (Flash verify + blind Pro judge) | 2026-12-20 | flash + pro | 363 leaves | 15 Flash corrections applied, 0 skipped; 6 spots judged (`verified: 6`, 1 medium reverted on crop); 9 unjudged Flash edits checked on crops (3 kept, 6 reverted) |
| Stage 4 (preflight, worddiff, HTML preview) | 2026-12-20 | book-canon | p0007–p0371 (365 leaves, 362 non-blank) | 6 `[[corr]]` verified on crops; 0 `worddiff` drops; `preflight.py` PASS (0 to fix, 0 waived, epubcheck 0/0/0, ODT ok) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-20 | `preflight PASS: canon-lucifer-delille v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 7, verse-joins 1, accents 7, rare-forms 10, serial-commas 1, missing-stop 1 — tools@714432be5 2026-12-20` | — | Ready to publish |

# Dacre: A Novel — Lady Theresa Lewis (1834)

IA: `dacrenovel01lewi` (vol. 1, 318 leaves), `dacrenovel02lewi` (vol. 2, 368 leaves), `dacrenovel03lewi` (vol. 3, 368 leaves) — University of California, Los Angeles / California Digital Library, 400 ppi (1,054 leaves total).
Eligibility: re-checked 2026-12-26: original English silver-fork novel published 1834 (London: Longman, Rees, Orme, Brown, Green, & Longman, 3 vols.; title page states “Edited by the Countess of Morley”). Only BiblioLife/POD scan reprints found; no free digital reading edition on Gutenberg, Standard Ebooks, Wikisource, Faded Page, Celebration of Women Writers, or Penn OBP.

## Status
Stage reached: Preflight PASS (ready for publish) | Next step: Publish v1 via `integrator`

## Page map
- **Volume I (`dacrenovel01lewi`, offset 0, `p0000`–`p0317`):**
  - `p0000`–`p0006`: cover, barcode, UCLA bookplate, blanks, IA/Microsoft digitization notice, blank
  - `p0007`: Title page (Vol. I) — `titlepage`
  - `p0008`: blank verso
  - `p0009`–`p0306`: Body text, pp. [1]–298 (Chaps. I–XIV; `p0306` ends “END OF THE FIRST VOLUME.” + Spottiswoode imprint)
  - `p0307`–`p0317`: blanks, library slip, barcode, back cover, color/white cards
- **Volume II (`dacrenovel02lewi`, offset 1000, `p1000`–`p1367`):**
  - `p1000`–`p1006`: cover, bookplate, blanks, IA/Microsoft digitization notice, blank
  - `p1007`: Title page (Vol. II) — `front`, `reading: false`
  - `p1008`: blank verso
  - `p1009`–`p1356`: Body text, pp. [1]–348 (Chaps. I–XIX; `p1356` ends “END OF THE SECOND VOLUME.” + Spottiswoode imprint)
  - `p1357`–`p1367`: blanks, library slip, barcode, back cover, color/white cards
- **Volume III (`dacrenovel03lewi`, offset 2000, `p2000`–`p2367`):**
  - `p2000`–`p2006`: cover, bookplate, blanks, IA/Microsoft digitization notice, blank
  - `p2007`: Title page (Vol. III) — `front`, `reading: false`
  - `p2008`: blank verso
  - `p2009`–`p2355`: Body text, pp. [1]–347 (Chaps. I–XXII; `p2355` ends “THE END.”)
  - `p2356`: Colophon (“London: / Printed by A. Spottiswoode, / New-Street-Square.”) — `back`, `reading: false`
  - `p2357`–`p2367`: blanks, library slip, barcode, back cover, color/white cards

Scan check: all 27 contact sheets (`sheet-01.jpg`–`sheet-27.jpg`) and 17 full-size leaves inspected 2026-12-26; problems: none. Clean scans, zero missing/duplicated/clipped leaves, zero illustrations or plates. Pencil annotations (author attribution on title pages, call numbers, stamped accession numbers, pencil note at end of Vol. II) ignored as non-printed marginalia.

## Decisions
- Cover image: Vol. I title page (`p0007`, 592×1000), since the library cloth binding (`p0001`) has no readable title.
- Multi-volume single-book structure: Vol. I title page `p0007` opens the reading editions; Vol. II title page (`p1007`), Vol. III title page (`p2007`), and Vol. III colophon (`p2356`) are kept in JSON only (`reading: false`). Vols. I, II, and III appear as `part` divisions keeping each volume’s own chapter numbering underneath (55 chapters total).
- Drive cache: subfolder `dacre-lewis` (`1zbddjVsKtmyic852U1I37wWQF561XPWU`, 19 parts).
- All 10 Flash (`gemini-3.8-flash-tiered`) inline italic edits (`p0235`, `p0257`, `p1181`, `p1198`, `p1243`, `p2110`, `p2138`, `p2157`, `p2158`, `p2189`) were verified false against the scan and reverted.
- All 4 `[[cont]]` additions (`p0028`, `p1067`, `p2038`, `p2192`) were verified unindented/correct on scan crops.
- Confirmed `[[corr]]` printer’s errors (9): `p1024` `Mr..`→`Mr.`, `p1084` `strenthens`→`strengthens`, `p1096` `to to`→`to`, `p1167` `brighest`→`brightest`, `p1224` `’`→`”`, `p2058` `orthy`→`worthy`, `p2101` `friendshp`→`friendship`, `p2207` `an an`→`an`, `p2223` `spririt’s`→`spirit’s`.
- Removed non-standard `[[rule]]` on `p2007`/`p2009`, repeated drop-head `DACRE.` on `p0009`/`p1009`/`p2009`, and `[[colophon]]` on `p2356` (added `[[page ?]]`). Added `keep_hyphens: ["p1028"]` (`well-dressed`).
- `worddiff.py` across all 3 volumes vs IA `_djvu.txt`: Vol. I `djvu=42078 ours=41031 flagged=4`, Vol. II `djvu=51222 ours=50030 flagged=2`, Vol. III `djvu=50053 ours=48988 flagged=2` — 0 dropped lines/sentences (all flags are front/back UCLA library OCR noise).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-26 | `gemini-helium-medium` (Pro) | 997/997 | 40 batches, 2 helpers (`dacre-pro-1`, `dacre-pro-2`), 0 recitation blocks, 0 fallback |
| Verify | 2026-12-26 | `gemini-3.8-flash-tiered` (Flash) | 997/997 | 40 batches, 8 helpers (`dacre-ver-1`–`8`), 42 patches applied (11 punct, 16 markup, 15 words), 0 skipped |
| Judge | 2026-12-27 | `gemini-helium-medium` (Pro) | 25/25 | 26 spots (`{'draft': 18, 'verified': 7, 'neither': 1}`), 19 report items reviewed |
| Preflight | 2026-12-27 | `preflight.py` | 997 | PASS (`0 to fix, 0 waived`), `epubcheck` 0/0/0, `odt: ok` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-27 | `preflight PASS: dacre-lewis v1 — 0 to fix, 0 waived; to look at: hyphen-joins 13, folios 4, quote-balance 9, accents 7, rare-forms 7, serial-commas 1, lowercase-after-stop 2 — tools@e687a7245 2026-12-27` | — | First publication. |

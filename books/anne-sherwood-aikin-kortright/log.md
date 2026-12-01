# Anne Sherwood: Or, The Social Institutions of England — Fanny Aikin-Kortright (1857)

IA: `annesherwoodorso01aiki`, `annesherwoodorso02aiki`, `annesherwoodorso03aiki` (University of Illinois Urbana-Champaign; 338 + 346 + 308 = 992 prepared leaves; 944 leaves in transcription range incl. 2 blank versos `p0008`, `p0014`).
Eligibility: re-checked 2026-12-01 — original 1857 English novel (London: Richard Bentley, 3 vols., anonymous on title page, dedication to Mrs. Beecher Stowe signed “Berkeley-Aikin”; Fanny Aikin-Kortright, 1821–1900). Complete UIUC scans with `_jp2.zip` for all 3 volumes; not in Project Gutenberg, Standard Ebooks, Wikisource (unlinked on author page), Faded Page, Celebration of Women Writers, VWWP, or Online Books Page (HathiTrust page images only); Open Library and web search show only 1857 editions and modern POD scan replicas (British Library Historical Print Editions, Forgotten Books, Kessinger).

## Status
Stage reached: Published v1 (2026-12-01) | Next step: —

## Page map
- **Volume I (`annesherwoodorso01aiki`, `p0000`–`p0337`, 338 leaves, 300 ppi):**
  - `p0000` dark frame · `p0001` blind-stamped dark cloth cover (untitled) · `p0002`–`p0004` UIUC bookplate and flyleaves with manuscript ownership/catalog notes
  - `p0005`–`p0006` Title page (`VOL. I.`, 3 epigraphs, Bentley 1857) and printer verso (`SAVILL AND EDWARDS`)
  - `p0007`–`p0008` Dedication (`TO MRS. BEECHER STOWE.`, signed `BERKELEY-AIKIN.`) and blank verso
  - `p0009`–`p0014` Preface (pp. `[v]`–`ix`, dated `CHELSEA, 1857.`) and blank verso (no printed Table of Contents)
  - `p0015`–`p0317` Body pp. `[1]`–`303` (Ch. I–XIX)
  - `p0318`–`p0319` Blurry hand-turning duplicate retakes of pp. 302–303 (`Delete` in scandata) — excluded
  - `p0320`–`p0328` Body pp. `304`–`312` (Ch. XIX–XX, ends `END OF VOL. I.`)
  - `p0329`–`p0337` Blank rear flyleaves, back cover, targets (no publisher ads)
- **Volume II (`annesherwoodorso02aiki`, `p1000`–`p1345`, 346 leaves, 500 ppi):**
  - `p1000`–`p1004` Dark frame, untitled cover, UIUC bookplate, blank flyleaves
  - `p1005`–`p1006` Vol. II title page and printer verso
  - `p1007`–`p1336` Body pp. `[1]`–`330` (Ch. I–XXIV, ends `END OF VOL. II.`)
  - `p1337`–`p1345` Blank verso, rear flyleaves, back cover, targets (no publisher ads)
- **Volume III (`annesherwoodorso03aiki`, `p2000`–`p2307`, 308 leaves, 300 ppi):**
  - `p2000`–`p2006` Dark frame, untitled cover, UIUC bookplate, date-due slip, blank flyleaves (no half-title)
  - `p2007`–`p2008` Vol. III title page and printer verso
  - `p2009`–`p2295` Body pp. `[1]`–`287` (Ch. I–XXII, ends `THE END.`)
  - `p2296` Printer colophon verso (`SAVILL AND EDWARDS`)
  - `p2297`–`p2307` Blank rear flyleaves, barcode pastedown, back cover, targets (no publisher ads)

Scan check: all 25 contact sheets (`sheet-01.jpg`–`sheet-25.jpg`) and 35+ full-size leaves checked 2026-12-01; problems: none (sole internal `Delete` pair `p0318`–`p0319` confirmed as blurry duplicate retakes of clean pp. 302–303 on `p0316`–`p0317`). Zero illustrations, vignettes, or ornaments.

## Decisions
- Cover image: Volume I’s title page (`p0005`, full-colour extraction) because the cloth cover (`p0001`) is untitled blind-stamped black cloth.
- Chapter openings use an ordinary full capital followed by small caps on the first word (no drop caps).
- `p0318`–`p0319` (blurry duplicate retakes of Vol. I pp. 302–303) excluded from `--pages` range and listed in `source.items[0].hidden_leaves`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, inspect, Drive, cover) | 2026-12-01 | pro (2 subagents) | 992 leaves / 25 sheets | All 25 contact sheets verified clean; 944 leaves selected (`p0005`–`p0317`, `p0320`–`p0328`, `p1005`–`p1336`, `p2007`–`p2296`) |
| Stage 2 (draft) | 2026-12-01 | pro (38 subagents) | 944/944 leaves | 0 recitation blocks, 0 fallback pages; `normalize.py` adjusted 134 files |
| Stage 3 (verify + judge) | 2026-12-01 | flash (38) + pro (judge) | 944 leaves; 10 spots / 8 pp. | 16 Flash corrections (0 skipped); judge 4 draft / 6 verified; 2× crop checks overturned 4 judge picks (`p1005`, `p1006`, `p1241`, `p1331`) + `p2008` colophon; restored `[[cont]]` on `p0177`, confirmed `p2290` |
| Stage 4 (worddiff + preflight) | 2026-12-01 | pro (2 spot-checkers) | 171,797 words | `worddiff.py` caught and restored 1 dropped bottom line on `p1187` (Vol. II p. 181), 0 other drops; fixed stanza break `p1235`; fixed 2 italic accents (`p1107` `déjeúner`, `p1212` `boná`); marked 26 unmistakable printer’s errors `[[corr]]`; added 6 `keep_hyphens` |
| Stage 5 (blind audit) | 2026-12-01 | pro (fresh auditor) | 6 random pp. (`p0320`, `p1185`, `p1272`, `p2170`, `p2181`, `p2268`) | `30/30` recall (100%), `2` candidates (`p1185` heading case & blind verse break: both non-errors), `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-01 | `preflight PASS: anne-sherwood-aikin-kortright v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, folios 2, quote-balance 17, accents 17, rare-forms 21, serial-commas 4, missing-stop 3, lowercase-after-stop 1, catchwords 3 — tools@d3ab2b92 2026-12-01` | `30/30` (100%, 6 pp., 0 real errors) | First publication (944 leaves, 3 vols. combined into 72 reading divisions, 26 `[[corr]]` marks, 0 fallback pages) |

# Maids of Honour: A Tale of the Court of George I — Robert Folkestone Williams (1845)

IA: `maidsofhonourtal01will` (Vol. I, UIUC; 326 leaves), `maidsofhonourtal02will` (Vol. II, UIUC; 342 leaves), `maidshonouratal03willgoog` (Vol. III, Princeton University / Google; 335 leaves). Total: 1,003 leaves (957 text leaves).
Note: UIUC Vol. III (`maidsofhonourtal03will`) was found during Stage 1 visual inspection to be missing opening pp. 2–3 (`p2009` = p. [1], `p2010` = p. 4) and was replaced with the complete 600 ppi `_jp2.zip` Princeton University scan (`maidshonouratal03willgoog`) of the same 1845 London Henry Colburn / Schulze & Co. first edition.
Eligibility: re-checked 2026-12-23 in `data/queue.json` (1845 London first edition, original English historical novel, no free digital reading edition, no post-1914 reset print edition, author d. 1872).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, 0 to fix, 0 waived; `worddiff` 0 dropped words/lines across all 3 volumes) | Next step: Publication (`tools/publish.py maids-of-honour-williams` + `tools/carousel.py add maids-of-honour-williams --kind title`).

## Page map
- **Volume I (`maidsofhonourtal01will`, offset 0, 326 leaves `p0000`–`p0325`):**
  - `p0000` untitled dark cloth board · `p0001` inside cover (`823 W675ma v.1`) · `p0002` blank endpaper · `p0003` library due-date slip · `p0004` UIUC bookplate · `p0005` IA stamp · `p0006` blank recto w/ UIUC stamp
  - `p0007` Vol. I title page (`MAIDS OF HONOUR: A TALE OF THE COURT OF GEORGE I. ... IN THREE VOLS. VOL. I. LONDON: HENRY COLBURN, PUBLISHER; GREAT MARLBOROUGH STREET. 1845.`) · `p0008` printer imprint (`LONDON: Printed by Schulze and Co., 13, Poland Street.`)
  - `p0009`–`p0012` Dedication to Sir Edward Bulwer Lytton, Bart., signed `FRANK RANELAGH. London, March 24th, 1845.` (pp. [iii]–vi)
  - `p0013`–`p0313` Chapters I–XII (pp. [1]–301, ending `END OF VOL. I.` + printer imprint)
  - `p0314`–`p0319` blank endpapers · `p0320` back pastedown barcode · `p0321` back cover · `p0322`–`p0325` color/white cards
- **Volume II (`maidsofhonourtal02will`, offset 1000, 342 leaves `p1000`–`p1341`):**
  - `p1000` untitled dark cloth board · `p1001` inside cover · `p1002` bookplate · `p1003` due-date slip · `p1004` UIUC stamp · `p1005` blank · `p1006` IA stamp
  - `p1007` Vol. II title page (`IN THREE VOLS. VOL. II.`) · `p1008` printer imprint
  - `p1009`–`p1330` Chapters I–XII (pp. [1]–322, ending `END OF VOL. II.` + printer imprint)
  - `p1331`–`p1335` blank endpapers · `p1336` back pastedown barcode · `p1337` back cover · `p1338`–`p1341` color/white cards
- **Volume III (`maidshonouratal03willgoog`, offset 2000, 335 leaves `p2000`–`p2334`):**
  - `p2000` Google boilerplate · `p2001` board/barcode · `p2002` Princeton bookplate · `p2003`–`p2004` blank endpapers
  - `p2005` Vol. III title page (`IN THREE VOLS. VOL. III.`) · `p2006` printer imprint
  - `p2007`–`p2330` Chapters I–XII (pp. [1]–324, ending `THE END.` + printer imprint)
  - `p2331` blank · `p2332`–`p2334` back barcode/due-date slip/endpaper

Scan check: all contact sheets (17 for Vols. I–II + 9 for replacement Vol. III), 15+ full-size leaves across all 3 volumes, and PIL pixel-extent height scans checked 2026-12-24; problems: none (after replacing UIUC Vol. III with Princeton Vol. III).

## Decisions
- Substituted `maidshonouratal03willgoog` (Princeton University, 600 ppi `_jp2.zip`) for UIUC `maidsofhonourtal03will`, which skipped opening pp. 2–3.
- Cover image `images/cover.jpg` (568×1000) cropped from full-size colour Vol. I title page (`p0007`), as front boards are untitled dark cloth.
- No illustrations or ornaments in any of the three volumes.
- Removed drop-head `MAIDS OF HONOUR.` above `# Chapter I.` on `p0013`, `p1009`, and `p2007`.
- Standardized all 36 chapter epigraph author attributions to uniform small-caps (`<sc>…</sc>`) matching the scans.
- Marked 19 scan-verified printer’s errors with `[[corr]]` (including `p0083` printed `CHAPTER V.` → `IV.`, `p0019` `had had`, `p0027` `news.`, `p0096` `dventures`, `p0178` `being.`, `p0179` stray `”`, `p0262` `sbould`, `p1026` `delighful`, `p1119` `usua lcordial` & `Sopny`, `p1127` `brighest`, `p1169` `sympsosia`, `p1210` `tyrany`, `p1276` `repectable`, `p1288` `or`, `p2027` `Lorship’s` & `sueh`, `p2046` `remarkble`, `p2204` `thé`, `p2246` `dénied`) and fixed 4 scan-verified transcription/markup items (`p0161` `salutation.`, removed bogus speck `[[fnref *]]` on `p1287`/`p1288`, removed verse `[[cont]]` at new stanza on `p1326`).
- Added `keep_hyphens` for `p0246` (`well-turned`) and `p1158` (`sylph-like`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-24 | Gemini Pro | 957 (`p0007-p0313,p1007-p1330,p2005-p2330`) | 39 batches; 957/957 complete, 0 missing, 0 recitation blocks; `normalize.py` updated 687 files |
| Verify | 2026-12-24 | Gemini Flash | 957 | 39 batches; 957/957 complete, 34 corrections applied, 0 skipped; `review.py`: 14 words, 16 markup, 4 punctuation, 0 outliers |
| Judge | 2026-12-24 | Gemini Pro (blind) | 18 spots on 18 pages | `{'verified': 15, 'draft': 3}`; all 6 `report.txt` items, `p2044` `[[cont]]`, and unjudged markup edits verified on scans |
| Worddiff | 2026-12-24 | `worddiff.py` | 186,469 words across 3 vols. | Vol. I `djvu=61174 ours=59143 flagged=13`, Vol. II `djvu=65846 ours=63558 flagged=16`, Vol. III `djvu=66510 ours=63768 flagged=17`; **0 dropped lines/sentences/words** (all flagged spans are library slips, Google boilerplate, or signatures/running heads) |
| Preflight | 2026-12-24 | `preflight.py` | 957 pages (43 divisions: 41 reading, 2 JSON-only) | `preflight PASS: maids-of-honour-williams v1 — 0 to fix, 0 waived; to look at: hyphen-joins 15, folios 2, verse-joins 4, accents 5, rare-forms 8, serial-commas 2 — tools@93f950965 2026-12-24` (`epubcheck` 0/0/0, LibreOffice ODT→PDF OK) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | `preflight PASS: maids-of-honour-williams v1 — 0 to fix, 0 waived; to look at: hyphen-joins 15, folios 2, verse-joins 4, accents 5, rare-forms 8, serial-commas 2 — tools@93f950965 2026-12-24` | — | Ready for first publication (3 volumes combined, 186,469 words) |
| 2 | 2026-12-30 | `preflight PASS: maids-of-honour-williams v2 — 0 to fix, 0 waived; to look at: hyphen-joins 15, folios 2, verse-joins 4, accents 5, rare-forms 7, serial-commas 2 — tools@03b611418 2026-12-30` | audit-029 | Moved italic comma inside <i> tag in ‘<i>countenance,</i>”’ on Vol. III p. 73 (p2079). |

# English Fashionables Abroad: A Novel — Mrs. C. D. Burdett (1827)

IA: `englishfashionab01burd` (vol. 1, 340 leaves), `englishfashionab02burd` (vol. 2, 366 leaves), `englishfashionab03burd` (vol. 3, 366 leaves); University of California (CDL) 400 ppi scans, 1,072 leaves total.
Eligibility: re-checked 2026-12-26: original English silver-fork novel published anonymously in 1827 (London: Henry Colburn, printed by A. J. Valpy, 3 vols.; pencilled attribution "By Mrs. C. D. Burdett" on all three title pages). Complete UC/CDL scans with `_jp2.zip` for all three volumes, zero scandata gaps, zero internal Delete leaves. Not in PG, Wikisource, Faded Page, Standard Ebooks, or post-1914 trade/scholarly print editions (only POD scan reprints). Published 1827 satisfies Rule 5.

## Status
Stage reached: Preflight PASS (ready to publish) | Next step: `integrator` publishes v1

## Page map
- **Volume I (`englishfashionab01burd`, offset 0, `p0000`–`p0339`, 340 leaves):**
  - `p0000` Delete (hidden) · `p0001` front cover/endpaper · `p0002` UCLA bookplate · `p0003` IA/Microsoft scan notice · `p0004` blank
  - `p0005` title page (`kind: "titlepage"`) · `p0006` printer imprint verso (A. J. Valpy)
  - `p0007`–`p0316` novel text, pp. 1–310 (Chap. I–VI)
  - `p0317`–`p0328` Notes to the First Volume, pp. 311–322 (`END OF VOLUME I.` + printer imprint on `p0328`)
  - `p0329`–`p0330` publisher’s advertisements (Popular Works Just Published by Henry Colburn)
  - `p0331` blank · `p0332` UCLA due-date slip · `p0333` barcode · `p0334` inside back cover · `p0335`–`p0339` Delete/color/white cards (hidden)
- **Volume II (`englishfashionab02burd`, offset 1000, `p1000`–`p1365`, 366 leaves):**
  - `p1000` Delete (hidden) · `p1001` front cover/endpaper · `p1002` UCLA bookplate · `p1003` IA/Microsoft scan notice · `p1004` blank
  - `p1005` half-title · `p1006` blank (hidden in `book.json`) · `p1007` title page · `p1008` printer imprint verso (`kind: "front", "reading": false`)
  - `p1009`–`p1353` novel text, pp. 1–345 (Chap. I–VI)
  - `p1354`–`p1356` Notes to the Second Volume, pp. 346–348 (`END OF VOLUME II.` + printer imprint on `p1356`)
  - `p1357` blank · `p1358` UCLA due-date slip · `p1359` barcode · `p1360` inside back cover · `p1361`–`p1365` Delete/color/white cards (hidden)
- **Volume III (`englishfashionab03burd`, offset 2000, `p2000`–`p2365`, 366 leaves):**
  - `p2000` Delete (hidden) · `p2001` front cover/endpaper · `p2002` UCLA bookplate · `p2003` IA/Microsoft scan notice · `p2004` blank
  - `p2005` half-title · `p2006` blank (hidden in `book.json`) · `p2007` title page · `p2008` printer imprint verso (`kind: "front", "reading": false`)
  - `p2009`–`p2348` novel text, pp. 1–340 (Chap. I–VI)
  - `p2349`–`p2354` Notes to the Third Volume, pp. 341–346 (`THE END.` + printer imprint on `p2354`)
  - `p2355`–`p2356` publisher’s advertisements
  - `p2357` blank · `p2358` UCLA due-date slip · `p2359` barcode · `p2360` inside back cover · `p2361`–`p2365` Delete/color/white cards (hidden)

Scan check: all 27 contact sheets (`sheet-01.jpg`–`sheet-27.jpg`), dimension/blank scan, and 12 full-size sample leaves (`p0005`, `p0006`, `p0007`, `p0311`, `p0328`, `p1007`, `p1009`, `p1356`, `p2007`, `p2009`, `p2354`) checked 2026-12-26; problems: minor folded corner top-right on `p0103` (marked `[[gap]]`) and ink smudge bottom of `p1218` (`[[supplied in va]]`). Zero missing, duplicated, clipped, or torn text leaves; no long `ſ` or catchwords.

## Decisions
- `images/cover.jpg` cropped from full-colour `p0005` (Vol. I title page, 590×1000), since the cover/endpaper (`p0001`) has no title.
- Author printed anonymously; pencilled attribution “By Mrs. C. D. Burdett” on all three title pages (not transcribed).
- Drive cache: subfolder `english-fashionables-abroad-burdett` (`1ZMu0bjft_PqQ1uOCE-937cKJyxwe4884`, 25 parts, 195.7 MB).
- Verified 37 unjudged Flash inline markup edits on crop strips: 32 reverted to Pro draft, 5 kept. Verified both `[[cont]]` removals (`p2217`, `p2289` — both correct).
- Checked 10 stray-accent flags from `preflight.py` (`beforè`, `óf`, `thé`, `pictúresque`, `loosé`, `onè`, `thè`, `êstate`, `havè`, `mè`) on scan crops: all 10 are genuine printed wrong-font accented sorts in the 1827 edition and preserved verbatim.
- `[[corr]]` count: 3 (`p1019` `suports`→`supports`, `p1022` `cne`→`one`, `p2284` `uukind`→`unkind`). Also fixed `p0208` `hcr`→`her`, `p1089` `auswered`→`answered`, `p2281` `Ecôd!`→`Ecòd!`, `p1095` `Fusaro!——The`→`Fusaro!—The`, and removed mid-page `[[cont]]` on `p1159`.
- `worddiff.py` across all 3 volumes: Vol. I `djvu=60088 ours=58373 flagged=4`, Vol. II `djvu=63323 ours=61403 flagged=4`, Vol. III `djvu=65259 ours=63129 flagged=2` — 0 dropped lines/sentences (all flags are bookplate/cover/running-header/due-date-slip noise).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-26 | `gemini-helium-medium` (Pro) | 1,028 | 14 helpers, 42 batches, **0 recitation blocks**; `normalize.py` changed 117 files |
| Verify | 2026-12-26/27 | `gemini-3.8-flash-tiered` (Flash) | 1,028 | 21 helpers, strict 5-page groups; 96 patches applied (43 markup, 37 words, 15 punct), 0 skipped |
| Judge | 2026-12-27 | `gemini-helium-medium` (Pro blind) | 45 (52 spots) | `{'verified': 35, 'draft': 15, 'neither': 2}`; 21 report items + 37 unjudged markup edits checked on scans |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-27 | `preflight PASS: english-fashionables-abroad-burdett v1 — 0 to fix, 0 waived; to look at: hyphen-joins 24, folios 3, quote-balance 5, verse-joins 2, accents 27, misprints 2, rare-forms 8, serial-commas 3, lowercase-after-stop 3, catchwords 1 — tools@996efb1e8 2026-12-27` | pending corpus audit | First publication (3 vols combined) |

# In Bonds: A Novel — Laura Preston (1867)

IA: `inbondsnovel00presrich` (University of California Libraries / Bancroft Library copy; 268 images, numbered `p0001`–`p0264` and `p0266`–`p0269`; `p0265` absent from archive).
Eligibility: re-checked 2026-12-16: complete 500 ppi IA scan with `_jp2.zip`; original English novel published in San Francisco by A. Roman & Company in 1867 under the pseudonym Laura Preston (Louise Palmer Heaven, b. 1846); no free digital reading edition elsewhere; no post-1914 trade or scholarly print edition; pre-1914 rule met.

## Status
Stage reached: Stage 4 complete (crops verified, worddiff clean, `preflight.py --skip-odt` 0 FAIL / epubcheck 0/0/0) | Next step: final full `preflight.py` (with LibreOffice ODT check) and publication by coordinator.

## Page map
- `p0001`: front cover (dark blind-stamped cloth, untitled)
- `p0002`: inside front cover with University of California / Bancroft Library bookplate
- `p0003`: dark endpaper
- `p0004`–`p0006`: blank flyleaves
- `p0007`: title page (`IN BONDS. / A NOVEL. / BY / LAURA PRESTON.` with Shakespeare epigraph, A. Roman & Company grizzly-bear publisher’s device `p0007-1.jpg`, San Francisco & New York 1867 imprint; pencil library note `pseud / Mrs Louise (Palmer) Heaven 1846-` omitted)
- `p0008`: copyright notice (1867, A. Roman & Co., Northern District of California) and printer imprint (`EDWARD BOSQUI & CO., PRINTERS, 517 Clay Street.`)
- `p0009`: dedication (`To Walter William Palmer, Esq., of San Francisco`, dated `SAN FRANCISCO, April, 1867.`)
- `p0010`: blank verso of dedication
- `p0011`–`p0253`: novel text, printed pp. [5]–247 (243 pages, `printed_page = leaf - 6`), 43 chapters numbered I–XLI, XLIII–XLIV (`CHAPTER XLII.` skipped in print; `CHAPTER XLIV. / CONCLUSION.` begins on `p0249` = p. 243 and ends mid-right-column on `p0253` = p. 247). Set in two columns throughout, with running header *In Bonds.* and outer corner folios. No printed table of contents; no body illustrations.
- `p0254`: blank verso of p. 247
- `p0255`–`p0258`: 4 pages of San Francisco commercial advertisements (Electro-Silicon / Wm. H. Keith & Co. with facsimile signature `p0255-1.jpg`; Steinway & Sons / M. Gray; Mrs. C. Cook Hair Jewelry with brooch engraving `p0257-1.jpg`; Grover & Baker’s Sewing Machines / R. G. Brown) — JSON only (`reading: false`)
- `p0259`–`p0261`: blank back flyleaves
- `p0262`–`p0264`: dark endpapers and back cover
- `p0266`–`p0269`: calibration / colour target cards

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), full-corpus dimension & ink-extent check, and 14 full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0011`, `p0012`, `p0052`, `p0105`, `p0155`, `p0200`, `p0249`, `p0253`, `p0255`, `p0258`) checked 2026-12-17; problems: none. Continuous printed pagination pp. [5]–247 with zero missing, duplicated, clipped, or obscured text leaves.

## Decisions
- Front cover (`p0001`) has no readable title (plain blind-stamped cloth), so `images/cover.jpg` is taken from the full-colour title page (`p0007`).
- Title-page publisher’s device cropped as `images/p0007-1.jpg` (`ornaments: ["p0007-1"]`); JSON-only ad graphics cropped as `images/p0255-1.jpg` and `images/p0257-1.jpg` and verified with `view_file`.
- Removed repeated drop-head book title `[[center]] IN BONDS.` above `# Chapter I.` on `p0011.txt`.
- Kept `keep_hyphens: ["p0079"]` (`sign-board`).
- Kept printed chapter numbering (Chapter XLIII directly after Chapter XLI on `p0245`), printed `‘Adelé.’` (`p0188`) vs `Adele` (`p0242`), dialect spellings (`convulutions`, `deadful`, `tort`, etc.), reverential `He`/`His`, `Alf.`/`Will.` abbreviations, and `p0021`→`p0022` single 8-line stanza `[[cont]]`.
- Stage 4 magnified-crop verification: reverted 2 erroneous Flash italic edits (`p0040` `afraid!`, `p0059` `March 22d, 1859.`), confirmed 2 valid Flash italic edits (`p0090` `<i>name</i>`, `p0134` `<i>Johnson.</i>`), restored missing word `there` on `p0049` (`many there that feared`), removed ink-speck period on `p0148` (`and lighting`), and confirmed all **17 `[[corr printed|corrected]]`** printer’s errors (`p0057` `suprised`, `p0066` `mad?”` & `also?”`, `p0078` `a a`, `p0086` `a a`, `p0087` `place.`, `p0095` `leading ing`, `p0125` `“Think, now, think.’`, `p0150` `glorius`, `p0165` `carriage.”`, `p0173` `disguise.”`, `p0180` `death?”`, `p0200` `shooks`, `p0219` `diference`, `p0222` `he.”`, `p0233` `lonly` & `ot`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, QA, Drive cache, crops, batch prep) | 2026-12-17 | — | p0001–p0269 (268 imgs) | PASS; Drive folder `10MeQuk-auRmPPBZkUe1INrGzeMop9ZJV` (11 zip parts); 11 draft batches (`p0007-p0258`) |
| Stage 2–3 (Pro draft, Flash verify, blind Pro judge) | 2026-12-17 | Pro + Flash | p0007–p0258 (252 pp.) | 252/252 pages; Flash applied 11 edits (0 skipped); blind judge settled 7 spots |
| Stage 4 (worddiff, crop audit, book.json, HTML check, preflight --skip-odt) | 2026-12-17 | — | p0007–p0258 | worddiff 0 flagged (`ours=132750`); 17 `[[corr]]` crop-confirmed; `preflight --skip-odt` 0 FAIL, epubcheck 0/0/0 |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

| 1 | 2026-12-17 | `preflight PASS: in-bonds-preston v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 41, verse-joins 1, accents 1, rare-forms 17, serial-commas 1, missing-stop 10, lowercase-after-stop 6, catchwords 2 — tools@3bd3284da 2026-12-17` | corpus audit cadence | First publication (201st novel). |

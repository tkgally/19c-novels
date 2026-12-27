# That Girl from Texas: A Novel — Jeannette H. Walworth (1888)

IA: `thatgirlfromtexa00walw` (The Library of Congress; 274 leaves, 300 ppi).
Eligibility: re-checked 2026-12-27 (vetted 2026-12-26 in `data/queue.json`): original English novel published in 1888 by Belford, Clarke & Co. (Chicago, New York, and San Francisco; 1 vol., 256 pp.); complete 300 ppi Library of Congress scan with `_jp2.zip` and zero missing/damaged text leaves; no free digital reading edition elsewhere; no post-1914 print edition; pre-1914 publication satisfies Rule 5.

## Status
Stage reached: Published v1 (book #325) | Next step: complete

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (plain library rebinding, no title)
- `p0002`–`p0006`: blank endpapers / flyleaves
- `p0007`: original illustrated front paper wrapper bound in, clipped along left edge (not usable as cover; skipped)
- `p0008`: verso of original front paper wrapper (“Books Most Read” publisher’s ad), clipped along right edge (skipped)
- `p0009`: half-title (“THAT / GIRL FROM TEXAS.”)
- `p0010`: blank
- `p0011`: title page (“THAT / GIRL FROM TEXAS / A Novel / BY / JEANNETTE H. WALWORTH … BELFORD, CLARKE & CO.”) — cropped for `images/cover.jpg` (recommended carousel `--kind title`)
- `p0012`: copyright verso (“COPYRIGHT, 1888, BY BELFORD, CLARKE & CO.”; printer imprint “E. B. SHELDON & Co., Electrotypers and Printers, New Haven, Conn.”)
- `p0013`: dedication (“TO MISS ESTELLE CLAYTON …”)
- `p0014`: blank
- `p0015`: contents (Chapters I–XXVI, pp. 9–254)
- `p0016`: blank
- `p0017`–`p0264`: novel text, continuous printed pages 9–256 (Chapters I–XXVI; ends “THE END.” on `p0264` / p. 256)
- `p0265`–`p0266`: back publisher’s advertisements (“BELFORD’S MAGAZINE”)
- `p0267`–`p0271`: blank endpapers / flyleaves
- `p0272`: back cover (plain library rebinding with barcode)
- `p0273`: colour card (`hidden_leaves`)

Transcription range: `p0009`–`p0266` (258 leaves: 3 blank interior versos `p0010`, `p0014`, `p0016`; 255 printed leaves).
Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), automated dimension/ink-extent scan across all 255 body leaves, and 15 full-size leaves (`p0007`, `p0008`, `p0009`, `p0011`, `p0012`, `p0013`, `p0015`, `p0017`, `p0060`, `p0110`, `p0160`, `p0210`, `p0264`, `p0265`, `p0266`) checked 2026-12-27; problems: none in book block (`p0009`–`p0266` crisp, complete, continuous folios 9–256, zero torn/missing/clipped text leaves; no interior illustrations or ornaments).

## Decisions
- Outer library cloth cover (`p0001`) has no title and bound-in paper wrapper (`p0007`) is clipped on the left edge, so Volume title page `p0011` is used for `images/cover.jpg` (recommended carousel `--kind title`).
- Clipped outer front wrapper (`p0007`–`p0008`) omitted from transcription; transcription begins at half-title `p0009` and runs through back advertisements `p0266` (`p0009`–`p0266`, 258 leaves; 31 divisions, 65,716 reading words / 66,434 total words).
- Author dates: Jeannette Ritchie Hadermann Walworth (1837–1918 per Library of Congress / IA authority; some biographical sources give Feb. 22, 1835).
- Recitation fallback: `p0264` hit an automated recitation filter on direct Pro drafting (`batch-11` fast-bailed before `p0265`–`p0266`); all 3 pages (`p0264`–`p0266`) were completed cleanly via `tools/ocr_fallback.py` (Tesseract + Gemini Pro JSONL corrections, 0 skipped patches).
- Unjudged Flash edits: every unjudged Flash edit (`p0137` `[[cont]]` removal, 8 inline markup edits, plus `p0035`, `p0092`, `p0096`, `p0265`, `p0266`) was checked on scan crops; 10 false Flash edits were reverted (`p0043` `accelerando`, `p0088` `class`, `p0092` `anyone`, `p0096` `someone`, `p0115` `you`, `p0137` `[[cont]]`, `p0147` `is`, `p0262` `M<sc>y</sc>`, `p0265` `[[center]]`, `p0266` `<i>CHICAGO…</i>`), while 3 confirmed Flash fixes were kept (`p0035` paragraph break, `p0110` `<i>saw</i>,`, `p0265` roman parens in `<i>Syracuse</i> (<i>N. Y.</i>) <i>Herald.</i>`).
- Judge + crop spot checks: blind Pro judge settled 31 spots on 27 pages (`27 draft / 4 verified`); magnified crop inspection caught 4 false judge/Flash readings (`p0233` ink speck in `kindness of`, `p0265` uninked type in `Bellamy’s` and `from`, `p0266` paper speck in `July 16`) and 4 bottom-line press-bounce period echoes (`p0012` `Conn.`, `p0070` `pleasure.`, `p0133` `slumber.`, `p0136` `juncture.`).
- Printer’s errors (`[[corr]]`): 15 crop-confirmed unmistakable printer’s errors marked (`p0027`, `p0043`, `p0056`, `p0064`, `p0106`, `p0121`, `p0133`, `p0172`, `p0178`, `p0184`, `p0207`, `p0226`, `p0240`, `p0260`, `p0263`). Dialect (`forbearin’` `p0024`), valid words (`retied` `p0200`), and unaccented `portiere` (`p0030`) left faithfully as printed.
- Page-break hyphens: `keep_hyphens` set to `["p0094", "p0106", "p0158"]` (`lace-trimmed`, `steel-gray`, `pearl-gray`); drop-head title removed above `# Chapter I.` on `p0017`.
- Completeness: full-volume `worddiff.py` against `thatgirlfromtexa00walw_djvu.txt` confirmed 0 dropped body lines or sentences (all 62 flagged chunks are running heads, skipped front wrapper, or 2-column ad reading order on `p0266`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-27 | Gemini Pro (`gemini-4-neon-high`) | 255 (`p0009`–`p0263`) | Direct Pro batches 1–11; 0 blocks on batches 1–10; `p0264` blocked in batch 11 |
| Draft fallback | 2026-12-27 | Tesseract + Gemini Pro (`gemini-4-neon-high`) | 3 (`p0264`–`p0266`) | `ocr_fallback.py` JSONL corrections, 0 skipped patches; `check-draft` 258/258; `normalize.py` changed 61 files |
| Second pass | 2026-12-27 | Gemini Flash (`gemini-3.8-flash-tiered`) | 258 (`p0009`–`p0266`) | 44 corrections applied (`14 words / 17 punct / 13 markup`), 0 skipped; 10 false unjudged edits reverted against scan crops |
| Blind judge | 2026-12-27 | Gemini Pro (`gemini-4-neon-high`) | 27 (31 spots) | `27 draft / 4 verified`; all 29 `report.txt` items + 2 high-conf verified items checked on crops; 15 `[[corr]]` marked |
| Preflight & worddiff | 2026-12-27 | `preflight.py` + `worddiff.py` | 258 | `PASS` (`0 to fix, 0 waived`); `epubcheck` 0/0/0; LibreOffice ODT OK; 0 dropped body lines in `_djvu.txt` worddiff |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-27 | `preflight PASS: that-girl-from-texas-walworth v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, accents 2, rare-forms 2, serial-commas 3 — tools@e6727a946 2026-12-27` | — | Verified by `@verifier`; published as book #325; carousel `--kind title` |

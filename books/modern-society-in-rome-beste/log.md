# Modern Society in Rome: A Novel — J. Richard Beste (1856)

IA: `modernsocietyinr00best` (Vol. I, 378 leaves, `WOLFF 473 v.1`), `modernsocietyinr00best_0` (Vol. II, 350 leaves, `WOLFF 473 v.2`), `modernsocietyinr00best_1` (Vol. III, 318 leaves, `WOLFF 473 v.3`). Contributor: Harry Ransom Center, University of Texas at Austin. Total: 1,046 leaves.
Eligibility: verified pre-1914 English novel (1856), 3 complete volumes on IA with `_jp2.zip` archives (360 ppi).

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: `@coordinator` publish (`tools/publish.py modern-society-in-rome-beste`).

## Page map
Volume I (`modernsocietyinr00best`, offset 0, `hidden_leaves: [0, 377]` strictly from `_scandata.xml` `addToAccessFormats="false"`):
- `p0000`: colour card (hidden)
- `p0001`: front cover (untitled blind-stamped blue cloth)
- `p0002`–`p0003`: front endpapers
- `p0004`: blank / IA digitization notice
- `p0005`: title page (VOL. I.)
- `p0006`: title verso (reservation of translation rights; printer `T. RICHARDS, 37, GREAT QUEEN STREET.`)
- `p0007`–`p0012`: Preface (printed pp. [i]–vi; footnote on `p0011`; Postscript on `p0012` explaining title change from *Coming Out*)
- `p0013`–`p0371`: text, Ch. I–XIV (printed pp. [1]–359; ends `END OF VOL. I.` + printer colophon)
- `p0372`–`p0373`: blank leaves
- `p0374`–`p0375`: rear endpapers
- `p0376`: back cover
- `p0377`: colour card (hidden)

Volume II (`modernsocietyinr00best_0`, offset 1000, `hidden_leaves: [0, 349]` strictly from `_scandata.xml` `addToAccessFormats="false"`):
- `p1000`: colour card (hidden)
- `p1001`: front cover
- `p1002`–`p1003`: front endpapers
- `p1004`: blank
- `p1005`: half-title (`MODERN SOCIETY IN ROME.`)
- `p1006`: blank verso (IA digitization notice stamp only; `[[page ?]]` + `[[blank]]`)
- `p1007`: title page (VOL. II.)
- `p1008`: title verso (reservation of translation rights; printer)
- `p1009`–`p1342`: text, Ch. I–XVI (printed pp. [1]–334; ends `END OF VOL. II.` + printer colophon)
- `p1343`–`p1345`: blank leaves
- `p1346`–`p1347`: rear endpapers
- `p1348`: back cover
- `p1349`: colour card (hidden)

Volume III (`modernsocietyinr00best_1`, offset 2000, `hidden_leaves: [0, 317]` strictly from `_scandata.xml` `addToAccessFormats="false"`):
- `p2000`: colour card (hidden)
- `p2001`: front cover
- `p2002`–`p2003`: front endpapers
- `p2004`: blank
- `p2005`: half-title (`MODERN SOCIETY IN ROME.`)
- `p2006`: blank verso (IA digitization notice stamp only; `[[page ?]]` + `[[blank]]`)
- `p2007`: title page (VOL. III.)
- `p2008`: title verso (reservation of translation rights; printer)
- `p2009`–`p2307`: text, Ch. I–XIV + `THE FUTURE OF ITALY.` (printed pp. [1]–299; ends `THE END.`)
- `p2308`: printer colophon (`T. RICHARDS, PRINTER, GREAT QUEEN STREET.`)
- `p2309`–`p2312`: publisher’s advertisement for *The Wabash* (4 pp., unnumbered; JSON only)
- `p2313`: blank
- `p2314`–`p2315`: rear endpapers
- `p2316`: back cover
- `p2317`: colour card (hidden)

Scan check: all 27 contact sheets (`sheet-01.jpg`–`sheet-27.jpg`) and 23 full-size leaves inspected 2026-12-31. Image-dimension/aspect scan across all 1,046 leaves confirmed median `1025×1800` with only the 6 hidden outer colour cards at `1200×1800`. Continuous printed pagination verified in `_scandata.xml` and on contact sheets across all 3 volumes (Vol. I `p0014`–`p0371` = pp. 2–359; Vol. II `p1010`–`p1342` = pp. 2–334; Vol. III `p2010`–`p2307` = pp. 2–299). Problems: none.

## Observations
- Title change note: the Preface Postscript (`p0012`) explains that while the work was in press, the author learned Miss Porter had already published a novel titled *Coming Out*, so he changed the title page to *Modern Society in Rome*, leaving the running heads and drop-head titles as `COMING OUT: OR THE SIEGE OF ROME.`
- Title-page epigraph variant: Vol. I reads “one was liable to be killed in it”; Vol. II and Vol. III read “one was likely to be killed in it”.
- Volume III, Chapter VIII (`p2193`, p. 185) is misprinted `CHAPTER VII.` in the original; marked `[[corr VII|VIII]]` and noted in `notes_on_text`.
- Volume III, p. 288 (`p2296`), prints an unreferenced `*` footnote on the Lord Chancellor; attached `[[fnref *]]` to `Lord ——,` and noted in `notes_on_text`.
- No catchwords, no long `ſ`, no plates or inline illustrations. Simple tapered rule ornaments above chapter heads.
- Printer’s signatures appear at bottom of gathering openings (e.g., `VOL. I.   B` on `p0013`, `VOL. II.   B` on `p1009`, `VOL. III.   B` on `p2009`) — omitted in transcription.
- Cover image: `images/cover.jpg` (569×1000, 30 KB) cropped from full-colour Vol. I title page (`p0005`), because the front board (`p0001`) is untitled blind-stamped blue cloth.

## Decisions
- Draft range: Vol. I `p0005`–`p0371` (367 leaves), Vol. II `p1005`–`p1342` (338 leaves, `p1006` internal blank verso), Vol. III `p2005`–`p2312` (308 leaves, `p2006` internal blank verso; includes colophon `p2308` and *The Wabash* ad `p2309`–`p2312`). Total: 1,013 leaves (1,011 drafted + 2 `[[blank]]`).
- Volume II/III front matter (`p1005`–`p1008`, `p2005`–`p2008`) and Volume III back matter (`p2308`–`p2312`) are marked `"reading": false` in `divisions` so they remain in JSON only.
- `keep_hyphens`: `["p1159", "p2068", "p2137"]` (`wood-merchant`, `thirty-five`, `blood-thirsty`).
- Scan-verified edits after blind judge: `p1006`/`p2006` kept as `[[page ?]]` + `[[blank]]`; `p1008` restored roman brackets outside `<i>…</i>`; `p2118` restored roman `imputation!`; `p0134` kept first `<i>Moglie</i>` italic and second `Moglie` roman per crop; `p2009` normalized drop-head to `[[center]]` matching Vols. I–II; `p1146` removed bogus `[[cont]]` after `<verse>`; `p0204` removed ink speck in `invasion. by`.
- Verified `[[corr]]` marks (6): `p0060` (`excellenly`→`excellently`), `p0131` (`propects`→`prospects`), `p0186` (`preformed`→`performed`, `perferred`→`preferred`), `p1338` (`litle`→`little`), `p2193` (`VII`→`VIII`).
- `worddiff.py` across all 3 volumes: 0 dropped lines or sentences (`p0`: djvu 64,725 vs ours 62,212; `p1`: djvu 59,437 vs ours 57,212; `p2`: djvu 54,483 vs ours 52,413).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-31 | Pro | 1,011 (+2 blank) | 41 batches, 0 recitation blocks; `normalize.py`: 624 files changed |
| Verify | 2026-12-31 | Flash | 1,013 | 41 batches (+4-page rerun `p1018–p1021`), 21 corrections applied, 0 skipped |
| Judge | 2026-12-31 | Pro | 10 (11 spots) | `{'verified': 8, 'draft': 3}`; 10 unjudged markup/`[[cont]]` items checked on crops |
| Preflight | 2026-12-31 | — | 1,013 | PASS (`0 to fix, 0 waived`); epubcheck 0/0/0; LibreOffice ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-31 | `preflight PASS: modern-society-in-rome-beste v1 — 0 to fix, 0 waived; to look at: hyphen-joins 15, joins 1, folios 2, quote-balance 6, drop-head-title 3, verse-joins 1, accents 11, rare-forms 6, serial-commas 1, missing-stop 5, catchwords 2 — tools@4862dd9c2 2026-12-31` | — | Ready to publish |

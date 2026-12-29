# Katherine Barry — Harry Hughes (1900)

IA: `katherinebarryno00hugh` (The Library of Congress; 286 leaves, 300 ppi).
Eligibility: re-checked 2026-12-28 (see `data/queue.json`): original English novel published 1900 by G. W. Dillingham Co., New York (1 vol., first ed.). Complete 300 ppi scan, `_jp2.zip` present, zero internal Delete leaves, zero scandata gaps. No free digital reading edition or post-1914 print edition found.

## Status
Stage reached: Stage 5 (published v1) | Next step: push to `main` and verify deploy.

## Page map
- `p0000` — color card (`addToAccessFormats="false"`, hidden)
- `p0001` — front cover (plain library buckram rebinding, no title)
- `p0002`–`p0003` — Library of Congress patterned endpapers
- `p0004`–`p0006` — blank flyleaves
- `p0007` — title page (`KATHERINE BARRY. / A NOVEL. / BY / Harry Hughes. / [ornament] / NEW YORK: / G. W. Dillingham Co., Publishers, / MDCCCC.`)
- `p0008` — copyright page (`COPYRIGHT, 1900, BY G. W. DILLINGHAM COMPANY. [All rights reserved.]`; LC stamps; non-reading `front` in JSON only)
- `p0009`–`p0272` — novel body, printed pages `[7]`–`270` (`leaf = page + 2`), 31 chapters (I–XXXI; note two consecutive chapters printed `CHAPTER VII.` on pp. `[54]`/`p0056` and `[62]`/`p0064`, skipping `VIII.`), ending `THE END.` on `p0272` (p. 270)
- `p0273`–`p0279` — G. W. Dillingham Co.’s Publications (publisher’s advertisements, omitted)
- `p0280`–`p0281` — blank flyleaves
- `p0282`–`p0283` — Library of Congress patterned endpapers (Heckman Bindery Aug 92 sticker on `p0283`)
- `p0284` — back cover (plain library buckram with LC barcode)
- `p0285` — color card (`addToAccessFormats="false"`, hidden)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), pixel-dimension and body ink-extent scan, and full-size sample leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0014`, `p0137`, `p0272`, `p0273`) checked 2026-12-29; problems: none (no missing, duplicated, clipped, torn, or obscured leaves).

`source.hidden_leaves`: `[0, 285]` (strictly the two `addToAccessFormats="false"` color-card leaves in `_scandata.xml`).
Transcribed range: `p0007`–`p0272` (266 leaves).

## Decisions
- `images/cover.jpg` cropped from the full-size colour title page `p0007` (544×1000 px) because the front cover (`p0001`) is a plain library buckram rebinding with no title.
- `images/p0007-1.jpg` cropped from `p0007` (278×221 px greyscale) for the small publisher’s ornament above the imprint.
- Publisher’s advertisements (`p0273`–`p0279`) are omitted from transcription.
- Removed drop-head `KATHERINE BARRY.` above `CHAPTER I.` on `p0009`.
- Kept both printed `CHAPTER VII.` headings (`p0056` and `p0064`); noted skipped `VIII.` in `notes_on_text`.
- Replaced `〓` in `p0102` with faintly inked `fri` (`fri’n’s`).
- 13 scan-verified `[[corr]]` printer’s-error marks: `p0012` (`Mr,`→`Mr.`), `p0014` (`II,`→`II.`), `p0028` (`infirmites`→`infirmities`), `p0055` (`parisioners`→`parishioners`), `p0085` (`fortuight`→`fortnight`), `p0094` (`sne`→`she`), `p0111` (`priest,`→`priest.`), `p0113` (`anticiaption`→`anticipation`), `p0217` (`father.`→`father`), `p0233` (`everthing`→`everything`), `p0249` (`th`→`the`), `p0258` (`cf`→`of`), `p0272` (`oder`→`odor`).
- Kept dialect spellings unmarked (`’mportance`, `crashin`, `bangin`, `frindship`, `praisin`, `chewin`, `sinds`, `to-morra`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-29 | `pro` | 113 | 11 batches; 153 pages routed to fallback after recitation blocks |
| Draft (fallback) | 2026-12-29 | Tesseract + `pro` | 153 | `p0042`–`p0056`, `p0083`–`p0106`, `p0112`–`p0131`, `p0162`–`p0166`, `p0168`–`p0256`; 1 skipped patch on `p0236` fixed from scan |
| Verify | 2026-12-29 | `flash` | 266 | 14 applied, 1 skipped (`p0111` comma fixed as `[[corr priest,|priest.]]`) |
| Judge | 2026-12-29 | `pro` | 9 spots | 7 verified, 2 draft; all 9 checked against scan |
| Worddiff | 2026-12-29 | `_djvu.txt` | 266 | `djvu=79399 ours=76032 flagged=2` (front endpaper noise + rear ads only; 0 dropped lines) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `PASS tools@7c98b3b6e 2026-12-29` | — | 266 leaves (113 Pro direct + 153 Tesseract/`ocr_fallback.py`); 13 `[[corr]]`; 0 waivers |

# Bianca’s Daughter — Justus Miles Forman (1910)

IA: `biancasdaughtern00form` (The Library of Congress; 362 leaves, 300 ppi).
Eligibility: checked 2026-12-18 (see `data/queue.json`): complete Library of Congress scan with `_jp2.zip` (0 Deletes, continuous pp. 1–[338] ending cleanly with `THE END`), original English novel published April 1910 by Harper & Brothers, no free digital reading edition elsewhere, no post-1914 trade/scholarly print edition, author Justus Miles Forman (1875–1915) pre-1914 rule met.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, 0 to fix, preview HTML verified) | Next step: Publication (`tools/publish.py biancas-daughter-forman`, `tools/carousel.py add biancas-daughter-forman --kind title`).

## Page map
- `p0000`: colour card (`addToAccessFormats=false`, in `source.hidden_leaves`)
- `p0001`: plain dark cloth library front cover, no title
- `p0002`: inside front cover with Library of Congress bookplate (`Class PZ3 / Book F76 Bi / Copy 2`)
- `p0003`–`p0007`: blank endpapers and flyleaves (`p0007` has pencil library mark)
- `p0008`: colour-tinted frontispiece portrait of a young woman holding a fan, signed by George Gibbs (`images/p0008-1.jpg`)
- `p0009`–`p0010`: tissue guard facing title page (`addToAccessFormats=false`, in `source.hidden_leaves`)
- `p0011`: title page (`BIANCA’S DAUGHTER / A NOVEL / BY / JUSTUS MILES FORMAN / ... / HARPER & BROTHERS / NEW YORK AND LONDON / MCMX`, two-colour black and rust-orange with Harper torch device `images/p0011-1.jpg`; used for `images/cover.jpg`)
- `p0012`: copyright page (`Copyright, 1910, by HARPER & BROTHERS. / All rights reserved. / Published April, 1910. / Printed in the United States of America.`)
- `p0013`–`p0014`: printed `CONTENTS` (Chapters I–XXVI; JSON-only)
- `p0015`: half-title (`BIANCA’S DAUGHTER`; JSON-only)
- `p0016`: blank verso (`[[blank]]`)
- `p0017`–`p0354`: novel body, pp. 1–[338] (26 chapters, continuous pagination, `p0017` = p. 1, `p0353` = p. 337, `p0354` = p. [338] ending cleanly with `THE END`; bottom-left bindery stamp `LRB S '16` on `p0354` omitted)
- `p0355`–`p0359`: blank rear flyleaves / endpapers
- `p0360`: plain back cover with LC barcode
- `p0361`: rear colour card (`addToAccessFormats=false`, in `source.hidden_leaves`)

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), 16 full-size leaves (`p0001`, `p0008`, `p0010`, `p0011`, `p0012`, `p0013`, `p0014`, `p0015`, `p0017`, `p0035`, `p0120`, `p0224`, `p0315`, `p0353`, `p0354`, `p0355`), `_scandata.xml` (0 Deletes, 0 pagination gaps, `hidden_leaves: [0, 9, 10, 361]`), and PIL pixel-extent height scan across `p0017`–`p0353` checked 2026-12-19; problems: none.

## Decisions
- `images/cover.jpg`: title page (`p0011`, `kind: "title"`, 628×1000) because the front cover (`p0001`) is a plain untitled library rebinding. Also cropped colour-tinted frontispiece (`images/p0008-1.jpg`, 588×1000) and Harper & Brothers torch device ornament (`images/p0011-1.jpg`, 384×478).
- Chapter openings (`p0017`, `p0035`, `p0224`, etc.) use a drop initial followed by FULL CAPITALS (`THE`, `IT`, `VITTORIA`), not `<sc>…</sc>`.
- `p0255` Flash unjudged `<b>for</b>` edit verified on 3× crop as slightly over-inked roman; reverted to plain `for`.
- Eleven unmistakable printer’s errors confirmed on 4× magnified scan crops and marked `[[corr printed|corrected]]`: `p0024` `upón`→`upon`, `p0048` `faussé`→`fausse`, `p0076` `them`→`then`, `p0108` `samll`→`small`, `p0148` `kness`→`knees`, `p0224` `Blake,`→`Blake.`, `p0264` `room.`→`room,`, `p0291` `once.`→`once.”`, `p0292` `you.’`→`you.”`, `p0299` `couduct`→`conduct`, `p0316` `night`→`might`.
- `p0108` end (`lost in thought`) continues into `p0109` (`—which was his normal bearing`), so no missing period; `p0257` `to—once.` kept as printed (possible self-interruption).
- `source.hidden_leaves` set to `[0, 9, 10, 361]` (exact `_scandata.xml` `addToAccessFormats=false` leaves) and verified against rendered HTML IA BookReader links (`p0008`→`n7`, `p0011`→`n8`, `p0017` p. 1→`n14`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-19 | Gemini Pro | 77 leaves | Direct Pro drafting; remaining 267 leaves hit recitation blocks |
| Draft (OCR fallback) | 2026-12-19 | Tesseract + Gemini Pro | 267 leaves | `p0017–p0035`, `p0061–p0065`, `p0067–p0110`, `p0116–p0120`, `p0122–p0135`, `p0161–p0165`, `p0167–p0186`, `p0191–p0236`, `p0246–p0354`; 0 skipped patches (`check-draft` 344/344; `normalize.py` 50 files) |
| Verify (2nd pass) | 2026-12-19 | Gemini Flash | 344 leaves | 14 batches; `apply-verify` 12 applied, 0 skipped; 1 unjudged `<b>` on `p0255` reverted after 3× crop |
| Blind judge | 2026-12-19 | Gemini Pro | 6 spots / 6 pages | `{'draft': 4, 'verified': 2}`; all 4 `report.txt` spots verified on 4× crops (`p0316` marked `[[corr night|might]]`) |
| Completeness (`worddiff`) | 2026-12-19 | — | 345 leaves | `djvu=86495 ours=85115 flagged=1` (djvu OCR noise on `p0013` Contents header; 0 dropped lines/words) |
| Preflight & HTML check | 2026-12-19 | — | 345 leaves | `PASS` (0 to fix, 0 waived; `epubcheck` 0/0/0; LibreOffice ODT OK); preview HTML (`index.html`, `01.html`, `02.html`) verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-19 | `preflight PASS: biancas-daughter-forman v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 1, contents 26, accents 1, rare-forms 9, serial-commas 2, missing-stop 2 — tools@54119bd79 2026-12-19` | — | Ready for first publication |

# The Last of the Cornets: A Novel — Gawin William Rowan Hamilton (1890)

Slug: `last-of-the-cornets-hamilton`
IA: `lastofcornetsnov01hami` (Vol. I, 208 leaves), `lastofcornetsnov02hami` (Vol. II, 206 leaves) — UIUC, London: F. V. White & Co., 1890 (2 vols.)

## Status
Stage 1 (scan verification, cover, & Drive cache) complete; draft batches prepared (354 text pages: Vol. I `p0007,p0009,p0013,p0015-p0195` + Vol. II `p1007,p1009,p1013-p1180`). Waiting for book 2 fallback wave / book 3 draft wave.

## Leaf / page map
### Volume I (`offset 0`, `lastofcornetsnov01hami`, 208 leaves)
- `p0000`–`p0006`: Color/delete card, dark cloth board, bookplate, blank flyleaves, half-title (skip)
- `p0007`: Title page (`THE LAST OF THE CORNETS. / A NOVEL. / BY / COLONEL ROWAN HAMILTON. / ... / IN TWO VOLUMES. / VOL. I. / LONDON: / F. V. WHITE & CO., / 31 SOUTHAMPTON STREET, STRAND, W.C. / 1890.`) — also used as `images/cover.jpg`
- `p0008`: Printer imprint verso (skip)
- `p0009`: Contents (Vol. I)
- `p0010`–`p0012`: Blank verso, half-title, F. V. White ad (skip)
- `p0013`: Errata slip (Vol. I)
- `p0014`: Blank verso (skip)
- `p0015`–`p0195`: Body text, Chapter I–Chapter XIII, pp. [1]–181 (`p0195` ends `END OF VOL. I.`)
- `p0196`–`p0207`: Blank endpapers, barcode, cards (skip)

### Volume II (`offset 1000`, `lastofcornetsnov02hami`, 206 leaves)
- `p1000`–`p1006`: Cards, cloth board, bookplate, flyleaves, half-title (skip)
- `p1007`: Title page (Volume II, JSON only: `reading: false`)
- `p1008`: Printer imprint verso (skip)
- `p1009`: Contents (Vol. II, JSON only)
- `p1010`–`p1012`: Blank verso, half-title, ad (skip)
- `p1013`–`p1180`: Body text, Chapter I–Chapter XIV, pp. [1]–168 (`p1180` ends `THE END.`)
- `p1181`–`p1205`: F. V. White publisher's catalog, endpapers, barcode, cards (skip)

Total pages to transcribe: **354** (Vol. I: 184, Vol. II: 170).

## Scan completeness check
- Inspected all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`) and title pages `p0007`, `p1007`.
- `_scandata.xml`: zero internal Delete leaves and zero page number gaps in either volume.
- Clean 1890 typography, crisp UIUC scan.

## Transcription & verification
- Pro direct draft: 206 pp. (all of Vol. II = 170/170 + 36 pp. Vol. I).
- `ocr_fallback.py` (local `tesseract` + Pro JSONL): 148 pp. (Vol. I); only 1 skipped patch (`p0178`), fixed manually.
- Flash verify: 354/354 (51 corrections, 0 skipped).
- Blind Pro judge: 32 spots / 29 pp. (32/32 `verified`).
- Internal blank versos added: `p0008`, `p0010`–`p0012`, `p0014`, `p1008`, `p1010`–`p1012`. Drop-head titles removed on `p0015` and `p1013`.
- Look items checked: `rare-forms` (`crede` Latin quote, `totted` up, `quarely` dialect, `potman` pub worker) all genuine; `worddiff` checked on both volumes.

## Worddiff completeness check
- Vol. I (`p0`): `djvu=26357 ours=24666 flagged=55` (all running heads, signature marks, printer imprint, and F. V. White ads; 0 dropped).
- Vol. II (`p1`): `djvu=28650 ours=22498 flagged=33` (all running heads, signature marks, printer imprint, and F. V. White ads; 0 dropped).

## Preflight
`preflight PASS: last-of-the-cornets-hamilton v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, folios 1, quote-balance 3, accents 2, rare-forms 4, lowercase-after-stop 6, catchwords 1 — tools@eaf269b6a 2026-12-25`


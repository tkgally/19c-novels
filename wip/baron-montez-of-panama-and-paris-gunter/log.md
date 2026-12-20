# Baron Montez of Panama and Paris — Archibald Clavering Gunter (1893)

IA: `baronmontezofpan00gunt` (Thomas Fisher Rare Book Library, University of Toronto; 298 leaves, 360 ppi).
Eligibility: checked 2026-12-19 (see `data/queue.json`) and confirmed 2026-12-20 on downloaded scan: complete 298-leaf scan with 0 `Delete` leaves in `_scandata.xml`, continuous printed pagination pp. 6–291 with 0 gaps, novel text pp. [7]–266 complete and clean; English novel published 1893; no free digital reading edition elsewhere; no post-1914 trade or scholarly print edition; pre-1914 rule met.

## Status
Stage reached: Stage 2 complete (266/266 draft leaves normalized; 11 Pro direct + 255 `ocr_fallback.py`) | Next step: Stage 3 Flash verification (11 batches).

## Page map
- `p0000` colour card (`hidden_leaves: [0, 297]`)
- `p0001` front cover (colour Routledge yellowback; extracted for `images/cover.jpg`)
- `p0002`–`p0004` front endpaper and Routledge’s Railway Library Advertiser (commercial ads; omitted)
- `p0005` half-title (pencil biographical note above printed title; ignored)
- `p0006` verso of half-title: publisher’s list (“Mr. Archibald Clavering Gunter’s Novels”)
- `p0007` title page (`London: George Routledge and Sons, Limited, 1893`)
- `p0008` verso of title page: printer’s imprint (`London: Bradbury, Agnew, & Co. Ld., Printers, Whitefriars.`)
- `p0009`–`p0010` Contents (pp. [5]–6; Books I–V, Chapters I–XXV)
- `p0011`–`p0044` Book I: *A Tragedy of the Early Isthmus*, Chapters I–IV (pp. [7]–40)
- `p0045`–`p0072` Book II: *The Franco-American*, Chapters V–VII (pp. 41–68; `p0055` p. 51 has illustrated calling card `card-montez.jpg`)
- `p0073`–`p0154` Book III: *The American Brother*, Chapters VIII–XIV (pp. 69–150; `p0094` p. 90 has script calling card `card-larchmont.jpg`)
- `p0155`–`p0220` Book IV: *The Struggle in Panama*, Chapters XV–XXI (pp. 151–216)
- `p0221`–`p0270` Book V: *The Hurly-Burly in Paris*, Chapters XXII–XXV (pp. 217–266; ends cleanly with `FINIS.` and printer’s colophon; pencil/ink ownership note “Glasgow August 1893” at bottom right of `p0270`, ignored)
- `p0271`–`p0296` rear Routledge publisher’s catalogues, Railway Library Advertiser, and Pears’ Soap back cover (26 pages; omitted)
- `p0297` back colour card (`hidden_leaves: [0, 297]`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), 14 full-size leaves (`p0001`, `p0005`–`p0011`, `p0055`, `p0094`, `p0140`, `p0200`, `p0250`, `p0270`), `_scandata.xml`, and pure-PIL pixel-extent height/width scan across all 298 leaves checked 2026-12-20. Median leaf size 1139×1800 (range 1119–1200×1800), 0 size outliers, 0 low-ink/blank gaps, 0 short/clipped text pages, 0 missing or torn pages.

## Decisions
- Transcription range: `p0005`–`p0270` (266 leaves: half-title, author’s book list, title page + verso, printed contents, and complete novel body pp. [7]–266). Front commercial ads (`p0002`–`p0004`) and rear 26-page publisher’s/commercial ads (`p0271`–`p0296`) are omitted, following the convention for yellowbacks (`within-an-ace-eastwood`).
- Cover image: `images/cover.jpg` cropped from `--full` colour front cover (`p0001`), where title and author are clearly readable.
- Inline facsimile cards: `p0055` (Baron Montez’s *carte de visite* with coronet) and `p0094` (Harry Larchmont’s visiting card) cropped from `--full` colour leaves as `images/card-montez.jpg` and `images/card-larchmont.jpg`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (IA fetch, prep, inspection, Drive cache, crops, draft prep) | 2026-12-20 | montez | p0000–p0297 (draft p0005–p0270) | 298 leaves fetched and inspected; 266 leaves queued in 11 draft batches |
| Stage 2 (Pro direct + OCR fallback + normalize + verify prep) | 2026-12-20 | pro / tesseract+pro | p0005–p0270 (266 leaves) | 11 Pro direct (`p0005`–`p0013`, `p0015`–`p0016`) + 255 `ocr_fallback.py` (0 skipped patches); `check-draft` 266/266; `normalize.py` 4 files updated; 11 verify batches prepared |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

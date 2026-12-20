# Baron Montez of Panama and Paris — Archibald Clavering Gunter (1893)

IA: `baronmontezofpan00gunt` (Thomas Fisher Rare Book Library, University of Toronto; 298 leaves, 360 ppi).
Eligibility: checked 2026-12-19 (see `data/queue.json`) and confirmed 2026-12-20 on downloaded scan: complete 298-leaf scan with 0 `Delete` leaves in `_scandata.xml`, continuous printed pagination pp. 6–291 with 0 gaps, novel text pp. [7]–266 complete and clean; English novel published 1893; no free digital reading edition elsewhere; no post-1914 trade or scholarly print edition; pre-1914 rule met.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, 0 to fix, 0 waived; HTML preview and word-stream completeness verified) | Next step: Stage 5 publish (`@coordinator`).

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
- Inline facsimile cards: `p0055` (Baron Montez’s *carte de visite* with coronet) and `p0094` (Harry Larchmont’s visiting card) cropped from `--full` colour leaves as `images/p0055-1.jpg` and `images/p0094-1.jpg` with descriptive alt text.
- Stage 4 edits: removed repeated drop-head title above `# Book I.` on `p0011`; added `[[cont]]` on `p0036` (flush-left continuation of `p0035`); reverted Flash false-positive `<i>Why</i>` -> `Why` on `p0262`; fixed em-dash `woman——”` -> `woman—”` on `p0085`; set `keep_hyphens: ["p0048"]` (`Franco-American`); marked 9 unmistakable 1893 printer’s errors with `[[corr]]` (`p0027`, `p0068`, `p0153`, `p0173`, `p0181`, `p0194`, `p0235`, `p0257`, `p0262`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (IA fetch, prep, inspection, Drive cache, crops, draft prep) | 2026-12-20 | montez | p0000–p0297 (draft p0005–p0270) | 298 leaves fetched and inspected; 266 leaves queued in 11 draft batches |
| Stage 2 (Pro direct + OCR fallback + normalize + verify prep) | 2026-12-20 | pro / tesseract+pro | p0005–p0270 (266 leaves) | 11 Pro direct (`p0005`–`p0013`, `p0015`–`p0016`) + 255 `ocr_fallback.py` (0 skipped patches); `check-draft` 266/266; `normalize.py` 4 files updated; 11 verify batches prepared |
| Stage 3 (Flash verify + review + blind Pro judge) | 2026-12-20 | flash / pro | p0005–p0270 (266 leaves) | 45 Flash corrections (0 skipped); 20 unjudged inline-markup edits checked on full-size scans (19 right, 1 reverted on `p0262`); blind Pro judge 11 spots on 11 pages (`verified`: 8, `draft`: 3), all 6 `judge/report.txt` items verified on scans |
| Stage 4 (Completeness, preflight, HTML visual check) | 2026-12-20 | montez | p0005–p0270 (266 leaves) | Aligned `_djvu.txt` word-stream check: 0 dropped lines/sentences (`ours=94,428` / `djvu=95,796`, ratio `0.9857`); all `preflight.py` observe items verified on scans; 9 `[[corr]]` marked; HTML preview (`index.html`, `01.html`, `03.html`, `08.html`, `13.html`, `31.html`) visually verified; `preflight.py PASS` (0 to fix, 0 waived) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-20 | `preflight PASS: baron-montez-of-panama-and-paris-gunter v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, quote-balance 2, contents 1, accents 6, rare-forms 6, serial-commas 4, lowercase-after-stop 1 — tools@473fbd32c 2026-12-20` | — | 95,582 reading words, 31 reading divisions (Title Page, Books I–V, Chapters I–XXV), 266 pages, 9 `[[corr]]`, 2 facsimile card figures, colour yellowback cover (`cover.jpg`) |

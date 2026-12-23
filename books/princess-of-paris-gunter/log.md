# A Princess of Paris — Archibald Clavering Gunter (1894)

IA: `princessofparisn00gunt` (Thomas Fisher Rare Book Library, University of Toronto; 298 leaves, 360 ppi).
Eligibility: re-checked 2026-12-22: original English historical novel published 1894 (London: George Routledge and Sons, Limited; also New York: Home Publishing Co., 1894; Archibald Clavering Gunter, 1847–1907). Complete scan (`princessofparisn00gunt_jp2.zip`), no free digital reading edition elsewhere, no post-1914 print edition (only POD scan replicas), author died >70 years ago.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, `worddiff` 0 dropped lines/words, 17 crop-verified `[[corr]]` marks, HTML/EPUB/ODT verified) | Next step: publication by `@coordinator` (`tools/publish.py`, carousel `cover`)

## Page map
- `p0000` colour card / spine & fore-edge (`hidden_leaves: [0]`)
- `p0001` illustrated yellowback front cover (`images/cover.jpg`)
- `p0002` inside front cover paste-down (bookplate + commercial ads)
- `p0003`–`p0004` Routledge’s Railway Library Advertiser (commercial ads)
- `p0005` half-title (“A PRINCESS OF PARIS.”)
- `p0006` list of Mr. Archibald Clavering Gunter’s novels
- `p0007` title page (*A Princess of Paris: A Novel*, London: George Routledge and Sons, Limited, 1894)
- `p0008` printer’s imprint verso (A. Bradley, London and County Printing Works, Drury Lane, W.C.)
- `p0009`–`p0010` Contents (pp. [3]–4)
- `p0011`–`p0094` Book I: Comrades of the Sword, Chapters I–VII (pp. [5]–88)
- `p0095`–`p0165` Book II: The Speculation in Beauty, Chapters VIII–XIV (pp. [89]–159)
- `p0166`–`p0289` Book III: A Princess of Paris, Chapters XV–XXV (pp. [160]–283, ending `FINIS.` + sequel notice for *The King’s Stockbroker*)
- `p0290`–`p0292` publisher’s advertisements (Routledge’s Uniform / Two-Shilling Novels)
- `p0293`–`p0295` Routledge’s Railway Library Advertiser (commercial ads)
- `p0296` back cover (Brooke’s Soap commercial ad)
- `p0297` back colour card

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), 14 full-size leaves (`p0001`, `p0007`–`p0011`, `p0050`, `p0095`, `p0130`, `p0165`–`p0166`, `p0210`, `p0250`, `p0289`), and a PIL row-ink pixel-extent check across all 279 text leaves (`p0011`–`p0289`) checked 2026-12-23; problems: none. Printed page numbers run continuously from [3] (`p0009`) through 283 (`p0289`). Only short text leaves are the three Book endings (`p0094`, `p0165`, `p0289`). No internal illustrations or decorative ornaments.

## Decisions
- Draft range: `p0005`–`p0292` (288 leaves: half-title through publisher’s book advertisements; excludes colour cards, front/back covers, and Railway Library commercial product ads).
- Cover: extracted in full colour from `p0001` (Routledge illustrated yellowback front cover; title and author clearly readable).
- Divisions: `p0005`–`p0006` (`front`, `reading: false`), `p0007`–`p0008` (`titlepage`), `p0009`–`p0010` (`contents`), Books I–III as `part` divisions from printed `# Book I.`–`# Book III.` headings (drop-head title `A PRINCESS OF PARIS` removed from `p0011`), `p0290`–`p0292` (`advertisements`, `reading: false`).
- Scan-crop verification: checked all 14 `judge/report.txt` items (normalized cracked 1-em dashes on `p0109`, `p0115`, `p0207`; kept broken `T` without stray `‘` on `p0139`/`p0140`/`p0142`), all 12 unjudged Flash inline-markup edits (kept 5, reverted 7 wrong italic changes on `p0085`, `p0184`, `p0201`–`p0204`), all 11 `quote-balance` items, all `accents`, `rare-forms`, and doubled-word hits. Marked 17 unmistakable printed misprints with `[[corr printed|corrected]]` (`p0021`, `p0041`, `p0052`, `p0064`, `p0095`, `p0098`, `p0113`, `p0139`, `p0169`, `p0173`, `p0174`, `p0182`, `p0197`, `p0202`, `p0204`, `p0214`, `p0270`); kept Irish dialect (`confidin’`, `chate`), archaic/variant spellings (`uxurious`, `mathematic`), and inconsistent French accents as printed.
- `worddiff.py` against `princessofparisn00gunt_djvu.txt`: 0 dropped lines or words (all 43 flagged items are pre-`p0005`/post-`p0292` commercial ads or running-head/margin OCR noise).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-23 | Gemini Pro | `p0005`–`p0009` (5) | Body pages hit recitation filter; routed remainder to `ocr_fallback.py` |
| Draft (`ocr_fallback.py`) | 2026-12-23 | Tesseract + Gemini Pro | `p0010`–`p0292` (283) | 9 balanced chunks (`task-01`–`task-09`), 0 skipped patches; `check-draft` 288/288 complete; `normalize.py` changed 3 files |
| Second pass (`verify`) | 2026-12-23 | Gemini Flash | `p0005`–`p0292` (288) | 12 batches, 62 corrections applied, 0 skipped; 18 spots on 17 pages sent to blind judge |
| Blind judge | 2026-12-23 | Gemini Pro | 17 pages (18 spots) | 10 draft, 5 verified, 3 neither; all 14 report items + 12 unjudged Flash markup edits checked on scan crops |
| Preflight & worddiff | 2026-12-23 | tools@9719b306c | 288 leaves | `PASS` (0 to fix, 0 waived; epubcheck 0/0/0; LibreOffice ODT ok); `worddiff` 0 dropped lines/words |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | `preflight PASS: princess-of-paris-gunter v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, contents 1, accents 10, rare-forms 5, serial-commas 1, catchwords 2 — tools@9719b306c 2026-12-23` | — | 288 leaves (279 text pp. [5]–283), 97,097 reading words (97,924 total), 17 `[[corr]]` marks, 283 fallback pages |

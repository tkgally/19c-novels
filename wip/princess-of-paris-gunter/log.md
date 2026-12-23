# A Princess of Paris — Archibald Clavering Gunter (1894)

IA: `princessofparisn00gunt` (Thomas Fisher Rare Book Library, University of Toronto; 298 leaves, 360 ppi).
Eligibility: re-checked 2026-12-22: original English historical novel published 1894 (London: George Routledge and Sons, Limited; also New York: Home Publishing Co., 1894; Archibald Clavering Gunter, 1847–1907). Complete scan (`princessofparisn00gunt_jp2.zip`), no free digital reading edition elsewhere, no post-1914 print edition (only POD scan replicas), author died >70 years ago.

## Status
Stage reached: Stage 2 complete (5 Pro direct + 283 `ocr_fallback.py` pages, 0 skipped patches; normalized; 12 Flash verify batches prepared) | Next step: Stage 3 Flash verification wave (`wip/princess-of-paris-gunter/verify/batches/`)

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

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-23 | Gemini Pro | `p0005`–`p0009` (5) | Body pages hit recitation filter; routed remainder to `ocr_fallback.py` |
| Draft (`ocr_fallback.py`) | 2026-12-23 | Tesseract + Gemini Pro | `p0010`–`p0292` (283) | 9 balanced chunks (`task-01`–`task-09`), 0 skipped patches; `check-draft` 288/288 complete; `normalize.py` changed 3 files |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

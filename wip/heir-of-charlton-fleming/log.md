# The Heir of Charlton: A Novel — May Agnes Fleming (1879)

IA: `heirofcharltonno00flem_0` (University of Toronto / Thomas Fisher Rare Book Library; 410 leaves, 300 ppi).
Eligibility: checked 2026-12-22 in `data/queue.json`: original English novel published 1879 (New York: G. W. Carleton & Co.; London: S. Low & Co.; copyright 1878); May Agnes Fleming (1840–1880); no free digital reading edition elsewhere; no post-1914 trade/scholarly print edition.

## Status
Stage reached: Stage 2 complete (9 Pro direct + 386 `ocr_fallback.py` pages, 0 skipped patches; normalized; 16 Flash verify batches prepared) | Next step: Stage 3 (Flash verification wave).

## Page map
- `p0000`: colour card
- `p0001`: front cover (dark blind-stamped cloth; title not printed on front cover)
- `p0002`–`p0006`: blank endpapers and flyleaves
- `p0007`: Internet Archive digitization notice (2020, University of Toronto)
- `p0008`: front publisher’s advertisement (“Popular Novels. By May Agnes Fleming.”, G. W. Carleton & Co.)
- `p0009`: title page (`THE HEIR OF CHARLTON. A Novel. BY MAY AGNES FLEMING… NEW YORK: Copyright, 1878, by G. W. Carleton & Co., Publishers. LONDON: S. LOW & CO. MDCCCLXXIX.`)
- `p0010`: verso of title page (blank except for University of Toronto library stamp dated Jan 29, 1969, and call number `PS 1679 F56 H37`)
- `p0011`–`p0012`: Contents (p. [v] Part First, p. vi Part Second)
- `p0013`–`p0229`: Part First, Chapters I–XXII (pp. [7]–223; `printed_page = leaf - 6`)
  - Ch. I (`p0013`, p. [7]) · Ch. II (`p0021`, p. 15) · Ch. III (`p0027`, p. 21) · Ch. IV (`p0033`, p. 27) · Ch. V (`p0040`, p. 34) · Ch. VI (`p0050`, p. 44) · Ch. VII (`p0061`, p. 55) · Ch. VIII (`p0072`, p. 66) · Ch. IX (`p0082`, p. 76) · Ch. X (`p0091`, p. 85) · Ch. XI (`p0110`, p. 104) · Ch. XII (`p0121`, p. 115) · Ch. XIII (`p0129`, p. 123) · Ch. XIV (`p0137`, p. 131) · Ch. XV (`p0145`, p. 139) · Ch. XVI (`p0154`, p. 148) · Ch. XVII (`p0163`, p. 157) · Ch. XVIII (`p0173`, p. 167) · Ch. XIX (`p0188`, p. 182) · Ch. XX (`p0200`, p. 194) · Ch. XXI (`p0212`, p. 206) · Ch. XXII (`p0223`, p. 217)
- `p0230`–`p0402`: Part Second, Chapters I–XVI (pp. [224]–396, ending `THE END.`; `printed_page = leaf - 6`)
  - Ch. I (`p0230`, p. [224]) · Ch. II (`p0240`, p. 234) · Ch. III (`p0248`, p. 242) · Ch. IV (`p0264`, p. 258) · Ch. V (`p0276`, p. 270) · Ch. VI (`p0288`, p. 282) · Ch. VII (`p0301`, p. 295) · Ch. VIII (`p0311`, p. 305) · Ch. IX (`p0317`, p. 311) · Ch. X (`p0331`, p. 325) · Ch. XI (`p0345`, p. 339) · Ch. XII (`p0356`, p. 350) · Ch. XIII (`p0368`, p. 362) · Ch. XIV (`p0380`, p. 374) · Ch. XV (`p0389`, p. 383) · Ch. XVI (`p0397`, p. 391)
- `p0403`–`p0407`: blank flyleaves and endpapers
- `p0408`: back cover
- `p0409`: colour card

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), 12 full-size leaves (`p0008`, `p0009`, `p0010`, `p0011`, `p0012`, `p0013`, `p0060`, `p0121`, `p0188`, `p0230`, `p0317`, `p0402`), and a pixel-extent height scan across all 410 leaves checked 2026-12-23; problems: none (all 390 body pages pp. 7–396 are continuous, crisp, unclipped, and complete; only short pages are legitimate chapter endings).

## Decisions
- Cover image: title page (`p0009`) extracted in full colour as `images/cover.jpg` because the front cloth cover (`p0001`) has no readable title.
- No illustrations, head-pieces, or tail-pieces in the volume (only decorative drop caps at chapter openings and plain rules).
- Chapter openings use a decorative drop initial followed by full capitals for the rest of the first word (`IT`, `BUT`, `ONCE`, `THE`, `OCTOBER`), transcribed in full capitals.
- Surname `Ffrench` is intentionally spelled with `Ff` throughout.
- OCR range: `p0008–p0402` (395 leaves: front ad leaf, title page, verso, 2 contents leaves, and 390 body leaves).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-23 | Gemini Pro | 9 (`p0008`–`p0012`, `p0133`–`p0136`) | Body pages hit recitation filter; routed remaining 386 leaves to `ocr_fallback.py` |
| Draft (fallback) | 2026-12-23 | Tesseract + Gemini Pro | 386 (`p0013`–`p0132`, `p0137`–`p0402`) | 11 parallel JSONL correction chunks; 0 skipped patches; `check-draft` 395/395 complete |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

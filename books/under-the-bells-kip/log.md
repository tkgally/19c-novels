# Under the Bells: A Romance — Leonard Kip (1879)

IA: `underbellsromanc00kipl` (The Library of Congress; 332 leaves, 300 ppi).
Eligibility: re-checked 2026-12-28: original English historical romance by Leonard Kip (1826–1906), published New York: G. P. Putnam’s Sons, 1879 (1 vol., [6], 307 pp., plus 2 pp. publisher’s advertisements). Complete 300 ppi Library of Congress scan with `_jp2.zip`. Not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or A Celebration of Women Writers; no post-1914 trade/scholarly print edition (only POD scan replicas).

## Status
Stage reached: **published** v1 (2026-12-28; 336th novel; carousel `site/carousel/under-the-bells-kip.jpg` 234×450 `--kind title`).

## Page map
- `p0000`: colour card (excluded)
- `p0001`: front cover (plain dark cloth, no title; excluded)
- `p0002`–`p0003`: marbled endpapers (excluded)
- `p0004`–`p0007`: blank flyleaves (excluded)
- `p0008`: front publisher’s advertisement verso (“By the same Author. THE DEAD MARQUISE.”)
- `p0009`: title page (`UNDER THE BELLS / A ROMANCE / BY / LEONARD KIP / ... / 1879`) — used as `images/cover.jpg`
- `p0010`: copyright & press imprint verso
- `p0011`: dedication (“I DEDICATE THIS VOLUME AFFECTIONATELY TO MY WIFE…”)
- `p0012`: blank verso
- `p0013`: Contents (Chapters I–XX; note Ch. XX is listed as p. 299 in Contents, actual start is p. 297 on `p0311`)
- `p0014`: blank verso
- `p0015`–`p0321`: novel text, printed pp. 1–307 (Chapters I–XX; leaf = printed page + 14; `p0321` ends “THE END.”). Chapter openings with decorative head-piece ornaments:
  - Ch. I `p0015` (p. [1]) · Ch. II `p0025` (p. [11]) · Ch. III `p0039` (p. [25]) · Ch. IV `p0055` (p. [41]) · Ch. V `p0074` (p. [60])
  - Ch. VI `p0091` (p. [77]) · Ch. VII `p0104` (p. [90]) · Ch. VIII `p0121` (p. [107]) · Ch. IX `p0136` (p. [122]) · Ch. X `p0150` (p. [136])
  - Ch. XI `p0167` (p. [153]) · Ch. XII `p0182` (p. [168]) · Ch. XIII `p0194` (p. [180]) · Ch. XIV `p0218` (p. [204]) · Ch. XV `p0237` (p. [223])
  - Ch. XVI `p0253` (p. [239]) · Ch. XVII `p0268` (p. [254]) · Ch. XVIII `p0282` (p. [268]) · Ch. XIX `p0294` (p. [280]) · Ch. XX `p0311` (p. [297])
- `p0322`: blank verso
- `p0323`–`p0324`: back publisher’s advertisements (G. P. Putnam’s Sons; note minor right-edge trim clipping 1–2 letters on some lines of `p0324`, omitted from reading editions)
- `p0325`–`p0327`: blank flyleaves (excluded)
- `p0328`–`p0329`: marbled endpapers (excluded)
- `p0330`: back cover with Library of Congress barcode (excluded)
- `p0331`: end colour card (excluded)

Transcription range: `p0008`–`p0324` (317 leaves).

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), 16 full-size leaves (`p0008`–`p0011`, `p0013`, `p0015`, `p0025`, `p0055`, `p0104`, `p0167`, `p0218`, `p0268`, `p0311`, `p0321`, `p0323`, `p0324`), `_scandata.xml`, and full-body pixel-extent height scan checked 2026-12-28; problems: none on novel text (all 307 text pages continuous, uniform 1097×1800 px, zero missing/duplicated/torn/clipped leaves; all 12 short leaves are chapter endings; minor right-edge clipping only on back ad leaf `p0324`). Drive cache uploaded to per-book subfolder `1zM8yTILyx1EgOVi_QhnREFqyntkw7cG_` (9 zip parts).

## Decisions
- Cover image: title page (`p0009`), since front cloth cover (`p0001`) has no visible title (`carousel.py --kind title`).
- Chapter openings use a 2-line drop initial followed by FULL CAPITALS (not small caps), e.g., `A LITTLE`, `PERE ROUFLET`, `“THE`; drop-head `UNDER THE BELLS.` above `CHAPTER I.` on `p0015` is omitted.
- All 20 decorative chapter head-pieces cropped to `images/pNNNN-1.jpg` (`--max 600 --gray`), visually verified, and listed in `book.json` `ornaments`.
- Chapter titles from the printed Table of Contents (`p0013`) supplied as `toc_title` on each chapter entry in `book.json` `divisions` so readers see Kip’s chapter titles in the generated contents while chapter headings remain faithful (`Chapter I.`, etc.).
- Printed names `Pere Rouflet` and `Cecile` (unaccented) and authorial spellings `religeuse`, `decyphered`, `resplendant` kept as printed.
- 26 confirmed original printer’s errors marked with `[[corr printed|corrected]]` after 2× magnified crop inspection: `p0026` (`him.`→`him,`), `p0040` (`moment.`→`moment,`), `p0063` (`abbessess`→`abbesses`), `p0068` (`statemanship`→`statesmanship`), `p0082` (`at at`→`at`), `p0085` (`constanly`→`constantly`), `p0135` (`transfered`→`transferred`, `manifestions`→`manifestations`), `p0166` (`‘I`→`“I`), `p0169` (`irrevence`→`irreverence`), `p0171` (`simplicty`→`simplicity`, `worldings`→`worldlings`), `p0184` (`it,`→`it,”`), `p0208` (`diligentiy`→`diligently`), `p0213` (`in in`→`in`), `p0226` (`ciasping`→`clasping`), `p0227` (`at at`→`at`), `p0230` (`‘Then`→`“Then`), `p0232` (`abandond`→`abandoned`), `p0234` (`striken`→`stricken`), `p0244` (`inate`→`innate`), `p0258` (`transspired`→`transpired`), `p0280` (`It`→`“It` and `here.’`→`here.”`), `p0302` (`hè`→`he`), `p0309` (`inspiration,`→`inspiration.`).
- 8 direct scan-verified fixes applied on crops (not printer’s errors): `p0008` bold `By the same Author.`, `p0010` upright roman `182` before italic `Fifth Avenue.`, `p0021` `resplandant`→`resplendant` (matching printed scan), `p0076` `implemens`→`implements`, `p0105` restored `[[cont]]`, `p0120` `strengtn`→`strength` (broken-ascender `h` confirmed on 2× crop), `p0200` `Do you-see`→`Do you see` (ink blot), `p0323`/`p0324` ad-page `[[supplied]]` cleanup.
- Rendered HTML visually inspected via headless Chrome screenshots (`index.html`, Title Page, Dedication, Chapter I, Chapter XIV, Chapter XX): cover, TOC with chapter titles, typography, and decorative chapter head-pieces render cleanly.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-28 | Gemini Pro | 25 (`p0008`–`p0025`, `p0058`–`p0063`, `p0070`) | Fast-bailed after 2 consecutive recitation blocks on `p0026`–`p0032` and `p0064`–`p0072` |
| Draft (fallback) | 2026-12-28 | Tesseract + Gemini Pro JSONL | 292 (`p0026`–`p0057`, `p0064`–`p0069`, `p0071`–`p0324`) | 0 skipped patches; 317/317 complete; normalized |
| Verify | 2026-12-28 | Gemini Flash (`gemini-3.8-flash-tiered`) | 317 (`p0008`–`p0324`) | 33 corrections applied, 0 skipped; 2 unjudged changes (`p0010`, `p0105`) verified on scan and reverted to Pro |
| Blind Judge | 2026-12-28 | Gemini Pro (fresh) | 27 pages (29 spots) | 22 draft, 6 verified, 1 neither (`p0021` `resplendant`); all 25 report items + preflight observe items + repeated-word sweep checked on 2× crops |
| Worddiff & Preflight | 2026-12-28 | — | 317 (79,200 words) | `worddiff`: 0 dropped lines/sentences (4 flagged blocks are endpaper/border OCR noise); `epubcheck` 0/0/0; LibreOffice ODT OK; `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-28 | `preflight PASS: under-the-bells-kip v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, contents 20, serial-commas 5, catchwords 2 — tools@1621ec91a 2026-12-28` | — | Published v1 (336th novel) |

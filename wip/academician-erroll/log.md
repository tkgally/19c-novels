# The Academician — Henry Erroll (1888)

IA: `academician01erro`, `academician02erro`, `academician03erro` (University of Illinois Urbana-Champaign; 302 + 290 + 306 = 898 prepared leaves; 400/400/500 ppi).
Eligibility: re-checked 2026-12-01: original English novel published in 1888 (London: Richard Bentley and Son, 3 vols., first ed.; pseudonym of Henry Charles Zerffi, 1851–1915). Complete UIUC scans with `_jp2.zip` for all 3 volumes; zero pagination gaps and zero internal `Delete` leaves. Not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page; no post-1914 non-POD print edition (only BL Historical Print / Creative Media Partners POD scan replicas). Author died 1915 (>70 years ago).

## Status
Stage reached: Stage 2 (836/836 draft normalized: 512 Pro direct + 324 `ocr_fallback.py` with 0 skipped patches; 70 ornaments cropped & visually verified) | Next step: Stage 3 (Flash second pass + blind Pro judge)

## Page map
- **Volume I (`academician01erro`, `p0000`–`p0301`, 302 leaves; transcribe `p0009`–`p0289` = 281 leaves):**
  - `p0000` black (`Delete`) · `p0001` plain dark cloth cover · `p0002`–`p0008` bookplate/slip/endpapers/inscribed flyleaf
  - `p0009` Title page (with Bentley crest `p0009-1`) · `p0010` blank verso · `p0011` Contents of Vol. I · `p0012` blank verso
  - `p0013`–`p0289` Chapters I–XII (printed pp. `1`–`277`, `END OF VOL. I.` + Clowes colophon; `leaf = 12 + folio`; signatures `VOL. I. 1`–`18`)
  - `p0290`–`p0301` blank verso/flyleaves/barcode/back cover/targets
- **Volume II (`academician02erro`, `p1000`–`p1289`, 290 leaves; transcribe `p1007`–`p1276` = 270 leaves):**
  - `p1000` black (`Delete`) · `p1001` plain dark cloth cover · `p1002`–`p1006` bookplate/slip/flyleaves
  - `p1007` Title page (with Bentley crest `p1007-1`) · `p1008` blank verso · `p1009` Contents of Vol. II · `p1010` blank verso
  - `p1011`–`p1276` Chapters I–XIII (printed pp. `1`–`266`, `END OF VOL. II.` + Clowes colophon; `leaf = 1010 + folio`; signatures `VOL. II. 19`–`35`)
  - `p1277`–`p1289` blank flyleaves/barcode/back cover/targets
- **Volume III (`academician03erro`, `p2000`–`p2305`, 306 leaves; transcribe `p2007`–`p2291` = 285 leaves):**
  - `p2000` black (`Delete`) · `p2001` plain dark cloth cover · `p2002`–`p2006` bookplate/slip/flyleaves
  - `p2007` Title page (with Bentley crest `p2007-1`) · `p2008` blank verso · `p2009` Contents of Vol. III · `p2010` blank verso
  - `p2011`–`p2291` Chapters I–XIII (printed pp. `1`–`281`, `THE END.` + Clowes colophon; `leaf = 2010 + folio`; signatures `VOL. III. 36`–`53`)
  - `p2292`–`p2305` blank verso/flyleaves/barcode/back cover/targets/trailing blanks

Total leaves to transcribe: **836** (`p0009`–`p0289`, `p1007`–`p1276`, `p2007`–`p2291`, including 6 blank versos `p0010`, `p0012`, `p1008`, `p1010`, `p2008`, `p2010`).

Scan check: all 23 contact sheets (`sheet-01.jpg`–`sheet-23.jpg`) and 127 full-size leaves (covers, all front matter, all 38 chapter openings, all 38 chapter endings, volume endings, and mid-volume samples) visually checked 2026-12-01; problems: none (zero missing, duplicated, clipped, or obscured pages).

## Decisions
- Plain dark library-rebound cloth cover (`p0001.jpg`) has no readable lettering; use full-colour Volume I title page (`p0009.jpg`) as `images/cover.jpg`.
- Include all 70 woodcut ornaments (3 Bentley title-page crests, 38 chapter headpieces, 29 chapter tailpieces) in `images/` and `book.json` `ornaments`.
- Chapter openings use initial full capital + small capitals for the opening word(s) (`“I <sc>don’t</sc> like it`), centered `# Chapter N.` and `[[subtitle]] ...` in title case (dropping the repeated drop-head `THE ACADEMICIAN.` above Ch. I of each volume? Check conventions — actually transcribe or omit? Standard practice: drop-head book title above Ch. I is omitted per `lessons.md` / `prompts/_rules.md`).
- No footnotes, no epigraphs, no illustrations; 5-line French verse quotation on `p0287`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

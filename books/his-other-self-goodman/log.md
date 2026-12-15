# His Other Self: A Story — Edward J. Goodman (1889)

IA: `hisotherselfstor00good` (Thomas Fisher Rare Book Library, University of Toronto; 198 leaves; 360 ppi).
Eligibility: re-checked 2026-12-15 (following 2026-12-14 vetting): original English novel by Edward John Goodman (1836–1921), published London: Ward & Downey, 1889 (1 vol., first edition, printed by Colston and Company, Edinburgh). No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, or Faded Page; no post-1914 trade/scholarly print edition. Published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 4 complete (`preflight.py --skip-epubcheck --skip-odt` = 0 to fix, 0 waived; HTML preview visually verified) | Next step: full serial `preflight.py` (with `epubcheck` + LibreOffice ODT) and `publish.py` by coordinator.

## Page map
- `p0000`: colour card (`hidden_leaves`, excluded)
- `p0001`: front illustrated paper wrapper (`PRICE ONE SHILLING / HIS OTHER SELF / BY E. J. GOODMAN / AUTHOR OF "TOO CURIOUS" &c.`, cropped to `images/cover.jpg`, excluded from transcription)
- `p0002`: blank inside front cover with library pencil shelfmark (excluded)
- `p0003`: half-title (`HIS OTHER SELF.`, printer’s signature `a`)
- `p0004`: blank verso of half-title
- `p0005`: title page (`HIS OTHER SELF. / A STORY. / BY / EDWARD J. GOODMAN, … / “Γνῶθι σεαυτὸν.” / LONDON: / WARD & DOWNEY, / 12 YORK STREET, COVENT GARDEN. / 1889. / [All Rights reserved.]`)
- `p0006`: title verso (`EDINBURGH: / COLSTON AND COMPANY, / PRINTERS.`)
- `p0007`: dedication (`DEDICATED / TO / JOSEPH HATTON / (IN MEMORY OF A DREAM) / BY / HIS FRIEND, / THE AUTHOR.`)
- `p0008`: blank verso with University of Toronto / IA 2020 digitization stamp
- `p0009`–`p0010`: printed Contents (pp. [vii]–viii, Chapters I–XIX)
- `p0011`–`p0194`: novel text, pp. [1]–184 (19 chapters, continuous; `leafNum = printed_page + 10`):
  - Ch. I The Magic Mirror: `p0011` (p. [1])
  - Ch. II Mr Max’s Customers: `p0019` (p. 9)
  - Ch. III The Chippendales: `p0028` (p. 18)
  - Ch. IV Albert Vane at Home: `p0036` (p. 26)
  - Ch. V The Escombes: `p0046` (p. 36)
  - Ch. VI The Man for the Mirror: `p0056` (p. 46)
  - Ch. VII A Drive to the City: `p0065` (p. 55)
  - Ch. VIII Friendship and Love: `p0076` (p. 66)
  - Ch. IX His Very—Very Self: `p0086` (p. 76)
  - Ch. X Mr Max is Puzzled: `p0098` (p. 88)
  - Ch. XI At the Club: `p0108` (p. 98)
  - Ch. XII On Delicate Ground: `p0118` (p. 108)
  - Ch. XIII Another Drive to the City: `p0128` (p. 118)
  - Ch. XIV A Compact: `p0138` (p. 128)
  - Ch. XV Substance and Shadow: `p0148` (p. 138)
  - Ch. XVI Deal Street Re-visited: `p0158` (p. 148)
  - Ch. XVII The Proposal: `p0168` (p. 158)
  - Ch. XVIII Release: `p0175` (p. 165)
  - Ch. XIX A New Life: `p0187` (p. 177), ending cleanly on `p0194` (p. 184) with `THE END.` and colophon `COLSTON AND COMPANY, PRINTERS, EDINBURGH.`
- `p0195`: blank inside back cover (excluded)
- `p0196`: back paper cover (Liebig Company’s Extract of Meat advertisement, excluded)
- `p0197`: colour card (`hidden_leaves`, excluded)

Scan check: all 5 contact sheets (`sheet-01.jpg`–`sheet-05.jpg`), 17 full-size leaves, `_scandata.xml` pagination check (0 mismatches across pp. 2–184), and a full-book PIL pixel-extent height/width/darkness scan across all 184 text leaves (`p0011`–`p0194`) checked 2026-12-15. Only two short ink-height leaves (`p0011` drop-title opening and `p0085` chapter end before Ch. IX), both verified spotless. Problems: none.

## Decisions
- Transcription range: `p0003-p0194` (192 leaves), excluding colour cards (`p0000`, `p0197`), front/back wrappers (`p0001`, `p0196`), and blank inside covers (`p0002`, `p0195`).
- Cover image: `images/cover.jpg` (631×1000 colour crop of illustrated front paper wrapper `p0001`, visually verified). No internal illustrations or woodcut ornaments.
- OCR fallback pages: two leaves (`p0028` and `p0145`) hit an automated output filter during Stage 2 Pro drafting and were transcribed via `tools/ocr_fallback.py` (local Tesseract OCR + Gemini Pro JSONL corrections against the scan), then verified in the regular Flash second pass and blind Pro judge pipeline. Documented in `book.json` `notes_on_text`.
- Stage 4 verification & scan-crop findings (2026-12-15):
  - Blind Pro judge (`judge/report.txt`): 3 spots on 3 pages (`p0005`, `p0086`, `p0194`), all verified on magnified scan crops: `p0005` `“T<sc>oo</sc> C<sc>urious</sc>,” …` confirmed; `p0194` uniform-cap colophon `COLSTON AND COMPANY, PRINTERS, EDINBURGH.` confirmed, and `p0006` title verso harmonized from `C<sc>olston</sc> A<sc>nd</sc> C<sc>ompany</sc>,` to uniform-cap `COLSTON AND COMPANY,` after crop check.
  - All 19 chapter openings inspected on composite scan crops: corrected 5 `<sc>` capitalizations (`p0056` `A<sc>lbert</sc> V<sc>ane</sc>`, `p0076` `M<sc>ajor</sc> E<sc>scombe</sc>`, `p0086` `A<sc>lbert</sc> V<sc>ane</sc>’s`, `p0138` `M<sc>ajor</sc> E<sc>scombe</sc>`, `p0158` roman `As` matching `p0108`). Fixed `[[right]] ` spacing on `p0040` embedded letter.
  - Full-volume `worddiff.py` and 1-to-1 / 2-word `_djvu.txt` sweep: confirmed 0 dropped lines/words across all 192 leaves, and caught 6 dialect normalizations/misreads across 5 pages that both Pro and Flash had smoothed over (`p0021` `perhaps`→`berhaps`, `p0026` `cheap`→`sheap`, `p0064` `always`→`alvays` and `window`→`vindow`, `p0091` `beeples`→`beoples`, `p0193` `would`→`vould`), all confirmed on magnified scan crops and restored to print.
  - All `preflight.py` observe lists (`hyphen-joins`, `quote-balance`, `accents`, `rare-forms`, `catchwords`) and drafter-flagged typos verified on magnified scan crops:
    - **21** unmistakable printer’s errors marked with `[[corr printed|corrected]]`: `p0016` (`”`→`“`), `p0026` (`buunds`→`bounds`), `p0082` (`accomodate`→`accommodate`), `p0089` (`in in`→`in` across line break), `p0097` (`I’ll`→`“I’ll`), `p0102` (`alreadydeveloped`→`already developed`), `p0105` (`’`→`”`), `p0106` (`mirror`→`mirror.`), `p0125` (`onw`→`own`), `p0128` (`No,”`→`“No,”`), `p0150` (`’`→`”`), `p0156` (`presence`→`presence.`), `p0157` (`moment`→`moment.`), `p0164` (`‘`→`“`), `p0169` (`Major`→`Major.` and `‘`→`“`), `p0175` (`his.reflections.`→`his reflections.`), `p0177` (`plans.?`→`plans?`), `p0179` (`’it.`→`it.`), `p0180` (`Your`→`“Your`), `p0193` (`replained`→`replied`).
    - Confirmed authentic dialect preserved unmarked: `p0018` `bot`, `p0062` `vons`, `p0106` `delling`, `p0108` `sbare`, `p0194` `faid`.
    - Confirmed retained as printed per `notes/style.md`: `p0040` `It thus worded,—`, `p0073` `She felt that she not acting courteously`, `p0175` `the house of the Escombe’s`.
    - `keep_hyphens`: none needed (all 9 page-break hyphen joins yield standard unhyphenated words: `preserved`, `reflected`, `prohibitive`, `unpleasant`, `remembered`, `himself`, `reproaches`, `reflections`, `proposal`).
    - `catchwords` (`p0182`→`p0183` `“For her sake?”` / `“For her sake.”`): confirmed genuine dialogue echo, not a catchword.
    - `accents` (`a`/`à`): all 11 `à` occurrences confirmed in French phrases (`à la Watteau`, `vis-à-vis`, `tête-à-tête`, `à la soubise`, etc.).
  - HTML preview built into `/tmp/novels/his-other-self-goodman/preview` and visually verified via headless Chrome screenshots (`index.html`, `01.html` title page + Greek epigraph, `02.html` dedication, `03.html` Ch. I, `06.html` Ch. IV + `p0040` letter, `20.html` Ch. XVIII + `p0184` letter, `21.html` Ch. XIX ending).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Intake | 2026-12-15 | book-goodman | 198 fetched / 192 to transcribe (`p0003-p0194`) | Spotless Fisher scan; Drive cached (`1salSL6_0ZAh1_zoCTR2v2pZluwlcAjbD`); cover cropped; 8 draft batches prepared |
| Draft | 2026-12-15 | Gemini Pro (+ `ocr_fallback.py`) | 192 (`p0003-p0194`) | 190 direct Pro + 2 fallback (`p0028`, `p0145`) |
| Verify + Judge | 2026-12-15 | Gemini Flash + Gemini Pro judge | 192 | 5 Flash edits (0 skipped); 3 blind Pro judge spots (all high confidence) |
| Stage 4 verify | 2026-12-15 | book-goodman | 192 | All 19 chapter openings + 29 magnified crops + full `_djvu.txt` 1-to-1 diff; 6 dialect/misread fixes, 5 `<sc>` fixes, 1 colophon fix, 21 `[[corr]]` marks; `preflight.py --skip-epubcheck --skip-odt` = 0 to fix, 0 waived; HTML preview verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-15 | `preflight PASS: his-other-self-goodman v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, accents 1, rare-forms 5, serial-commas 4, catchwords 1 — tools@35e333685 2026-12-15` | corpus `quality_audit.py` | First publication (170th novel; 192 pp. [190 Pro + 2 fallback `p0028`/`p0145`], 57,575 reading words, 21 `[[corr]]`, 21 reading divisions, `cover` carousel). |

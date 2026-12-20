# A Woman in the Case: A Story — Bessie A. Turner (1875)

IA: `womanincasestory00turn` (The Library of Congress; 304 leaves, 300 ppi).
Eligibility: Checked 2026-12-19 (`data/queue.json`): Rule 1: complete 300 ppi Library of Congress scan on IA with `_jp2.zip` (304 images, 0 `_scandata.xml` Deletes, continuous printed pp. 9–288 with 0 gaps, ending cleanly with Ch. XXXIX and “THE END.” on p. 288). Rule 2: original English novel published in 1875 (New York: G. W. Carleton & Co. / London: Low, Son & Co., MDCCCLXXV, 1 vol.; by Miss Bessie Turner / Bessie A. Turner). Rule 3: not in Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, Penn Online Books Page, A Celebration of Women Writers, Wright American Fiction HTML, or Google quoted-phrase search. Rule 4: Open Library and Google Search show only 1875–1876 Carleton/Belford editions, 1970/1982 Wright & CIHM microforms, and 2006 UMich POD scan replicas; no post-1914 trade or scholarly print edition found. Rule 5: published before 1914.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, HTML preview verified, `READY TO PUBLISH`) | Next step: `tools/publish.py woman-in-the-case-turner` (by coordinator)

## Page map
- `p0000`: colour card (`hidden_leaves: [0]`)
- `p0001`: front cover (dark blind-stamped cloth with publisher monogram “CARLETON” only; no title)
- `p0002`: front pastedown with Library of Congress bookplate (`PZ3 .T8513 W Copy 2`)
- `p0003`–`p0009`: blank flyleaves/endpapers
- `p0010`: frontispiece (Albertype portrait of Bessie A. Turner with facsimile signature and credit “ALBERTYPE, E. BIERSTADT, NEW YORK.”)
- `p0011`: title page (“A WOMAN IN THE CASE. A Story, BY MISS BESSIE TURNER. … NEW YORK: G. W. Carleton & Co., Publishers. LONDON: LOW, SON & CO. MDCCCLXXV.”) with Carleton publisher’s device (`images/p0011-1.jpg`)
- `p0012`: copyright & printer imprint verso (`Copyright, 1875, by G. W. CARLETON & CO.` / `JOHN F. TROW & SON, PRINTERS AND STEREOTYPERS, 205-213 East 12th St., NEW YORK.`)
- `p0013`: Preface (signed `B. T.`, `NEW YORK, October, 1875.`)
- `p0014`: blank verso (`[[blank]]`)
- `p0015`–`p0016`: Contents (pp. [7]–8; Chapters I–XXXIX)
- `p0017`–`p0296`: main text, Chapters I–XXXIX, printed pp. 9–288 continuously (note printer’s folio misprint `157` for `167` on `p0175`; ending with “THE END.” on p. 288)
- `p0297`–`p0301`: blank endpapers (auto-numbered 289–293 in IA `_scandata.xml`, visually confirmed blank)
- `p0302`: rear cover (Library of Congress barcode)
- `p0303`: rear colour card (`hidden_leaves: [303]`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), `_scandata.xml` (0 Deletes, 0 page-number gaps), pixel-dimension and ink-extent scans across all 304 leaves, and 15 full-size leaves (`p0001`, `p0010`, `p0011`, `p0012`, `p0013`, `p0015`, `p0016`, `p0017`, `p0060`, `p0115`, `p0119`, `p0170`, `p0230`, `p0295`, `p0296`) checked 2026-12-20; problems: none.

## Decisions
- Front cover (`p0001`) carries only the publisher’s blind-stamped “CARLETON” monogram without the book title, so `images/cover.jpg` is cropped from the title page (`p0011`, 616×1000 px).
- Frontispiece portrait (`p0010`) cropped as `images/p0010-1.jpg` (653×1000 px); title-page Carleton publisher’s device (`p0011`) cropped as `images/p0011-1.jpg` (300×278 px). Standard decorative chapter headpieces/tailpieces omitted from page files.
- Drop-head title `A WOMAN IN THE CASE.` removed from `p0017`; blank verso `p0014.txt` added (`[[blank]]`) so the leaf sequence `p0010`–`p0296` is unbroken (287 page files).
- Direct Pro drafting hit systematic recitation blocks after 17 pages (`p0010`–`p0013`, `p0015`, `p0061`–`p0066`, `p0070`, `p0086`–`p0090`); the remaining 269 pages were drafted via `tools/ocr_fallback.py` (local Tesseract OCR + Pro JSONL corrections, 0 skipped patches after fixing 5 find-string mismatches) and recorded in `draft/fallback.json` and `book.json` `notes_on_text`.
- `keep_hyphens: ["p0019"]` (`pale-featured`).
- 13 confirmed printer’s errors marked with `[[corr printed|corrected]]` after zoomed scan-crop verification: `p0042` (`Russell.”`→`Russell.`, `now`→`“now`), `p0067` (`John.`→`John,`), `p0109` (`you you`→`you`), `p0128` (`aud`→`and`), `p0167` (`daughtes`→`daughters`), `p0210` (`manners`→`manners.`), `p0212` (`chamber.`→`chamber`), `p0228` (`acquainance`→`acquaintance`), `p0237` (`quarrei`→`quarrel`), `p0247` (`‘Have`→`“Have`), `p0249` (`‘“Bob`→`‘Bob`), `p0290` (`you?” Bless`→`you? Bless`).
- 3 transcription fixes applied after zoomed crop review (`p0091` `“’Arry`→`‘’Arry`, `p0109` `Russéll`→`Russell`, `p0192` `remem,bered`→`remembered`), plus 9 chapter drop-cap openings standardized from `<sc>` to full caps to match the printed book.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-20 | Gemini Pro | 17 | `p0010`–`p0013`, `p0015`, `p0061`–`p0066`, `p0070`, `p0086`–`p0090`; remaining pages hit recitation blocks |
| Draft (fallback) | 2026-12-20 | Tesseract + Gemini Pro | 269 | 7 parallel Pro JSONL correction tasks; 0 skipped patches after fixing 5 find-string mismatches; 286/286 complete; 5 files normalized |
| Verify | 2026-12-20 | Gemini Flash | 286 | 12 verify batches; 34 corrections applied, 0 skipped, 0 normalized; 1 unjudged inline-markup/para edit (`p0045`) verified right on scan |
| Judge | 2026-12-20 | Gemini Pro (blind) | 21 | 21 spots on 21 pages (`draft: 1`, `verified: 20`); all 5 `judge/report.txt` items verified right on zoomed scan crops |
| Preflight & Worddiff | 2026-12-20 | Tools + visual crop checks | 287 | `worddiff.py`: 0 dropped lines/sentences (all 22 flags are running heads/frontispiece noise); `preflight.py`: `PASS` (`0 to fix`, epubcheck 0/0/0, ODT ok); HTML preview verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-20 | `preflight PASS: woman-in-the-case-turner v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, folios 2, quote-balance 7, contents 1, openings 1, accents 1, rare-forms 1, catchwords 1 — tools@a8591a695 2026-12-20` | — | Ready to publish (41 reading divisions, 58,428 reading words, 13 `[[corr]]`) |

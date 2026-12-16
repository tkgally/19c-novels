# Dinna Forget: A Novel in One Volume — John Strange Winter (1890)

IA: `dinnaforgetnovel00wint` (Thomas Fisher Rare Book Library, University of Toronto; 230 leaves, 360 ppi).
Eligibility: checked 2026-12-16: complete 360 ppi UofT Fisher scan on IA (`_jp2.zip`; continuous pp. `[9]`–`214` ending `THE END.` + printer colophon, 0 gaps, 0 internal Deletes); original 1890 English novel by John Strange Winter [pseud. of Henrietta Eliza Vaughan Stannard, 1856–1911] (London: Trischler and Company, 1 vol.); not on PG, Standard Ebooks, Wikisource, Faded Page, OBP, or CWW; no post-1914 non-POD print edition.

## Status
Stage reached: Stage 4 complete (structure, crop checks, `worddiff.py`, and preflight cleanup) | Next step: full preflight (`epubcheck` + LibreOffice ODT), HTML visual inspection, and publication

## Page map
- `p0000` colour card (`hidden_leaves`, omitted)
- `p0001` front pictorial paper cover (`PRICE ONE SHILLING. / DINNA FORGET / By JOHN STRANGE WINTER / LONDON: TRISCHLER & CO., 18, NEW BRIDGE STREET, E.C.`; source for `images/cover.jpg`, omitted from transcription)
- `p0002`–`p0004` third-party commercial ads (Beecham’s Pills, Blenkiron’s Braces, Whelpton’s Pills; omitted)
- `p0005` half-title (`DINNA FORGET.`, `front`, `reading: false`)
- `p0006` third-party commercial ads (Hayman’s Balsam, Matthew’s Fuller’s Earth, Rowland’s Rondeletia; omitted, `hidden_leaves`)
- `p0007` title page (`DINNA FORGET. / A Novel. / IN ONE VOLUME. / BY JOHN STRANGE WINTER ... London: TRISCHLER AND COMPANY, 18, NEW BRIDGE STREET, E.C. / 1890.`, `titlepage`)
- `p0008` third-party commercial ad (Pond’s Tooth Paste; omitted, `hidden_leaves`)
- `p0009` printed Contents (`CONTENTS.`, Chapters I–XX, `contents`, `reading: false`)
- `p0010` third-party commercial ads (To Stout People / The Aurophone; omitted, `hidden_leaves`)
- `p0011`–`p0216` body text, Chapters I–XX, pp. `[9]`–`214` (206 pages), ending `THE END.` and printer’s colophon (`W. WILFRED HEAD AND MARK, Printers, Fleet Lane, Old Bailey, E.C.`) on `p0216`
- `p0217` third-party commercial ad (John Brinsmead & Sons’ Pianofortes; omitted, `hidden_leaves`)
- `p0218`–`p0225` 8 pages of publisher’s book advertisements (List of Works by John Strange Winter, *Harvest*, Works by John Strange Winter, *The Crooked Billet*, *A Russian Princess*, *Madame Midas*, *The Girl from Malta*; `advertisements`, `reading: false`)
- `p0226`–`p0228` third-party commercial ads (Chlorodyne, Oetzmann & Co., Pears’ Soap back cover; omitted)
- `p0229` colour card (`hidden_leaves`, omitted)

Scan check: all 6 contact sheets, full-book dimension & vertical ink-extent check, `_scandata.xml` pagination continuity check (`p0012`–`p0216` = pp. 10–214, 0 gaps), and 14 full-size leaves (`p0001`, `p0005`, `p0007`, `p0009`, `p0011`, `p0020`, `p0056`, `p0107`, `p0150`, `p0198`, `p0206`, `p0216`, `p0218`, `p0222`) visually verified 2026-12-16; problems: none (note: vertical paper fold in scanned leaf `p0155`–`p0156`, pp. 153–154).

## Decisions
- `images/cover.jpg` (`628 × 1000` px, 170 KB) cropped from full-colour front pictorial cover `p0001`. No interior illustrations or decorative ornaments in the novel body; removed uncropped `[[image: royal coat of arms]]` on non-reading rear ad leaf `p0223`.
- Transcribing 217 leaves (`5,7,9,11-216,218-225`): half-title, title page, printed contents, all 206 body pages (Chapters I–XX), and 8 pages of Trischler & Co. / John Strange Winter book advertisements; omitting third-party commercial product ads (`p0002`–`p0004`, `p0006`, `p0008`, `p0010`, `p0217`, `p0226`–`p0228`), with interior excluded leaves `[6, 8, 10, 217]` listed in `source.hidden_leaves` alongside colour cards `[0, 229]`.
- Typography & structure: clean 360 ppi Victorian roman type; all 20 chapter openings confirmed on scans as 2-line drop-caps followed by full capitals (`IT`, `DOROTHY STRODE`, …, `BY`); drop-head `DINNA FORGET. / BY / JOHN STRANGE WINTER...` above `CHAPTER I.` on `p0011`, running heads, and bottom-right signatures omitted; `keep_hyphens: ["p0144", "p0170"]` (`decent-looking`, `honest-looking`).
- Drive cache uploaded to folder `dinna-forget-winter` (`1fbk_afvEzTEbyVSU0vvyTBSi0OHuSwlp`), 7 parts (55.4 MB).
- Stage 4 crop & sweep fixes (verified on 3x–5x crops via `crop_spot.py`):
  - Marked **21** unmistakable 1890 compositor typos `[[corr printed|corrected]]`: `p0023` (`drawing-roem`), `p0027` (`couldn t`), `p0030` (`need,`), `p0031` (`intoa`), `p0054` (`ne`), `p0075` (`home.`), `p0092` (`Aylmert his`, `‘However,`), `p0102` (`1`), `p0103` (`lenthg`), `p0105` (`Dorothy,`), `p0110` (`“Eh?’`), `p0151` (`Dck`, `mnid`), `p0158` (`wirdow`), `p0171` (`docr`), `p0172` (`it`), `p0198` (`au`), `p0205` (`quarter`), `p0206` (`anxiety.`), `p0212` (`door`).
  - Confirmed `p0051` (`money,`) is a broken-tailed comma (transcribed `,`); `p0033` (`barra[[supplied ck]]`) is ink-loss/type-bite; leaf `p0155`–`p0156` (pp. 153–154) has a vertical paper crease pinching one narrow column of letters (kept `p0155` `back` / `see` and restored `p0156` `the`, `hunting`, `woman`, `there`, `gallantry` as plain text); rising metal spaces on `p0193` (`see [you`) and `p0212` (`I[ ]got`) stay omitted; authentic dialect/period spellings (`p0034` `yo`, `p0108` `countrie`, `p0126` `slavey`, `p0127` `or a should`, `p0133` `’ansom`, `p0141` `wiolets`, `p0154` `’orspital`, `p0156` `had laid`) stay unmarked.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1. Setup & crops | 2026-12-16 | — | 230 scanned / 217 targeted | Drive cached (7 parts, 55.4 MB); cover `images/cover.jpg` cropped from `p0001` |
| 2. Draft | 2026-12-16 | Gemini Pro + Tesseract/Pro fallback | 217 | 15 direct Pro (`p0033`–`p0047`), 202 `ocr_fallback.py` (`p0005`, `p0007`, `p0009`, `p0011`–`p0032`, `p0048`–`p0216`, `p0218`–`p0225`); normalized |
| 3. Verify & judge | 2026-12-16 | Gemini Flash + Pro judge | 217 | 31 spots on 28 pages (27 verified, 4 draft) |
| 4. Structure, crops, worddiff & preflight prep | 2026-12-16 | Gemini Pro | 217 | Full `worddiff.py` (0 dropped words/lines); inspected all 31 judge spots, `review.py` diffs, all preflight `observe` lists, rare-word/2-letter/capitalized/paragraph-end sweeps, front matter, letters, `p0216`, and ads `p0218`–`p0225` on 3x–5x scan crops; 21 `[[corr]]` marked, `p0051` broken comma fixed, 5 `p0156` crease words restored, `p0223` ad image ref removed; `preflight.py --skip-epubcheck --skip-odt`: 0 to fix, 0 waived |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: dinna-forget-winter v1 — 0 to fix, 0 waived; to look at: hyphen-joins 1, rare-forms 3, serial-commas 6, lowercase-after-stop 1, catchwords 2 — tools@1dce0872b 2026-12-16` | periodic | First publication (192nd novel; 52,956 reading words; 21 reading divisions; pictorial cover & carousel). |

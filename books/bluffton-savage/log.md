# Bluffton: A Story of To-day — Minot J. Savage (1878)

IA: `blufftonstoryoft00savaiala` (University of California Libraries, UCLA SRLF; 268 leaves: `p0001`–`p0264`, `p0266`–`p0269`; no `_scandata.xml`).
Eligibility: Checked 2026-12-21 (see `data/queue.json`): complete 400 ppi CDL scan with `_jp2.zip`; original English novel published 1878 by Minot Judson Savage (1841–1918); no free digital reading edition elsewhere; no post-1914 print edition.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, ready to publish) | Next step: Stage 5 publication (`publish.py`, `carousel.py`, ledger/metrics/deploy).

## Page map
Formula for all front-matter and body text leaves: `printed page = leaf number − 6`.

- `p0001`: front cover (plain dark library buckram, no title)
- `p0002`: front pastedown (UCLA library bookplate)
- `p0003`–`p0004`: blank front flyleaf
- `p0005`: front flyleaf recto (handwritten “Marian J. Savage / Boston, Mass.” and stamp “10 CENTS EACH / 3 FOR 25”)
- `p0006`: blank
- `p0007`: title page (`BLUFFTON: / A STORY OF TO-DAY. / BY / M. J. SAVAGE. / BOSTON: / LEE AND SHEPARD, PUBLISHERS. / NEW YORK: / CHARLES T. DILLINGHAM. / 1878.`) — [p. 1]
- `p0008`: copyright page (`COPYRIGHT, 1878, BY LEE AND SHEPARD.` and `Franklin Press: Electrotyped and Printed by Rand, Avery, & Co., Boston.`) — [p. 2]
- `p0009`: `NOTE.` (dated `MAY, 1878.`) — p. 3
- `p0010`: blank — [p. 4]
- `p0011`–`p0012`: `CONTENTS.` — pp. 5–6
- `p0013`–`p0019`: Ch. I. *At the Levee* — pp. 7–13
- `p0020`–`p0028`: Ch. II. *On the Steamer* — pp. 14–22
- `p0029`–`p0035`: Ch. III. *Retrospect* — pp. 23–29
- `p0036`–`p0044`: Ch. IV. *First Sunday at Bluffton* — pp. 30–38
- `p0045`–`p0057`: Ch. V. *To the Cave* — pp. 39–51
- `p0058`–`p0066`: Ch. VI. *The Convalescence* — pp. 52–60
- `p0067`–`p0077`: Ch. VII. *Other Strands in the Thread* — pp. 61–71
- `p0078`–`p0089`: Ch. VIII. *Mark and Tom talk* — pp. 72–83
- `p0090`–`p0101`: Ch. IX. *A Game of Croquet, and Who won* — pp. 84–95
- `p0102`–`p0109`: Ch. X. *The Minister in His Work* — pp. 96–103
- `p0110`–`p0117`: Ch. XI. *Underground Rumblings* — pp. 104–111
- `p0118`–`p0128`: Ch. XII. *Mr. Forrest and Mrs. Grey* — pp. 112–122
- `p0129`–`p0139`: Ch. XIII. *A Soul come to Judgment* — pp. 123–133
- `p0140`–`p0151`: Ch. XIV. *The Offence* — pp. 134–145
- `p0152`–`p0161`: Ch. XV. *Madge entreats* — pp. 146–155
- `p0162`–`p0167`: Ch. XVI. *A Terrible Suspicion* — pp. 156–161
- `p0168`–`p0179`: Ch. XVII. *An Exchange at Maple City* — pp. 162–173
- `p0180`–`p0191`: Ch. XVIII. *The Council* — pp. 174–185
- `p0192`–`p0201`: Ch. XIX. *Tom Speaks* — pp. 186–195
- `p0202`–`p0213`: Ch. XX. *The Broken Ring* — pp. 196–207
- `p0214`–`p0224`: Ch. XXI. *Reconsideration* — pp. 208–218
- `p0225`–`p0234`: Ch. XXII. *The Revenge of Slighted Love* — pp. 219–228
- `p0235`–`p0243`: Ch. XXIII. *Adrift* — pp. 229–237
- `p0244`–`p0254`: Ch. XXIV. *A Strange Meeting* — pp. 238–248 (ends cleanly with `Franklin Press: Rand, Avery, & Co., Boston.` colophon at bottom of p. 248)
- `p0255`–`p0258`: Lee & Shepard publisher’s advertisements (*The Fall of Damascus*, *Voyage of the Paper Canoe*, *From Hand to Mouth*, *Seola*)
- `p0259`–`p0261`: blank rear flyleaves
- `p0262`: UCLA library date-due slip
- `p0263`: UCLA library barcode / call-number pastedown
- `p0264`: back cover (plain dark library buckram)
- `p0266`–`p0269`: colour / greyscale calibration cards (note `p0265` is not present in the IA archive)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`) and 16 full-size leaves (`p0007`, `p0008`, `p0009`, `p0011`, `p0012`, `p0013`, `p0045`, `p0062`, `p0090`, `p0110`, `p0111`, `p0129`, `p0162`, `p0202`, `p0237`, `p0254`) visually verified 2026-12-21; printed pagination runs continuously pp. 3, 5–248 with 0 missing, duplicated, clipped, or torn text pages. No illustrations or ornaments.

## Decisions
- Cover image: `p0001` is a plain dark library rebinding with no title; cropped full-colour title page `p0007` as `images/cover.jpg` (588×1000 px, 66 KB; `carousel` kind `title`).
- Chapter openings: magnified crop inspection in Stage 3/4 confirmed all 24 chapter openings use drop initial + small caps (`~1.25–1.3× x-height`, noticeably shorter than body capitals); harmonized Chs. XIX–XXIV (`p0192`, `p0202`, `p0214`, `p0225`, `p0235`, `p0244`) to `<sc>...</sc>` to match Chs. I–XVIII.
- Transcription range: `p0007`–`p0254` (248 leaves: title page, copyright, Note, blank verso `p0010`, Contents, and Chapters I–XXIV). Drop-head title on `p0013` omitted; author’s `Note` (`p0009`) set `"reading": true` (26 reading divisions total).
- `keep_hyphens`: `["p0248"]` (`oak-grove`).
- Stage 4 scan-crop fixes: removed 2 stray ink-speck periods (`p0014` `young. blood`, `p0040` `down. the`); restored printed space (`p0164` `fellers ’s`); removed `[[cont]]` across 6 stanza-end page breaks (`p0062`, `p0065`, `p0066`, `p0149`, `p0161`, `p0234`); un-nested `<verse>` from `<blockquote>` on `p0238`; confirmed dialect forms (`shufflin’`, `’postle`, `persume`, `insinuatin’`, `trampin’`) and `banding` unmarked; marked 7 scan-verified original printer’s errors with `[[corr]]`: `p0045` (`Richard’s|Richard`), `p0072` (`reed|reed.`), `p0165` (`‘|“`), `p0180` (`neighbors|neighbors’`), `p0224` (`’|”`), `p0232` (`Josè|José`), `p0252` (`opporunity|opportunity`).
- Word completeness (`worddiff.py`): 64,717 words, 0 dropped lines or sentences (only running headers, library bookplate, Contents, and trailing ads flagged).
- HTML check: built via `build_site.build_book` into `/tmp/novels/bluffton-savage/html_check` and verified `index.html`, `01.html` (Title Page), `02.html` (Note), `03.html` (Ch. I), `08.html` (Ch. VI verse), `25.html` (Ch. XXIII letters + verse), and `26.html` (Ch. XXIV + colophon).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1. Scan prep & Drive cache | 2026-12-21 | — | 268 leaves | 7 sheets + 16 full leaves checked; 9 parts uploaded to Drive folder `1F09FFbQkCf0jTX0YpXu2aBOingYJcHyV` |
| 2. Draft | 2026-12-21 | Gemini Pro | `p0007`–`p0254` (248) | 175 direct + 73 `ocr_fallback.py` (`p0110`, `p0128`–`p0146`, `p0158`–`p0181`, `p0190`–`p0216`, `p0253`–`p0254`), 0 skipped |
| 3. Verify & Judge | 2026-12-21 | Gemini Flash / Pro | 248 / 22 spots | 48 Flash corrections (0 skipped); blind Pro judge 22/22 (20 verified, 2 draft) |
| 4. Structure, spot-reads & preflight | 2026-12-21 | — | 248 | 7 `[[corr]]`, 6 chapter openings harmonized, `worddiff` 0 drops, HTML verified, `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: bluffton-savage v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, quote-balance 7, rare-forms 6, serial-commas 2 — tools@c94dd9cdf 2026-12-21` | — | Ready to publish (`epubcheck` 0/0/0, LibreOffice ODT ok) |

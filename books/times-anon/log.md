# The Times: A Novel — Anonymous (1811)

IA: `timesnovel01lond` (Vol. I; University of Illinois Urbana-Champaign; 212 leaves) & `timesnovel02lond` (Vol. II; University of Illinois Urbana-Champaign; 190 leaves).
Eligibility: re-checked 2026-12-06: Rule 1: complete 2-volume 500 ppi UIUC scans on IA (`_jp2.zip` in both volumes; London: Printed for Henry Colburn, 1811; Vol. I dedication + preface pp. [iii]–viii, body pp. [1]–186 continuous ending “END OF THE FIRST VOLUME.” + 2 pp. Colburn ads; Vol. II pp. [1]–172 continuous ending “THE END.”). Rule 2: original English domestic/epistolary novel, 1811 (`1700 <= year <= 1913`). Rule 3: no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, or quoted-phrase web search (`"in what relates to my beloved pupils" "Sir William Leslie"` = 0 hits). Rule 4: no post-1914 non-POD print edition found. Rule 5: published 1811 (< 1914).

## Status
Stage reached: Stage 4 complete — **READY TO PUBLISH** | Next step: `tools/publish.py times-anon`, `carousel.py add times-anon --kind title`, ledger/metrics/site updates (by coordinator).

## Page map
Volume I (`timesnovel01lond`, offset 0, 212 leaves `p0000`–`p0211`):
- `p0000` Delete (hidden) · `p0001` untitled library buckram cover (`823 T482 v.1`) · `p0002` UIUC bookplate pastedown · `p0003` blank flyleaf · `p0004` IA digitization stamp verso
- `p0005` Vol. I title page (`THE TIMES, / A NOVEL. / IN TWO VOLUMES. / VOL. I. ... 1811.`) · `p0006` printer imprint verso (*Richard Taylor and Co., Shoe Lane, London.*)
- `p0007`–`p0008` Dedication (`TO MRS. HAMILTON.`, unnumbered pp. [iii]–[iv])
- `p0009`–`p0012` Preface (`PREFACE.`, pp. [v]–viii)
- `p0013`–`p0125` Vol. I body, pp. [1]–113 (113 leaves)
- `p0126`–`p0127` Delete (hidden; visually verified uncropped duplicate retakes of pp. 112–113, `p0124`–`p0125`, sitting cleanly between continuous pp. 113 and 114)
- `p0128`–`p0200` Vol. I body continued, pp. 114–186 (73 leaves; ends `END OF THE FIRST VOLUME.` + printer colophon)
- `p0201`–`p0202` Publisher’s advertisements (`NEW NOVELS, ROMANCES, &c. Just published by H. COLBURN…`, items 1–20, 2 unnumbered leaves)
- `p0203`–`p0205` blank rear flyleaves/pastedown · `p0206` rear cover · `p0207`–`p0211` Delete / Color Cards / White Cards (hidden)

Volume II (`timesnovel02lond`, offset 1000, 190 leaves `p1000`–`p1189`):
- `p1000` Delete (hidden) · `p1001` untitled library cover (`823 T482 v.2`) · `p1002` UIUC bookplate pastedown · `p1003`–`p1004` blank flyleaves
- `p1005` Vol. II half-title (`THE TIMES. / VOL. II.`) · `p1006` printer imprint verso · `p1007` Vol. II title page (`VOL. II. ... 1811.`) · `p1008` blank verso with IA digitization stamp
- `p1009`–`p1180` Vol. II body, pp. [1]–172 (172 leaves; ends `THE END.` + printer colophon; `FRAGMENTS.` on `p1133` p. 125)
- `p1181`–`p1183` blank rear flyleaves/pastedown · `p1184` rear cover · `p1185`–`p1189` Delete / Color Cards / White Cards (hidden)

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), automated pixel-extent/height/darkness scan across all 402 leaves, and 24 full-size leaves checked 2026-12-06; problems: none (minor top-margin crease across leaf `p0129`/`p0130` pp. 115–116 slightly clips top of running folio `115`/`116` but all body text is completely legible; `p0126`–`p0127` confirmed duplicate retakes; no torn, clipped, or missing text pages; modern Roman type, no long-ſ; bottom-right catchwords and signatures present throughout).

## Decisions
- Cover image: Volume I front cover (`p0001`) is an untitled library buckram binding (`823 T482 v.1`), so `images/cover.jpg` is cropped from full-size colour Volume I title page (`p0005`).
- No illustrations or pictorial ornaments (only simple printer swell rules).
- Transcribed leaf range: `5-125,128-202,1005-1007,1009-1180` (371 leaves total; omits blank endpapers, library covers/bookplates, IA stamp leaves, colour/white cards, and verified duplicate `Delete` retakes `p0126`–`p0127`).
- Volume structure: no chapter headings (continuous narrative interspersed with letters and `FRAGMENTS.` on Vol. II p. 125); Volumes I and II will be `part` divisions in `book.json`, with Vol. II half-title/verso/title page (`p1005`–`p1007`) and Vol. I Colburn ads (`p0201`–`p0202`) kept in JSON only.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-06 | Gemini Pro | 371 (`p0005`–`p0125`, `p0128`–`p0202`, `p1005`–`p1007`, `p1009`–`p1180`) | 15 batches (`--batch-size 25`), 0 recitation blocks; `check-draft` 371/371 OK; `normalize.py` changed 135 files. |
| Verify | 2026-12-06 | Gemini Flash | 371 | 15 batches (`--batch-size 25`); 8 corrections applied, 0 skipped, 0 length outliers, 0 `[[cont]]` changes; 1 unjudged markup edit on `p0201` (`ISADORA of MILAN`, confirmed lowercase roman `of` on zoomed crop); 7 spots on 6 pages (`p0005`, `p0189`, `p0193`, `p0199`, `p1007`, `p1170`) prepared for blind Pro judge. |
| Judge | 2026-12-06 | Gemini Pro (blind) | 6 (7 spots) | `verified: 6, draft: 1`; `report.txt` (2 items) + all 7 spots verified on zoomed crops: restored periods on `p0005` (`BOND STREET.`, `1811.`) and uniform plain capitals on `p1007` (`ENGLISH AND FOREIGN PUBLIC LIBRARY,`); confirmed `p1170` uniform capitals (`TO THE LADY DOWAGER LESLIE.`) and `p0189`/`p0193`/`p0199` page-end hyphen fixes. |
| Stage 4 QA | 2026-12-06 | Main session | 372 (incl. blank verso `p1008`) | `worddiff.py` across both vols. vs. `_djvu.txt`: 0 dropped lines/words; fine-grained `_djvu.txt` + 62k-word corpus OOV sweep + magnified crop checks fixed 2 transcription errors (`p0035` `charining`→`charming`; `p1009` spurious pencil-mark comma after `perfidy`), confirmed period spellings (`headach`, `exhilirated`, `prophanation`, `unmixt`, `forgo`), and verified all 9 `[[corr]]` printer’s errors on zoomed crops (`p0071` `auguish`, `p0116` `snch`, `p0128` `chaming`, `p0165` `Ro ert`, `p0198` `clapsed`, `p1041` `or` & `deserve`, `p1087` `posssible`, `p1152` `supense`). Spot-read front matter, letters (`p0162`, `p1048`, `p1155`), and rendered HTML preview (`index.html`, `01.html`–`05.html`); `epubcheck` 0/0/0, LibreOffice ODT→PDF OK. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-06 | `preflight PASS: times-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 13, folios 1, accents 1, rare-forms 1, serial-commas 2 — tools@2f0a5a1c 2026-12-06` | Corpus quality audit pool (`data/audits.json`) | First publication (372 page files / 371 content leaves, ~47,000 reading words / 47,478 total words; 9 printer’s errors marked). |

# The Privateer: A Tale of the Sea — Anonymous (1848 [1821 sheets])

IA: `privateertaleofs01lond` (Vol. I; University of Illinois Urbana-Champaign; 228 leaves) and `privateertaleofs02lond` (Vol. II; University of Illinois Urbana-Champaign; 244 leaves).
Eligibility: re-checked 2026-12-06: complete 500 ppi UIUC scans on IA (`_jp2.zip` in both volumes); English novel originally printed 1821 (William Clowes, Northumberland-court) and reissued 1848 by Andrews, New Bond Street, London with cancel title pages (1700–1913); no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, or web search; no post-1914 non-POD print edition found (OCLC/COPAC record only the Illinois copy of this reissue); published pre-1914 (public domain).

## Status
Stage reached: Stage 4 complete — READY TO PUBLISH (`preflight PASS`, 440 page files, 62,162 reading words / 63,364 total words) | Next step: `publish.py privateer-anon` & `carousel.py add privateer-anon --kind title` via coordinator

## Page map
- **Volume I (`privateertaleofs01lond`, `p0000`–`p0227`, 228 leaves):**
  - `p0000` Delete (hidden) · `p0001` plain dark library cloth cover (call no. `823 P9391 v.1`, no title) · `p0002` library bookplate/endpaper · `p0003`–`p0004` blank flyleaves
  - `p0005` Vol. I title page (`THE PRIVATEER; A TALE OF THE SEA, IN TWO VOLUMES. ... VOL. I. LONDON: ANDREWS, NEW BOND STREET. 1848.`) · `p0006` blank verso (`[[blank]]`)
  - `p0007`–`p0218` text pp. [1]–212 (9 chapters: Ch. I `p0007` [1], Ch. II `p0029` [23], Ch. III `p0049` [43], Ch. IV `p0072` [66], Ch. V `p0103` [97], Ch. VI `p0123` [117], Ch. VII `p0144` [138], Ch. VIII `p0166` [160], Ch. IX `p0193` [187]; ends `p0218` p. 212 `END OF VOL. I.` + `LONDON, PRINTED BY WILLIAM CLOWES, Northumberland-court.`)
  - `p0219`–`p0221` blank flyleaves/endpaper · `p0222` back cover (barcode) · `p0223`–`p0227` Delete / Color Cards / White Cards (hidden)
- **Volume II (`privateertaleofs02lond`, `p1000`–`p1243`, 244 leaves):**
  - `p1000` Delete (hidden) · `p1001` plain dark library cloth cover (`823 P9391 v.2`) · `p1002` library bookplate/endpaper · `p1003`–`p1004` blank flyleaves
  - `p1005` Vol. II title page (`... VOL. II. LONDON: ANDREWS, NEW BOND STREET. 1848.`) · `p1006` blank verso (`[[blank]]`)
  - `p1007`–`p1229` text pp. [1]–219 (8 chapters as printed — chapter numbering jumps directly from Chapter III at `p1051` p. 45 to Chapter V at `p1067` p. 61 with continuous pagination; p. 143 misnumbered `141` on `p1149`: Ch. I `p1007` [1], Ch. II `p1027` [21], Ch. III `p1051` [45], Ch. V `p1067` [61], Ch. VI `p1081` [75], Ch. VII `p1111` [105], Ch. VIII `p1141` [135], Ch. IX `p1195` [187]; ends `p1229` p. 219)
  - Verified duplicate `Delete` retake pairs (hidden in scandata, excluded from transcription): `p1154`–`p1155` (hand-obscured retakes of pp. 150–151, sitting cleanly between continuous `p1153` p. 147 and `p1156` p. 148; clean pp. 150–151 at `p1158`–`p1159`) and `p1212`–`p1213` (hand-obscured retakes of pp. 190–191, sitting cleanly between continuous `p1211` p. 203 and `p1214` p. 204; clean pp. 190–191 at `p1198`–`p1199`).
  - `p1230` unnumbered verso of p. 219 (`FINIS.` + `L<sc>ondon</sc>: PRINTED BY W[[corr -|.]] CLOWES, Northumberland-court.`)
  - `p1231`–`p1234` 4 unnumbered pages of J. Andrews’s Circulating Library notice, publisher’s book list, Terms of Subscription, and Conditions and Regulations (from the 1821 sheets; JSON only)
  - `p1235`–`p1237` blank flyleaves/endpaper · `p1238` back cover (barcode) · `p1239`–`p1243` Delete / Color Cards / White Cards (hidden)
- **Scan check:** All 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`), a pixel-extent height/corner check across all 472 prepared leaves (all text leaves uniform 119/120 paper height, zero torn corners or clipped margins), and 18 full-size leaves inspected 2026-12-06; problems: none (two `Delete` retake pairs verified as duplicates). No illustrations or decorative ornaments (typographic rules only).

## Decisions
- Cover image: Vol. I title page (`p0005`) cropped from full-size colour scan (`images/cover.jpg`, 640×1000 px, 49 KB), because front board (`p0001`) is plain dark library cloth with no title.
- Chapter openings use a tall initial followed by true small capitals (`I<sc>t</sc>`, `T<sc>he</sc>`), verified on scans.
- Volume II printed chapter numbering omits Chapter IV (jumping from Chapter III on p. 45 to Chapter V on p. 61 with continuous pagination) and misnumbers p. 143 as `141` (`p1149`); both kept as printed and noted in `notes_on_text`.
- Volume II p. 10 (`p1016`): `but by [[supplied the]] events` resolves top-right corner paper abrasion verified on 500 ppi colour crop.
- Scottish patronymic `M‘Kay` (169×) / `M’Kay` (2× on `p1153`, `p1179`), period spellings (`embarassment`, `substracted`, `breaths`, `thousandeth`, `duett`, `dont-ye`, `wont`, `befal`, `protegée`/`protégée`, `subpœnâ`/`subpœna`), and epigraph archaisms kept strictly as printed.
- Zoomed-crop QA across all 10 judge spots, `judge/report.txt`, all preflight `observe` lists, corpus OOV sweep, paragraph-end sweep, and anomaly sweep:
  - Fixed 11 scan-verified transcription/markup items: reverted judge/Flash speck comma on `p0186` (`this wood`) and hallucinated comma on `p1207` (`The dark lowering eye`); fixed `p1078` `countenauce`→`countenance` (clean `n` on crop), `p1168` `word.——he`→`word——he` (mid-height broken dash dot), `p0049` `C<sc>oriolanus</sc>.`, `p0076` added missing `[[cont]]`, `p1111` moved `[[right]]` outside `</blockquote>`, and removed `[[cont]]` from 4 new-stanza verse page tops (`p0038`, `p0102`, `p0218`, `p1050`).
  - Marked 30 crop-verified `[[corr]]` printer’s errors (including `p0169` `decipline`, `p0204` `aonther`, `p0215` `heb rooded`, `p1055` `Henry,,`, `p1058` `the the`, `p1069` `she was`, `p1091` `chose`, `p1105` `deliverry`, `p1124` `heheld`, `p1179` `quèstion` & `Sir,’,`, `p1230` `W-`, `p1232` `prevading` & `exceedlngly`, plus 16 missing/stray quotation marks & missing full stop on `p0098`).
- Andrews Circulating Library pages (`p1231`–`p1234`) transcribed for JSON only (`kind: "advertisements"`, `reading: false`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-06 | Gemini Pro | 438 | 18 batches (`p0005`, `p0007`–`p0218`, `p1005`, `p1007`–`p1153`, `p1156`–`p1211`, `p1214`–`p1234`), 0 recitation blocks; `normalize.py` changed 209 files |
| Verify | 2026-12-06 | Gemini Flash | 438 | 18 batches; 11 corrections applied, 0 skipped, 0 `[[cont]]` changes; 1 unjudged markup edit (`p0171` roman `et`) and 2 length outliers (`p1167`/`p1168` page-break alignment) verified on scans; 10 spots on 9 pages queued for blind Pro judge |
| Judge | 2026-12-06 | Gemini Pro | 9 | 10 spots (`verified: 9, draft: 1`); all 10 spots verified on zoomed crops (reverted `p0186` speck comma & `p1207` hallucinated comma; marked `p1043` `right.’` and `p1230` `W-` as `[[corr]]`) |
| Stage 4 QA | 2026-12-06 | Main session | 440 | `worddiff.py` across both volumes (0 dropped lines/words); corpus OOV + paragraph-end + anomaly sweeps; 38 crop-verified edits + 2 blank versos (`p0006`, `p1006`); HTML preview verified (20 reading pages, 62,162 reading words / 63,364 total); `preflight.py` PASS |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-06 | `preflight PASS: privateer-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, folios 2, verse-joins 3, accents 3, rare-forms 12, serial-commas 1 — tools@17cf801e 2026-12-06` | Periodic corpus audit (`data/audits.json`) | First publication (ready to publish). |

# The Armenians: A Tale of Constantinople — Charles MacFarlane (1830)

IA: `armenianstaleofc01macf`, `armenianstaleofc02macf`, `armenianstaleofc03macf` (University of Illinois Urbana-Champaign; 354 + 350 + 372 = 1,076 leaves).
Eligibility: checked 2026-12-23 (`data/queue.json`): original English historical novel by Charles MacFarlane (1799–1858), first edition 1830 (London: Saunders and Otley, 3 vols., dedicated to Thomas Hope). Complete 500 ppi UIUC scans with `_jp2.zip` for all three volumes. No free digital reading edition elsewhere (checked PG, Standard Ebooks, Wikisource, Faded Page, Penn Online Books Page) and no post-1914 reset print edition. Author died >70 years ago.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, `0 to fix`) | Next step: `@coordinator` to run `publish.py`, `carousel.py`, and update `notes/metrics.md` / `data/queue.json`.

## Page map

### Volume I (`armenianstaleofc01macf`, offset 0, 354 leaves `p0000`–`p0353`)
- `p0000` Delete · `p0001` dark library cover · `p0002` UIUC bookplate · `p0003`–`p0004` blank · `p0005` IA digitization page · `p0006` blank
- `p0007` title page (`VOL. I.`) · `p0008` imprint (`Ibotson and Palmer`)
- `p0009`–`p0013` Dedication to Thomas Hope, Esq. (pp. [iii]–vii, dated London, April 25, 1830) · `p0014` blank verso
- `p0015`–`p0297` Body (pp. [1]–283): Ch. I `p0015` (p. [1]) · Ch. II `p0052` (p. 38) · Ch. III `p0080` (p. 66) · Ch. IV `p0119` (p. 105) · Ch. V `p0158` (p. 144) · Ch. VI `p0180` (p. 166) · Ch. VII `p0206` (p. 192) · Ch. VIII `p0261` (p. 247) · Ch. IX `p0281` (p. 267)
- `p0298` blank verso (p. [284])
- `p0299`–`p0342` Notes (pp. [285]–328; ends `END OF VOL. I.` + imprint)
- `p0343`–`p0347` blank · `p0348` back cover/barcode · `p0349` Delete · `p0350`–`p0351` color cards · `p0352`–`p0353` white cards

### Volume II (`armenianstaleofc02macf`, offset 1000, 350 leaves `p1000`–`p1349`)
- `p1000` Delete · `p1001` dark library cover · `p1002` UIUC bookplate · `p1003` blank · `p1004` IA digitization page · `p1005`–`p1006` blank
- `p1007` title page (`VOL. II.`) · `p1008` imprint (`S. Manning and Co.`)
- `p1009`–`p1301` Body (pp. [1]–293): Ch. I `p1009` (p. [1]) · Ch. II `p1049` (p. 41) · Ch. III `p1099` (p. 91) · Ch. IV `p1151` (p. 143) · Ch. V `p1177` (p. 169) · Ch. VI `p1231` (p. 223) · Ch. VII `p1270` (p. 262)
- `p1302` blank verso (p. [294])
- `p1303`–`p1337` Notes (pp. [295]–329; ends `END OF VOL. II.`) · `p1338` printer's imprint (`S. Manning and Co.`)
- `p1339`–`p1343` blank · `p1344` back cover/barcode · `p1345` Delete · `p1346`–`p1347` color cards · `p1348`–`p1349` white cards

### Volume III (`armenianstaleofc03macf`, offset 2000, 372 leaves `p2000`–`p2371`)
- `p2000` Delete · `p2001` dark library cover · `p2002` UIUC bookplate · `p2003`–`p2004` blank · `p2005` IA digitization page · `p2006` blank
- `p2007` title page (`VOL. III.`) · `p2008` imprint (`Gunnell and Shearman`)
- `p2009`–`p2315` Body (pp. [1]–307): Ch. I `p2009` (p. [1]) · Ch. II `p2040` (p. 32) · Ch. III `p2077` (p. 69) · Ch. IV `p2120` (p. 112) · Ch. V `p2142` (p. 134) · Ch. VI `p2182` (p. 174) · Ch. VII `p2211` (p. 203) · Ch. VIII `p2246` (p. 238)
- `p2316` blank verso (p. [308])
- `p2317` half-title `NOTES.` (p. [309]) · `p2318` blank verso (p. [310])
- `p2319`–`p2358` Notes (pp. [311]–350; ends `THE END.` + imprint)
- `p2359`–`p2360` Publisher's advertisements (`New Works Published by Saunders and Otley`)
- `p2361`–`p2365` blank · `p2366` back cover/barcode · `p2367` Delete · `p2368`–`p2369` color cards · `p2370`–`p2371` white cards

Scan check: all 27 contact sheets (1,076 leaves), 14 full-size leaves across all 3 volumes (`p0007`, `p0008`, `p0009`, `p0015`, `p0299`, `p0342`, `p1007`, `p1009`, `p1303`, `p1337`, `p2007`, `p2009`, `p2317`, `p2358`), `_scandata.xml` pagination continuity check (0 mismatches across all 1,007 numbered pages), and full-corpus PIL pixel-extent/aspect/black-pixel scan checked 2026-12-24; problems: none.

## Decisions
- Cover image: Vol. I front cover (`p0001`) is a plain dark library binding without a title; `images/cover.jpg` cropped from `--full` colour Vol. I title page (`p0007`).
- No illustrations or decorative ornaments in any volume.
- Volume II and III title pages/imprints, Volume III `NOTES.` half-title (`p2317`), and Volume III publisher's advertisements (`p2359`–`p2360`) transcribed for JSON only (`reading: false`).
- Five internal blank versos (`p0014`, `p0298`, `p1302`, `p2316`, `p2318`) added as `[[blank]]` page files.
- Removed drop-head title `THE ARMENIANS.` above `# Chapter I.` on `p0015`, `p1009`, `p2009`.
- Harmonized 12 `[[fnref N]]` endnote callouts in Vol. III (`p2123`–`p2216`) to `<sup>(N)</sup>` to match the other 305 callouts.
- Checked all 7 `judge/report.txt` items, all 23 unjudged inline-markup edits, and all `preflight.py` `misprints`, `rare-forms`, `quote-balance`, and `lowercase-after-stop` candidates against scans: marked 22 unmistakable printer's errors with `[[corr]]` (turned letters `aud`/`elegauce`/`postnre`/`womau`, dropped/wrong letters `sigh`/`cars`/`hehind`/`livelihod`/`reufsed`/`th`, missing parens in note callouts `6)`/`(10`, and misplaced/missing quotation marks), fixed 7 scan-verified transcription/markup errors (`p0041` `Buyukderè`, `p0303`/`p1324`/`p1328`/`p1330`/`p2070`/`p2357` italics, `p2019` `countenance`, `p2345` `hundred.”—`).
- Added 8 compound `keep_hyphens` entries (`p0038`, `p0186`, `p0282`, `p1061`, `p1249`, `p2028`, `p2068`, `p2096`) and 1 `chapter-levels` waiver in `book.json` for the 24 `## Chapter` subheadings inside the three Notes divisions.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-24 | Gemini Pro | 1,017 | 41 batches (`batch-01`–`batch-41`), 0 recitation blocks; `check-draft` 1,017/1,017; `normalize.py` changed 691 files. |
| Verify | 2026-12-24 | Gemini Flash | 1,017 | 41 batches + 3-page retry (`p2302`–`p2304`); `apply-verify` 1,017/1,017, 54 corrections (6 punctuation, 41 markup, 7 words), 0 skipped; 13 judge spots prepared. |
| Judge | 2026-12-24 | Gemini Pro | 13 spots | `{'draft': 4, 'verified': 9}`; all 7 `judge/report.txt` items and all 23 unjudged inline-markup edits inspected on scans. |
| Worddiff | 2026-12-24 | `worddiff.py` | 1,017 (149,219 words) | Vol. I: `djvu=52166 ours=50609 flagged=5`; Vol. II: `djvu=49064 ours=47846 flagged=3`; Vol. III: `djvu=52509 ours=50764 flagged=5` — 0 dropped lines, sentences, or words across all 3 volumes (all flagged spans are IA notices, running heads/signatures, imprints, or blank-top OCR noise). |
| Preflight | 2026-12-24 | `preflight.py` | 1,022 (incl. 5 blanks) | `PASS`, `0 to fix, 24 waived`; `epubcheck` 0/0/0; LibreOffice ODT->PDF OK; all 32 reading divisions + 5 JSON-only divisions verified. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | `preflight PASS: armenians-macfarlane v1 — 0 to fix, 24 waived; to look at: hyphen-joins 18, folios 2, quote-balance 13, accents 62, rare-forms 20, serial-commas 2, lowercase-after-stop 2 — tools@fec9efa25 2026-12-24` | — | Ready for publication. |

# Charles Vernon: A Transatlantic Tale — Henry Senior (1849)

IA: `charlesvernontra01seni` (Vol. I, 314 leaves in `_jp2.zip`), `charlesvernontra02seni` (Vol. II, 376 leaves in `_jp2.zip`) — University of Illinois Urbana-Champaign, 500 ppi (690 prepared leaves total; IA metadata `imagecount` lists 312 + 372 = 684).
Eligibility: re-checked 2026-12-11 via `ia.py meta` and web search: 1849 London Longman, Brown, Green, & Longmans first edition (2 vols., by Lieut.-Col. Henry Senior, 1794–1861); complete 500 ppi UIUC `_jp2.zip` scans for both volumes; no free digital reading edition on Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, Online Books Page, or quoted-phrase search (`"how five years have altered you, Captain Vernon"`: 0 hits); no post-1914 trade or scholarly print edition (only POD scan replicas such as Elibron/Adegi, Palala, Forgotten Books, Kessinger); published before 1914 (Rule 5 met).

## Status
Stage reached: Published v1 (124th published novel) | Next step: complete.

## Page map
- **Vol. I (`p0000`–`p0313`, 314 leaves; hidden `[0, 309, 310, 311, 312, 313]`; printed pp. [1]–292, Chapters I–XIII):**
  - `p0000` hidden Delete (black) · `p0001` plain dark library front board (no lettering) · `p0002` UIUC library bookplate (`823 Se55c v.1`) · `p0003`–`p0004` blank flyleaves · `p0005`–`p0006` IA digitization slip + blank verso
  - `p0007` half-title (`CHARLES VERNON. / VOL. I.`) · `p0008` half-title verso (printer’s imprint `London: / Spottiswoode and Shaw, / New-street-Square.`) · `p0009` title page (`VOL. I.`, London: Longman, Brown, Green, & Longmans, 1849) · `p0010` blank verso · `p0011` Preface (`Glassdrummond, / Ireland, 1848.`) · `p0012` blank verso
  - `p0013`–`p0304` body pp. [1]–292 (Chapters I–XIII; `p0013` unnumbered p. 1, `p0014`–`p0304` printed pp. 2–292 continuously with zero mismatches; `p0304` ends `END OF THE FIRST VOLUME.` + printer’s imprint `London: / Spottiswoode and Shaw, / New-street Square.`)
  - `p0305`–`p0307` blank flyleaves · `p0308` back board (UIUC barcode `3 0112 042028149`) · `p0309`–`p0313` hidden Delete, Color Cards, White Cards
- **Vol. II (`p1000`–`p1375`, 376 leaves; hidden `[0, 8, 9, 371, 372, 373, 374, 375]`; printed pp. [1]–353, Chapters I–XIV):**
  - `p1000` hidden Delete (black) · `p1001` plain dark library front board · `p1002` blank endpaper · `p1003` IA digitization slip · `p1004` UIUC library bookplate (`823 Se55c v.2`)
  - `p1005` half-title (`CHARLES VERNON. / VOL. II.`) · `p1006` half-title verso (printer’s imprint `London: / Spottiswoode and Shaw, / New-street-Square.`) · `p1007` title page (`VOL. II.`) · `p1008`–`p1009` hidden Delete (motion-blurred duplicate re-shoots of half-title verso and title page — EXCLUDED) · `p1010` blank verso
  - `p1011`–`p1363` body pp. [1]–353 (Chapters I–XIV; `p1011` unnumbered p. 1, `p1012`–`p1363` printed pp. 2–353 continuously with zero mismatches; `p1363` ends `THE END.`)
  - `p1364` final verso (printer’s imprint `London: / Spottiswoode and Shaw, / New-street-Square.`) · `p1365`–`p1366` publisher’s advertisements (`WORKS IN GENERAL LITERATURE.`, items I–XVIII, `London: Longman, Brown, Green, and Longmans.`)
  - `p1367`–`p1369` blank flyleaves · `p1370` back board (UIUC barcode `3 0112 042028131`) · `p1371`–`p1375` hidden Delete, Color Cards, White Cards
- **Transcription `--pages` range:** `p0007-p0304,p1005-p1007,p1010-p1366` (298 + 3 + 357 = **658 leaves**, including 3 blank versos `p0010`, `p0012`, `p1010`, the Vol. II final printer’s imprint `p1364`, and the 2-page Vol. II publisher’s advertisements `p1365`–`p1366`; excluding hidden duplicate leaves `p1008`–`p1009`).
- **Scan check:** All 18 contact sheets (`sheet-01.jpg`–`sheet-18.jpg`), a PIL pixel-extent/width/height/darkness scan across all 690 prepared leaves, `leaves.json` printed page-number continuity (0 mismatches across Vol. I pp. 2–292 and Vol. II pp. 2–353), and 21+ full-size leaves across both volumes (`p0001`, `p0007`–`p0013`, `p0030`, `p0080`, `p0180`, `p0240`, `p0304`, `p0305`, `p1005`, `p1007`, `p1011`, `p1179`, `p1269`, `p1363`–`p1365`) inspected 2026-12-11. Problems: none; all 10 short-extent body leaves (`p0092`, `p0169`, `p0203`, `p0304`, `p1030`, `p1083`, `p1178`, `p1204`, `p1236`, `p1342`) verified as normal chapter-end pages; no illustrations or decorative ornaments in either volume.

## Decisions
- Front boards (`p0001`, `p1001`) are plain library cloth rebindings without lettering; Volume I’s title page (`full/p0009.jpg`) is cropped (`0.06,0.05,0.90,0.92`, `556×1000`, JPEG q75) as `images/cover.jpg` and visually verified.
- No illustrations or decorative ornaments appear anywhere in either volume.
- Volume I (`charlesvernontra01seni`) and Volume II (`charlesvernontra02seni`) match their printed title-page volume numbers (`VOL. I.` on `p0009`, `VOL. II.` on `p1007`). Combined into one digital volume with 31 reading divisions (Title Page, Preface, Volume I + Chapters I–XIII, Volume II + Chapters I–XIV; 117,822 reading words) and 4 JSON-only divisions (Vol. I half-title `p0007`–`p0008`, Vol. II front matter `p1005`–`p1010`, Vol. II printer’s imprint `p1364`, Vol. II advertisements `p1365`–`p1366`).
- Chapter openings (and the Preface on `p0011`) use a normal initial capital followed by small capitals on the first word (e.g., `“L<sc>and</sc>!`, `A<sc>n</sc>`, `T<sc>he</sc>`), without drop caps; Vol. I Chapter XIII (`p0292`) is confirmed on the scan to be printed `As Cæsar` without small caps.
- Drop-head titles (`CHARLES VERNON.` + double rule) appear above `CHAPTER I.` on `p0013` and `p1011` and are omitted per style rules.
- Half-titles (`p0007`, `p1005`) and Vol. I title page (`p0009`) updated from `<sc>Vol.</sc>` / `<sc>In Two Volumes.</sc>` to full capitals (`VOL. I.`, `VOL. II.`, `IN TWO VOLUMES.`) matching the scans and Vol. II title page (`p1007`).
- Embedded letters are set full-width in body type across both volumes with opening `“` on each paragraph (no running margin quotes; `running_quotes.py` flagged only 3 nested quotations inside letters on `p0135`, `p0139`, `p0142` and was not applied). Inconsistent `<blockquote>` wrappers on `p1337`–`p1338`, `p1340`–`p1342`, `p1354`–`p1355` were removed after confirming full-width typography on `p1338.jpg` and `p1355.jpg`; multi-line address headers on `p0133` and `p0145` were joined onto single `[[right]]` lines matching `p1221` and `p1226`. One footnote appears in the novel (`p1268`, verified against scan).
- `keep_hyphens`: `["p0073", "p0117"]` (`lime-trees` across `p0072`→`p0073` matching `mango-trees` on `p0073`, and `mash-mash` across `p0116`→`p0117` matching `mash-mash` on `p0252`). Other non-trivial page-break joins (`merriment` `p0023`, `Vindegrave` `p0028`, `eternal` `p0288`, `dispirited` `p1153`, `persuading` `p1336`) and `Bar-` | `bara’s` (`p1144`→`p1145`) verified on scans.
- **Unjudged Flash inline-markup edits verified on zoomed crops:**
  - `p0040`: `creolice` confirmed roman on crop → kept Flash edit.
  - `p1366` item XII: `Mrs.` confirmed lowercase roman `rs` on crop → kept Flash edit.
  - `p1366` item XIII: `to my` confirmed small caps on crop → reverted Flash edit to `<sc>etters to my</sc>`.
  - `p1366` items XV–XVI: `M<sc>oore’s</sc>` and `S<sc>outhey’s</sc>` confirmed small-cap `’S` on crop → reverted Flash edits.
- **Blind judge spots (6 spots on 5 pages; judge chose 2 draft / 4 verified) verified on zoomed crops:**
  - `p0009`: `LIEUT.-COL. HENRY SENIOR.` confirmed full caps (draft kept).
  - `p0111`: `Vernon rose through` confirmed printed `rose` on crop (draft kept) and marked `[[corr rose|rode]]`.
  - `p0163`: `favorite racer,` confirmed comma on crop (verified kept).
  - `p1007`: `IN TWO VOLUMES.` and `VOL. II.` confirmed full caps (verified kept).
  - `p1167`: `——(here` confirmed 2-em dash on scan (verified kept).
- **Full-volume `_djvu.txt` completeness check (`worddiff.py`, default and `--min-net 2`):**
  - Vol. I (`p0`): `djvu=55319 ours=54036 flagged=3` (`p0007` bookplate, `p0064` & `p0230` running headers/stamps) — 0 dropped lines/words.
  - Vol. II (`p1`): initially flagged `p1224` (`-8/+0`, genuine dropped line `delightful to his friends, and who was so`, restored directly from `p1224.jpg`); re-run: `djvu=67173 ours=65405 flagged=4` (`p1005` IA slip, `p1036` header/signature, `p1270` garbled letter heading `Miss Vernon to Miss Vivian.`, `p1365` garbled ad item VIII) — 0 dropped lines/words.
- **Archaic spellings and dialect preserved unmarked (all verified on zoomed crops):** `negroe` (`p0039`), `’trong` (`p0235`), `tainting` and `Heidelberg tun` (`p1190`), `lik niger` (`p1287`), `Vindegrave` (`p0027`–`p0028`), French `à` (`cap-à-pie`, `tête-à-tête`, `à la militaire`, `à l’Amérique`).
- **Printer’s errors corrected with `[[corr printed|corrected]]` (13 total, all verified on zoomed crops/scans):**
  1. `p0094` (Vol. I p. 82): `[[corr “Ah said Vernon, stopping immediately,” is|“Ah,” said Vernon, stopping immediately, “is]]` — misplaced closing quote and missing opening quote around dialogue tag.
  2. `p0095` (Vol. I p. 83): `[[corr the|“the]]` — missing opening quote after `“Have I,” asked he,`.
  3. `p0111` (Vol. I p. 99): `[[corr rose|rode]]` — wrong letter (`s` for `d`) in `as Vernon rose through the cane pieces`.
  4. `p0164` (Vol. I p. 152): `[[corr personal personal|personal]]` — printed dittography.
  5. `p0215` (Vol. I p. 203): `[[corr H. V.”|“H. V.”]]` — missing opening quote on letter signature line.
  6. `p0301` (Vol. I p. 289): `[[corr as as|as]]` — line-break dittography.
  7. `p1051` (Vol. II p. 41): `[[corr of of|of]]` — line-break dittography.
  8. `p1133` (Vol. II p. 123): `[[corr Barcelona.”|Barcelona.]]` — stray closing quote ending indirect-speech paragraph.
  9. `p1139` (Vol. II p. 129): `[[corr No,|“No,]]` — missing opening quote starting dialogue paragraph.
  10. `p1143` (Vol. II p. 133): `[[corr Carlos.”|Carlos.]]` — stray closing quote ending narrative sentence.
  11. `p1161` (Vol. II p. 151): `[[corr ready.”|ready.]]` — stray closing quote ending indirect-speech paragraph.
  12. `p1174` (Vol. II p. 164): `[[corr rises.|rises.”]]` — missing closing quote ending dialogue paragraph.
  13. `p1336` (Vol. II p. 326): `[[corr himslf|himself]]` — dropped letter `e` in `himself`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1. Setup & Drive cache | 2026-12-11 | — | 690 (658 transcribed) | UIUC 500 ppi Vol. I + Vol. II; 0 scan defects; `cover.jpg` cropped from `p0009`. |
| 2. Draft | 2026-12-11 | Gemini Pro | 658 | Full transcription normalized. |
| 3. Second pass & judge | 2026-12-11 | Gemini Flash / Pro | 658 | 6 spots on 5 pages judged (`draft: 2`, `verified: 4`); 5 unjudged inline-markup edits + 1 spacing edit (`p0192`). |
| 4. Structure, crops, worddiff & fast preflight | 2026-12-11 | Gemini Pro | 658 | Restored dropped line on `p1224` (`worddiff.py`); verified all 5 unjudged Flash edits (kept 2, reverted 3 on `p1366`); verified all 6 judge spots & all preflight observe items on zoomed crops; normalized 7 `<blockquote>` letter pages & 2 multi-line address headers; marked 13 verified `[[corr]]` errors; `keep_hyphens` `["p0073", "p0117"]`; fast `preflight.py --skip-epubcheck --skip-odt`: `0 to fix, 0 waived`, `quote-balance` ok. |
| 5. Full preflight, HTML preview & publish | 2026-12-11 | — | 658 | Full `preflight.py` (`epubcheck` 0/0/0 + LibreOffice ODT conversion) `PASS`; verified rendered HTML TOC, Vol. I–II parts, and IA leaf URLs (`n8` on Vol. I title page, `n8` on Vol. II Ch. I across hidden `p1008`–`p1009`) in `/tmp/novels/site-vernon`; published via `tools/publish.py charles-vernon-senior` and added to cover carousel (`title`). |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-11 | `preflight PASS: charles-vernon-senior v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, folios 1, accents 1, rare-forms 5, serial-commas 5, catchwords 1 — tools@2b86204bf 2026-12-11` | — | First publication (124th novel). |

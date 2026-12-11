# Charles Vernon: A Transatlantic Tale — Henry Senior (1849)

IA: `charlesvernontra01seni` (Vol. I, 314 leaves in `_jp2.zip`), `charlesvernontra02seni` (Vol. II, 376 leaves in `_jp2.zip`) — University of Illinois Urbana-Champaign, 500 ppi (690 prepared leaves total; IA metadata `imagecount` lists 312 + 372 = 684).
Eligibility: re-checked 2026-12-11 via `ia.py meta` and web search: 1849 London Longman, Brown, Green, & Longmans first edition (2 vols., by Lieut.-Col. Henry Senior, 1794–1861); complete 500 ppi UIUC `_jp2.zip` scans for both volumes; no free digital reading edition on Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, Online Books Page, or quoted-phrase search (`"how five years have altered you, Captain Vernon"`: 0 hits); no post-1914 trade or scholarly print edition (only POD scan replicas such as Elibron/Adegi, Palala, Forgotten Books, Kessinger); published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 1 complete (fetched, prepared, inspected, Drive-cached, cover cropped, draft batches prepared) | Next step: Stage 2 Gemini Pro drafting (`wip/charles-vernon-senior/draft/batches/`).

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
- Volume I (`charlesvernontra01seni`) and Volume II (`charlesvernontra02seni`) match their printed title-page volume numbers (`VOL. I.` on `p0009`, `VOL. II.` on `p1007`).
- Chapter openings (and the Preface on `p0011`) use a normal initial capital followed by small capitals on the first word (e.g., `“L<sc>and</sc>!`, `A<sc>n</sc>`, `T<sc>he</sc>`), without drop caps.
- Drop-head titles (`CHARLES VERNON.` + double rule) appear above `CHAPTER I.` on `p0013` and `p1011`.
- Numerous embedded letters occur in both volumes with opening quotation marks at each paragraph; occasional footnotes appear (e.g., `p1268`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

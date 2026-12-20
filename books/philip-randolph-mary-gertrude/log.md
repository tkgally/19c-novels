# Philip Randolph: A Tale of Virginia — Mary Gertrude (1845)

IA: `philiprandolphta00mary` (Information and Library Science Library, University of North Carolina at Chapel Hill; 186 leaves in `_jp2.zip` / `_scandata.xml`, 500 ppi).
Eligibility: checked 2026-12-19 (`data/queue.json`): complete 500 ppi UNC scan with `_jp2.zip` (4 hidden/delete/color-card leaves at outer ends: 0, 183, 184, 185; continuous printed pagination pp. 6–177); original English historical novel published 1845 by D. Appleton & Co. (New York) and George S. Appleton (Philadelphia) under the pseudonym Mary Gertrude; no free digital reading edition elsewhere; no post-1914 trade/scholarly print edition; pre-1914 rule met.

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, 0 to fix, 0 waived; HTML preview inspected) | Next step: READY TO PUBLISH (`@coordinator`)

## Page map
- `p0000`: blank/delete (hidden)
- `p0001`: front cover (dark embossed cloth, series title "LIBRARY FOR MY YOUNG COUNTRYMEN", no book title)
- `p0002`: UNC library bookplate
- `p0003`: library lending slip
- `p0004`: frontispiece steel engraving (rotated 90° CCW in binding; wooded river/lake with canoes and boats; "Drawn by Lieut. Hood, R. N." / "Engd by E. Finden.") -> `images/p0004-1.jpg`
- `p0005`: title page (p. [3]) -> `images/cover.jpg`
- `p0006`: title verso (`[[blank]]`, IA digitization stamp only)
- `p0007`–`p0008`: Preface (pp. [5]–6, dated July, 1844)
- `p0009`–`p0179`: Novel text, Chapters I–XXIII (pp. [7]–177, ending cleanly with centered blackletter "My Hope." and "THE END."):
  - Ch. I `p0009` (p. [7]) · Ch. II `p0014` (p. 12) · Ch. III `p0019` (p. 17) · Ch. IV `p0029` (p. 27) · Ch. V `p0038` (p. 36) · Ch. VI `p0042` (p. 40) · Ch. VII `p0047` (p. 45) · Ch. VIII `p0052` (p. 50) · Ch. IX `p0061` (p. 59) · Ch. X `p0068` (p. 66) · Ch. XI `p0075` (p. 73) · Ch. XII `p0080` (p. 78) · Ch. XIII `p0085` (p. 83) · Ch. XIV `p0098` (p. 96) · Ch. XV `p0104` (p. 102) · Ch. XVI `p0111` (p. 109) · Ch. XVII `p0115` (p. 113) · Ch. XVIII `p0125` (p. 123) · Ch. XIX `p0133` (p. 131) · Ch. XX `p0145` (p. 143) · Ch. XXI `p0156` (p. 154) · Ch. XXII `p0162` (p. 160) · Ch. XXIII `p0167` (p. 165)
- `p0180`–`p0181`: rear endpapers (library stamp only)
- `p0182`: back cover
- `p0183`: blank/delete (hidden)
- `p0184`–`p0185`: color cards (hidden)

Scan check: all 5 contact sheets (`sheet-01.jpg`–`sheet-05.jpg`), 14 full-size leaves (`p0001`, `p0004`–`p0009`, `p0025`, `p0050`, `p0080`, `p0110`, `p0145`, `p0170`, `p0179`), `_scandata.xml`, and a PIL pixel-extent height/width scan across all 186 prepared leaves checked 2026-12-20; problems: none (0 pagination gaps across pp. 6–177, 0 text-page size/ink-extent outliers, sharp 500 ppi print throughout).

## Decisions
- Front cover (`p0001`) shows only the embossed series title ("LIBRARY FOR MY YOUNG COUNTRYMEN") without the book title, so `images/cover.jpg` is cropped from the full-colour title page (`p0005`).
- Frontispiece engraving (`p0004`) is bound sideways (90° CCW) and is rotated 90° clockwise as `images/p0004-1.jpg` (`frontispiece: "p0004-1"` in `book.json`, `pages/p0004.txt`).
- Transcribed leaf range: `p0004`–`p0179` (176 page files: frontispiece `p0004`, title page `p0005`, blank title verso `p0006`, Preface `p0007`–`p0008`, Chapters I–XXIII `p0009`–`p0179`).
- Removed drop-head title `[[center]] PHILIP RANDOLPH.` above `# Chapter I.` on `p0009.txt` so it does not leak into the Preface.
- `keep_hyphens`: `["p0028", "p0150"]` (`to-night`, matching hyphenated `to-night`/`to-day`/`to-morrow` throughout; and compound adjective `still-captive`).
- Marked 18 verified 1845 printer’s errors (`[[corr]]`) on magnified crops: `p0021` `heen`→`been`, `p0030` `Phiilp’s`→`Philip’s`, `p0031` `Philp`→`Philip`, `p0057` `wonnded`→`wounded`, `p0058` `suceeded`→`succeeded`, `p0062` `admition`→`admiration`, `p0063` `doubtlet`→`doublet`, `p0081` `‘`→`“`, `p0091` `teli`→`tell`, `p0094` `be`→`he` and `iittle`→`little`, `p0108` `Besides`→`“Besides`, `p0110` `reply.`→`reply,`, `p0150` `opportunies`→`opportunities`, `p0152` `aud`→`and`, `p0156` `P<sc>[[corr ihilip|hilip]]</sc> R<sc>andolph</sc>`, `p0164` `procceded`→`proceeded`, `p0174` `wllling`→`willing`. Left dialect `whereever` (`p0036`) unmarked.
- Fixed 4 false periods on magnified crops: `p0081` `Alice pouted, and` (ink speck), `p0089` `the other, so undauntedly` (comma), `p0102` `younger party, and some` and `tribe, he` (broken-tailed commas). Supplied 3 corner-rubbed words on the final leaf: `p0178` `ma[[supplied de]]`, `p0179` `nev[[supplied e]]r`, `thou[[supplied gh]]`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-20 | randolph | 186 scanned / 174 to transcribe | IA fetch, greyscale prep, 5 contact sheets, 14 full-size leaves, pixel-extent scan, Drive cache, cover & frontispiece crops, draft batch prep |
| Stage 2 draft | 2026-12-20 | Gemini Pro | 174/174 (`p0005,p0007-p0179`) | 7 batches, 0 recitation blocks, `check-draft` clean, `normalize.py` (130 files updated), 7 verify batches prepared |
| Stage 3 verify & judge | 2026-12-20 | Gemini Flash + Gemini Pro | 174/174 | 12 Flash edits applied (1 harmless dup skipped), 3 unjudged inline-markup edits verified on crops, 9 blind judge spots (`verified`: 8, `draft`: 1), 15 crop checks, `worddiff.py` 0 dropped lines |
| Stage 4 preflight & HTML check | 2026-12-20 | randolph | 176 (`p0004`–`p0179`) | 8 preflight observe crops verified (8 more `[[corr]]` marked, total 18; `p0102` broken comma fixed; `p0006.txt` added); `preflight.py` PASS (`0 to fix, 0 waived`, `epubcheck` 0/0/0, LibreOffice ODT PASS); HTML preview inspected (`index.html`, `01.html`, `02.html`, `03.html`, `23.html`, `25.html`); 57,851 reading words |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-20 | `preflight PASS: philip-randolph-mary-gertrude v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, serial-commas 2, missing-stop 1 — tools@473fbd32c 2026-12-20` | — | Ready to publish (176 page files, 57,851 words, 18 `[[corr]]`, 3 `[[supplied]]`) |

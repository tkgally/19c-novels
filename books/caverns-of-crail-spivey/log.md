# The Caverns of Crail — Thomas Sawyer Spivey (1912)

IA: cavernsofcrail00spiviala (University of California Libraries; 320 leaves, numbered p0001–p0321 with p0317 absent in back endpapers).
Drive cache: subfolder `caverns-of-crail-spivey` (`1ys8twpcS0qclj6DBwxhFLX9MgrPhd56s`, 13 parts, 101.3 MB).
Eligibility: checked 2026-12-16 (complete 400 ppi UCLA scan on IA with `_jp2.zip`; original English novel published 1912 by The Cosmopolitan Press, New York; no free digital reading edition; no post-1914 trade or scholarly reprint; pre-1914 rule met, Thomas Sawyer Spivey 1856–1938).

## Status
Stage reached: Stage 4 complete (`preflight.py --skip-odt`: 0 to fix, 0 waived; W3C epubcheck 0/0/0) | Next step: Final `preflight.py` (with LibreOffice ODT check) and publication by `@coordinator`.

## Page map
- `p0001`: front cover (gold-stamped black cloth: “THE CAVERNS OF CRAIL / THOMAS SAWYER SPIVEY”; used for `images/cover.jpg`)
- `p0002`: blank front endpaper
- `p0003`: handwritten author presentation inscription (“With my best compliments / Thomas Sawyer Spivey / Beverly Hills / July 16/22”) and pencil “Autographed 1.25”
- `p0004`: blank verso
- `p0005`: half-title (“THE CAVERNS OF CRAIL”, with UCLA library stamp)
- `p0006`: boxed list “OTHER BOOKS BY THOMAS SAWYER SPIVEY”
- `p0007`: title page (“THE CAVERNS OF CRAIL / A Novel / BY / THOMAS SAWYER SPIVEY / NEW YORK / THE COSMOPOLITAN PRESS / 1912”; pencil “307” at bottom right)
- `p0008`: copyright page (“Copyright, 1912, by THE COSMOPOLITAN PRESS”)
- `p0009`: CONTENTS (Chapters I–XIX, pp. 7–296; stamped “2133002” at bottom)
- `p0010`: blank verso of Contents
- `p0011`–`p0311`: novel text, printed pp. 7–307 (`leaf - 4 = printed page`), continuous with zero gaps, duplicates, or clipped/obscured leaves:
  - Ch. I (`p0011`, p. 7): THE TRIPLE ALLIANCE
  - Ch. II (`p0018`, p. 14): CYAXARES PLANS WAR AGAINST DEIOCES
  - Ch. III (`p0034`, p. 30): CYAXARES’ ADVENTURE IN BALERIA
  - Ch. IV (`p0061`, p. 57): THE PILGRIMAGE TO THE SHRINE OF THE HOLY STATE
  - Ch. V (`p0084`, p. 80): THE CAVERNS OF CRAIL
  - Ch. VI (`p0104`, p. 100): THE TRAGEDY AT THE HOUSE IN BALERIA
  - Ch. VII (`p0118`, p. 114): A MISSION TO THE COURT OF ASTYAGES
  - Ch. VIII (`p0136`, p. 132): CAMBYSES RETURNS TO THE CAVERNS OF CRAIL
  - Ch. IX (`p0158`, p. 154): CYAXARES AT THE COURT OF THE SAPOR
  - Ch. X (`p0178`, p. 174): THE CITY OF KINGS
  - Ch. XI (`p0195`, p. 191): WITHIN THE PALACES OF KINGS
  - Ch. XII (`p0207`, p. 203): THE GATHERING OF THE CLANS
  - Ch. XIII (`p0226`, p. 222): THE DEATH OF THE SAPOR
  - Ch. XIV (`p0240`, p. 236): THE BATTLE BEFORE ASPAHAN
  - Ch. XV (`p0250`, p. 246): HOME-COMING OF PHRAORTES
  - Ch. XVI (`p0260`, p. 256): THE SEPARATION OF CHURCH AND STATE
  - Ch. XVII (`p0274`, p. 270): DEIOCES STANDS IN THE MARKET-PLACE
  - Ch. XVIII (`p0288`, p. 284): CYAXARES AND CAMBYSES DINE AT THE “THREE FISHERMEN”
  - Ch. XIX (`p0300`, p. 296): CYAXARES BECOMES SAPOR (ends `p0311`, p. 307)
- `p0312`–`p0314`: blank back flyleaves
- `p0315`: back pastedown with UCLA barcode `A 000 098 376 0`
- `p0316`, `p0318`–`p0321`: dark back cover/boards and blank endpapers (`p0317` absent in scan)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), Python dimension and pixel-extent height checks across `p0011`–`p0311` (median text height 1466 px; only 5 pages <80%, all confirmed chapter endings: `p0033`, `p0083`, `p0117`, `p0287`, `p0311`), and 16 full-size leaves (`p0001`, `p0003`, `p0005`–`p0009`, `p0011`, `p0059`, `p0127`, `p0146`, `p0178`, `p0227`, `p0287`, `p0311`, `p0320`) checked 2026-12-17; problems: none.

## Decisions
- Cover image: front cover (`p0001`, gold-stamped black cloth, clearly readable title and author) cropped to `images/cover.jpg` (661×1000, 96 KB) and visually verified. No illustrations or ornaments in the book.
- Transcription range: `p0005-p0311` (307 leaves: half-title through p. 307, excluding front cover, blank endpapers, handwritten inscription, and back boards/flyleaves).
- OCR fallback: direct Pro drafting hit recitation filters on several batches (`50` pages drafted directly); `257` leaves (`p0013–p0029`, `p0061`, `p0063–p0079`, `p0090–p0311`) were drafted via `tools/ocr_fallback.py` (local Tesseract + Gemini Pro JSONL corrections against page scans), followed by full Gemini Flash verification and blind Gemini Pro judging. Recorded in `book.json` `notes_on_text`.
- Chapter openings: all 19 chapters print drop-cap initial + full capitals on the scan; fixed `p0104` (`A<sc>t</sc>` → `AT`) and `p0136` (`“W<sc>hat</sc>` → `“WHAT`) after confirming on zoomed crops.
- Printer’s errors marked `[[corr printed|corrected]]` (5 total, all confirmed on magnified crops):
  - `p0068` (p. 64): `[[corr plannned|planned]]`
  - `p0127` (p. 123): `[[corr possibilty|possibility]]`
  - `p0148` (p. 144): `[[corr Candies|Candes]]` (Candes appears 24 times elsewhere, including 2 paragraphs earlier on `p0148`)
  - `p0192` (p. 188): `[[corr world,.|world,]]`
  - `p0220` (p. 216): `[[corr Shalemities|Shalemites]]` (Shalemites appears at the top of `p0220` and twice on `p0243`)
- Kept as printed (verified on crops): `Nabonassar` (`p0046`) / `Nabonassor` (`p0048`, `p0184`, `p0189`), `roundlesed` (`p0224`), `coöperation` (`p0127`), and all 7 non-compound page-break hyphen joins (`interference`, `contracting`, `acknowledgment`, `representations`, `descended`, `patriarchal`, `undertaking`).
- Worddiff (`_djvu.txt`): `djvu=85450 ours=83255 flagged=16` — all 16 flags verified as non-text (UCLA stamp on `p0005`, `<sc>` tag diffs on `p0006`/`p0009` confirmed 100% complete, and 13 running headers); 0 dropped lines/words across 81,772 reading words.
- HTML preview (`index.html`, `01.html`, `02.html`, `07.html`) compiled and inspected; 20 reading divisions (Title Page + Chapters I–XIX) render cleanly.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, verify, Drive cache, cover, prepare-draft) | 2026-12-17 | — | p0005–p0311 | 100% clean scan; Drive folder `1ys8twpcS0qclj6DBwxhFLX9MgrPhd56s`; 13 draft batches prepared |
| Stage 2 (draft + OCR fallback) | 2026-12-17 | Gemini Pro + Tesseract fallback | p0005–p0311 | 50 direct + 257 fallback (`p0013–p0029`, `p0061`, `p0063–p0079`, `p0090–p0311`) |
| Stage 3 (verify + blind judge) | 2026-12-17 | Gemini Flash + Gemini Pro | p0005–p0311 | 6 Flash edits applied (0 skipped); 5 spots judged (`verified: 3, draft: 2`) |
| Stage 4 (spot-reads, worddiff, preflight --skip-odt) | 2026-12-17 | — | p0005–p0311 | 0 dropped lines; 2 chapter openings fixed; 5 `[[corr]]` marked; `preflight --skip-odt` 0 to fix, 0 waived, epubcheck 0/0/0 |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 (pending ODT) | 2026-12-17 | `preflight INCOMPLETE: caverns-of-crail-spivey v1 — 0 to fix, 0 waived; skipped: odt; to look at: hyphen-joins 8, serial-commas 2, catchwords 1 — tools@3bd3284da 2026-12-17` | — | Ready for final LibreOffice preflight and publication |

| 1 | 2026-12-17 | `preflight PASS: caverns-of-crail-spivey v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, serial-commas 2, catchwords 1 — tools@af233ef77 2026-12-17` | corpus audit cadence | First publication (203rd novel). |

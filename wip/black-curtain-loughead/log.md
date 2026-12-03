# The Black Curtain — Flora Haines Loughead (1898)

IA: `blackcurtain00loug` (Boston Public Library; 388 prepared leaves, 360 ppi).
Eligibility: re-checked 2026-12-03: original English-language American novel published in 1898 (Boston and New York: Houghton, Mifflin and Company / The Riverside Press; Flora Haines Loughead, 1855–1943). Complete, crisp BPL scan on IA (`_jp2.zip` present, zero internal `Delete` leaves, zero pagination gaps). Not in Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, Penn Online Books Page, or Celebration of Women Writers. Open Library and Google Search show only the 1898 Houghton Mifflin edition and POD scan reprints (Kessinger, Creative Media Partners, Forgotten Books).

## Status
Stage reached: Stage 2 complete (374/374 drafted: 26 Pro direct + 348 `ocr_fallback.py`, 0 skipped patches) | Next step: Stage 3 (Flash second pass + blind Pro judge)

## Page map
`p0000` colour card · `p0001` front cover · `p0002`–`p0007` pastedown, archive stamp, blank flyleaves · `p0008` facing ad box ("By Mrs. Loughead") · `p0009` title page (with Riverside Press device `p0009-1`) · `p0010` copyright verso · `p0011`–`p0012` Contents (`[iii]`–`iv`) · `p0013`–`p0381` Chapters I–XLIX (printed pp. `[1]`–`369`, `printed_page = leaf_num - 12`) · `p0382` Riverside Press colophon (`[370]`) · `p0383`–`p0386` blank flyleaves, rear pastedown, back cover · `p0387` rear colour card + IA slip.
Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`) and 35 full-size leaves checked 2026-12-03; problems: none (zero missing, duplicated, clipped, or obscured pages).

## Decisions
- Transcribing `p0009`–`p0382` (374 leaves: title page, copyright, printed contents, Ch. I–XLIX, and colophon). Front publisher ad box (`p0008`) excluded.
- Riverside Press woodcut device on `p0009` cropped as ornament `images/p0009-1.jpg`.
- Cover image: used colour title page (`p0009`) for `images/cover.jpg` (594×1000) because the dark-stamped lettering on dark green cloth (`p0001`) has low contrast at thumbnail size; visually verified both `cover.jpg` and greyscale ornament `p0009-1.jpg` (`view_file`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-03 | Gemini Pro | 26 | 15 batches (`p0009`–`p0011`, `p0059`–`p0063`, `p0084`–`p0092`, `p0109`, `p0184`–`p0188`, `p0285`–`p0287`); fast-bailed on 2 consecutive recitation blocks |
| Draft (`ocr_fallback.py`) | 2026-12-03 | Tesseract + Gemini Pro | 348 | Parallel `OMP_THREAD_LIMIT=1` Tesseract + 10 Pro subagents (`F01`–`F10`); `0` skipped patches; `normalize.py` 0 changes |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

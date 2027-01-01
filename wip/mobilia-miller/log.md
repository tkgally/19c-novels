# Mobilia: A Novel — George Ernest Miller (1886)

IA: `mobilianovel00mill` (Library of Congress; 152 leaves).
Eligibility: re-checked 2027-01-01: English novel in 1 vol. (1886, copyright by the author). Checked `data/queue.json` (`books` and `rejected`) for `Miller` and `Mobilia`: no duplicates. `check_duplicate.py` PASS: 0 matches ≥ 10% across 426 published novels (highest: `precipitate-choice-anon`, 0.02%, 7/42092 shared 8-word sequences).

## Status
Stage reached: Stage 2 complete (`draft/` checked 137/137 and normalized, 6 verify batches prepared) | Next step: Gemini Flash verify batches (`p0007`–`p0143`)

## Page map
- `p0000` colour calibration card (hidden)
- `p0001` inside front cover / endpaper with LC shelfmark labels
- `p0002`–`p0006` blank flyleaves
- `p0007` title page (`[1]`; also used as `images/cover.jpg`, 620×1000, 37 KB)
- `p0008` epigraph (“Speak of me as I am…”; `[2]`)
- `p0009`–`p0143` text, printed pp. [3]–137 (offset: printed page = leaf − 6; 29 chapters, ending “THE END.” on p. 137)
- `p0144` blank with pencil mark `705`
- `p0145`–`p0149` blank flyleaves
- `p0150` back pastedown with LC barcode
- `p0151` colour calibration card (hidden)

Scan check: all 4 contact sheets (`sheet-01.jpg`–`sheet-04.jpg`) and 8 full-size leaves (`p0007`, `p0008`, `p0009`, `p0040`, `p0075`, `p0105`, `p0142`, `p0143`) checked 2027-01-01; uniform 1800 px height across all 152 images; note: the title page bears `Copyright, by the Author, 1886.` with no printed city or publisher name. **Physical tears found during drafting (re-inspected visually on full-size scans 2027-01-01):**
- `p0010` (p. 4): small top-right corner tear clipping ends of lines 1, 2, and 4 (`who h〓`, `a go〓`, `incalculabl〓 use to`).
- `p0079` (p. 73) / `p0080` (p. 74): same top-center triangular tear (recto/verso) clipping 4 lines on p. 73 (`p〓pirit`, `an〓`, `The 〓 were`, `our 〓cret`) and 3 lines on p. 74 (`〓13th, 1885.`, `could 〓 to give`, `talking t〓y beloved!`).
No other scan of `mobilianovel00mill` exists on IA (`ia.py search` returns only this 152pp LC copy). Only `p0010`, `p0079`, and `p0080` have `〓` across the entire 137-leaf draft.

## Decisions
- Drive cache folder `mobilia-miller`: `1vvtwRUYl00J_6d3L94myZ_nhNe4l3uHs` (4 parts, 30.8 MB).
- `images/cover.jpg` cropped from full-colour `p0007` title page (no readable printed cover in scan).
- Draft range: `p0007`–`p0143` (137 leaves).
- Author birth year from IA metadata: `Miller, George Ernest, 1855-`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2027-01-01 | pro | `p0007`–`p0143` (137) | `check-draft` 137/137, 0 missing, 0 refused; `normalize.py` changed 31 files; tears on `p0010`, `p0079`, `p0080` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

# Is Marriage a Failure?: A Novel — Hana Jean (1898)

IA: ismarriagefailur00jean (Library of Congress; 172 leaves).
Eligibility: re-checked 2027-01-01: English novel in one volume by Hana Jean (Omaha, Neb.: American Book Publishing Co., 1898; copyright notice 1896). Complete 300 ppi LC scan (`_jp2.zip`, 172 leaves). Not in `data/queue.json` (checked both `books` and `rejected` for `Jean` / `Is Marriage a Failure`). `check_duplicate.py` PASS: 0 matches >= 10.0% across 426 published novels (highest: `john-van-buren-politician-anon` 0.01%, 4/31935 shared 8-word sequences).

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: Publish `is-marriage-a-failure-jean` v1

## Page map
- `p0000` colour card
- `p0001` front cover (dark cloth, silver/grey stamped title: *Is Marriage a Failure*)
- `p0002` inside front cover (LC label)
- `p0003` patterned endpaper
- `p0004` blank leaf with LC stamp
- `p0005`–`p0006` blank flyleaf (pencil note at foot of `p0006`)
- `p0007` title page (`[1]`: “IS MARRIAGE A FAILURE? / A Novel. / DEDICATED TO THOSE I LOVE: TO MY MOTHER AND FATHER, / BY HANA JEAN. / [verse] / OMAHA, NEB.: / AMERICAN BOOK PUBLISHING CO. / 1898.”; LC copyright deposit stamp FEB 11 1898)
- `p0008` copyright page (`[2]`: “9347 / Copyrighted by The Author, 1896. / All rights reserved.”)
- `p0009` contents (`(3)`) — Chapters I–XIV
- `p0010` contents cont. (`4`) — Chapters XV–XXIV
- Note: printed pages 5–6 are absent (typical skipped blank leaf before text; Contents ends at Ch. XXIV p. 150 and text opens on p. [7]).
- `p0011`–`p0158` body text, printed pp. `[7]`–`154` (`leaf_index - printed_page = 4` throughout; 148 leaves, 148 pages; ends with `[THE END.]` on `p0158` / p. 154)
- `p0159`–`p0167` blank leaves
- `p0168`–`p0169` patterned rear endpapers
- `p0170` back cover (LC barcode)
- `p0171` colour card

Scan check: all 5 contact sheets (`sheet-01.jpg`–`sheet-05.jpg`) and 11 full-size leaves (`p0001`, `p0007`–`p0011`, `p0041`, `p0080`, `p0120`, `p0158`, `p0159`) checked 2027-01-01; widths 1082–1200 px, heights uniform 1800 px; problems: none (no missing, duplicated, clipped, or torn pages).

## Decisions
- Use `p0001` (front cloth cover, clearly legible title *Is Marriage a Failure*) as `images/cover.jpg` cropped in colour from the full-resolution scan.
- Transcription range: `p0007`–`p0158` (152 leaves).
- Crop-verified `[[corr]]` markers (14 total): `p0007` (`yon’ve`→`you’ve`), `p0020` (`equisite`→`exquisite`), `p0023` (`whoes`→`whose`, `supenintend`→`superintend`), `p0036` (`hankerchief`→`handkerchief`), `p0077` (`th`→`the`), `p0081` (`aloue`→`alone`), `p0093` (`appearaces`→`appearances`), `p0094` (`paiu`→`pain`), `p0097` (`weathy`→`wealthy`), `p0107` (`loug`→`long`), `p0111` (`women`→`woman`), `p0127` (`nursey`→`nursery`, `winsom`→`winsome`). Also restored `OMAHA, NEB.:` (`p0007`), `A FAIR` (`p0011`), `A BRIGHT` (`p0016`), and `[[cont]]` (`p0053`).
- `worddiff.py`: `djvu=32012 ours=30855 flagged=4` — 0 dropped words/lines (4 flagged are LC label/stamp, blackletter `A Novel`, and running headers).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2027-01-01 | Gemini Pro | `p0007`–`p0158` (152) | 7 batches, 0 recitation blocks, `check-draft` 152/152 complete, `normalize.py` changed 73 files |
| Verify | 2027-01-01 | Gemini Flash | `p0007`–`p0158` (152) | 7 batches, 35 corrections applied, 0 skipped, 0 errors |
| Judge | 2027-01-01 | Gemini Pro (blind) | 16 pages (32 spots) | `{'draft': 23, 'verified': 7, 'neither': 2}`; spot-checked `p0007`, `p0011`, `p0016`, `p0053`, `p0111`, `p0121`, `p0156`, plus all misprints/rare-forms |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: is-marriage-a-failure-jean v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 10, contents 20, openings 12, verse-joins 3, serial-commas 2, missing-stop 1 — tools@8afd44bf4 2027-01-01` | — | 152 leaves, ~30,390 words, 24 chapters, 14 `[[corr]]` markers |

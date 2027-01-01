# Mobilia: A Novel — George Ernest Miller (1886)

IA: `mobilianovel00mill` (Library of Congress; 152 leaves).
Eligibility: re-checked 2027-01-01: English novel in 1 vol. (1886, copyright by the author). Checked `data/queue.json` (`books` and `rejected`) for `Miller` and `Mobilia`: no duplicates. `check_duplicate.py` PASS: 0 matches ≥ 10% across 426 published novels (highest: `precipitate-choice-anon`, 0.02%, 7/42092 shared 8-word sequences).

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: Publish (`tools/publish.py mobilia-miller`)

## Page map
- `p0000` colour calibration card (hidden)
- `p0001` inside front cover / endpaper with LC shelfmark labels
- `p0002`–`p0006` blank flyleaves
- `p0007` title page (`[1]`; also used as `images/cover.jpg`, 620×1000, 37 KB)
- `p0008` epigraph (“Speak of me as I am…”; `[2]`, kept as verso of `titlepage`)
- `p0009`–`p0143` text, printed pp. [3]–137 (offset: printed page = leaf − 6; 29 chapters, ending “THE END.” on p. 137; printed p. 71 on `p0077` is misnumbered `17`)
- `p0144` blank with pencil mark `705`
- `p0145`–`p0149` blank flyleaves
- `p0150` back pastedown with LC barcode
- `p0151` colour calibration card (hidden)

Scan check: all 4 contact sheets (`sheet-01.jpg`–`sheet-04.jpg`) and 8 full-size leaves (`p0007`, `p0008`, `p0009`, `p0040`, `p0075`, `p0105`, `p0142`, `p0143`) checked 2027-01-01; uniform 1800 px height across all 152 images; note: the title page bears `Copyright, by the Author, 1886.` with no printed city or publisher name. **Physical tears found during drafting (re-inspected visually on full-size scans 2027-01-01):**
- `p0010` (p. 4): small top-right corner tear clipping ends of lines 1, 2, and 4 — resolved with `[[supplied ad]]`, `[[supplied od deal]]`, `[[supplied e]]`.
- `p0079` (p. 73) / `p0080` (p. 74): same top-center triangular tear (recto/verso) clipping 4 lines on p. 73 (`[[gap]]`, `[[gap]]`, `[[gap]]`, `[[supplied se]]cret`) and 3 lines on p. 74 (`[[supplied March]] 13th, 1885.`, `[[gap]]`, `t[[supplied o m]]y`).
No other scan of `mobilianovel00mill` exists on IA (`ia.py search` returns only this 152pp LC copy). Documented in `book.json` `notes_on_text`.

## Decisions
- Drive cache folder `mobilia-miller`: `1vvtwRUYl00J_6d3L94myZ_nhNe4l3uHs` (4 parts, 30.8 MB).
- `images/cover.jpg` cropped from full-colour `p0007` title page (no readable printed cover in scan).
- Draft range: `p0007`–`p0143` (137 leaves).
- Author birth year from IA metadata: `Miller, George Ernest, 1855-`.
- 13 `[[corr]]` markers applied after scan verification: `p0009` (`eldery`→`elderly`, `frution`→`fruition`), `p0011` (`slendor`→`slender`), `p0071` (`cosideration`→`consideration`), `p0093` (`Socrtaes`→`Socrates`, `Gouverment`→`Government`, `seeme`→`seems`), `p0098` (`stating’she`→`stating she`), `p0100` (`millioniare`→`millionaire`), `p0105` (`chieftan`→`chieftain`, `queeen`→`queen`), `p0133` (`announcment`→`announcement`), `p0143` (`densor`→`denser`).
- Inline `<i>` edits checked on scans: reverted `p0053` (`she` is roman), `p0056` (`<i>pickled!</i>`), `p0097` (`<i>Lane!</i>`), `p0102` (`<i>wife!</i>`), `p0132` (`<i>then</i>`); kept `p0135` (`<i>these</i>`).
- `worddiff.py`: 0 dropped words/lines (`djvu=44077`, `ours=42841`, 3 flagged: `p0007` title OCR noise, `p0116` two-column pipe table order verified complete on scan, `p0143` end/barcode OCR noise).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2027-01-01 | pro | `p0007`–`p0143` (137) | `check-draft` 137/137, 0 missing, 0 refused; `normalize.py` changed 31 files; tears on `p0010`, `p0079`, `p0080` |
| Verify | 2027-01-01 | flash | `p0007`–`p0143` (137) | `apply-verify` 137/137, 11 corrections applied, 0 skipped; 6 inline `<i>` edits + 4 punctuation spots |
| Judge | 2027-01-01 | pro | 3 pages (4 spots) | 1 draft (`p0049` `anyhow!”`), 3 verified (`p0049`, `p0062`, `p0098`); `p0098` verified as stray printed apostrophe `stating[[corr ’| ]]she` |
| Preflight | 2027-01-01 | — | 137 leaves | `preflight PASS: mobilia-miller v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, folios 2, quote-balance 27, verse-joins 1, accents 2, rare-forms 2 — tools@254520acb 2027-01-01` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: mobilia-miller v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, folios 2, quote-balance 27, verse-joins 1, accents 2, rare-forms 2 — tools@254520acb 2027-01-01` | — | 137 leaves, ~42,813 words, 13 `[[corr]]`, 6 `[[supplied]]`, 4 `[[gap]]` |

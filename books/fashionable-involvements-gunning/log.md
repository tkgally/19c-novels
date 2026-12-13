# Fashionable Involvements: A Novel — Susannah Gunning (1800)

IA: `bib_fict_6722378_1` (Vol. I, 268 leaves) and `bib_fict_6722378_2` (Vol. II, 246 leaves) — Johns Hopkins University Sheridan Libraries, 514 leaves total.
Eligibility: re-checked 2026-12-13 (see `data/queue.json`): 1800 Dublin two-volume edition by Mrs. Susannah Gunning (c. 1740–1800), complete 360 ppi IA scans with `_jp2.zip`, no free digital reading edition elsewhere, no post-1914 non-POD print edition.

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: Publication by `@coordinator`

## Page map
Volume I (`bib_fict_6722378_1`, offset 0, `p0000`–`p0267`):
- `p0000`: colour card
- `p0001`: front cover (plain untitled leather)
- `p0002`–`p0005`: spine/edge views
- `p0006`–`p0010`: pastedown and blank flyleaves
- `p0011`: half-title ("FASHIONABLE INVOLVEMENTS: A NOVEL.")
- `p0012`: blank verso
- `p0013`: Vol. I title page ("... VOL. I. DUBLIN: PRINTED BY D. GRAISBERRY, FOR P. WOGAN, P. BYRNE, W. PORTER, J. RICE, AND G. FOLINGSBY. 1800.")
- `p0014`: blank verso
- `p0015`–`p0261`: body text, Chap. I (unnumbered p. [5]) through p. 251 ("END OF THE FIRST VOLUME."), continuous pagination with zero gaps (misimposed/transposed spread at `p0176`–`p0177` restored to reading order `p0175`→`p0177`→`p0176`→`p0178` via `leaf_order`)
- `p0262`–`p0266`: blank endpapers and back cover
- `p0267`: colour card

Volume II (`bib_fict_6722378_2`, offset 1000, `p1000`–`p1245`):
- `p1000`: colour card
- `p1001`: front cover (plain untitled leather)
- `p1002`–`p1005`: spine/edge views
- `p1006`–`p1010`: pastedown and blank flyleaves
- `p1011`: half-title
- `p1012`: blank verso
- `p1013`: Vol. II title page ("... VOL. II. ...")
- `p1014`: blank verso
- `p1015`–`p1238`: body text, Chap. I (unnumbered p. [5]) through p. 228 ("FINIS."), continuous pagination with zero gaps
- `p1239`–`p1244`: blank endpapers and back cover
- `p1245`: colour card

Scan check: all 13 contact sheets (`sheet-01.jpg`–`sheet-13.jpg`), paper-extent height scan across all 514 leaves (median 856×1544 px, 0 short/narrow outliers), and 12 full-size leaves (`p0011`, `p0013`, `p0015`, `p0016`, `p0080`, `p0261`, `p1011`, `p1013`, `p1015`, `p1080`, `p1160`, `p1238`) inspected 2026-12-13; problems: none.

## Decisions
- Cover image (`images/cover.jpg`) cropped from full-colour Vol. I title page (`p0013`) since outer binding is untitled plain leather.
- 1800 Dublin print uses long `ſ` (normalized to `s`), bottom-right catchwords, printer’s signatures (`Vol. I.`, `B`, `C`, etc.), drop-head running titles (`Fashionable Involvements.`) above Chap. I of each volume, and drop-initial + full-capitals openings (`THE`, `WILL`, `WHETHER`, `SPEAK`).
- Transcribing 479 leaves (`p0011`–`p0261`, `p1011`–`p1238`), excluding outer covers, spine strips, colour cards, and endpapers.
- Restored misimposed spread in Volume I (`p0176` printed 165 [actual p. 167] and `p0177` printed 166) via `"leaf_order": [["p0177", "p0176"]]` in `book.json`.
- Set `"keep_hyphens": ["p1066"]` for `well-Plumed`.
- Marked 44 confirmed printed typographical errors with `[[corr printed|corrected]]` after visual verification on magnified scan crops.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch/prep/sheets/Drive/cover) | 2026-12-13 | — | 514 leaves | 15 parts (112.0 MB) uploaded to Drive folder `1xG80rZxX40ehhmuhNEr2tO--FEH8wo26`; `images/cover.jpg` (543×1000) verified |
| Stage 2 (Pro draft + normalize) | 2026-12-13 | `gemini-4-neon-medium` | 479 | 479/479 complete, 0 recitation blocks; `normalize.py` changed 110 files |
| Stage 3 (Flash verify + blind Pro judge) | 2026-12-13 | `gemini-3.8-flash-tiered` + `gemini-4-neon-medium` | 479 | 0 unapplied corrections, 0 length outliers, 0 `[[cont]]` edits; 96 spots on 85 pages judged (`draft: 77, verified: 19`); reverted 95 bogus Flash pure italic removals; checked all 7 `verified`/uncertain spots on scans |
| Stage 4 (preflight + worddiff + `f↔s` sweep + HTML check) | 2026-12-13 | `gemini-4-neon-medium` | 479 | All `observe` lists (`misprints`, `rare-forms`, `lowercase-after-stop`, `hyphen-joins`, `accents`) checked on magnified crops (44 `[[corr]]` marked); `worddiff.py` confirmed 0 dropped lines/sentences; `f↔s` sweep confirmed 0 `f↔s` errors; HTML (`index.html`, `01.html`, `03.html`, `26.html`, `68.html`) verified; `epubcheck` 0/0/0, LibreOffice ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-13 | `preflight PASS: fashionable-involvements-gunning v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, folios 4, quote-balance 54, accents 4, serial-commas 1, catchwords 2 — tools@60f9da8f4 2026-12-13` | — | First publication (~87,247 words, 65 chapters across 2 volumes) |

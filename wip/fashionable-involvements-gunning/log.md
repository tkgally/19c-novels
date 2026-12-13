# Fashionable Involvements: A Novel — Susannah Gunning (1800)

IA: `bib_fict_6722378_1` (Vol. I, 268 leaves) and `bib_fict_6722378_2` (Vol. II, 246 leaves) — Johns Hopkins University Sheridan Libraries, 514 leaves total.
Eligibility: re-checked 2026-12-13 (see `data/queue.json`): 1800 Dublin two-volume edition by Mrs. Susannah Gunning (c. 1740–1800), complete 360 ppi IA scans with `_jp2.zip`, no free digital reading edition elsewhere, no post-1914 non-POD print edition.

## Status
Stage reached: Stage 2 complete | Next step: Stage 3 (Flash second-pass verification + blind Pro judge)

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
- `p0015`–`p0261`: body text, Chap. I (unnumbered p. [5]) through p. 251 ("END OF THE FIRST VOLUME."), continuous pagination with zero gaps (note: misimposed/transposed spread at `p0176`–`p0177` noted during Stage 2 drafting — to be verified and ordered via `leaf_order` in Stage 4)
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
- 1800 Dublin print uses long `ſ` (normalized to `s`), bottom-right catchwords, printer’s signatures (`Vol. I.`, `B`, `C`, etc.), drop-head running titles (`Fashionable Involvements.`) above Chap. I of each volume, and drop-initial + full-capitals openings (`THE`, `WILL`, `WHETHER`, `SPEAK`). Drafters explicitly instructed on all of these, plus an `f↔s` sweep scheduled in Stage 4.
- Transcribing 479 leaves (`p0011`–`p0261`, `p1011`–`p1238`), excluding outer covers, spine strips, colour cards, and endpapers.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch/prep/sheets/Drive/cover) | 2026-12-13 | — | 514 leaves | 15 parts (112.0 MB) uploaded to Drive folder `1xG80rZxX40ehhmuhNEr2tO--FEH8wo26`; `images/cover.jpg` (543×1000) verified |
| Stage 2 (Pro draft + normalize) | 2026-12-13 | `gemini-4-neon-medium` | 479 | 479/479 complete, 0 recitation blocks; `normalize.py` changed 110 files |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

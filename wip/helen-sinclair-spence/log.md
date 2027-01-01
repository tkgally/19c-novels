# Helen Sinclair: A Novel — Elizabeth Isabella Spence (1799)

IA: `bim_eighteenth-century_helen-sinclair-a-novel_spence-elizabeth-isabel_1799_1` (Vol. I; 219 leaves, 800 ppi BIM scan), `bim_eighteenth-century_helen-sinclair-a-novel_spence-elizabeth-isabel_1799_2` (Vol. II; 232 leaves, 800 ppi BIM scan); 451 leaves total.
Eligibility: re-checked 2027-01-01: not in `data/queue.json` `books` or `rejected` (only `helen-sinclair-spence` itself queued). `check_duplicate.py` PASS (`0 matches >= 10.0% across 426 published novels`, highest `marston-st-clair`: 0.01%, 7/69517 shared 8-word sequences).

## Status
Stage reached: Stage 1 complete (IA fetched, duplicate check PASS, 451 greyscale pages prepared, all 12 contact sheets + full-size sample inspected, cached to Google Drive folder `1FBPGoo2njn6h39tMM2pfKMxfpNd2_nKE`, `cover.jpg` cropped and verified, `draft/batches/` prepared for 449 unique leaves). | Next step: Gemini Pro drafting (`@coordinator`).

## Page map
### Volume I (`bim_eighteenth-century_helen-sinclair-a-novel_spence-elizabeth-isabel_1799_1`, 219 leaves, `hidden_leaves: []`)
- `p0000`: Title page (`HELEN SINCLAIR: / A / NOVEL. / BY / A LADY. ... VOL. I. / LONDON: / Printed for T. Cadell, Jun. and W. Davies, / in the Strand. / 1799.`)
- `p0001`: Title verso (Harvard College Library stamp Apr 16 1929)
- `p0002`–`p0004`: Dedication (`TO MRS. FORDYCE.`, signed `ELIZABETH ISABELLA SPENCE. / London, / January 1799.`)
- `p0005`: blank verso
- `p0006`–`p0030`: printed pp. 1–25 (`Chapter I.` opens on `p0006`, p. 1)
- `p0031`–`p0032`: **duplicate microfilm scan** of printed pp. 24–25 (same text/stains as `p0029`–`p0030`; excluded from drafting)
- `p0033`–`p0218`: printed pp. 26–211 (`Chap. III.` opens on `p0033`, p. 26; ends cleanly on `p0218`, p. 211, with `END OF THE FIRST VOLUME.`)

### Volume II (`bim_eighteenth-century_helen-sinclair-a-novel_spence-elizabeth-isabel_1799_2`, 232 leaves, `hidden_leaves: []`)
- `p1000`: Title page (`VOL. II. ... 1799.`)
- `p1001`: Title verso (Harvard College Library stamp Apr 16 1929)
- `p1002`–`p1231`: printed pp. 1–230 (`Chapter XV.` opens on `p1002`, p. 1; `Chapter the Last.` opens on `p1222`, p. 221; ends cleanly on `p1231`, p. 230, with `THE END.`)

Scan check: all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`) and full-size leaves (`p0000`, `p0002`, `p0004`, `p0006`, `p0029`, `p0030`, `p0031`, `p0032`, `p0033`, `p0110`, `p0218`, `p1000`, `p1002`, `p1115`, `p1231`) checked 2027-01-01. All 451 leaves are uniformly 1800 px high (widths 1023–1283 px). Typography is sharp 1799 Roman with long `ſ`, printed catchwords, and printer’s signatures. Problems: duplicate microfilm exposure of Vol. I pp. 24–25 at `p0031`–`p0032` (excluded from draft); otherwise no missing, clipped, or torn pages.

## Decisions
- Exclude duplicate microfilm leaves `p0031`–`p0032` (copies of `p0029`–`p0030`, Vol. I pp. 24–25) from drafting and reading editions.
- Keep `source.items[*].hidden_leaves` empty (`[]`) for both volumes because IA `_scandata.xml` lists zero `addToAccessFormats="false"` leaves.
- `images/cover.jpg` cropped from full-size Vol. I title page `p0000` (570×1000, greyscale, verified visually).
- Google Drive cache: folder `helen-sinclair-spence` (`1FBPGoo2njn6h39tMM2pfKMxfpNd2_nKE`), 21 parts (159.0 MB).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch & prep | 2027-01-01 | — | 451 | `src-v1` (219, offset 0) + `src-v2` (232, offset 1000) |
| Duplicate check | 2027-01-01 | — | all | PASS, max 0.01% (`marston-st-clair`) |
| Drive cache | 2027-01-01 | — | 451 | 21 parts uploaded to `1FBPGoo2njn6h39tMM2pfKMxfpNd2_nKE` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

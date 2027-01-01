# Helen Sinclair: A Novel — Elizabeth Isabella Spence (1799)

IA: `bim_eighteenth-century_helen-sinclair-a-novel_spence-elizabeth-isabel_1799_1` (Vol. I; 219 leaves, 800 ppi BIM scan), `bim_eighteenth-century_helen-sinclair-a-novel_spence-elizabeth-isabel_1799_2` (Vol. II; 232 leaves, 800 ppi BIM scan); 451 leaves total.
Eligibility: re-checked 2027-01-01: not in `data/queue.json` `books` or `rejected` (only `helen-sinclair-spence` itself queued). `check_duplicate.py` PASS (`0 matches >= 10.0% across 426 published novels`, highest `marston-st-clair`: 0.01%, 7/69517 shared 8-word sequences).

## Status
Stage reached: Stage 4 complete — `preflight PASS` (0 to fix, 2 waived; epubcheck 0/0/0; ODT OK). | Next step: Publish (`@publisher`).

## Page map
### Volume I (`bim_eighteenth-century_helen-sinclair-a-novel_spence-elizabeth-isabel_1799_1`, 219 leaves, `hidden_leaves: []`)
- `p0000`: Title page (`HELEN SINCLAIR: / A / NOVEL. / BY / A LADY. ... VOL. I. / LONDON: / Printed for T. Cadell, Jun. and W. Davies, / in the Strand. / 1799.`)
- `p0001`: Title verso (Harvard College Library stamp Apr 16 1929)
- `p0002`–`p0004`: Dedication (`TO MRS. FORDYCE.`, signed `ELIZABETH ISABELLA SPENCE. / London, / January 1799.`)
- `p0005`: blank verso
- `p0006`–`p0030`: printed pp. 1–25 (`Chapter I.` opens on `p0006`, p. 1)
- `p0031`–`p0032`: **duplicate microfilm scan** of printed pp. 24–25 (same text/stains as `p0029`–`p0030`; excluded from drafting and waived in `book.json`)
- `p0033`–`p0218`: printed pp. 26–211 (`Chap. III.` opens on `p0033`, p. 26; p. 98 on `p0105` misnumbered `68`; ends cleanly on `p0218`, p. 211, with `END OF THE FIRST VOLUME.`)

### Volume II (`bim_eighteenth-century_helen-sinclair-a-novel_spence-elizabeth-isabel_1799_2`, 232 leaves, `hidden_leaves: []`)
- `p1000`: Title page (`VOL. II. ... 1799.`)
- `p1001`: Title verso (Harvard College Library stamp Apr 16 1929)
- `p1002`–`p1231`: printed pp. 1–230 (`Chapter XV.` opens on `p1002`, p. 1; `Chapter the Last.` opens on `p1222`, p. 221; ends cleanly on `p1231`, p. 230, with `THE END.`)

Scan check: all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`) and full-size leaves (`p0000`, `p0002`, `p0004`, `p0006`, `p0013`, `p0014`, `p0029`, `p0030`, `p0031`, `p0032`, `p0033`, `p0035`, `p0071`, `p0105`, `p0110`, `p0139`, `p0212`, `p0218`, `p1000`, `p1002`, `p1046`, `p1047`, `p1104`, `p1115`, `p1125`, `p1140`, `p1193`, `p1231`) plus magnified crops (`p0014`, `p1104`, `p1125`) checked 2027-01-01. All 451 leaves are uniformly 1800 px high (widths 1023–1283 px). Typography is sharp 1799 Roman with long `ſ`, printed catchwords, and printer’s signatures. Problems: duplicate microfilm exposure of Vol. I pp. 24–25 at `p0031`–`p0032` (excluded from draft, waived in `book.json`).

## Decisions
- Exclude duplicate microfilm leaves `p0031`–`p0032` (copies of `p0029`–`p0030`, Vol. I pp. 24–25) from drafting and reading editions; waived under `leaves` in `book.json`.
- Keep `source.items[*].hidden_leaves` empty (`[]`) for both volumes because IA `_scandata.xml` lists zero `addToAccessFormats="false"` leaves.
- `images/cover.jpg` cropped from full-size Vol. I title page `p0000` (570×1000, greyscale, verified visually).
- Google Drive cache: folder `helen-sinclair-spence` (`1FBPGoo2njn6h39tMM2pfKMxfpNd2_nKE`), 21 parts (159.0 MB).
- Multi-volume setup: Vol. II title page and verso (`p1000`–`p1001`) marked `"reading": false`; `parts` group Vol. I (`before: "p0006"`) and Vol. II (`before: "p1002"`).
- Scan-verified edits: removed drop-head titles on `p0006` and `p1002`; removed kept catchword `attended.` on `p1046`; reverted italic on `Ashburnham, 26 Sept.` (`p1140`); kept roman on `p0004` and `p1193`; 5 `[[corr]]` markers (`p0014` `servant[[corr .|]]`, `p0139` `[[corr Bnt|But]]`, `p0212` `[[corr forgeting|forgetting]]`, `p1104` `his[[corr ..|.]]`, `p1125` `immediate[[corr ’|l]]y`). Kept printed forms `stilness` (`p0035`), Scots `siler` / `hersek` (`p0071`), and misnumbered folio `68` for p. 98 (`p0105`).
- `keep_hyphens`: `["p1053", "p1068", "p1081"]` (`ill-natured`, `Grosvenor-square`, `mantua-makers`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch & prep | 2027-01-01 | — | 451 | `src-v1` (219, offset 0) + `src-v2` (232, offset 1000) |
| Duplicate check | 2027-01-01 | — | all | PASS, max 0.01% (`marston-st-clair`) |
| Drive cache | 2027-01-01 | — | 451 | 21 parts uploaded to `1FBPGoo2njn6h39tMM2pfKMxfpNd2_nKE` |
| Draft | 2027-01-01 | pro | 449 | 18 batches, 0 recitation blocks, 0 `〓`; `normalize.py`: 284 files changed |
| Verify | 2027-01-01 | flash | 449 | 18 batches (+3 omitted in batch-01), 27 corrections applied, 0 skipped; `normalize.py`: 0 changed |
| Judge | 2027-01-01 | pro | 24 | blind A/B: 10 draft, 13 verified, 1 neither; all 5 medium + 3 inline `<i>` checked on scans |
| `f↔s` sweep | 2027-01-01 | — | 449 | 0 long-`ſ` errors remaining |
| Preflight | 2027-01-01 | — | 449 | `PASS` (0 to fix, 2 waived; epubcheck 0/0/0; ODT OK) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: helen-sinclair-spence v1 — 0 to fix, 2 waived; to look at: hyphen-joins 16, folios 3, quote-balance 14, accents 3, misprints 1, rare-forms 2 — tools@cbf2547a6 2027-01-01` | — | First publication. |

# Henrietta, Countess Osenvor: A Sentimental Novel — Pierre Henri Treyssac de Vergy (1770)

IA: `bim_eighteenth-century_henrietta-countess-osen_treyssac-de-vergy-pierr_1770_1` (239 leaves) and `bim_eighteenth-century_henrietta-countess-osen_treyssac-de-vergy-pierr_1770_2` (261 leaves) — 800 ppi microfilm scans (`bim_microfilm`, 500 leaves total, 0 `addToAccessFormats="false"` hidden leaves).
Eligibility: re-checked 2026-12-31. `check_duplicate.py --ia` PASS (0 matches >= 10.0% across 411 published novels; highest: `betty-standish-anderson`: 0.00%, 1/46256 shared 8-word sequences). Complete English epistolary sentimental novel published in London by J. Roson, 1770; no free digital reading edition; only POD reprints after 1914; pre-1914 public domain.

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: publish via `@publisher`.

## Page map
### Volume I (`p0000`–`p0238`, 239 leaves)
- `p0000` half-title (`HENRIETTA, COUNTESS OSENVOR, A SENTIMENTAL NOVEL.`)
- `p0001` blank verso
- `p0002` title page (`VOL. I.`)
- `p0003` blank verso
- `p0004` dedication (`TO Lady Harr**t Stan***e.`)
- `p0005` blank verso
- `p0006`–`p0008` Preface (pp. vii–ix)
- `p0009` Advertisement (for Vol. II of *The Lovers*)
- `p0010` Advertisement (for *The Scotchman*)
- `p0011` blank verso
- `p0012`–`p0238` text, Letter I–Letter XXXVII (pp. 1–227, continuous; printed folio `11` for 111 on `p0122`; ends `End of the First Volume.`)

### Volume II (`p1000`–`p1260`, 261 leaves)
- `p1000` half-title (`HENRIETTA, COUNTESS OSENVOR, A SENTIMENTAL NOVEL.`)
- `p1001` blank verso
- `p1002` title page (`VOL. II.`)
- `p1003` blank verso
- `p1004`–`p1258` text, Letter I–Letter XXXI (pp. 1–255, continuous; ends `End of the Second Volume.`)
- `p1259`–`p1260` blank endleaves

Scan check: all 13 contact sheets (`sheet-01.jpg`–`sheet-13.jpg`) and 12 full-size leaves (`p0002`, `p0004`, `p0006`, `p0009`, `p0012`, `p0100`, `p0238`, `p1002`, `p1004`, `p1120`, `p1250`, `p1258`) checked 2026-12-31; pixel dimension/size check run on all 500 leaves; problems: none (crisp 1770 microfilm scans, zero torn/short/missing/duplicated leaves).

## Decisions
- No cover image in microfilm scan; `images/cover.jpg` extracted from Volume I's title page (`p0002`, 570×1000 greyscale, `--kind title`).
- Combined into a single digital volume with Volume I and Volume II as `part` divisions, preserving each volume's own letter numbering.
- `source.hidden_leaves` and `source.items[*].hidden_leaves` are empty (`[]`), matching `_scandata.xml` (0 `addToAccessFormats="false"` leaves).
- Removed 3 uncropped decorative fleuron tags (`p0008`, `p0012`, `p1004`) and Volume II drop-head title (`p1004`).
- Fixed absorbed catchword `rate—` on `p0220` back to `despe-` joining `[[cont]]rate—` on `p0221`.
- Marked 10 unmistakable printed typos with `[[corr]]`: `p0045` (`this.`→`this,`), `p0070` (`oraor`→`orator`), `p0190` (`conciousness`→`consciousness`), `p0219` (`wiil`→`will`), `p1101` (`determind`→`determined`), `p1109` (`ploting`→`plotting`), `p1124` (`agrecably`→`agreeably`), `p1162` (`FOOR`→`POOR`), `p1180` (`briliiant`→`brilliant`), `p1218` (`I’!l`→`I’ll`).
- Left authentic 1770 forms and quirks as printed: folio `11` for 111 (`p0122`), `suprise` (`p0122`), `suprized` (`p0143`), `amased` (`p1027`), `têtê à têtê` (`p1123`), `incog. whilst` (`p0139`), `Letter. II.` / `XIII.` / `XXXI.` / `VIII.` headings, and 18th-century unclosed speech quotes.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-31 | Pro | 492 + 8 blank | 20 batches, 0 recitation blocks, `check-draft` 500/500, 269 normalized |
| Verify | 2026-12-31 | Flash | 500 | 20 batches, 45 corrections applied, 0 skipped, 7 inline-markup verified on scans |
| Judge | 2026-12-31 | Pro (blind) | 38 | 19 draft / 19 verified (32 high, 6 medium); all `report.txt` items verified |
| Worddiff | 2026-12-31 | script | 500 | Vol. I `djvu=24606 ours=21514 flagged=35`, Vol. II `djvu=25154 ours=21890 flagged=60`, 0 dropped lines |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-31 | `preflight PASS: henrietta-countess-osenvor-vergy v1 — 0 to fix, 0 waived; to look at: hyphen-joins 11, folios 3, quote-balance 209, openings 23, accents 1, rare-forms 3, lowercase-after-stop 1 — tools@b92edcafd 2026-12-31` | — | Ready to publish (`epubcheck` 0/0/0, ODT OK) |

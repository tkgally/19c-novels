# Sketches of Character; or, Specimens of Real Life: A Novel — Anonymous (1815)

IA: `sketchesofcharac01lond`, `sketchesofcharac02lond`, `sketchesofcharac03lond` (University of Illinois Urbana-Champaign; 246 + 292 + 340 = 878 leaves).
Edition: Third edition, in three volumes. London: Printed for Longman, Hurst, Rees, Orme, and Brown, Paternoster-Row, 1815. Printed by A. Strahan, Printers-Street, London.

## Status
Stage reached: Stage 4 (PASS) | Next step: Publish (`tools/publish.py sketches-of-character-anon`)

## Page map

### Volume I (`sketchesofcharac01lond`, offset `0`, 246 leaves `p0000`–`p0245`)
- `hidden_leaves` (from `_scandata.xml` `addToAccessFormats="false"`): `[0, 241, 242, 243, 244, 245]`
- `p0000` colour card · `p0001` front cover (library spine label, unreadable title) · `p0002`–`p0004` flyleaves/bookplate
- `p0005` title page (`VOL. I.`, `THIRD EDITION.`, `1815.`) · `p0006` printer’s imprint verso
- `p0007`–`p0008` Address (pp. iii–iv) · `p0009`–`p0010` Preface (pp. v–vi) · `p0011`–`p0012` Contents (pp. vii–viii)
- `p0013`–`p0235` body, pp. 1–223 (`END OF VOL. I.` on `p0235`, printed p. 223; continuous, no missing or duplicate pages)
- `p0236` blank verso with show-through · `p0237`–`p0239` blank flyleaves · `p0240` barcode/endpaper · `p0241`–`p0245` hidden (back endpapers/card/cover)

### Volume II (`sketchesofcharac02lond`, offset `1000`, 292 leaves `p1000`–`p1291`)
- `hidden_leaves` (from `_scandata.xml` `addToAccessFormats="false"`): `[0, 287, 288, 289, 290, 291]`
- `p1000` colour card · `p1001` front cover · `p1002`–`p1004` flyleaves/bookplate
- `p1005` title page (`VOL. II.`, `THIRD EDITION.`, `1815.`) · `p1006` printer’s imprint verso
- `p1007`–`p1008` Contents (pp. iii–iv)
- `p1009`–`p1282` body, pp. 1–274 (`END OF VOL. II.` on `p1282`, printed p. 274; continuous, no missing or duplicate pages)
- `p1283`–`p1285` blank flyleaves · `p1286` barcode/endpaper · `p1287`–`p1291` hidden

### Volume III (`sketchesofcharac03lond`, offset `2000`, 340 leaves `p2000`–`p2339`)
- `hidden_leaves` (from `_scandata.xml` `addToAccessFormats="false"`): `[0, 58, 59, 286, 287, 335, 336, 337, 338, 339]`
- `p2000` colour card · `p2001` front cover · `p2002`–`p2008` flyleaves/bookplate/blanks
- `p2009` title page (`VOL. III.`, `THIRD EDITION.`, `1815.`) · `p2010` printer’s imprint verso
- `p2011`–`p2012` Contents (pp. iii–iv)
- `p2013`–`p2057` body, pp. 1–45 (`p2057` left edge clipped in raw IA JP2, losing 1–2 letters on left margin of each line — inferable from context; catchword `sent` matches p. 46)
- `p2058`–`p2059` hidden (blurry mid-turn hands/pages)
- `p2060`–`p2285` body, pp. 46–271
- `p2286`–`p2287` hidden (uncropped duplicate shots of pp. 272–273)
- `p2288`–`p2328` body, pp. 272–312 (`FINIS.` on `p2328`, printed p. 312; continuous across skipped leaves `p2286`–`p2287`)
- `p2329`–`p2333` blank flyleaves · `p2334` barcode/endpaper · `p2335`–`p2339` hidden

Transcribed leaf range (825 leaves): `p0005-p0235,p1005-p1282,p2009-p2057,p2060-p2285,p2288-p2328`.
Scan check: all 22 contact sheets and full-size samples across all 3 volumes checked 2027-01-01; dimensions uniform (`1044x1800` Vol. I body, `968x1800` Vol. II body, `1037x1800` Vol. III body). Problems: `p2057` (Vol. III, p. 45) has 1–2 letters clipped at the left margin in the raw IA JP2 (`1824x3165`); all missing letters are inferable from context and no lines are lost.

## Typography & images
- Modern short `s` throughout (no long `ſ`).
- Printed catchwords at bottom right, volume labels (`VOL. I.`, `VOL. II.`, `VOL. III.`) at bottom left, and printer’s signatures at bottom centre — omit during transcription.
- Chapter openings have drop initials followed by ALL CAPS words (transcribed in full capitals).
- No illustrations or plates; `images/cover.jpg` cropped from full-colour Vol. I title page (`p0005`, `608x1000`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2027-01-01 | gemini-pro | 825 | 33 batches, 0 recitation blocks; 520 files normalized |
| Verify | 2027-01-01 | gemini-flash | 825 | 33 batches (+5 gap rerun `p2104,p2105,p2110-p2112`); 63 corrections, 2 skipped |
| Judge | 2027-01-01 | gemini-pro | 48 (53 spots) | 47 verified, 5 draft, 1 neither; 12 report items checked on crops |
| Preflight & spot-reads | 2027-01-01 | main + crops | 825 | 12 `[[corr]]` marked; 3 drop-heads removed; 11 openings normalized; `worddiff` 0 dropped lines |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: sketches-of-character-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, folios 2, quote-balance 28, note-tail 1, verse-joins 3, accents 3, misprints 1, rare-forms 17, serial-commas 2, lowercase-after-stop 12 — tools@d7c5b6726 2027-01-01` | pending corpus audit | First publication (3 vols. combined) |

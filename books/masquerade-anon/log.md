# The Masquerade; or, The History of Lord Avon and Miss Tameworth — Anonymous (1769)

IA: `bim_eighteenth-century_the-masquerade-or-the-_1769_1` (Vol. I, 215 leaves), `bim_eighteenth-century_the-masquerade-or-the-_1769_2` (Vol. II, 220 leaves) (Internet Archive; Harvard College Library copy; 435 leaves total).
Eligibility: re-checked 2026-12-06 — original 1769 English epistolary novel (London: Robinson and Roberts, 2 vols.), complete 800 ppi IA scans with `_jp2.zip` for both volumes, no free digital reading edition elsewhere, only POD scan reprints (Nabu Press, HardPress, Forgotten Books) after 1914.

## Status
Stage reached: Stage 5 (published v1) | Next step: none (complete)

## Page map
- Vol. I (`p0000`–`p0214`, 215 leaves): `p0000` half-title · `p0001` blank verso · `p0002` title page (`THE MASQUERADE; OR, THE HISTORY OF LORD AVON AND MISS TAMEWORTH. IN A SERIES OF LETTERS. VOL. I. LONDON, Printed for ROBINSON and ROBERTS, at No. 25, in Pater-Noster-Row. MDCCLXIX.`) · `p0003` blank verso (Harvard stamp) · `p0004`–`p0214` text pp. [1]–211 (Letters I–XXVIII, ending `The End of the First Volume.`).
- Vol. II (`p1000`–`p1219`, 220 leaves): `p1000` half-title · `p1001` blank verso · `p1002` title page (`VOL. II.`) · `p1003` blank verso (Harvard stamp) · `p1004`–`p1219` text pp. [1]–216 (Letters XXIX–LXIV, ending `FINIS.`).
Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), 59 full-size sample leaves, `scandata.xml` (`0` `Delete`/hidden leaves), and PIL corner-anomaly scan checked 2026-12-06; problems: none (zero missing, duplicated, torn, clipped, or illegible leaves; minor tight inner gutter on `p1026`/`p1048` and small ink blot on `p0100` `at` all legible).

## Decisions
- Drive cache: 435 working leaves packed into 12 zip parts and uploaded to Drive subfolder `1IamlmeqFyLZfC_uAois7QBS_iDmAj48_` (`masquerade-anon`).
- Letter openings: plain 2-line drop cap followed by full capitals (`SUCH`, `NOT`, etc.) — transcribed in full capitals per `notes/lessons.md`, not `X<sc>…</sc>`.
- Omit Vol. I/II drop-head titles (`THE MASQUERADE.`) above `LETTER I.` (`p0004`) and `LETTER XXIX.` (`p1004`), bottom-right catchwords, running heads, signatures, press figures, and continuation-line running opening quotation marks.
- No pictorial ornaments or illustrations (only printer’s type rules and floret bars).
- Cover image: Volume I title page (`p0002`), deskewed 1.3° clockwise and cropped cleanly from full-resolution scan (`537×1000` px).
- Stage 4 verification & sweeps:
  - Verified all 3 unjudged Flash edits on scans (`p1116` `[[cont]]` removal confirmed; `p1212` `<sc>` addition confirmed; `p1030` bogus `<sc>` removal reverted to `Lord A<sc>von</sc>.`).
  - Full-book `f↔s` + OOV + subtitle sweeps and 3× magnified scan crops caught and fixed 4 additional errors (`p1169` & `p1205` `Doffy`→`Dossy`, `p1144` & `p1150` `Lady Avon`→`Lady A<sc>von</sc>`), confirmed `p1100` `somehow` and `p1106` printed `laft`, formatted `p0002`/`p1002` title pages line-by-line, and verified 26 unmistakable 1769 printer’s errors marked `[[corr]]` (18 word/sort/dittography typos incl. `p0063`–`p0064` `bet-`/`[[corr better|ter]]` + 8 missing/stray quotation marks).
  - `worddiff.py` across both volumes confirmed 0 dropped lines or sentences across ~64,361 words.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 2 draft | 2026-12-06 | Gemini Pro | 435/435 | 18 batches direct, 0 recitation blocks, 0 fallback pages; `normalize.py` updated 207 files |
| Stage 3 verify | 2026-12-06 | Gemini Flash | 435/435 | 18 batches; 23 corrections applied, 0 skipped; 3 unjudged checked on scans (`p1030` bogus `<sc>` removal reverted) |
| Stage 3 judge | 2026-12-06 | Gemini Pro (blind) | 20 spots / 19 pp. | 11 verified, 9 draft; all 9 report items + `Doffy`/`Dossy` + `p1106` `laft` verified on 3× crops |
| Stage 4 preflight & sweeps | 2026-12-06 | — | 435 | `worddiff.py` 0 dropped lines; OOV/`f↔s`/subtitle sweeps fixed 4 spots; 26 crop-verified `[[corr]]`; HTML preview (67 reading divisions) verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-06 | `preflight PASS: masquerade-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, folios 2, quote-balance 7, serial-commas 6, catchwords 1 — tools@680ce41b 2026-12-07` | Periodic corpus audit (`data/audits.json`) | First publication (1769, 2 vols. combined, 435 leaves, 67 reading divisions, 26 `[[corr]]`, `epubcheck` 0/0/0, ODT OK) |

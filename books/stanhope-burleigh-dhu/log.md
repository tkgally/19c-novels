# Stanhope Burleigh: The Jesuits in Our Homes — Digitization Log

- **Slug:** `stanhope-burleigh-dhu`
- **Author:** Helen Dhu (pseudonym of Charles Edwards Lester — verify exact attribution before publishing)
- **Publication:** New York: Stringer & Townsend, 222 Broadway, 1855 (1 vol., 406 pp.)
- **IA identifier:** `stanhopeburleigh00dhuhiala` (University of California Libraries, UCLA; 428 leaves in `_jp2.zip`, 400 ppi)
- **Scandata note:** `scandata.zip` returned HTTP 500 during `ia.py fetch`; no `_scandata.xml` present in `src/`, so `hidden_leaves` is `[]` (no leaves flagged in scandata).
- **Page-number offset:** `printed_page = leaf - 10` verified continuously across front matter (`p0024` = `xiv`, `p0026` = `xvi`) and novel text (`p0027` = `[17]`, `p0100` = `90`, `p0200` = `190`, `p0300` = `290`, `p0356` = `346`, `p0415` = `405`, `p0416` = `406`).

## Complete Leaf / Page Map

| Leaves | Printed | Contents | Drafted? |
|---|---|---|---|
| `p0001` | — | Front cover (blind-stamped dark cloth; no readable title) | skip |
| `p0002` | — | UCLA library bookplate | skip |
| `p0003`–`p0005` | — | Blank front endpapers / flyleaves | skip |
| `p0006` | plate | Frontispiece engraving (J. Dallas / N. Orr Sc. NY): *“This Land of Light, Truth, and Liberty…”* (`page 406.`) | draft (caption) + crop `images/frontispiece.jpg` |
| `p0007` | — | Faint offset/duplicate impression of engraved title page | skip |
| `p0008` | — | Blank verso | skip |
| `p0009` | plate | Engraved illustrated title page (`Stanhope Burleigh / The Jesuits in Our Homes`, J. Dallas del. / N. Orr Sc.) | draft + crop `images/cover.jpg` |
| `p0010` | — | Blank verso | skip |
| `p0011` | `[i]` | Printed title page | draft |
| `p0012` | `[ii]` | Copyright notice (1855, Stringer & Townsend, S.D.N.Y.) | draft |
| `p0013` | `[iii]` | Dedication (“TO THE YOUNG MEN OF THE REPUBLIC.”; uses decorative long s `ſ`; UCLA call number `PS 2244 L567s` and stamp `1693648`) | draft |
| `p0014` | `[iv]` | Blank | skip |
| `p0015`–`p0024` | `[v]`–`xiv` | “TO THE READER.” (dated New York, Eighth of January, 1855) | draft |
| `p0025`–`p0026` | `[xv]`–`xvi` | “CONTENTS.” (Chapters I–XLII) | draft |
| `p0027`–`p0416` | `[17]`–`406` | Novel text (Chapters I–XLII; `p0416` ends with Washington/eagle/Constitution tailpiece engraving and `FINIS.`) | draft + crop `images/tailpiece-406.jpg` |
| `p0417`–`p0418` | — | Publisher’s advertisements (Stringer & Townsend: Weiss’s *French Protestant Refugees*; J. Fenimore Cooper *People’s Edition*) | draft |
| `p0419`–`p0421` | — | Blank back flyleaves / endpapers | skip |
| `p0422` | — | UCLA due-date slip | skip |
| `p0423` | — | UCLA barcode (`AA 000 033 403 7`) | skip |
| `p0424` | — | Back cover (blind-stamped dark cloth) | skip |
| (`p0425`) | — | Absent from IA `_jp2.zip` (428 total leaves spanning `p0001`–`p0429`) | — |
| `p0426`–`p0429` | — | IA colour/greyscale calibration card and edge/blank scans | skip |

## Prep Notes

- **Contact sheets:** All 11 sheets (`sheet-01.jpg`–`sheet-11.jpg`) inspected visually.
- **Full-size leaf checks:** 23 leaves inspected (`p0001`, `p0005`, `p0006`, `p0007`, `p0009`, `p0011`, `p0012`, `p0013`, `p0015`, `p0024`, `p0025`, `p0026`, `p0027`, `p0100`, `p0200`, `p0300`, `p0356`, `p0415`, `p0416`, `p0417`, `p0418`, `p0424`, `p0426`).
- **Dimensions:** 394 leaves are `1110×1800`, 16 leaves `1033×1800`, 10 leaves `1067×1800`, 6 leaves `1218×1800`, 1 leaf `1189×1800` (`p0001`), 1 leaf `1257×1800` (`p0424`). No torn or short leaves.
- **Typography note for drafters:** `p0013` (Dedication) uses the decorative long s (`ſ`), which should be transcribed accurately as modern `s` or noted per project style (confirm against `notes/style.md`). Chapters I–XLII run cleanly with no missing or duplicated leaves.

## Status

Ready to publish v1 (2026-12-31).
- Draft: 410 pages, direct Gemini Pro (`0` recitation blocks, `0` OCR fallback).
- Second pass: Gemini Flash verified 410/410 pages (16 corrections applied, 0 skipped).
- Blind judge: 7 spots on 6 pages judged by fresh Gemini Pro (`judge/report.txt`).
- Word-stream check (`worddiff.py` vs. IA `_djvu.txt`): 92,552 DJVU vs. 90,307 ours; all 66 flagged items inspected (running heads, library plates, none dropped body text).
- Printer's errors marked `[[corr]]`: 9 (`p0049` `bnt`, `p0077` `life.`, `p0117` `thè`, `p0123` `youth.`, `p0156` `anybody`, `p0159` `girl`, `p0164` `her.`, `p0182` `à`, `p0353` `fasicnations`).
- Internal blanks created: `p0007`, `p0008`, `p0010`; `p0009-1.jpg` copied from `cover.jpg`; redundant drop-head title on `p0027` removed.
- Preflight: `preflight PASS: stanhope-burleigh-dhu v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 8, openings 1, accents 2, rare-forms 1 — tools@244d335d3 2026-12-31`

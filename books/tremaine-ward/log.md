# Tremaine; or, The Man of Refinement — Robert Plumer Ward (1825)

IA: `tremaineormanofr01war` (Vol. I, 390 leaves), `tremaineormanofr02ward` (Vol. II, 408 leaves), `tremaineormanofr03ward` (Vol. III, 402 leaves) (University of Illinois Urbana-Champaign; 1,200 leaves total).
Eligibility: re-checked 2026-12-01 (see `data/queue.json`); confirmed 2026-12-07 on all 30 contact sheets and full-size leaves.

## Status
Stage reached: Ready to publish | Next step: `tools/publish.py tremaine-ward`

## Page map
- **Volume I** (`p0000`–`p0389`, 390 leaves):
  - `p0000`–`p0009` boards, Wenlock bookplate, library slips, blank endpapers (excluded)
  - `p0010` engraved frontispiece (*Evelyn Hall.*, sideways on leaf, rotated 270° to `images/p0010-1.jpg`)
  - `p0011` Vol. I title page (`TREMAINE, OR THE MAN OF REFINEMENT. SECOND EDITION. IN THREE VOLUMES. VOL. I. LONDON: HENRY COLBURN, NEW BURLINGTON STREET. 1825.`; cropped to `images/cover.jpg`) · `p0012` verso (`PRINTED BY COX AND BAYLIS, GREAT QUEEN STREET.`)
  - `p0013`–`p0017` The Author’s Preface (pp. [iii]–vii) · `p0018` blank verso
  - `p0019`–`p0022` The Editor’s Preface (pp. [ix]–xii)
  - `p0023`–`p0378` Vol. I body, pp. [1]–344 (Chapters I–XL, ending `END OF VOL. I.` + printer’s imprint), excluding 12 confirmed blurry hand-in-frame Delete retakes (`p0100`–`p0101`, `p0122`–`p0123`, `p0316`–`p0317`, `p0344`–`p0347`, `p0362`–`p0363`)
  - `p0379`–`p0389` endpapers, back board, colour/white cards (excluded)
- **Volume II** (`p1000`–`p1407`, 408 leaves):
  - `p1000`–`p1006` boards, bookplate, library slips, blank endpapers (excluded)
  - `p1007` Vol. II title page · `p1008` verso (`PRINTED BY SHACKELL AND ARROWSMITH, JOHNSON'S-COURT, FLEET-STREET.`) (`reading: false`)
  - `p1009`–`p1395` Vol. II body, pp. [1]–383 (Chapters I–XLIII, with two chapters printed `CHAP. XXXIX.` on `p1336` and `p1350`, ending `END OF VOL. II.`), excluding 4 confirmed blurry hand-in-frame Delete retakes (`p1134`–`p1135`, `p1146`–`p1147`)
  - `p1396` Vol. II colophon (`reading: false`)
  - `p1397`–`p1407` endpapers, back board, colour/white cards (excluded)
- **Volume III** (`p2000`–`p2401`, 402 leaves):
  - `p2000`–`p2006` boards, bookplate, library slips, blank endpapers (excluded)
  - `p2007` Vol. III title page · `p2008` verso (`PRINTED BY B. CLARKE, WELL STREET.`) (`reading: false`)
  - `p2009`–`p2388` Vol. III body, pp. [1]–380 (Chapters I–XXI, ending `THE END.` + printer’s imprint)
  - `p2389` Author’s postscript `NOTE.` (unnumbered recto after p. 380)
  - `p2390`–`p2401` endpapers, back board, colour/white cards (excluded)

Scan check: all 30 contact sheets (`sheet-01.jpg`–`sheet-30.jpg`), 20+ full-size leaves across all 3 volumes, and a full dimension check across all 1,200 leaves checked 2026-12-07; 0 dimension outliers, 0 missing/torn/clipped pages. All 16 internal `Delete` leaves (`p0100`–`p0101`, `p0122`–`p0123`, `p0316`–`p0317`, `p0344`–`p0347`, `p0362`–`p0363`, `p1134`–`p1135`, `p1146`–`p1147`) visually confirmed as blurry hand-in-frame scanner retakes and excluded from transcription.

## Decisions
- `images/cover.jpg`: Volume I title page (`p0011`, full-size colour crop), since outer boards are untitled marbled paper.
- `images/p0010-1.jpg`: Engraved frontispiece (*Evelyn Hall.*, rotated 270° upright from `full/p0010.jpg`).
- Multi-volume edition combined into one digital volume with `parts` for Volume I, Volume II, and Volume III; Volume II & III title pages and Vol. II colophon kept in JSON only (`reading: false`).
- Preserved duplicate printed chapter numbering `CHAP. XXXIX.` in Volume II (`p1336` and `p1350`).
- On `p0243` (Vol. I, p. 217), a nested footnote reference inside a continued footnote is rendered parenthetically in place: `(Mém. Marmontel, tom iii. p. 18.)`.
- `keep_hyphens`: `p0195`, `p2132`.
- 9 printer’s errors marked `[[corr]]` after verifying each on magnified scan crops (`p0137`, `p1123`, `p1256`, `p1299`, `p1383`, `p2041`, `p2042`, `p2044`, `p2057`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-07 | Gemini Pro (`pro`) | 1,126/1,126 | Direct Pro transcription (46 batches); `0` recitation blocks, `0` fallback pages; normalized |
| Verify | 2026-12-07 | Gemini Flash (`flash`) | 1,126/1,126 | Independent second pass; 84 corrections applied (`1` skipped); 9 unjudged inline-markup edits verified on scan crops (5 reverted, 3 kept) |
| Judge | 2026-12-07 | Gemini Pro (`pro`) | 57 pp (71 spots) | Blind A/B spot judging (`34` draft / `37` verified); `worddiff.py` across all 3 volumes (247,689 words) confirmed `0` dropped lines; HTML preview checked (111 reading divisions, 240,193 reading words) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-07 | `preflight PASS: tremaine-ward v1 — 0 to fix, 0 waived; to look at: hyphen-joins 10, joins 1, folios 2, quote-balance 35, note-tail 1, verse-joins 2, accents 20, rare-forms 16, serial-commas 1, catchwords 1 — tools@f364f548 2026-12-07` | — | First publication; 1,126 transcribed pages across 3 volumes (240,193 reading words, 111 reading divisions); 9 `[[corr]]`, 2 `keep_hyphens`; Drive cache `18QRe4GNoM4eKGw7b1RkJSuXd_GYt7AD-` (39 parts). |
| 2 | 2026-12-09 | preflight PASS: tremaine-ward v2 — 0 to fix, 0 waived — tools@4142f46a 2026-12-09 | audit-005 | Moved italic semicolon inside <i>lucky;</i> on Vol. III p. 267 (p2275) |

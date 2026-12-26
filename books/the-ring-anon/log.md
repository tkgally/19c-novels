# The Ring: A Novel, in a Series of Letters — Anonymous (“By a Young Lady”) (1784)

IA: `bim_eighteenth-century_the-ring-a-novel-in-a-_young-lady_1784_{1,2,3}_0` (Bodleian Library microfilm via ECCO / IA; 375 frames across 3 vols).
Eligibility: re-checked 2026-12-26: original English epistolary novel published anonymously in 1784 (Dublin: S. Price, W. & H. Whitestone, et al., 3 vols continuously paginated pp. [1]–371). Complete scans with `_jp2.zip` for all 3 volumes. Not in PG, Wikisource, Faded Page, or post-1914 print edition.

## Status
Stage reached: published v1 (2026-12-26) | Next step: none (complete).

## Page map
- **Vol. I** (`p0000`–`p0144`): `p0000` title page (`cover.jpg`), `p0001` blank/stamp (hidden), `p0002` Advertisement, `p0003` blank (hidden), `p0004`–`p0143` pp. [5]–144 (Letters I–XLV, headpiece `p0004-1.jpg`), `p0144` blank (hidden).
- **Vol. II** (`p1000`–`p1128`): `p1000` title page (JSON only; slight left-edge clip on `PRINTED`), `p1001` blank (hidden), `p1002`–`p1127` pp. [147]–272 (Letters XLVI–CIII, headpiece `p1002-1.jpg`), `p1128` blank (hidden).
- **Vol. III** (`p2000`–`p2100`): `p2000` title page (JSON only), `p2001` blank (hidden), `p2002`–`p2098` pp. [275]–371 (Letters CIV–CXLVIII, `FINIS.`, headpiece `p2002-1.jpg`), `p2099`–`p2100` blank/stamp (hidden).
Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`) and 36 full-size sample leaves checked 2026-12-26; problems: none (zero missing pages; dark frames readable at full size; minor left-edge clip on Vol. II title page `p1000` `P` in `PRINTED`).

## Decisions
- `cover.jpg` cropped from Vol. I title page (`p0000`); decorative headpieces cropped from `p0004`, `p1002`, and `p2002`.
- Combined into a single digital edition with Volumes I–III as `parts`.
- 1784 long `ſ` rendered as `s`; bottom-right catchwords and signatures omitted.
- Flash verify caught a +1 draft shift at `p2057`–`p2070` (`p2057.jpg`, p. 330, had been skipped); realigned `p2057`–`p2071`, drafted `p2057`, and re-verified `p2057`–`p2071` cleanly.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-26 | Gemini Pro (15 batches + `p2057`) | 367/367 | 0 recitation blocks, 0 fallback |
| Verify | 2026-12-26 | Gemini Flash | 367/367 | 98 edits (0 skipped); realigned `p2057`–`p2071` |
| Judge | 2026-12-26 | Gemini Pro (2 blind batches) | 79 spots / 71 pp | 51 verified, 26 draft, 2 neither (`p1049`, `p1098` marked `[[corr]]`) |
| Worddiff | 2026-12-26 | `tools/worddiff.py` | 3 vols | ~109,123 words (ECCO `_djvu.txt` OCR is very sparse/noisy) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-26 | `preflight PASS: the-ring-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, folios 9, quote-balance 30, note-tail 1, drop-head-title 1, openings 15, accents 2, misprints 2, rare-forms 25, missing-stop 3, lowercase-after-stop 7, catchwords 2 — tools@df3ee84b9 2026-12-26` | — | First publication; title carousel |

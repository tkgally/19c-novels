# An Indiana Man — Le Roy Armstrong (1890)

IA: `indianaman00arms_1` (The Library of Congress; 236 leaves, 300 ppi).
Eligibility: re-checked 2026-12-29 — original English novel (Chicago: F. J. Schulte & Co., 1890, 1 vol.); complete LOC scan with `_jp2.zip` and `_orig_jp2.tar`, 0 scandata gaps; not in Project Gutenberg (`pg_catalog.csv`), Standard Ebooks, English Wikisource, Faded Page, UPenn Online Books Page, or Google quoted-phrase search; no post-1914 trade/scholarly print edition.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, ready for independent `@verifier` check) | Next step: `@verifier` check then publication

## Page map
- `p0000`: colour card (`addToAccessFormats="false"`, hidden)
- `p0001`: front cover (maroon cloth, gilt title “AN INDIANA MAN / . . . ARMSTRONG”)
- `p0002`–`p0006`: Library of Congress stamp leaf and blank front endpapers/flyleaves
- `p0007`: title page (`AN INDIANA MAN / BY Le ROY ARMSTRONG / OF THE CHICAGO HERALD / CHICAGO / 1890`)
- `p0008`: copyright verso (`COPYRIGHT / BY Le ROY ARMSTRONG. / 1890.`)
- `p0009`: `CONTENTS.` (p. v; Chapters 1–25, pp. 7–216)
- `p0010`: blank verso (`[[blank]]`)
- `p0011`–`p0222`: body text, pp. [7]–218 (`THE END.` on `p0222`)
- `p0223`–`p0234`: blank rear endpapers and rear cover (LOC barcode)
- `p0235`: colour card (`addToAccessFormats="false"`, hidden)

Scan check: all 6 contact sheets and 10 full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0011`, `p0060`, `p0120`, `p0180`, `p0220`, `p0222`) inspected 2026-12-29; image dimension scan uniform (`median 1151×1800`, 73–356 KB, 0 outliers); problems: none. No long `ſ`, no catchwords, no interior illustrations or ornaments.

Transcribed range: `p0007-p0009,p0011-p0222` (215 pages) plus blank verso `p0010.txt` (`[[blank]]`).
`source.hidden_leaves`: `[0, 235]` (strictly matching IA `_scandata.xml` `addToAccessFormats="false"`).

## Decisions
- Cover image cropped from full-colour front cover `p0001` (`639×1000` px, JPEG q75) because title and author surname are clearly readable on the cloth binding.
- Title page `p0007` carries no publisher imprint (only `CHICAGO / 1890`); `publisher` recorded as `F. J. Schulte & Co.` per Open Library / bibliographic records.
- Recitation filter blocked direct Pro drafting on `p0009` and `p0011` after `p0007`–`p0008`; all 213 remaining pages (`p0009`, `p0011`–`p0222`) were drafted via `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 7 Gemini Pro JSONL correction chunks). Named in `notes_on_text`.
- Removed drop-head title `AN INDIANA MAN.` above `# Chapter I.` on `p0011.txt`.
- Confirmed on full-size scans: `p0032` `;` (`on my merits; and`), `p0165` `.` (`other men.`), `p0176` `socked` (intentional slang verb), `p0115` missing closing `”` marked `[[corr |”]]`, `p0128` printed `vetern` marked `[[corr vetern|veteran]]`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-29 | Pro | `p0007`–`p0008` (2 pp.) | Hit recitation blocks on `p0009`, `p0011` |
| Draft (fallback) | 2026-12-29 | Tesseract + Pro JSONL | `p0009`, `p0011`–`p0222` (213 pp.) | 7 chunks; fixed 3 skipped quote/dash patches (`p0026`, `p0144`, `p0170`), re-applied with 0 skipped patches; `check-draft` 215/215 complete; `normalize.py` 0 changed |
| Second pass | 2026-12-29 | Flash | `p0007`–`p0009`, `p0011`–`p0222` (215 pp.) | 9 batches; 5 applied / 0 skipped, 0 length outliers, 0 unjudged markup edits |
| Blind judge | 2026-12-29 | Pro | 3 spots on 3 pp. | `draft`: 1, `verified`: 2; both `report.txt` items (`p0032`, `p0165`) confirmed on scan |
| Worddiff | 2026-12-29 | `worddiff.py` | 44,259 words | 0 dropped lines/sentences (all 9 flags are running heads, contents, or cover/stamp OCR noise) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: an-indiana-man-armstrong v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, contents 25, rare-forms 1, serial-commas 2 — tools@01580eee8 2026-12-29` | — | Ready for `@verifier` |

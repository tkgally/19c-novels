# A Grain of Madness: A Romance — Lida A. Churchill (1902)

IA: `grainofmadnessro00chur` (The Library of Congress; 238 leaves, 300 ppi).
Eligibility: re-checked 2026-12-28 (per `data/queue.json`): original English novel published in 1902 (New York, London, and Montreal: The Abbey Press, 1 vol., first ed., by Lida Abbie Churchill). Complete 300 ppi LC scan (`_jp2.zip` present, zero `addToAccessFormats="false"` hidden leaves, zero scandata pagination gaps). No free digital reading edition on Project Gutenberg, Standard Ebooks, The Online Books Page, Wikisource, Faded Page, or A Celebration of Women Writers. No post-1914 print edition found. Pre-1914 publication satisfies Rule 5.

## Status
Stage reached: 4 (ready for `@verifier`) | Next step: `@verifier` review and `@publisher` publish

## Page map
- `p0000`: colour card (skipped)
- `p0001`: front cover (cropped in full colour → `images/cover.jpg`, 633×1000)
- `p0002`: inside front cover with LC bookplate (skipped)
- `p0003`–`p0004`: blank front endpapers (skipped)
- `p0005`: title page (unnumbered, `kind: "titlepage"`)
- `p0006`: copyright verso (unnumbered; LC deposit Nov. 10, 1902)
- `p0007`: printed Contents, Chapters I–XXVIII (unnumbered, `kind: "contents"`, `reading: false`)
- `p0008`: blank verso (`[[blank]]`)
- `p0009`: dedication (unnumbered, `kind: "dedication"`)
- `p0010`: blank verso (`[[blank]]`)
- `p0011`–`p0232`: body text, printed pp. 7–228 (28 chapters, I–XXVIII; ends on p. 228 with tail-piece ornament “THE END” → `images/p0232-1.jpg`, 600×296)
- `p0233`–`p0235`: blank back endpapers (skipped)
- `p0236`: back cover with LC barcode (skipped)
- `p0237`: colour card (skipped)

Total page files in `wip/grain-of-madness-churchill/pages/`: 228 (`p0005`–`p0232`, including 2 `[[blank]]` versos `p0008` and `p0010`).
`source.hidden_leaves`: `[]` (verified from `grainofmadnessro00chur_scandata.xml`: zero leaves have `addToAccessFormats="false"`).
Drive cache: folder `grain-of-madness-churchill` (`1AeEULB5Ta2QqG9z9mRCiG9mgyLtAn5TQ`), 7 zip parts (52.3 MB).

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`) and 12 full-size leaves (`p0005`, `p0006`, `p0007`, `p0009`, `p0011`, `p0042`, `p0082`, `p0124`, `p0165`, `p0198`, `p0219`, `p0232`) checked 2026-12-28; problems: none (LC perforation stamp on title page leaves all text legible).

## Decisions
- Front cover `p0001` used as `images/cover.jpg` (silver lettering on burgundy cloth, clearly readable title and author).
- Tail-piece ornament on `p0232` (“THE END”) cropped to `images/p0232-1.jpg` and registered in `book.json` `ornaments`.
- Internal blank versos `p0008` and `p0010` represented as `[[blank]]` page files.
- Drop-head title `A GRAIN OF MADNESS.` above Chapter I on `p0011` omitted per `notes/lessons.md`.
- Stray rising-space mark before `far out` on `p0097` omitted after full-size scan inspection.
- 8 unmistakable printer’s errors marked with `[[corr printed|corrected]]` after full-size scan verification:
  - `p0011`: `[[corr Fatber|Father]]`
  - `p0026`: `[[corr can.|can]]`
  - `p0069`: `[[corr her.’|her.”]]`
  - `p0073`: `[[corr relization|realization]]`
  - `p0077`: `[[corr circumstaces|circumstances]]`
  - `p0080`: `[[corr wholy|wholly]]`
  - `p0145`: `[[corr louds|clouds]]`
  - `p0157`: `[[corr noislessly|noiselessly]]`

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-28 | Gemini Pro | 23 | `p0005`–`p0007`, `p0009`, `p0011`, `p0057`–`p0068`, `p0070`–`p0075` (plus 2 `[[blank]]`: `p0008`, `p0010`). Recitation filter blocked `p0012`–`p0020`, `p0069`, `p0076`–`p0081`. |
| Draft (fallback) | 2026-12-28 | Tesseract + Gemini Pro JSONL | 203 | `p0012`–`p0056`, `p0069`, `p0076`–`p0232`. Parallel `OMP_THREAD_LIMIT=1` Tesseract + 8 JSONL batches (`task-01`–`task-08`); 0 skipped patches, 0 recitation blocks. |
| Verify | 2026-12-28 | Gemini Flash (`gemini-3.8-flash-tiered`) | 228 | Strict 5-page groups (`batch-01`–`batch-10`). 10 corrections applied, 0 skipped, 0 unapplied, 0 length outliers, 0 `[[cont]]`/markup edits. |
| Blind Judge | 2026-12-28 | Gemini Pro | 10 | 10 spots on 10 pages: 6 `draft`, 4 `verified`; `p0026`, `p0097` resolved on full-size scans. |
| Worddiff | 2026-12-28 | `tools/worddiff.py` | 228 | `djvu=57580 ours=55899 flagged=9` — all 9 are LC stamp / running-head / roman-numeral OCR noise; 0 dropped lines or sentences. |
| Preflight | 2026-12-28 | `tools/preflight.py` | 228 | `PASS` (0 to fix, 0 waived; `epubcheck`: 0 fatals/0 errors/0 warnings; LibreOffice ODT ok). |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-28 | `preflight PASS: grain-of-madness-churchill v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, quote-balance 5, serial-commas 2, missing-stop 5 — tools@e746a9bd9 2026-12-28` | — | Initial publication candidate. |

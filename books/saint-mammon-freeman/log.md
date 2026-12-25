# Saint Mammon: A Novel of American Society — William Neely Freeman (1908)

IA: `saintmammonnovel00free` (The Library of Congress; 454 leaves; single volume).
Eligibility: re-checked 2026-12-25: published 1908 in New York by The Broadway Publishing Co. (copyright 1908 by William Neely Freeman, b. 1860; Library of Congress copy deposit Oct. 26, 1908, call no. PZ3.F8811S, LCCN 08031163). Complete, readable `_jp2.zip` scan (454 leaves, `[4], 440 p. : ill.`). No free digital reading edition found on Project Gutenberg, Standard Ebooks, Wikisource, or Faded Page. No real post-1914 print edition. Author pre-1914 assumption applies.

## Status
Stage reached: preflight PASS (0 to fix, 0 waived) | Next step: publish (`@publisher`)

## Page map
- `p0000`: colour card (hidden)
- `p0001`: front cover (brown/olive cloth, black & red stamping: *Saint Mammon / A Literary Blue Book / of / American Society / By A member of it*, with four satirical drawings)
- `p0002`–`p0004`: blank endpapers / copyright deposit stamp
- `p0005`: title page (*SAINT MAMMON / A Novel of American Society* / penciled *Wm. N. Freeman* / ornament / *NEW YORK / THE BROADWAY PUBLISHING CO. / 1908*)
- `p0006`: copyright verso (*Copyright, 1908, by WILLIAM NEELY FREEMAN*, LoC stamp)
- `p0007`: blank
- `p0008`: frontispiece illustration (*Mrs. Snubbody-Jones very graciously permits herself to be at home to Society.*)
- `p0009`–`p0014`: printed pp. 1–6 (*THE AUTHOR’S BEST BOW*; jester illustration on `p0009`)
- `p0015`–`p0442`: printed pp. 7–434 (Books I–IX)
  - `p0015` (p. 7): Book I, Chapter I
  - `p0067` (p. 59): Book II, Chapter I
  - `p0147` (p. 139): Book III, Chapter I
  - `p0216` (p. 208): Book IV, Chapter I
  - `p0253` (p. 245): Book V, Chapter I
  - `p0305` (p. 297): Book VI, Chapter I
  - `p0336` (p. 328): Book VII, Chapter I
  - `p0391` (p. 383): Book VIII, Chapter I
  - `p0425` (p. 417): Book IX, Chapter I
- `p0443`–`p0448`: printed pp. 435–440 (*CONCLUSION*; St. Dunstan illustration on `p0443`; devil tailpiece and *The End* on `p0448`)
- `p0449`–`p0451`: blank endpapers (Bookkeeper deacidification stamp on `p0451`)
- `p0452`: back cover / LoC barcode
- `p0453`: colour card (hidden)

Scan check: all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`) inspected, plus 12 full-size leaves (`p0001`, `p0005`, `p0006`, `p0008`, `p0009`, `p0015`, `p0100`, `p0200`, `p0300`, `p0400`, `p0443`, `p0448`). Pixel-height scan across all 454 leaves: uniform `1092×1800`, 0 outliers. Ink-height scan across all 440 body leaves (`p0009`–`p0448`): median 275/300 px, 0 short/torn pages. Page numbers run continuously 1–440 with 0 gaps. Text ends cleanly with *The End* on p. 440 (`p0448`). Problems: none.

## Decisions
- Cover image: `images/cover.jpg` cropped from front cover `p0001` (crisp, clearly readable title and distinctive red/black illustrations). Carousel kind: `cover`.
- Illustrations extracted from full-colour JP2 leaves: `p0005-1.jpg` (title-page lyre ornament), `p0008-1.jpg` (frontispiece, wired as `"frontispiece": "p0008-1"`), `p0009-1.jpg` (jester, p. 1), `p0443-1.jpg` (St. Dunstan and the devil, p. 435; placed below `# Conclusion`), `p0448-1.jpg` (devil above footlights, p. 440).
- Transcription range: `p0005`–`p0448` (444 leaf files: 443 transcribed + blank `p0007`; `p0000`–`p0004`, `p0449`–`p0453` excluded as colour cards, boards, and endpapers).
- Structure: 1 volume; `Title Page`, `The Author’s Best Bow`, 9 Books (`Book I`–`Book IX`) with `## Chapter` headings nested underneath, and `Conclusion`.
- `keep_hyphens`: `["p0221"]` (`Uppercrust-Miller`, matching the book's mid-line usage).
- 12 crop-verified `[[corr]]` printer’s errors corrected (`p0083`, `p0182`, `p0192`, `p0250`, `p0282`, `p0283`, `p0304`, `p0365`, `p0383`, `p0387`, `p0390`, `p0411`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft probe | 2026-12-25 | gemini-pro | 5 | `p0005`, `p0006`, `p0008`, `p0107`, `p0109`; fast-bailed on recitation blocks (`p0009`, `p0010`, `p0106`, `p0108`, `p0110`, `p0111`) |
| Fallback draft | 2026-12-25 | Tesseract + gemini-pro | 438 | `OMP_THREAD_LIMIT=1` parallel Tesseract + 18 Pro JSONL tasks (0 recitation blocks, 3 skipped patches resolved) |
| Second pass | 2026-12-25 | gemini-flash | 443 | 14 edits applied, 0 skipped, 0 length outliers; `p0084` & `p0413` `[[cont]]` removed confirmed on scan |
| Blind judge | 2026-12-25 | gemini-pro | 10 | 10 spots (`5` verified, `2` draft, `3` neither/structural `#`→`##`); all 6 crop-checked (`p0031`, `p0162`, `p0168`, `p0283`, `p0358`, `p0436`) |
| `worddiff` | 2026-12-25 | — | 443 | `djvu=104818 ours=102584 flagged=4` (only LoC stamps on `p0005`/`p0006` and Bookkeeper slip on `p0448`/`p0451`); 0 dropped lines/sentences |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-25 | `preflight PASS: saint-mammon-freeman v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, accents 1, misprints 4, rare-forms 1, serial-commas 2, missing-stop 3, catchwords 1 — tools@0e398a732 2026-12-25` | — | Ready to publish |


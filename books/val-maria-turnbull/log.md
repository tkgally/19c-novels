# Val-Maria — Frances Hubbard Turnbull (1893)

IA: `cu31924022206738` (Cornell University Library; 222 leaves; Kirtas APT 2400, 300 ppi).
Title page: *Val-Maria. A Romance of the Time of Napoleon I.* By Mrs. Lawrence Turnbull, author of *The Catholic Man*. Philadelphia: J. B. Lippincott Company, 1893.
Copyright page: “Copyright, 1893, by Francese L. Turnbull. Printed by J. B. Lippincott Company, Philadelphia.”
Eligibility: 1 vol, English original (1893), complete readable scan with `_jp2.zip` on IA; assigned by coordinator in session.
Drive cache folder: `1HXyReYHDq6j6mvLRkX3dL3CwAK6duFqA` (`val-maria-turnbull` subfolder inside `19C Novels`, 5 parts, 38.3 MB).

## Status
Stage reached: preflight PASS, handed off to `@verifier` | Next step: verification & publish

## Page map
- `p0000`: front cover (ornamental cream/gold/silver-stamped cloth with faded rose spine, title “VAL-MARIA”) -> `images/cover.jpg`
- `p0001`: Cornell University Library bookplate (Gift of M. W. Sampson, A.229409)
- `p0002`: Cornell barcode strip (`3 1924 022 206 738`)
- `p0003`: Cornell digitization notice
- `p0004`–`p0008`: blank leaves
- `p0009`: frontispiece plate (signed Kenyon Cox, 1892) -> `images/p0009-1.jpg` (`frontispiece: "p0009-1"`)
- `p0010`–`p0011`: blank leaves (`[[blank]]` files)
- `p0012`: title page (unnumbered [1]; publisher’s device -> `images/p0012-1.jpg`)
- `p0013`: copyright page (verso [2])
- `p0014`: dedication (“Most tenderly inscribed to a little child…”)
- `p0015`: blank verso (`[[blank]]` file)
- `p0016`–`p0213`: main text, printed pages 3–200 (`printed = leaf − 13`), Chapters First–Twelfth, ending with “THE END,” (printed with a comma, verified on 4× crop) and tail-piece on `p0213` (p. 200)
- `p0214`: blank verso of p. 200 (`[[blank]]` file)
- `p0215`: publisher’s advertisement (*The Catholic Man: A Study*, by Mrs. Lawrence Turnbull)
- `p0216`–`p0220`: blank endpapers
- `p0221`: back cover

`hidden_leaves`: `[]` (no leaves marked `addToAccessFormats="false"` in `cu31924022206738_scandata.xml`).

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`) and 12+ full-size leaves (`p0000`, `p0004`–`p0006`, `p0008`, `p0009`, `p0012`–`p0014`, `p0050`, `p0100`, `p0130`, `p0160`, `p0180`, `p0200`, `p0213`, `p0215`) checked 2026-12-30; problems: none. Image heights uniform (1800 px across all 222 leaves).

## Decisions
- Direct Pro drafting hit recitation filters on `p0014`, `p0016`, `p0068`, and `p0069` after writing 7 pages (`p0012`, `p0013`, `p0063`–`p0067`). Fast-bailed and ran parallel `OMP_THREAD_LIMIT=1` Tesseract + 6 Pro JSONL correction chunks for the remaining 195 pages (0 skipped patches). Named in `notes_on_text`.
- Cropped `images/cover.jpg` from full-colour `p0000`, `images/p0009-1.jpg` (frontispiece) from `p0009`, and all 25 decorative ornaments (12 chapter head-pieces, 12 chapter tail-pieces, and `p0012-1.jpg` publisher’s device) listed in `book.json` `ornaments`; visually checked all crops.
- Verified 4 unmistakable printer’s errors on scan/zoomed crops and marked with `[[corr]]`: `p0031` (`Louis!’` → `Louis!”`), `p0143` (`feel` → `fell`), `p0172` (`throne..` → `throne.`), `p0175` (`permanant` → `permanent`).
- Confirmed on 3× zoomed crops: `p0085` `transit.` (ink fleck above `i`), `p0101` `impression` (broken left arch of `m`), `p0191` `our art` (broken `r`), `p0060` `<i>a pâté</i>` (both words italic), `p0077` `had dwelt` (ink speck), `p0078` `Madonna mia!` (ink speck) + added `[[cont]]`.
- Reverted Flash unjudged inline markup errors on `p0038` (`bonne` roman) and `p0215` (`[[right]] 715-717 Market Street, Philadelphia.` roman).
- Kept `keep_hyphens: ["p0211"]` (`love-wrought`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch & prep | 2026-12-30 | tools | 222 | `cu31924022206738` (Cornell), 6 contact sheets, Drive subfolder `1HXyReYHDq6j6mvLRkX3dL3CwAK6duFqA` |
| Draft (direct) | 2026-12-30 | Pro (`gemini-helium-medium`) | 7 | `p0012`, `p0013`, `p0063`–`p0067`; hit recitation blocks on `p0014`, `p0016`, `p0068`, `p0069` |
| Draft (OCR fallback) | 2026-12-30 | Tesseract + Pro JSONL | 195 | Parallel `OMP_THREAD_LIMIT=1` Tesseract (62s) + 6 Pro chunks (`fb-01`–`fb-06`), 0 skipped patches |
| Second pass verify | 2026-12-30 | Flash (`gemini-3.8-flash-tiered`) | 202 | 21 batches (10-page batches, 5-page groups); 30 corrections applied, 0 skipped, 7 inline markup changes checked |
| Blind judge | 2026-12-30 | Pro (`gemini-helium-medium`) | 20 | 20 spots on 20 pages: 10 verified, 9 draft, 1 neither; all uncertain spots checked on scan/3× crops |
| Word-stream diff | 2026-12-30 | `worddiff.py` | 202 | `djvu=34846 ours=34081 flagged=2` (both flags are Cornell library front matter before `p0012`); 0 dropped lines/sentences |
| Preflight | 2026-12-30 | `preflight.py` | 206 | `PASS` (`0 to fix, 0 waived`, epubcheck `0/0/0`, LibreOffice ODT OK) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: val-maria-turnbull v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, image-before-heading 12, accents 5, serial-commas 3, missing-stop 3 — tools@f622af507 2026-12-30` | — | First build, ready for verifier |

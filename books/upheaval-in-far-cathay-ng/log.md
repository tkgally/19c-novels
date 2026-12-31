# The Upheaval in Far Cathay — Ng Hing Shang (1904)

IA: `cu31924023150976` (Cornell University Library; 198 leaves; `_jp2.zip`, `_scandata.xml`, `_djvu.txt`).
Title page prints: `THE UPHEAVAL IN FAR CATHAY (A Novel). BY NG HING SHANG. WRITTEN IN THE CORONATION YEAR OF KING EDWARD VII. Shanghai: PRINTED AT THE SHANGHAI MERCURY, LIMITED. 1904.`
Queue entry uses author `Hing-shang Ng` (surname `Ng`, given name `Hing Shang`); `book.json` uses the title-page order `Ng Hing Shang` with `sort: "Ng, Hing Shang"`.

Eligibility: re-checked 2026-12-31 from `data/queue.json` and `tools/check_duplicate.py` on `cu31924023150976_djvu.txt`:
- Duplicate check: **PASS** — 0 matches >= 10.0% across 401 published novels (highest: `marquis-and-merchant-collins`, 0.02%, 7/35980 shared 8-word sequences).

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: `publish.py upheaval-in-far-cathay-ng` (ready to publish).

## Page map
- `p0000` front cover (red cloth, black dragon and title/author lettering; library “ASIA” sticker at top-left cropped out for `images/cover.jpg`)
- `p0001` front flyleaf with Cornell University Library / Charles William Wason Collection bookplate
- `p0002` barcode sticker (`3 1924 023 150 976`)
- `p0003` IA/Cornell digitization notice
- `p0004` title page (unnumbered; slanted title layout, small printer’s rule ornament)
- `p0005` blank verso with handwritten library shelfmark (`Wason DS 771.5 N57`, `W.27401`)
- `p0006` Contents (unnumbered)
- `p0007` blank verso
- `p0008`–`p0191` body text, printed pp. 1–184 (`leaf = printed + 7`):
  - `p0008` (p. 1) Chapter I. — The Banquet.
  - `p0021` (p. 14) Chapter II. — Li Sih Jin.
  - `p0035` (p. 28) Chapter III. — The Wedding
  - `p0046` (p. 39) Chapter IV. — Spreading the Net.
  - `p0074` (p. 67) Chapter V. — Sih Jin’s Wiles.
  - `p0084` (p. 77) Chapter VI. — The Liu Yuen.
  - `p0095` (p. 88) Chapter VII. — The Plot Miscarries.
  - `p0113` (p. 106) Chapter VIII. — The Revolutionary Conference.
  - `p0130` (p. 123) Chapter IX. — Sih Jin’s Superstition.
  - `p0143` (p. 136) Chapter X. — The Abbot of Tien Choh.
  - `p0157` (p. 150) Chapter XI. — The Monk’s Counsel.
  - `p0169` (p. 162) Chapter XII. — The Reformer in the Toils.
  - `p0183` (p. 176) Chapter XIII. — The Upheaval.
  - `p0189` (p. 182) Chapter XIV. — China’s Future.
  - `p0191` (p. 184) ending + floral tailpiece (`images/p0191-1.jpg`)
- `p0192`–`p0195` Glossary, printed pp. [185]–188 (Chinese terms and names across Mandarin, Cantonese, and Shanghai dialects)
- `p0196` blank leaf
- `p0197` back cover

Hidden leaves (`_scandata.xml` `addToAccessFormats="false"`): **none** (`[]`).

Scan check: all 5 contact sheets (`sheet-01.jpg`–`sheet-05.jpg`), full-leaf dimension/blank scan (all 198 leaves are 1113×1800 px), and 14 full-size leaves inspected 2026-12-31 (`p0000` colour, `p0004`, `p0006`, `p0008`, `p0021`, `p0035`, `p0036`, `p0046`, `p0084`, `p0113`, `p0130`, `p0143`, `p0183`, `p0189`, `p0191`, `p0192`, `p0195`).
Problems: **none** — pagination runs continuously from p. 1 (`p0008`) to p. 188 (`p0195`) with no missing, duplicated, torn, or clipped leaves.

## Decisions
- `images/cover.jpg` cropped from full-colour `p0000` (`0.06,0.08,0.99,0.99`, 632×1000 px, 141 KB) to exclude the top-left library “ASIA” sticker and spine strip.
- `images/p0191-1.jpg` cropped from `p0191` (`0.380,0.585,0.660,0.635`, `--gray --max 600`, 389×113 px, 6.4 KB) as the end-of-novel ornament. No other illustrations or plates are present (chapter openings have decorative drop-initials; Ch. IV `p0046` and Ch. X `p0143` have decorative opening double quotes before the drop-initial `T`).
- Early typos spotted during inspection (verify on magnified crops in Stage 4): `p0008` prints `Any why not?` (for `And why not?`); `p0021` prints `chooses to habitate such abodes The red` (missing period after `abodes`).
- Draft leaf range: `p0004,p0006,p0008-p0195` (190 leaves; excluding cover/endpapers/barcode/notice `p0000`–`p0003`, blank versos `p0005` and `p0007`, blank leaf `p0196`, and back cover `p0197`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Prep & inspect | 2026-12-31 | @book-cathay | 198 scanned (190 to draft) | Clean Cornell scan; duplicate check PASS (0.02% max); 0 hidden leaves; cover + tailpiece ornament cropped |
| Draft / Fallback | 2026-12-31 | Pro (+ Tesseract OCR fallback) | 190 | 57 pages via `ocr_fallback.py` (`p0065,p0067-p0080,p0086-p0105,p0141-p0155,p0189-p0195`) |
| Verify + Judge | 2026-12-31 | Flash + Pro blind | 190 (3 judged) | 2 unjudged verify edits checked (`p0009` `[[cont]]`, `p0036` `<i>Or</i>`); `p0185` `’rising` confirmed on crop as risen metal space (removed) |
| Stage 4 | 2026-12-31 | @book-cathay | 192 page files (~34,609 words) | Added `[[blank]]` for `p0005` & `p0007`; removed 12 uncropped placeholder `[[image:]]` lines & `p0008` drop-head title; fixed 4 full-cap chapter openings (`p0035,p0046,p0157,p0169`); added 19 `[[corr]]` marks; `worddiff.py` 0 dropped lines |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-31 | `preflight PASS: upheaval-in-far-cathay-ng v1 — 0 to fix, 0 waived; to look at: quote-balance 2, rare-forms 2, serial-commas 1, catchwords 1 — tools@d855f4fd4 2026-12-31` | — | Ready to publish; `epubcheck` 0/0/0, LibreOffice ODT ok, 19 `[[corr]]` marks |

# A Carpet Knight (Harford Flemming, 1885)

- Slug: `a-carpet-knight-flemming`
- IA item: `cu31924022498806` (Cornell University Library, 458 leaves, `_jp2.zip` 153.3 MB)
- Status: **ready to publish**
- Preflight: `preflight PASS: a-carpet-knight-flemming v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 2, accents 1, serial-commas 2 — tools@eb7dfc814 2026-12-31`

## Stage 1 checks

- **Duplicate check (`tools/check_duplicate.py`)**: PASS — 0 matches >= 10.0% across 401 published novels (highest: `grain-of-madness-churchill`, 0.03%, 17/55,687 shared 8-word sequences).
- **Scandata `addToAccessFormats="false"` (`hidden_leaves`)**: none (`[]`).
- **Image dimensions**: 458 leaves, widths 1125–1201 px, height 1800 px uniformly, 0 outliers.
- **Contact sheets**: all 12 sheets (`sheet-01.jpg`–`sheet-12.jpg`) inspected visually. Crisp, clean typography throughout; no torn corners, clipped lines, missing pages, or duplicated pages. Printed page numbers run continuously from 1 (`p0006`) to 436 (`p0441`), with `leaf = printed_page + 5`.
- **Full-size leaf spot checks**: `p0000` (cover), `p0004` (title page), `p0005` (copyright/printer’s imprint), `p0006` (Ch. I, p. 1), `p0046` (p. 41), `p0115` (p. 110), `p0116` (Ch. XI, p. 111), `p0162` (verse, p. 157), `p0251` (p. 246), `p0343` (p. 338), `p0402` (p. 397), `p0441` (final page, p. 436). All sharp and fully legible.
- **Illustrations/images**:
  - `images/cover.jpg` (649 × 1000, RGB): full-colour red cloth front cover from `p0000`, title and author clearly readable. Visually verified.
  - `images/p0004-1.jpg` (261 × 252, greyscale): Houghton, Mifflin & Co. shield device on title page `p0004`. Visually verified.
  - No interior plates, engravings, or illustrations.

## Stage 2–3 summary

- Drafted `p0004`–`p0441` (438 leaves; ~102,187 words excluding markup).
- **OCR fallback (`tools/ocr_fallback.py`)**: 162 leaves blocked by recitation filters during primary drafting (`p0039–p0053, p0104–p0128, p0134, p0163–p0178, p0205, p0209–p0228, p0284, p0287, p0290, p0292, p0297, p0300, p0302, p0326, p0329–p0378, p0392–p0403, p0415–p0428`), drafted via local Tesseract OCR + Gemini Pro JSONL corrections against scan images.
- Independently proofread by Gemini Flash (`verify`) and adjudicated blindly by Gemini Pro (`judge`: 6 spots on 6 pages — 5 `verified`, 1 `draft`).

## Stage 4 verification & fixes

- **Judge & verify spot checks (magnified crops)**:
  - `p0285` (`share. nor`, judge `sure: medium`): magnified/zoomed crop confirmed printed dot on baseline (no comma tail) → marked `share[[corr .|,]] nor`.
  - `p0370` (`law business` vs `law-business`, judge `sure: low`): magnified crop confirmed slanted ink speck/smudge, not a hyphen → kept `law business`.
  - `p0244` (`Jacqueminots`, verify removed `<i>`): confirmed roman on crop.
  - `p0427` (`Faithfully yours,`, verify removed `<i>`): confirmed roman on crop.
- **Preflight observe-list crop checks & edits**:
  - `p0006`: removed drop-head title `[[center]] A CARPET KNIGHT.` above `# Chapter I.`.
  - `p0094`: magnified crop confirmed wrong-sort tilde-o `dões` → marked `[[corr dões|does]]`.
  - `p0163`: removed `[[cont]]` at top of new 4-line stanza (`Trembled the oak leaves…`) following completed stanza on `p0162`.
  - `p0167`: magnified crop confirmed stray closing quote after narration (`spoke.”`) → marked `spoke.[[corr ”|]]`.
  - `p0199`: magnified crop confirmed turned-`n` typo `foud` → marked `[[corr foud|fond]]`.
  - `p0064`: added `p0064` to `keep_hyphens` in `book.json` (`drawing-room`, 35× hyphenated elsewhere).
- **`[[corr]]` count**: **4** (`p0094`, `p0167`, `p0199`, `p0285`).
- **`worddiff.py`**: `djvu=108192 ours=103171 flagged=2` — both flagged items are outside the transcribed range (`p0004` skipped Cornell bookplate before title page; `p0441` skipped 12-p. Houghton, Mifflin publisher’s catalogue after end of novel). **0 dropped lines or sentences.**
- **Chapter divisions**: re-verified all 36 `at` leaves directly against `# Chapter` headings in `pages/*.txt` and corrected 19 thumbnail-estimate mismatches in `book.json` and the table below.
- **Remaining preflight `to look at` items (all benign)**: `hyphen-joins 4` (`p0212` `attesting`, `p0256` `announcement`, `p0364` `seaman`, plus summary count); `quote-balance 2` (`p0255` normal multi-block letter closing); `accents 1` (English `a` vs. French `à`); `serial-commas 2` (two-item phrases in `summary` and `omitted_from_reading`).
- **`epubcheck`**: 0 fatals / 0 errors / 0 warnings. LibreOffice ODT conversion ok.

## Leaf / page map

| Leaves | Contents |
|---|---|
| `p0000` | Front cover (red cloth, embossed title/epigraph/author; used for `images/cover.jpg`) |
| `p0001` | Cornell University Library bookplate (Benno Loewy Library) |
| `p0002` | Presentation inscription and library call-number sticker |
| `p0003` | Digitization notice |
| `p0004` | Title page (`kind: "titlepage"`; publisher shield `p0004-1.jpg`) |
| `p0005` | Copyright notice (1885) and Riverside Press printer’s imprint (`reading: false`) |
| `p0006`–`p0441` | Novel text, printed pp. 1–436 (Chapters I–XXXVI; formula: `leaf = p + 5`) |
| `p0442`–`p0453` | Publisher’s catalogue (“Works of Fiction Published by Houghton, Mifflin and Company”, 12 pp.; excluded) |
| `p0454`–`p0456` | Blank endpapers (excluded) |
| `p0457` | Back cover (excluded) |

### Chapter openings (verified against `pages/*.txt`)

| Chapter | Leaf | Printed p. |
|---|---|---|
| I | `p0006` | 1 |
| II | `p0017` | 12 |
| III | `p0030` | 25 |
| IV | `p0037` | 32 |
| V | `p0047` | 42 |
| VI | `p0058` | 53 |
| VII | `p0070` | 65 |
| VIII | `p0079` | 74 |
| IX | `p0095` | 90 |
| X | `p0103` | 98 |
| XI | `p0116` | 111 |
| XII | `p0135` | 130 |
| XIII | `p0151` | 146 |
| XIV | `p0170` | 165 |
| XV | `p0184` | 179 |
| XVI | `p0197` | 192 |
| XVII | `p0210` | 205 |
| XVIII | `p0223` | 218 |
| XIX | `p0228` | 223 |
| XX | `p0248` | 243 |
| XXI | `p0264` | 259 |
| XXII | `p0273` | 268 |
| XXIII | `p0285` | 280 |
| XXIV | `p0300` | 295 |
| XXV | `p0313` | 308 |
| XXVI | `p0322` | 317 |
| XXVII | `p0336` | 331 |
| XXVIII | `p0347` | 342 |
| XXIX | `p0356` | 351 |
| XXX | `p0366` | 361 |
| XXXI | `p0374` | 369 |
| XXXII | `p0386` | 381 |
| XXXIII | `p0403` | 398 |
| XXXIV | `p0409` | 404 |
| XXXV | `p0418` | 413 |
| XXXVI | `p0429` | 424 |

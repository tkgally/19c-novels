# The X Jewel: A Scottish Romance of the Days of James VI — Frederick Charles Moncreiff (1896)

IA: `xjewelscottishro00monc` (University of California Libraries; 286 leaves, 400 ppi).
Eligibility: checked 2026-12-04: complete 400 ppi UC/CDL scan on IA (`_jp2.zip`; continuous pp. [1]–262 ending `THE END`, 0 gaps, 0 internal Deletes); original 1896 English historical novel by Hon. Frederick Charles Moncreiff (1847–1929; New York: Harper & Brothers); not on PG, Standard Ebooks, Wikisource, Faded Page, OBP, or CWW; no post-1914 non-POD print edition.

## Status
Stage reached: Published v1 | Next step: done

## Page map
- `p0000`–`p0006` scanner mesh, stamped cloth front cover (`p0001`, source for `images/cover.jpg`), endpapers/flyleaves with library handwriting (omitted)
- `p0007`–`p0008` Title page (with Harper & Brothers torch emblem `p0007-1`) and Copyright verso (`1896`)
- `p0009`–`p0270` Body text, Chapters I–XX, pp. `[1]`–`262`, ending `THE END` on `p0270`
- `p0271`–`p0276` 6 pages of Harper & Brothers publisher’s advertisements (`reading: false`)
- `p0277`–`p0285` blank verso, rear flyleaves/barcodes, rear board, calibration cards (omitted)

Scan check: all 8 contact sheets and 58 full-size leaves visually verified 2026-12-04; problems: none.

## Decisions
- `images/cover.jpg` (`616 × 1000` px) cropped from front cloth cover `p0001` (crisp `THE X JEWEL` + jewelled St. Andrew’s cross & thistles).
- Harper & Brothers torch emblem cropped from `p0007` as `images/p0007-1.jpg` (`355 × 420` px, `ornaments`).
- Omit drop-head `THE X JEWEL` above `# Chapter I` on `p0009`, omit numeric signatures `1`–`17` (including bottom-left `1` on `p0009`), and preserve 16th-century Scots/archaic dialect verbatim.
- Leaves `p0008`–`p0256` and `p0262`–`p0276` (264 pages) hit the recitation filter during Pro drafting and were drafted via `tools/ocr_fallback.py` (parallel Tesseract OCR + Gemini Pro JSONL corrections against scans, `0` skipped patches), followed by independent Gemini Flash proofreading across all 270 pages and blind sampled audit covering 6 fallback pages (`29/29` = `100%`, `0` real errors).
- Stage 4 crops verified `p0027` (`[[corr Council.|Council.”]]`), `p0077` (inline flush-right `J. U.”` on single-paragraph note, clearing `quote-balance` to `0`), `p0194`–`p0195` grammatical `that | that`, and all 11 `rare-forms` Scots/16th-c words.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-04 | Gemini Pro + `ocr_fallback.py` | 270 (`p0007`–`p0276`) | 6 Pro direct (`p0007`, `p0257`–`p0261`) + 264 `ocr_fallback.py` (`0` skipped patches) |
| Second pass | 2026-12-04 | Gemini Flash | 270 | 4 corrections applied (`p0128`, `p0272`, `p0273`, `p0276`), 0 skipped |
| Blind judge | 2026-12-04 | Gemini Pro | 3 (3 spots) | 2 draft (`p0273`, `p0276` full-cap `HARPER & BROTHERS`), 1 verified (`p0128` `<sc>le</sc>`) |
| Stage 4 checks | 2026-12-04 | Gemini Pro + tools | 270 | `worddiff.py` 0 dropped words across 60,325 words; `p0027` `[[corr]]` & `p0077` note fixed (`quote-balance` `0`); title page, copyright, verse, and all letters spot-read |
| Blind audit | 2026-12-04 | Gemini Pro | 6 fallback (`p0027`, `p0030`, `p0050`, `p0059`, `p0122`, `p0129`) | `29/29` (`100%`) planted-error recall, `0` candidates, `0` real residual errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-04 | `preflight PASS: x-jewel-moncreiff v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, accents 1, rare-forms 11, serial-commas 2, missing-stop 1, catchwords 1 — tools@2e77ac3f 2026-12-04` | `29/29` (100%), 0 real errors | First publication (52nd published novel); 21 reading divisions (Title Page + Chapters I–XX) |

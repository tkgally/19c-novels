# The Honor of the Braxtons — J. William Fosdick (1902)

Slug: `the-honor-of-the-braxtons-fosdick`
IA identifier: `honorofbraxtonsn00fosd_0` (Getty Research Institute, 1 vol., 422 leaves `p0000`–`p0421`)

Note: Scout entry listed author as “William J. Fosdick”; both the front cloth cover (`p0001`) and title page (`p0013`) print **J. William Fosdick**, and the publisher imprint on `p0013` is **J. F. Taylor & Company**. Updated in `book.json`.

## Eligibility

Checked 2027-01-01 (scout + re-checked on fetched `_djvu.txt`):
- English novel by J. William Fosdick (New York: J. F. Taylor & Company, 1902).
- Complete 500 ppi Getty Research Institute scan on IA with `_jp2.zip` (422 leaves, 188,143,201 bytes, zip integrity OK).
- `check_duplicate.py` on fetched `honorofbraxtonsn00fosd_0_djvu.txt`: **PASS** — 0 matches ≥ 10.0% across 431 published novels (highest: `aureola-mackenzie`: 0.01%, 3/49819 shared 8-word sequences).
- No hits in PG `pg_catalog.csv`, Standard Ebooks, Wikisource, Faded Page, OBP, or quoted web search.
- Open Library shows only 1902 J. F. Taylor & Co.; no post-1914 print edition found.

## Stage 1: Fetch, inspection, and preparation

- Fetched `honorofbraxtonsn00fosd_0` into `/tmp/novels/the-honor-of-the-braxtons-fosdick/src`.
- Prepared 422 greyscale working leaves (77.3 MB) in `/tmp/novels/the-honor-of-the-braxtons-fosdick/pages`.
  - Uniform height: 1800 px across all 422 leaves; widths: 1132–1200 px (median 1133 px).
  - Pixel-extent check across `p0015`–`p0399`: 0 short/torn pages (median ink-extent 1800 px).
- Generated and inspected all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`) and full-size sample leaves (`p0001`, `p0010`, `p0013`, `p0014`, `p0015`, `p0021`, `p0022`, `p0023`, `p0024`, `p0177`, `p0250`, `p0398`, `p0399`).
- Packed and uploaded 10 cache parts (78.3 MB) to Google Drive folder `1n-FsIxhpdjKk6zpQQpbc5PEDSaRQ4RZ4` (`wip/the-honor-of-the-braxtons-fosdick/source.json` updated).

## Leaf / page map (`p0000`–`p0421`)

- `hidden_leaves` (strictly matching IA `_scandata.xml` `addToAccessFormats="false"`): `[0, 11, 12, 421]`
  - `p0000`: Color Card
  - `p0011`, `p0012`: Tissue guards
  - `p0421`: Color Card
- Front matter:
  - `p0001`: Front cover (deep green cloth with gilt title, crimson/gold coat of arms “HONOR”, “J · WILLIAM FOSDICK”) — extracted full-color to `images/cover.jpg` (629×1000, 81 KB)
  - `p0002`: Inside front cover paste-down with label (“COLL. U. M. ART. IN FICTION”)
  - `p0003`–`p0006`: Blank endpapers
  - `p0007`: Half-title (“The Honor of the Braxtons”)
  - `p0008`–`p0009`: Blank leaves
  - `p0010`: Frontispiece plate (“Alina Durlan.”)
  - `p0011`–`p0012`: Tissue guards (hidden)
  - `p0013`: Title page (`The HONOR OF THE BRAXTONS / A NOVEL / By J. WILLIAM FOSDICK / ... / NEW YORK / J. F. TAYLOR & COMPANY / 1902`)
  - `p0014`: Blank verso (no copyright notice)
- Body (`p0015`–`p0399`, 385 leaves):
  - **305 continuous text leaves**: printed pp. 1 (`p0015`) – 305 (`p0399`), **33 chapters** — all 33 chapter opening leaf numbers match expected printed page numbers in `_scandata.xml` (33/33 exact OK).
  - **40 unnumbered full-page halftone illustration plates**, each immediately followed by a blank leaf (`b-1` plate, `b` blank):
    `21, 33, 45, 51, 57, 63, 69, 79, 91, 99, 109, 119, 127, 137, 149, 159, 169, 177, 185, 193, 209, 217, 225, 235, 247, 255, 263, 271, 281, 289, 295, 301, 311, 319, 331, 343, 355, 365, 373, 387`.
    (Corresponding blank versos: `22, 34, 46, 52, 58, 64, 70, 80, 92, 100, 110, 120, 128, 138, 150, 160, 170, 178, 186, 194, 210, 218, 226, 236, 248, 256, 264, 272, 282, 290, 296, 302, 312, 320, 332, 344, 356, 366, 374, 388`.)
- Back matter:
  - `p0400`: Blank verso
  - `p0401`–`p0416`: Publisher’s advertisements (J. F. Taylor & Company, 16 pp.)
  - `p0417`–`p0418`: Blank endpapers
  - `p0419`: Inside back cover paste-down (Getty Center Library barcode)
  - `p0420`: Back cover
  - `p0421`: Color Card (hidden)

## Images (`wip/the-honor-of-the-braxtons-fosdick/images/`)

- 42 images total (4.3 MB):
  - `cover.jpg` (629×1000, 81 KB, full-color cloth front cover from `p0001`)
  - 41 cropped halftone illustration plates (`p0010-1.jpg` frontispiece + 40 body plates, longest side 900 px) — all 41 visually verified via `crops-1.jpg` and `crops-2.jpg`; `p0177-1.jpg` re-cropped to restore pale sky at top (899×649) and re-verified full-size.

## Draft preparation

- Leaf range: `7,10,13,15-21,23-33,35-45,47-51,53-57,59-63,65-69,71-79,81-91,93-99,101-109,111-119,121-127,129-137,139-149,151-159,161-169,171-177,179-185,187-193,195-209,211-217,219-225,227-235,237-247,249-255,257-263,265-271,273-281,283-289,291-295,297-301,303-311,313-319,321-331,333-343,345-355,357-365,367-373,375-387,389-399`
- **348 leaves** (half-title, frontispiece, title page, 305 text pages, 40 body plates) -> **14 batches** (`batch-size 25`) in `wip/the-honor-of-the-braxtons-fosdick/draft/batches/`.

## Stage 4: Verification, structure, and preflight

- **Judge report (8 items) & inline markup edits (14 edits):** Verified on magnified scan crops (`verify-1.jpg`, `verify-2.jpg`).
  - Confirmed judge winners: `p0091` (plate + italic caption), `p0094` (`ON` full-caps drop-cap), `p0171` (`stopped`), `p0190` (`oblivion`), `p0198` (`grand-father`), `p0266` (`——`), `p0318` (`prodding`), `p0367` (`August.` missing closing quote on scan -> marked `[[corr August.|August.”]]`).
  - Confirmed Flash inline edits: italic French `!`/`?` (`p0123`, `p0367`, `p0370`, `p0372`, `p0386`, `p0389`, `p0392`), roman `Marie` (`p0144`), and italic plate captions (`p0045`, `p0051`, `p0365`, `p0373`, `p0387`).
- **Observe-list scan checks & `[[corr]]` fixes (6 total):**
  - `p0047`: `[[corr Cushing.|Cushing,]]`
  - `p0192`: `[[corr àbout|about]]` (printed wrong-sort `à`)
  - `p0324`: `[[corr up.|up,]]`
  - `p0336`: `[[corr steadily.|steadily]]` (stray printed period)
  - `p0352`: `[[corr boys.|boys,]]`
  - `p0367`: `[[corr August.|August.”]]` (omitted closing quote)
- **Assets & internal blanks:**
  - Cropped title-page publisher’s device (`Cum tacent clamant`) to `images/p0013-1.jpg` (226×306, greyscale, verified).
  - Verified all 41 interior plate `[[image: ...]]` entries match `images/pNNNN-1.jpg` (43 images total incl. `cover.jpg` and `p0013-1.jpg`).
  - Added 43 internal `[[blank]]` page files (`p0008`, `p0009`, `p0014`, and 40 plate versos).
- **Structure/metadata (`book.json`):** Configured `divisions` (`p0007` half-title `reading: false`, `p0010` frontispiece, `p0013` titlepage, `p0015` chapter), `keep_hyphens: ["p0103", "p0278"]`, `setting`, `period`, `subjects`, factual `summary`, `omitted_from_reading`, `notes_on_text` (documenting all 303 `ocr_fallback.py` pages), and `history`.
- **`worddiff.py`:** `djvu=79968 ours=75203 flagged=51` — 0 dropped body text; all 51 flags are running heads, drop-cap/plate OCR noise, or the 2,798 words of omitted back-matter publisher’s ads after `p0399`.
- **Preflight stamp:**
  `preflight PASS: the-honor-of-the-braxtons-fosdick v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, quote-balance 12, openings 6, accents 13, serial-commas 6 — tools@ca559d927 2027-01-01`
  (Full output saved to `wip/the-honor-of-the-braxtons-fosdick/preflight.txt`.)

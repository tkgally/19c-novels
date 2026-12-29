# Log: The Society in Search of Truth; or, Stock Gambling in San Francisco (J. F. Clark, 1878)

- **Slug:** `society-in-search-of-truth-clark`
- **IA identifier:** `cu31924021994060` (Cornell University Library, 300 ppi, Kirtas APT 2400, 340 images)
- **Collation:** viii, [9]–326 pp., incl. full-page wood-engraved facsimile on p. 193 (`p0198`).
- **Hidden leaves (`addToAccessFormats="false"` in `_scandata.xml`):** none (`[]`).

## Stage 1 — Scan fetch, completeness check, and leaf/page map (2026-12-29)

- Fetched `cu31924021994060` (`_scandata.xml`, `_djvu.txt`, `_jp2.zip`, 123.6 MB).
- Prepared 340 greyscale working leaves (1093×1800 px, 91.1 MB) in `/tmp/novels/society-in-search-of-truth-clark/pages`.
- Pixel-dimension scan: all 340 leaves identical (1093×1800 px, zero outliers).
- PIL ink-extent scan (scaled to 292 px height, median 276 px): only expected blank leaves (`p0004`, `p0005`, `p0009`, `p0332`–`p0338`) and short front-matter/contents leaves (`p0002`, `p0003`, `p0007`, `p0008`, `p0013`). No torn or clipped body pages.
- Visually inspected all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) plus full-size key leaves (`p0000`, `p0004`, `p0006`, `p0007`, `p0008`, `p0010`, `p0011`, `p0012`, `p0013`, `p0014`, `p0198`, `p0331`). Text runs continuously with zero missing, duplicated, clipped, or obscured pages.

### Complete leaf / printed-page map

| Leaves | Printed pages | Contents |
|---|---|---|
| `p0000` | — | Front cover (dark green/black cloth, gold-stamped *Stock Gambling IN San Francisco.*) |
| `p0001` | — | Front pastedown / Cornell University Library bookplate |
| `p0002` | — | Free endpaper (barcode, handwritten call number) |
| `p0003` | — | IA/Cornell digitization notice |
| `p0004`–`p0005` | — | Blank endpapers |
| `p0006` | [i] | Title page (`THE SOCIETY IN SEARCH OF TRUTH; OR, Stock Gambling in San Francisco. A NOVEL.`) |
| `p0007` | [ii] | Copyright notice (1878, J. F. Clark) |
| `p0008` | [iii] | `DEDICATORY.` (*To the Lovers of Truth*) |
| `p0009` | [iv] | Blank verso (`[[blank]]`) |
| `p0010`–`p0011` | [v]–vi | `PREFACE.` (signed `THE AUTHOR.`; note: `p0011` prints `“the markct,”` — verify on crop during proofing) |
| `p0012`–`p0013` | [vii]–viii | `CONTENTS.` (Chap. I–XLV; note: `p0013` XLIII `what came` has faint ink fade) |
| `p0014`–`p0197` | [9]–192 | Chapters I–XXVIII (note: `p0014` bottom line has printed `bard` with handwritten `hard` underneath) |
| `p0198` | 193 | Full-page wood-engraved facsimile of mining stock certificate (`GALLOPING COW MINING COMPANY`), printed sideways |
| `p0199`–`p0331` | 194–326 | Chapters XXVIII cont.–XLV, ending `FINIS.` on `p0331` (printed 326) |
| `p0332`–`p0338` | — | Blank endpapers |
| `p0339` | — | Back cover |

- **Formula:** `printed_page = leaf_num - 5` (for `p0014`–`p0331`).
- **Transcribed range:** `p0006-p0331` (326 leaves, with `p0009` blank).

### Images cropped (`wip/society-in-search-of-truth-clark/images/`)

- `cover.jpg` (607×1000 px, colour): full front cover (`p0000`) from `--full`.
- `p0198-certificate.jpg` (1000×583 px, greyscale, rotated 90° CCW): mining stock certificate facsimile (`p0198`, printed p. 193) from `--full`, box `0.079,0.086,0.906,0.948`.
- Both crops visually verified with `view_file`. No other illustrations found in the book.

### Drive cache

- Subfolder `society-in-search-of-truth-clark` inside “19C Novels”: `1f9rOfyckuslON5-fFfkmbtCbJgWu51a2`
- Uploaded 12/12 zip parts (`pages-001.zip`–`pages-012.zip`, 91.2 MB total), all `drive_id`s recorded in `source.json`.

### Draft batches prepared (`wip/society-in-search-of-truth-clark/draft/batches/`)

- `batch-01.md` through `batch-14.md` (326 pages: `p0006`–`p0331`, batch size 25; `batch-14.md` has the last 1 page `p0331`).

## Stage 2 — Draft (`ocr_fallback.py` + direct Pro) (2026-12-29)

- Direct Pro `batch-01` drafted 9 pages (`p0006`, `p0008`–`p0015`); `p0007` and `p0016`–`p0020` hit the automated recitation filter.
- Remaining 317 pages (`p0007`, `p0016`–`p0331`) ran through `tools/ocr_fallback.py` (Tesseract `--psm 4 -l eng`, `OMP_THREAD_LIMIT=1`) + 13 parallel Gemini Pro JSONL correction tasks (`fb-01`–`fb-13`).
- `ocr_fallback.py apply`: 317 pages written, 3 skipped patches inspected and resolved (`p0153` and `p0219` already fixed; `p0301` `‘Squire` → `’Squire`).
- `check-draft`: 326/326 complete, `missing=[]`; `normalize.py`: 3 files changed.

## Stage 3 — Flash second pass, review, and blind Pro judge (2026-12-29)

- `prepare-verify` → 14 Flash batches (`batch-01`–`batch-14`, 326/326 `.corr` files).
- `apply-verify`: 326/326 pages written, 33 corrections applied, 0 skipped; `normalize.py`: 0 files changed.
- `review.py`: `{'words': 3, 'punctuation': 7, 'markup': 23}`, 10 spots on 9 pages.
- Unjudged inline-markup / `[[cont]]` edits verified on scans: all 5 Flash edits confirmed correct (`p0045` `[[cont]]`, `p0076` roman subtitle, `p0194` `[[cont]]`, `p0292` uniform caps `ESCAPE OF CAPTAIN BLAND!`, `p0329` roman colon `“<i>Ladies and Gentlemen</i>:`).
- Blind Pro judge: `10 spots on 9 pages: {'verified': 8, 'draft': 2}`; 6 report spots inspected on scans:
  - `p0038`: marked `[[corr cf|of]]` (wrong sort `c`).
  - `p0043`: kept `“the depth` (damaged opening double quote).
  - `p0045`: kept `stock-boards` (line-break compound).
  - `p0159`: marked `[[corr ‘|“]]And now,”` (dropped second inverted comma).
  - `p0163`: kept `it savored` (ink speck, not comma).
  - `p0292`: overrode judge to `ESCAPE OF CAPTAIN BLAND!` (uniform small-caps on magnified crop); marked `[[corr ,.|.]]` on `hopeful tidings,.`.
- `p0198.txt`: image tag updated to `[[image: Facsimile of a Galloping Cow Mining Company stock certificate]]` matching renamed `images/p0198-1.jpg`.

## Stage 4 — Worddiff, structure, printer’s errors, and preflight (2026-12-29)

- `worddiff.py` against `cu31924021994060_djvu.txt`: zero dropped lines or sentences; all diffs are running heads, the Cornell bookplate (`p0006`), or the p. 193 certificate image text (`p0198`/`p0199`).
- `book.json` updated with plain factual summary, `omitted_from_reading`, `notes_on_text`, and `divisions`.
- Removed uncropped `[[image: decorative tailpiece ornament]]` from `p0008.txt` and drop-head title above `# Chapter I.` on `p0014.txt`. Replaced opening quotes with Unicode ditto marks `〃` in account tables on `p0045.txt` and `p0046.txt`.
- Verified and marked 24 unmistakable printer’s errors with `[[corr printed|corrected]]` (`p0011` `markct`, `p0014` `bard`, `p0017` `socities`, `p0038` `cf`, `p0107` `influcncing`, `p0134` `unusul`, `p0152` `corteous` & `Nonesense`, `p0159` `‘`→`“`, `p0181` `powerfull` & `supprise` & `pestiverous`, `p0209` `hehind`, `p0219` `impresison` & `Blank` & `Gcneral`, `p0266` `ineded`, `p0276` `dowu`, `p0292` `,.`, `p0306` `eare` & `morow` & `respedts`, `p0330` `vastnesss` & `rsources`).
- Remaining `rare-forms` (`cinched`, `desertin’`, `moile`) are intentional slang/dialect and kept unmarked.
- Preflight: `preflight PASS: society-in-search-of-truth-clark v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 15, contents 3, rare-forms 3, serial-commas 4, missing-stop 6, lowercase-after-stop 5, catchwords 1 — tools@b1af727a4 2026-12-29`

### Verifier fixes applied (2026-12-29)

- `p0019.txt`: marked printed dittography `himhimself` → `[[corr himhimself|himself]]` (total `[[corr]]`: 25; updated `book.json` `notes_on_text`).
- `book.json`: added `"reading": true` to `Dedicatory` (`p0008`).
- Re-ran preflight: `preflight PASS: society-in-search-of-truth-clark v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 15, contents 3, rare-forms 3, serial-commas 4, missing-stop 6, lowercase-after-stop 5, catchwords 1 — tools@b1af727a4 2026-12-29`

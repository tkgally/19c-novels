# William and Mary — David Hickey (1884)

IA: `williammarytaleo00hick` (Fisher - University of Toronto; 332 leaves, 360 ppi, `addToAccessFormats="false"` hidden leaves `[0, 331]`).
Eligibility: re-checked 2026-12-29: original English historical novel (Toronto: William Briggs; Montreal: C. W. Coates; Halifax: S. F. Huestis, 1884, 1 vol.). Complete IA scan with `_jp2.zip` (142.7 MB). No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or UPenn Online Books Page. No post-1914 real print edition found (only POD scan reprints). Pre-1914 satisfies Rule 5.

## Status
Stage reached: Preflight PASS, ready for independent verification | Next step: `@verifier` review and publish

## Page map
- `p0000`: colour card (`hidden_leaves: [0, 331]`)
- `p0001`: front cover (royal blue pebbled cloth with gilt title; cropped to `images/cover.jpg`, 639×1000)
- `p0002`: University of Toronto Library bookplate
- `p0003`: blank
- `p0004`: IA digitization notice
- `p0005`–`p0006`: blank
- `p0007`: title page (`[i]`; decorative rule cropped to `images/p0007-1.jpg`, listed in `ornaments`)
- `p0008`: copyright verso (`[ii]`)
- `p0009`–`p0010`: Preface (`[iii]`, `iv`; ivy/rose tail-piece cropped to `images/p0010-1.jpg`, listed in `ornaments`)
- `p0011`–`p0014`: Contents (`v`–`viii`; ivy/rose tail-piece cropped to `images/p0014-1.jpg`, listed in `ornaments`)
- `p0015`–`p0323`: body text, Chapters I–LVIII (printed pp. `9`–`317`, ends `THE END.`)
- `p0324`–`p0326`: publisher’s advertisements (“BOOKS PUBLISHED BY WILLIAM BRIGGS”)
- `p0327`: blank (`[[blank]]`)
- `p0328`–`p0329`: blank
- `p0330`: back cover (blank)
- `p0331`: colour card (`hidden_leaves: [0, 331]`)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and 12 full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0011`, `p0015`, `p0087`, `p0155`, `p0223`, `p0289`, `p0323`, `p0324`) plus `p0327` checked 2026-12-29; pixel-extent/page-height check across all 332 leaves showed median `1110x1800` with zero body-page size outliers (only `p0000` and `p0331` colour cards at `1200x1800`). `_scandata.xml` has 0 page-number gaps. Problems: none.

Drive cache: 9 parts uploaded to subfolder `william-and-mary-hickey` (`1_T7nhQcLV6jF9WxIi9t7LjFnTd7wVZKm`).

## Decisions
- `images/cover.jpg` extracted from full-colour `p0001` (readable gilt title on blue cloth cover); suggested carousel kind: `cover`.
- `images/p0007-1.jpg`, `images/p0010-1.jpg`, `images/p0014-1.jpg` cropped and listed in `book.json` `"ornaments"`.
- Drop initial `T` in Chapter I (`p0015`) is followed by full capitals `HE`, transcribed `THE` per `notes/lessons.md`; redundant centered drop-head title `WILLIAM AND MARY.` above `# Chapter I.` omitted from `p0015.txt`.
- Printer’s signatures (e.g., `2` on `p0015`, `15` on `p0223`) omitted during transcription.
- Dialect (New England Yankee speech and Irish speech) and printed spellings (`Louisburg`, `Brittanick`, `vapor`, `labor`, `abbe`/`abbè`/`abbé`/`abbessé`) preserved as printed.
- Direct Pro drafting hit automated recitation/output filter blocks across most body pages (`batch-03`..`batch-05` fast-bailed 0/25; `batch-01` wrote 9, `batch-02` wrote 1), so 311 leaves (`p0008`, `p0017`–`p0036`, `p0038`–`p0327`) were drafted via `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract `.raw.txt` + 8 Pro JSONL correction subagents, 0 blocked, 0 skipped patches).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-29 | Gemini Pro | 10 | `p0007`, `p0009`–`p0016`, `p0037`; rest fast-bailed on recitation filter |
| Draft (OCR fallback) | 2026-12-29 | Tesseract + Gemini Pro JSONL | 311 | `p0008`, `p0017`–`p0036`, `p0038`–`p0327` (`p0327` = `[[blank]]`); 0 blocked, 0 skipped |
| Second pass (`verify`) | 2026-12-29 | Gemini Flash | 321 | 25 edits applied (markup 13, punctuation 10, words 2), 0 skipped, 0 length outliers |
| Blind judge | 2026-12-29 | Gemini Pro | 11 (12 spots) | `{'verified': 10, 'draft': 1, 'draft (could not undo: edit by hand)': 1}`; 5 report items + 8 unjudged markup edits checked on scans (`p0039` reverted `“’thinkin’`→`“thinkin’`, `p0325` reverted `Neville Trueman` bold-italic→bold-roman) |
| Crop spot checks | 2026-12-29 | Main session | 20+ crops | Confirmed 12 `[[corr]]` printer’s errors (`p0021` `reckles`→`reckless`, `p0027` `committing.`→`committing`, `p0124` `youself`→`yourself`, `p0126` `presistently`→`persistently`, `p0170` `Gen,`→`Gen.`, `p0219` `enormons`→`enormous`, `p0270` `fightiug`→`fighting`, `p0277` `viilage`→`village`, `p0285` `floor`→`floor.`, `p0288` `ufficient`→`sufficient`, `p0301` `effecually`→`effectually`, `p0313` `habor`→`harbor`); kept dialect (`fends`, `cleer`, `fack`, `pertends`, `heers`), `hilled`, `abbessé`, and reverential `He`/`His` unmarked |
| `worddiff` | 2026-12-29 | Local | 321 | `djvu=97441 ours=95633 flagged=20` (all OCR noise from front matter/contents/ads + `p0077` `mys——that` dash split verified on scan; 0 dropped body lines) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: william-and-mary-hickey v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, folios 1, quote-balance 3, contents 1, openings 1, verse-joins 1, accents 1, rare-forms 13, missing-stop 27 — tools@4a3a52833 2026-12-29` | — | EPUBCheck 0/0/0, LibreOffice ODT OK; saved to `wip/william-and-mary-hickey/preflight.txt` |

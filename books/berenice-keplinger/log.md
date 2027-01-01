# Berenice: A Novel — E. M. Keplinger (1878)

IA: berenicenovel00kepl (The Library of Congress; 416 leaves, 300 ppi).
Eligibility: vetted 2027-01-01 (see `data/queue.json`). Double-checked `check_duplicate.py` on `berenicenovel00kepl_djvu.txt`: PASS (0 matches >= 10.0% across 431 published novels; highest `strife-wallace`: 0.01% (5/77001 shared 8-word sequences)).

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: publish (`tools/publish.py berenice-keplinger`)

## Page map
- `p0000`: colour card (`hidden_leaves: [0, 415]`, IA `addToAccessFormats="false"`)
- `p0001`: plain green cloth front cover (no title; full-colour inspected)
- `p0002`: marbled endpaper
- `p0003`–`p0004`: blank (`p0004` width outlier 998x1800, blank leaf)
- `p0005`: dedication ("TO JAMES I. DAY...") — `reading: false` (precedes title page)
- `p0006`: blank (`[[blank]]`)
- `p0007`: title page ("BERENICE. A NOVEL. BY MRS. E. M. KEPLINGER. (QUEEN OF HEARTS.) ... NEW ORLEANS: MISS S. M. HAIGHT, PUBLISHER. 1878.") — used for `images/cover.jpg` (607x1000)
- `p0008`: copyright page ("Copyright Secured.") — `reading: false`
- `p0009`–`p0010`: Contents (note: Book Third jumps from IX to XII in the printed Contents)
- `p0011`: Author's note ("Owing to the hurried manner...", signed "E. M. K.")
- `p0012`: blank (`[[blank]]`)
- `p0013`–`p0088`: Book First, Chapters I–X (printed pp. 9–84)
- `p0089`–`p0272`: Book Second, Chapters I–XIX (printed pp. 85–268; tailpiece ornament `images/p0272-1.jpg` cropped from `full/p0272.jpg`, 600×214)
- `p0273`–`p0409`: Book Third, Chapters I–XVI (printed pp. 269–405; ends "THE END." on `p0409`; printed numbering jumps from IX to XII; printed folios `243`/`251` on `p0347`/`p0355` for pp. 343/351)
- `p0410`: blank verso of `p0409` with faint show-through and mirrored offset impression of an errata slip (no recto scan of the slip in IA, no errata text in `_djvu.txt`)
- `p0411`: blank
- `p0412`–`p0413`: Library of Congress endpapers (note: `_scandata.xml` mislabeled `p0413` as page 409)
- `p0414`: back board with Library of Congress barcode
- `p0415`: colour card (`hidden_leaves: [0, 415]`, IA `addToAccessFormats="false"`)

`hidden_leaves`: `[0, 415]` (strictly matching IA `_scandata.xml` `addToAccessFormats="false"`).
Illustrations/ornaments: `images/cover.jpg` (607×1000 from `full/p0007.jpg`), `images/p0272-1.jpg` (600×214 greyscale tailpiece ornament from `full/p0272.jpg`). Both verified visually.
Scan check: all 11 contact sheets and full-size sample (`p0004`, `p0005`, `p0007`–`p0013`, `p0089`, `p0200`, `p0272`, `p0273`, `p0350`, `p0408`–`p0413`, plus full-colour `p0001` and `p0007`) inspected 2027-01-01; pixel extents checked across all 416 leaves (heights all 1800, widths 998–1200; sole width outlier is blank `p0004`). Continuous text, no missing/duplicated/torn/clipped text pages.

## Decisions
- Front cover `p0001` is plain green cloth with no title, so `images/cover.jpg` uses the title page `p0007`.
- Draft range excludes blanks, endpapers, boards, and colour cards: `p0005,p0007-p0011,p0013-p0409` (403 pages, 17 batches of 25), plus internal blank versos `p0006.txt`, `p0012.txt` (`[[blank]]`).
- Dedication leaf `p0005` stands before the title page, so it is marked `reading: false` and noted in `omitted_from_reading`.
- Book First/Second/Third marked as `part` divisions in `book.json` (`p0013`, `p0089`, `p0273`); Book Third's printed chapter jump IX→XII and folio misprints `243`/`251` (`p0347`/`p0355`) are preserved and noted in `notes_on_text`.
- `keep_hyphens: ["p0401"]` added for `purple-black`.
- `p0410` shows faint mirrored offset of an errata slip whose recto is not present in the IA scan; no errata text exists in `_djvu.txt`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| IA fetch & prep | 2027-01-01 | — | 416 leaves | 109.3 MB greyscale pages, 11 contact sheets, cover from `p0007`, tailpiece `p0272-1` |
| Duplicate check | 2027-01-01 | — | full `_djvu.txt` | PASS: 0.01% max vs `strife-wallace` (5/77001) |
| Draft + verify + judge | 2027-01-01 | Pro + Flash + Pro | 403 pages | 43 Flash edits, 34 judge spots (`{'verified': 22, 'draft': 11, 'neither': 1}`) |
| Stage 4 crops & fixes | 2027-01-01 | — | 26 edits + 1 line | Verified all 15 `judge/report.txt` items, 2 `[[cont]]` + 7 inline markup diffs on crops. Fixed `p0157` (`’”`→`”`), `p0181` (`[[corr friendship|friendship.]]`), `p0384` (`[[corr 1mpossible|impossible]]`), `p0402` (`[[corr np|up]]`), `p0247` (`[[corr bave|have]]`), `p0238` (`[[corr puspose|purpose]]`, `[[corr her|her.]]`), `p0120` (`[[corr convice|convince]]`, `[[corr you.|you;]]`), `p0156` (`[[corr people.|people,]]`), and 18 standalone `[[corr 1|I]]` wrong-sorts. Restored dropped sentence on `p0362` caught by `worddiff.py`. |
| `worddiff.py` | 2027-01-01 | — | full `_djvu.txt` | `djvu=175470 ours=171409 flagged=7`: caught dropped sentence on `p0362` (restored); remaining 6 flags are OCR noise/trailing endpaper |
| `preflight.py` | 2027-01-01 | — | 405 files | PASS: `0 to fix, 0 waived`; `epubcheck` 0/0/0, LibreOffice ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: berenice-keplinger v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, folios 4, quote-balance 54, contents 39, rare-forms 36, missing-stop 4, lowercase-after-stop 2 — tools@69bc8052c 2027-01-01` | — | Ready to publish |

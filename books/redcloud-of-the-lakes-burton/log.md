# Redcloud of the Lakes: A Novel — Frederick R. Burton (1909)

IA: `redcloudoflakesn00burt` (Internet Archive; 402 leaves, 350 ppi).
Eligibility: re-checked 2027-01-02: English novel by Frederick R. Burton (1861–1909), New York: G. W. Dillingham Company, 1909. Complete text scan (pp. 9–374, Chapters I–XXXVI, ending "THE END."). `check_duplicate.py` on `redcloudoflakesn00burt_djvu.txt`: PASS, 0 matches >= 10.0% across 446 published novels (highest: `wonderful-wheel-earle`, 0.01%, 2/31220 shared 8-word sequences).

## Status
Stage reached: Preflight PASS, ready to publish | Next step: Publish v1

## Page map
- `p0000` Color Card (hidden, `addToAccessFormats="false"`)
- `p0001` Front cover (used for `images/cover.jpg`)
- `p0002` Bookplate (Earl Ford McNaughton)
- `p0003`–`p0004` Blank
- `p0005` Internet Archive digitization stamp
- `p0006` Half-title (`REDCLOUD`)
- `p0007`–`p0008` Tissue guard (hidden, `addToAccessFormats="false"`; frontispiece "Redcloud" skipped by IA scanner, edge visible on `p0007` and impression visible through tissue on `p0008`)
- `p0009` Title page (`REDCLOUD OF THE LAKES / A NOVEL / By FREDERICK R. BURTON ...`, emblem cropped to `images/p0009-1.jpg`)
- `p0010` Copyright verso (`Copyright, 1909, by G. W. Dillingham Company`)
- `p0011` Dedication (`TO LADY JANE KENNEY-HERBERT. New York, March, 1909.`)
- `p0012` Blank
- `p0013`–`p0014` Contents (Chapters I–XXXVI)
- `p0015` Illustrations list (Frontispiece + 4 plates; `reading: false`)
- `p0016` Blank
- `p0017`–`p0068` Body text pp. 9–60 (Chapters I–VII)
- `p0069` Plate 1: *Onagon had stories for the children, who adored him.* (facing p. 61; `images/p0069-1.jpg`)
- `p0070` Blank verso of plate 1
- `p0071`–`p0122` Body text pp. 61–112 (Chapters VII–XII)
- `p0123` Plate 2: *The Wedding Journey.* (facing p. 113; `images/p0123-1.jpg`)
- `p0124` Blank verso of plate 2
- `p0125`–`p0198` Body text pp. 113–186 (Chapters XII–XVIII)
- `p0199` Plate 3: *Megissun solemnly repeated the story of the familiar vision.* (facing p. 186; `images/p0199-1.jpg`)
- `p0200` Blank verso of plate 3
- `p0201`–`p0216` Body text pp. 187–202 (Chapters XVIII–XIX)
- `p0217` Plate 4: *The sorrow of the mother.* (facing p. 203; `images/p0217-1.jpg`)
- `p0218` Blank verso of plate 4
- `p0219`–`p0390` Body text pp. 203–374 (Chapters XIX–XXXVI; ends "THE END.")
- `p0391`–`p0395` Publisher's advertisements (`STRONGHEART`, `NEW BOOKS AND NEW EDITIONS`)
- `p0396`–`p0399` Blank
- `p0400` Back cover
- `p0401` Color Card (hidden, `addToAccessFormats="false"`)

`hidden_leaves`: `[0, 7, 8, 401]` (strictly `_scandata.xml` `addToAccessFormats="false"`).
Transcription range: `p0009`–`p0390` (382 leaves).

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), pixel-extent height check (402 images, uniform 1800 px height, 0 height outliers), and full-size sample (`p0001`, `p0007`, `p0008`, `p0009`, `p0015`, `p0017`, `p0069`, `p0070`, `p0071`, `p0123`, `p0199`, `p0216`, `p0217`, `p0390`) checked 2027-01-02; problems: frontispiece plate ("Redcloud") skipped by IA scanner between leaves 6 and 9 (tissue guard only). All printed body pages 9–374 and all 4 internal plates are present, crisp, and continuous.

## Decisions
- Cover image: front cover `p0001` (title and author clearly readable; recommend `--kind cover` for carousel).
- Transcribe `p0009`–`p0390` (382 leaves); blank internal versos (`p0012`, `p0016`, `p0070`, `p0124`, `p0200`, `p0218`) get `[[blank]]` rather than being added to `hidden_leaves`.
- Marked 6 unmistakable printed typos with `[[corr]]`: `dsecend` (`p0023`), `superflous` (`p0225`), `ocasion` (`p0244`), `vast-ry` (`p0259`), `swetheart` (`p0320`), `hubsand` (`p0374`). Marked faded `ld,` on `p0322` as `[[supplied ld,]]`.
- Preserved original dialect and variant spellings as printed (`shaps`, `wrily`, and Redcloud's letter in Chapter XXXVI).
- Restored `“<i>Bozho,</i>”` on `p0059` and `“<i>bozhos</i>”` on `p0390` after checking scans; omitted drop-head title `REDCLOUD OF THE LAKES.` above `# Chapter I.` on `p0017`.
- Converted all 4 plate captions (`p0069`, `p0123`, `p0199`, `p0217`) from ALL CAPS to upper and lower case per `notes/style.md`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2027-01-02 | Pro | 25 | `p0009`–`p0033` (`batch-01`); `batch-02` hit recitation at `p0034` |
| Plates + blanks | 2027-01-02 | direct | 8 | 4 plates (`p0069`, `p0123`, `p0199`, `p0217`) + 4 blank versos |
| Draft (fallback) | 2027-01-02 | Tesseract + Pro JSONL | 349 | 1,410 patches across `corr-01.jsonl`–`corr-08.jsonl`, 0 skipped |
| Verify | 2027-01-02 | Flash | 382 | 16 batches; 18 corrections applied, 1 skipped (`p0132`) |
| Judge | 2027-01-02 | Pro (blind) | 7 | 7 spots on 7 pages (`draft kept` 4 plates, `verified` 2, `draft` 1) |
| Worddiff | 2027-01-02 | `worddiff.py` | 382 | `djvu=102888 ours=98907 flagged=14` (0 dropped text) |
| Preflight | 2027-01-02 | `preflight.py` | 382 | `PASS` (0 to fix, 0 waived; epubcheck 0/0/0, ODT ok) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-02 | `preflight PASS: redcloud-of-the-lakes-burton v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 1, rare-forms 5, serial-commas 2, missing-stop 1, lowercase-after-stop 4 — tools@f34d35544 2027-01-02` | — | First publication |

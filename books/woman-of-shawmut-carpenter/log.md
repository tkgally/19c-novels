# A Woman of Shawmut: A Romance of Colonial Times — Edmund Janes Carpenter (1891)

IA: `womanofshawmutro00carpiala` (University of California Libraries; 280 leaves, 400 ppi, `scandata.zip` parsed for `addToAccessFormats="false"`).
Eligibility: re-checked 2026-12-30 in `data/queue.json` (complete UCal Libraries scan, English novel published 1891 by Little, Brown, and Company, Boston; no free digital reading edition on PG/SE/Wikisource/Faded Page/Online Books Page; no post-1914 trade print edition, Hansebooks 2017 POD only; pre-1914 public domain).

## Status
Stage reached: Stage 4 complete (`preflight PASS`). | Next step: HTML visual inspection & publish (`tools/publish.py woman-of-shawmut-carpenter`).

## Stage 4 summary
- Preflight: `preflight PASS: woman-of-shawmut-carpenter v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, quote-balance 4, contents 12, verse-joins 1, accents 1, rare-forms 4, serial-commas 4, lowercase-after-stop 2 — tools@dd66c366d 2026-12-30` (`epubcheck`: 0/0/0, ODT LibreOffice OK).
- Worddiff: `worddiff (p0): djvu=36260 ours=34801 flagged=18` — all 18 flags are running-head OCR noise, front-endpaper bookplate, or back-matter publisher’s advertisements (`p0266`); 0 dropped lines.
- Metrics: **258 page files** (231 transcribed + 12 plate pages + 15 `[[blank]]` versos), ~**34,600 raw words**, **29 verified images** (`cover.jpg`, `p0013-1.jpg` title vignette, 12 Frank T. Merrill full-page plates `p0010-1.jpg`…`p0237-1.jpg`, 15 illustrated chapter head-pieces `p0019-1.jpg`…`p0241-1.jpg`), **1 `[[corr]]` marker**.
- Crop checks resolved:
  - Chapter heading periods (`p0035` Ch. II., `p0046` Ch. III., `p0064` Ch. IV., `p0098` Ch. VI., `p0191` Ch. XII.): all 5 print a period after the Roman numeral in the illustrated head-piece (kept).
  - `p0223` (`said the child. “a good,`): unmistakable period-for-comma printer’s error → `[[corr .|,]]`.
  - `p0206` (`Kirkby`): printed as `Kirkby` (kept as printed).
  - `p0260` (`p. @`): literally printed `@` abbreviation (kept as printed).
  - Archaic spellings in 17th-century records/psalms (`grasse`, `onely`, `sunke`, `betwene`, `removèd`) and Appendix abbreviations (`lib. viii.`, `Esqr. on`) kept as printed.
  - `keep_hyphens: ["p0082"]` (`market-|stead`).
- Structure & images: renamed plate/vignette images to `pNNNN-1.jpg`, extracted & verified all 15 illustrated chapter head-pieces (`max 600 px`, greyscale), moved each head-piece `[[image:…]]` below `# Chapter N.` (clearing all 15 `image-before-heading` warnings), converted 37 Appendix endnote refs (`[[fnref 2]]`–`[[fnref 38]]`) to `<sup>N</sup>` (retaining `[[fnref 1]]`/`[[fn 1]]` on `p0023`), and added `[[page ?]]\n\n[[blank]]\n` for all 15 blank versos.
- `book.json`: added plain factual `summary`, `divisions` (`titlepage: p0013`, `contents: p0017`, `appendix: p0253`), `omitted_from_reading`, `notes_on_text` (documenting 226 `ocr_fallback.py` pages + 1 `[[corr]]`), and `keep_hyphens`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Prep & cache | 2026-12-30 | — | 280 leaves | IA `womanofshawmutro00carpiala`; 4 Drive cache parts; 14 verified crops |
| Draft prepared | 2026-12-30 | — | 231 pages | 10 batches in `draft/batches/` |
| Draft + Fallback | 2026-12-30 | Pro / Tesseract | 231 pages | 5 direct Pro + 226 `ocr_fallback.py` JSONL Pro corrections |
| Verify + Judge | 2026-12-30 | Flash / Pro | 231 pages | 8 judge spots (`verified`: 8) |
| Stage 4 & Preflight | 2026-12-30 | — | 258 files | 15 head-pieces cropped, 1 `[[corr]]`, worddiff OK, preflight `PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `tools@dd66c366d 2026-12-30` | — | Ready to publish |

## Page map
Leaves `p0001`–`p0276`, `p0278`–`p0281` (280 total; no `p0000`, no `p0277`).
Hidden leaves (strictly from IA `scandata.xml` `addToAccessFormats="false"` inside `scandata.zip`): `[11, 12, 278, 279, 280, 281]`.

- `p0001` front cover (brown/cream cloth, terracotta cameo, gilt title — cropped to `images/cover.jpg`)
- `p0002` inside front cover (blank)
- `p0003` front endpaper (library label) · `p0004` blank
- `p0005` inscribed flyleaf ("To Emily / From Leslie / May 26th 1893") · `p0006` blank
- `p0007` half-title ("A WOMAN OF SHAWMUT") · `p0008` blank
- `p0009` blank (back of frontispiece plate) · `p0010` frontispiece plate (cropped to `images/frontispiece.jpg`)
- `p0011`–`p0012` blank tissue (`hidden_leaves`)
- `p0013` title page (floral vignette cropped to `images/title-vignette.jpg`)
- `p0014` copyright / printer imprint (University Press: John Wilson and Son, Cambridge)
- `p0015` dedication ("TO WILLIAM DEAN HOWELLS.") · `p0016` blank
- `p0017` List of Illustrations · `p0018` blank
- `p0019`–`p0030` text pp. [9]–20 (Ch. I opens `p0019`, Ch. II opens `p0035`)
- `p0031` plate (facing p. 20, `images/plate-p0020.jpg`) · `p0032` blank
- `p0033`–`p0040` text pp. 21–28
- `p0041` plate (facing p. 29, `images/plate-p0029.jpg`) · `p0042` blank
- `p0043`–`p0046` text pp. 29–32
- `p0047` plate (facing p. 32, `images/plate-p0032.jpg`) · `p0048` blank
- `p0049`–`p0066` text pp. 33–50
- `p0067` plate (facing p. 50, `images/plate-p0050.jpg`) · `p0068` blank
- `p0069`–`p0090` text pp. 51–72
- `p0091` plate (facing p. 73, `images/plate-p0073.jpg`) · `p0092` blank
- `p0093`–`p0130` text pp. 73–110
- `p0131` plate (facing p. 110, `images/plate-p0110.jpg`) · `p0132` blank
- `p0133`–`p0150` text pp. 111–128
- `p0151` plate (facing p. 129, `images/plate-p0129.jpg`) · `p0152` blank
- `p0153`–`p0188` text pp. 129–164
- `p0189` blank · `p0190` plate (facing p. 165, `images/plate-p0165.jpg`)
- `p0191`–`p0212` text pp. 165–186
- `p0213` plate (facing p. 186, `images/plate-p0186.jpg`) · `p0214` blank
- `p0215`–`p0220` text pp. 187–192
- `p0221` plate (facing p. 192, `images/plate-p0192.jpg`) · `p0222` blank
- `p0223`–`p0236` text pp. 193–206
- `p0237` plate (facing p. 206, `images/plate-p0206.jpg`) · `p0238` blank
- `p0239`–`p0252` text pp. 207–220 (novel ends `p0252`)
- `p0253`–`p0266` Appendix pp. [221]–234 (notes 1–35; "THE END." on `p0266`)
- `p0267`–`p0268` publisher's advertisements (Little, Brown & Co.; omitted from transcription)
- `p0269`–`p0275` blank endpapers / library barcode (`p0275`)
- `p0276` back cover
- `p0278`–`p0279` color cards (`hidden_leaves`) · `p0280`–`p0281` white cards (`hidden_leaves`)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), pixel-extent height scan across all 280 leaves, and 14 full-size leaves (`p0001`, `p0010`, `p0013`, `p0014`, `p0017`, `p0019`, `p0023`, `p0031`, `p0060`, `p0091`, `p0118`, `p0151`, `p0175`, `p0213`, `p0252`, `p0253`, `p0266`, `p0267`, `p0268`) checked 2026-12-30; problems: none. Very crisp, clean 400 ppi scan; zero missing, duplicated, clipped, or torn pages. Printed text runs continuously pp. [9]–234 (226 text pages + 11 interior plates + 11 blank versos = 248 leaves).

Drive cache: uploaded 4 zip parts (31.1 MB) to subfolder `woman-of-shawmut-carpenter` (`1XDyXSnn9fW6cppjr5FdhIvMS7h0YLY9r`).

Images extracted and visually verified (`wip/woman-of-shawmut-carpenter/images/`):
- `cover.jpg` (636×1000, colour, cropped to remove left spine edge/barcode)
- `title-vignette.jpg` (600×283, greyscale, floral vignette from `p0013`)
- `frontispiece.jpg` (`p0010`, 457×900, greyscale)
- 11 interior Frank T. Merrill plates (`plate-p0020.jpg` … `plate-p0206.jpg`, longest side 900 px, greyscale)

## Decisions
- `scandata.zip` (not bare `_scandata.xml`) carries the IA scribe XML with namespace `http://archive.org/scribe/xml`; its `addToAccessFormats="false"` entries are strictly `[11, 12, 278, 279, 280, 281]`.
- Exact draft range (`--pages`): `7,13-15,17,19-30,33-40,43-46,49-66,69-90,93-130,133-150,153-188,191-212,215-220,223-236,239-266` (231 leaves -> 10 batches at batch-size 25).
- 15 chapters (each with an illustrated `Chapter N` vignette header); Appendix pp. [221]–234 (notes 1–35). Notes in body use superscript numerals (`¹⁴`, etc.) pointing to Appendix or page footnotes (e.g. `p0023` footnote `1`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Prep & cache | 2026-12-30 | — | 280 leaves | IA `womanofshawmutro00carpiala`; 4 Drive cache parts; 14 verified crops |
| Draft prepared | 2026-12-30 | — | 231 pages | 10 batches in `draft/batches/` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

# Undercurrents — Richard B. Kimball (1864)

IA: `undercurrentsnov00kimb` (University of Illinois Urbana-Champaign; 446 leaves, 650 ppi).
Eligibility: checked 2026-12-08 (recorded in `data/queue.json`): complete 1-volume 650 ppi UIUC scan with `_jp2.zip`, `_scandata.xml`, and `_djvu.txt`; original American novel in English (1864 Seventh Edition, New York: Carleton / Leipsic: Tauchnitz; first published 1862 as *Undercurrents of Wall-Street: A Romance of Business*); no free digital reading edition elsewhere; no non-POD print edition after 1914; Richard Burleigh Kimball (1816–1892) died over 70 years ago.

## Status
Stage reached: Published v1 (100th published novel; `preflight PASS: 0 to fix, 0 waived`, HTML visual check verified, `carousel.py add --kind title`) | Next step: none

## Page map
- `p0000` front colour card (hidden in `scandata.xml`)
- `p0001` front dark embossed cloth cover (Carleton device in centre, no readable title)
- `p0002` inside front board / UIUC Library bookplate (Julius Doerner collection, purchased 1918)
- `p0003`–`p0004` blank front endpaper
- `p0005`–`p0006` front flyleaf (`p0005` pencil ownership inscription “Chas Fairfield Cherokee Ia.”; `p0006` blank)
- `p0007` half-title (`UNDERCURRENTS.`, JSON only)
- `p0008` list of uniform works by the same author (`UNIFORM WITH THIS VOLUME, And by the same Author:`, JSON only)
- `p0009` title page (*Undercurrents. A Novel. By Richard B. Kimball*, Seventh Edition, New York: Carleton, Publisher, 413 Broadway; Leipsic: Tauchnitz, M.DCCC.LXIV.; Carleton Arabic colophon device cropped as `images/p0009-1.jpg`; full-colour title page used for `images/cover.jpg`)
- `p0010` copyright verso (1862, Richard B. Kimball; M’Crea & Miller, Stereotypers; C. A. Alvord, Printer)
- `p0011` dedication (`To Pelatiah Perit, President of the Chamber of Commerce, in the City of New York…`, with UIUC library stamps omitted)
- `p0012` blank verso of dedication
- `p0013`–`p0014` printed Contents (unnumbered p. [7] and p. 8; Part First Ch. I–XIX, Part Second Ch. I–XXIII, Part the Last Ch. I–XXIV = 66 chapters; JSON only)
- `p0015`–`p0148` Part First, Chapters I–XIX, printed pp. [9]–142 (constant leaf−page offset = 6; `p0015` opens with drop-head title, 4-line epigraph, and Chapter I; `p0148` ends `END OF PART FIRST.`)
- `p0149`–`p0304` Part Second, Chapters I–XXIII, printed pp. [143]–298 (`p0149` opens with repeated drop-head title omitted, `PART SECOND.`, 3-line epigraph, and Chapter I; `p0304` ends `END OF PART SECOND.`)
- `p0305`–`p0434` Part the Last, Chapters I–XXIV, printed pp. [299]–428 (`p0305` opens with repeated drop-head title omitted, `PART THE LAST.`, 3-line epigraph, and Chapter I; `p0434` ends cleanly `THE END.`)
- `p0435`–`p0438` Carleton publisher’s advertisements (`p0435` catalogue title leaf with Carleton colophon device cropped as `images/p0435-1.jpg`; `p0436`–`p0438` printed pp. 4–6; `kind: "advertisements"`, `reading: false`, JSON only)
- `p0439`–`p0443` blank rear flyleaves and rear endpaper (`p0443` has UIUC “PRESERVATION REVIEW 4/04” stamp)
- `p0444` rear cloth cover (with UIUC barcode)
- `p0445` rear colour card (hidden in `scandata.xml`)

Scan check: all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`), 29 full-size leaves (`p0001`–`p0015`, `p0056`, `p0103`, `p0148`, `p0149`, `p0181`, `p0194`, `p0195`, `p0210`, `p0274`, `p0305`, `p0332`, `p0337`, `p0434`–`p0439`), full-volume pixel-extent/ink-height/width scan across all 420 body leaves (`p0015`–`p0434`), exact 1-to-1 verification of all 66 chapter openings against printed Contents, and 12-word duplicate-chunk check on `_djvu.txt` checked 2026-12-08; problems: none (0 missing leaves, 0 duplicates, 0 torn corners, 0 clipped lines, 0 width outliers; all 20 shortest body leaves are natural chapter-ending pages, shortest `p0332` = p. 326 verified visually; inner-gutter shadow on mid-book leaves does not obscure text).

## Decisions
- `images/cover.jpg`: full-colour title page (`p0009`, 540×1000 px, JPEG q75) because the dark embossed cloth cover (`p0001`) has no readable title.
- Ornaments: Carleton publisher’s colophon device cropped in greyscale from full-size `p0009` (`images/p0009-1.jpg`, 328×253 px) and `p0435` (`images/p0435-1.jpg`, 328×235 px), visually verified via `view_file`. No other illustrations or pictorial ornaments in the volume.
- Transcription range: `p0007`–`p0438` (432 leaves: half-title, front list, title page, copyright verso, dedication + blank verso, printed contents, body pp. [9]–428, and 4 pages of Carleton publisher’s advertisements).
- Drive cache: 13 zip parts (`pages-001.zip`–`pages-013.zip`, 102.3 MB) uploaded to dedicated subfolder `undercurrents-kimball` (`13dN6SLV18tZLwwJejBim_cQZ1yq9ZtjW`); all 13 file IDs verified verbatim against `gdrive readonly ls`.
- Fallback page: `p0177` (printed p. 171) triggered an automated recitation filter during direct drafting and was transcribed via `tools/ocr_fallback.py` (local `tesseract` + Gemini Pro scan-verified JSONL patches), then verified letter-by-letter against `p0177.jpg` in Stage 4 (0 errors).
- Part divisions: `p0015` (`Part First`, retaining printed drop-head `# Undercurrents.` + 4-line epigraph), `p0149` (`Part Second`, repeated `UNDERCURRENTS.` omitted above `# Part Second.` to match `p0305` and avoid `drop-head-title`), and `p0305` (`Part the Last`) are configured directly in `book.json` `"divisions"` with `kind: "part"` (no duplicate `"parts"` array), nesting all 66 chapters cleanly (74 total divisions, 71 reading divisions, 111,535 reading words).
- Letters: William Moulton’s letter (`p0418`–`p0420`) wrapped in `<blockquote>` for consistency with O. L. Farley’s note (`p0418`), Glynn’s letter (`p0103`–`p0104`), and Downer’s letter (`p0386`–`p0387`).
- Magnified scan-crop overrides & corrections: 3× crop on `p0010` set `B<sc>y</sc> RICHARD B. KIMBALL,` (full-height caps after `B<sc>y</sc>`); 2× crop on `p0437` restored roman `A novel.` (ink-gapped `l`, not italic `!`); 4× crop on `p0381` confirmed worn-descender `y` in `to-day.` (not `v`); `p0009`, `p0037`, `p0069`, `p0148`, `p0185`, `p0195`, `p0360` (`forebore`), and `p0387` confirmed on crops; omitted page-break hyphen restored on `p0290` (`questiona-` / `ble,`); `keep_hyphens: ["p0088"]` (`birth-day`); 34 unmistakable printer’s errors marked with `[[corr]]` across 31 pages, all verified on magnified crops.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep & Drive cache | 2026-12-08 | — | 446 prepared, 432 to transcribe (`p0007`–`p0438`) | 13 Drive parts (`13dN6SLV18tZLwwJejBim_cQZ1yq9ZtjW`); 18 draft batches prepared |
| Stage 2 drafting | 2026-12-08 | Gemini Pro | 432/432 (`p0007`–`p0438`) | 431 Pro direct + 1 `ocr_fallback.py` (`p0177`), 0 skipped |
| Stage 3 verification & judging | 2026-12-08 | Gemini Flash + Pro | 432/432 | Flash verify `16` applied (`0` skipped); blind Pro judge `11` spots on `10` pp. (`7` verified / `4` draft) |
| Stage 4 crops, worddiff & structure | 2026-12-08 | — | 432/432 | Full `worddiff.py` (default & `--min-net 3`) confirmed 0 dropped lines across 114,622 transcribed words; 50+ magnified crops verified (`p0010`, `p0149`, `p0381`, `p0418`–`p0420`, `p0437`, `p0290`, 34 `[[corr]]`); `keep_hyphens: ["p0088"]`; 74 divisions (71 reading); Python-level checks 0 enforce fails |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-08 | `preflight PASS: undercurrents-kimball v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, folios 1, contents 2, verse-joins 1, accents 1, rare-forms 1, missing-stop 7 — tools@b1a58a63 2026-12-08` | Corpus sampled audits (`data/audits.json`) | First publication (100th published novel); HTML visually verified (`index.html`, `01.html`–`04.html`, `07.html`, `23.html`, `47.html`, `48.html`, `68.html`, `71.html`); `carousel.py add --kind title` |
| 2 | 2026-12-08 | `preflight PASS: undercurrents-kimball v2 — 0 to fix, 0 waived; to look at: hyphen-joins 8, folios 1, contents 2, verse-joins 1, accents 1, rare-forms 1, missing-stop 7 — tools@2f4aba4f 2026-12-08` | Quality audit #4 (`data/audits.json`) | Quality audit #4 (`audit-004`): restored 2-em dash `him——myself.` on `p0125`. |

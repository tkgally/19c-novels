# Undercurrents — Richard B. Kimball (1864)

IA: `undercurrentsnov00kimb` (University of Illinois Urbana-Champaign; 446 leaves, 650 ppi).
Eligibility: checked 2026-12-08 (recorded in `data/queue.json`): complete 1-volume 650 ppi UIUC scan with `_jp2.zip`, `_scandata.xml`, and `_djvu.txt`; original American novel in English (1864 Seventh Edition, New York: Carleton / Leipsic: Tauchnitz; first published 1862 as *Undercurrents of Wall-Street: A Romance of Business*); no free digital reading edition elsewhere; no non-POD print edition after 1914; Richard Burleigh Kimball (1816–1892) died over 70 years ago.

## Status
Stage reached: Stage 1 complete (scan verified, Drive cached, 18 draft batches prepared) | Next step: Stage 2 Gemini Pro drafting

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
- `p0149`–`p0304` Part Second, Chapters I–XXIII, printed pp. [143]–298 (`p0149` opens with drop-head title, `PART SECOND.`, 3-line epigraph, and Chapter I; `p0304` ends `END OF PART SECOND.`)
- `p0305`–`p0434` Part the Last, Chapters I–XXIV, printed pp. [299]–428 (`p0305` opens with drop-head title, `PART THE LAST.`, 3-line epigraph, and Chapter I; `p0434` ends cleanly `THE END.`)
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

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep & Drive cache | 2026-12-08 | — | 446 prepared, 432 to transcribe (`p0007`–`p0438`) | 13 Drive parts (`13dN6SLV18tZLwwJejBim_cQZ1yq9ZtjW`); 18 draft batches prepared |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

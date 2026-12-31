# The Petrie Estate — Helen Dawes Brown (1893)

- **Slug:** `petrie-estate-brown`
- **IA identifier:** `petrieestate00brow` (Boston Public Library, 330 leaves, 500 ppi, `petrieestate00brow_jp2.zip` 160.4 MB, SHA-1 `d48d31c331e9433aa3e49ba2b464fa058a8fe6e4`)
- **Imprint:** Boston and New York: Houghton, Mifflin and Company / The Riverside Press, Cambridge, 1893. Copyright, 1893, by Helen Dawes Brown.
- **Eligibility re-check (2026-12-30):**
  - Pre-1914 English novel (1893), Helen Dawes Brown (1857–1941), died >70 years ago.
  - No free digital reading edition on Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, or Penn Online Books Page (only listed in an advertisement inside PG #37299 *Talks to Freshman Girls*).
  - No reset print edition after 1914 (only Hansebooks 2024 and Kessinger 2007 print-on-demand scan replicas).
- **Scan & contact-sheet inspection (2026-12-30):**
  - All 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and 10 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0008`, `p0009`, `p0060`, `p0150`, `p0220`, `p0324`) inspected.
  - Image dimensions: 330 leaves, height 1800 px, width 1082–1200 px.
  - Zero missing, duplicated, clipped, or torn pages; zero page-number gaps in `_scandata.xml` from leaf 10 (p. 2) through leaf 328 (p. 320).
  - Final text page `p0324` (p. 316) ends cleanly with `"Come, love."`.
  - No interior illustrations; only the Riverside Press woodcut device (`Tout bien ou rien`) on title page `p0005`.
- **Crops (`wip/petrie-estate-brown/images/`):**
  - `cover.jpg` (618×1000) — full-colour front cloth cover (`p0001`, crisp gilt title and author; paper library label sits on the lower-left edge inside the decorative border).
  - `p0005-1.jpg` (494×600, greyscale) — Riverside Press woodcut device on title page `p0005`.

## Leaf / page map

| Leaves | Printed | Contents | Action |
|---|---|---|---|
| `p0000` | — | IA colour card / ruler (`addToAccessFormats="false"`) | Hidden (`source.hidden_leaves`) |
| `p0001` | — | Front cloth cover (*The Petrie Estate*) | Cropped as `images/cover.jpg`; skipped from text |
| `p0002` | — | Inside front cover (Houghton Mifflin Reference Library label) | Skipped |
| `p0003` | — | Front flyleaf (library stamp) | Skipped |
| `p0004` | — | Blank verso | Skipped |
| `p0005` | [i] | Title page (with Riverside Press device) | Transcribe (`titlepage`); ornament `p0005-1` |
| `p0006` | [ii] | Copyright page (1893, Riverside Press colophon) | Transcribe (`front`) |
| `p0007`–`p0008` | [iii]–iv | Contents (Chapters I–XXIII on `p0007`; XXIV–XXVII on `p0008`) | Transcribe (`contents`) |
| `p0009`–`p0324` | [1]–316 | Body text (Chapters I–XXVII; ends `"Come, love."` on p. 316) | Transcribe |
| `p0325`–`p0326` | — | Blank endpapers | Skipped |
| `p0327` | — | Inside back cover (BPL barcode) | Skipped |
| `p0328` | — | Back cover | Skipped |
| `p0329` | — | IA colour card / ruler (`addToAccessFormats="false"`) | Hidden (`source.hidden_leaves`) |

**Transcribed leaf range:** `p0005`–`p0324` (**320 leaves**).

## Stage 2–4 summary (2026-12-31)

- **Drafting:** 48 leaves drafted directly by **Gemini Pro** (`p0005`–`p0007`, `p0030`–`p0069`, `p0105`–`p0109`); 272 leaves (`p0008`–`p0029`, `p0070`–`p0104`, `p0110`–`p0324`) encountered recitation-filter blocks and were prepared via local Tesseract OCR (`--psm 6 -l eng`) with **Gemini Pro** JSONL corrections against the scan (1 skipped patch on `p0315` fixed manually). `check-draft`: 320/320 complete.
- **Second pass:** 320/320 leaves proofread by **Gemini Flash** (24 corrections applied, 0 skipped, 0 length outliers, 0 unapplied).
- **Blind spot judge:** **Gemini Pro** judged 12 spots on 7 pages (`{'verified': 10, 'draft': 2}`). All 3 `judge/report.txt` items verified on zoomed scan crops:
  - `p0068`: `smiled upon her, but sat` confirmed correct.
  - `p0181`: `pleas-sure` genuinely printed → marked `[[corr pleassure|pleasure]]`.
  - `p0298`: stray ink speck after `Mrs.` → corrected to `Mrs. Appleby’s,`.
- **Additional scan-verified fixes:**
  - `p0009`: removed repeated drop-head title `THE PETRIE ESTATE.` above `# Chapter I.`.
  - `p0151`: marked stray double period `lowered[[corr ..|.]]`; verified `hest` is genuine archaic English.
  - `p0141`: confirmed `[[cont]]` removal (indented paragraph).
  - `p0143`: confirmed printed pronunciation macron `Devīne`.
  - `p0227`: restored `<i>tell</i>?”` (italic word, upright question mark).
  - `p0232`: confirmed `New Types` is roman title case.
- **Completeness vs. IA `_djvu.txt` (`tools/worddiff.py`):** `djvu=71,736`, `ours=66,840`, `flagged=153` — all flagged chunks are IA `_djvu.txt` OCR noise, running heads, or the Houghton Mifflin library plate on `p0002`. Zero dropped lines or paragraphs.
- **Preflight stamp:**
  `preflight PASS: petrie-estate-brown v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, accents 2, rare-forms 1, serial-commas 5, catchwords 2 — tools@bb8c24af9 2026-12-31`
  (`epubcheck`: 0 fatals / 0 errors / 0 warnings; LibreOffice ODT: `ok`).

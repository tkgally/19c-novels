# Wynville; or, Clubs and Coteries — Daniel Owen Madden (1852)

Status: **published** v1 (2026-12-27; 333rd novel)

## Eligibility
Re-checked 2026-12-27 against `notes/selection.md` §“Before starting” (initial check in `data/queue.json`, 2026-12-27):
- Complete 500 ppi UIUC scans of all 3 volumes on IA with `_jp2.zip` (note IA identifier swap verified directly on the title pages and endings: Vol. I = `wynvilleorclubsc01madd`, Vol. II = `wynvilleorclubsc03madd`, Vol. III = `wynvilleorclubsc02madd`).
- Original English political and society novel published anonymously in 1852 (London: Charles J. Skeet, 3 vols.).
- Web search (`"Wynville" "Clubs and Coteries" gutenberg OR ebook OR reprint` and `"Wynville" "Miss Lucy Dormer" OR "Gaspar Cleveland"`) confirms no free digital reading edition and no post-1914 trade/scholarly print edition (only General Books / Forgotten Books POD scan replicas).
- Author Daniel Owen Madden (1815–1859); published before 1914 (Rule 5).

## Leaf / page map (1,004 leaves across 3 volumes)
- **Vol. I** (`wynvilleorclubsc01madd`, offset 0: `p0000`–`p0339`, 340 leaves):
  - `p0000`–`p0008`: color card, cover (blind-stamped cloth), endpapers, UIUC bookplate, return slip, blanks (hidden)
  - `p0009`: Vol. I title page (`VOL. I.`; also used for `images/cover.jpg`)
  - `p0010`: printer imprint verso (hidden)
  - `p0011`: dedication (*To Lord Viscount Palmerston*)
  - `p0012`: blank (hidden)
  - `p0013`–`p0014`: Preface (dated `Brighton, Feb. 18th, 1852.`)
  - `p0015`: *The Age of Pitt and Fox* review notice (JSON only)
  - `p0016`: blank (hidden)
  - `p0017`–`p0327`: Vol. I text, printed pp. [1]–311 (continuous, zero gaps; `p0327` ends `END OF VOL. I.`)
  - `p0328`–`p0339`: blanks, barcode, back cover, color card (hidden)
- **Vol. II** (`wynvilleorclubsc03madd`, offset 1000: `p1000`–`p1319`, 320 leaves):
  - `p1000`–`p1006`: color card, cover, endpapers, bookplate, return slip, blank (hidden)
  - `p1007`: Vol. II title page (`VOL. II.`; JSON only)
  - `p1008`: printer imprint verso (hidden)
  - `p1009`–`p1308`: Vol. II text, printed pp. [1]–300 (continuous, zero gaps; `p1308` ends `END OF VOL. II.`)
  - `p1309`–`p1319`: blanks, barcode, back cover, color card (hidden)
- **Vol. III** (`wynvilleorclubsc02madd`, offset 2000: `p2000`–`p2343`, 344 leaves):
  - `p2000`–`p2006`: color card, cover, endpapers, bookplate, return slip, blank (hidden)
  - `p2007`: Vol. III title page (`VOL. III.`; JSON only)
  - `p2008`: printer imprint verso (hidden)
  - `p2009`–`p2331`: Vol. III text, printed pp. [1]–323 (continuous, zero gaps; `p2331` ends `THE END.`)
  - `p2332`–`p2343`: blanks, barcode, back cover, color card (hidden)

## Inspection notes
- All 26 contact sheets (`sheet-01.jpg`–`sheet-26.jpg`) and 10 full-size leaves (`p0009`, `p0011`, `p0013`, `p0015`, `p0017`, `p0327`, `p1007`, `p1308`, `p2007`, `p2331`) inspected: crisp, flat, evenly lit, zero missing/clipped/torn/blank text leaves.
- Pixel-extent & blank scan across all 1,004 leaves: zero blank leaves anywhere in the text; smallest ink heights correspond cleanly to short chapter-ending pages (`p1072`, `p0092`, `p0050`, `p1040`, etc.).
- No illustrations or ornaments in any volume.
- `images/cover.jpg`: 656×1000 JPEG from full-size RGB `p0009` (Vol. I title page, since cloth cover is blank/blind-stamped); visually verified.
- Note for drafting/verifying: omit printed footer signatures (`VOL. I. B`, `B 2`, etc.).
- Google Drive cache: 22 zip parts uploaded to subfolder `wynville-madden` (`1Cq1vKHOBEnJ-3Kn1Q7DbY9tCwLd0fwha`).

## Transcription, verification, and publication
- Drafting: 937 pages drafted directly by Gemini Pro; 5 pages (`p0015`, `p0017`–`p0020`) blocked by recitation filter and transcribed via local Tesseract OCR + Gemini Pro JSONL corrections (`tools/ocr_fallback.py`, 0 skipped patches).
- Verification: independent Gemini Flash second-pass proofreading across all 942 pages (11 corrections applied: 6 markup, 1 punctuation, 4 words; 0 skipped, 0 unapplied, 2 `[[cont]]` changes on `p0327`/`p1074`, 3 unjudged inline markup edits on `p0014`/`p0149`/`p1035`, 0 length outliers).
- Blind Pro judge: 5 spots on 5 pages, settled and checked against scan crops alongside the 2 `[[cont]]` changes and 3 unjudged markup edits.
- Completeness: `tools/worddiff.py` across all 3 volumes (with swapped IA IDs verified on title pages: Vol. I = `01`, Vol. II = `03`, Vol. III = `02`) showed 0 dropped body lines across 129,390 words (all flags are library slips/imprints/running heads).
- Word count: 133,168 reading words (133,383 total); 8 `[[corr]]` marks; 0 waivers; `keep_hyphens`: `p1153`, `p1211`, `p1224`, `p2062`.
- HTML preview checked: 70 HTML pages across 3 volume parts (cover/Vol. I title page, summary, dedication, Preface, `Volume I` part page, Chapter I, Vol. III final chapter, and swapped IA scan links all verified with `showpb` control).
- Carousel: `site/carousel/wynville-madden.jpg` (`295×450`, `--kind title`).
- Preflight stamp: `preflight PASS: wynville-madden v1 — 0 to fix, 0 waived; to look at: hyphen-joins 13, folios 2, quote-balance 19, verse-joins 3, accents 5, misprints 1, rare-forms 5, serial-commas 4, catchwords 1 — tools@c59eb7b0f 2026-12-28`


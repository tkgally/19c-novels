# The Leaven of Love — Clara Louise Burnham (1908)

Status: **published** v1 (2026-12-27; 332nd novel)

## Eligibility
Re-checked 2026-12-27 against `notes/selection.md` §“Before starting” (initial check in `data/queue.json`, 2026-12-26):
- Complete 500 ppi Boston Public Library scan on IA (`leavenoflovenove00burn_0`, 362 leaves, `_jp2.zip`, zero Delete leaves, zero pagination gaps).
- Original English novel published in September 1908 (Boston and New York: Houghton Mifflin Company, The Riverside Press Cambridge).
- Web search (`"The Leaven of Love" "Clara Louise Burnham" gutenberg OR ebook OR reprint` and `"The Leaven of Love" "Regina Beach" "Burnham"`) confirms no free digital reading edition and no post-1914 trade/scholarly print edition (only Kessinger / Leopold Classic Library Amazon POD scan replicas).
- Author Clara Louise Burnham (1854–1927); published before 1914 (Rule 5).

## Leaf / page map (`leavenoflovenove00burn_0`, 362 leaves: `p0000`–`p0361`)
- `p0000`: color card (hidden)
- `p0001`: front cover (color decorated cover with portrait of Sibyl; hidden; used for `images/cover.jpg`)
- `p0002`–`p0005`: endpapers / BPL library bookplate (hidden)
- `p0006`: ad leaf (*By Clara Louise Burnham*; hidden)
- `p0007`: half-title (*THE LEAVEN OF LOVE*; JSON only)
- `p0008`–`p0009`: blank (hidden)
- `p0010`: color frontispiece by Harrison Fisher, *SIBYL* (`images/p0010-1.jpg`)
- `p0011`–`p0012`: tissue guard (hidden)
- `p0013`: title page with Houghton Mifflin device (`images/p0013-1.jpg`)
- `p0014`: copyright notice (1908 Clara Louise Burnham; Published September 1908; JSON only)
- `p0015`–`p0016`: Contents (Chapters I–XXVI)
- `p0017`: second half-title (*THE LEAVEN OF LOVE*; JSON only)
- `p0018`: blank (hidden)
- `p0019`–`p0348`: novel text, printed pp. [1]–330 (continuous, zero gaps; `p0348` ends `“…and sorrow and sighing shall flee away.”`)
  - Note: leaf number − 18 = printed page number (`p0019` = p. 1, `p0348` = p. 330).
- `p0349`: blank verso (hidden)
- `p0350`: Riverside Press colophon
- `p0351`–`p0354`: publisher’s advertisements (hidden)
- `p0355`–`p0358`: blank (hidden)
- `p0359`: library barcode (hidden)
- `p0360`: back cover (hidden)
- `p0361`: color card (hidden)

## Inspection notes
- All 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`) and 12 full-size leaves (`p0001`, `p0010`, `p0013`, `p0014`, `p0015`, `p0016`, `p0019`, `p0100`, `p0200`, `p0348`, `p0349`, `p0350`) inspected: crisp, flat, evenly lit, zero blank/missing/clipped/torn text leaves.
- Pixel-extent height scan: all 362 prepared leaves are 1800 px tall; zero blanks in body; text-leaf ink heights range cleanly from 1262 to 1620 px.
- `images/cover.jpg`: 629×1000 color JPEG from RGB `p0001` (visually verified).
- `images/p0010-1.jpg`: 655×1000 color JPEG frontispiece crop (visually verified).
- `images/p0013-1.jpg`: 430×600 greyscale ornament crop of Houghton Mifflin device (`TOVT BIEN OV RIEN`, visually verified).
- Note for drafting/verifying: Riverside Press prints spaced contractions (e.g. `did n’t`, `have n’t`, `she ’ll`).
- Google Drive cache: 9 zip parts uploaded to subfolder `leaven-of-love-burnham` (`1gXCIjztUtjg2qZJE1O5EprIjvVqhh0oF`).

## Transcription, verification, and publication
- Drafting: 7 front-matter pages drafted directly by Gemini Pro (`p0007`, `p0010`, `p0013`–`p0017`); 331 pages (`p0019`–`p0348`, `p0350`) blocked by recitation filter and transcribed via local Tesseract OCR + Gemini Pro JSONL corrections (`tools/ocr_fallback.py`, 0 skipped patches).
- Verification: independent Gemini Flash second-pass proofreading across all 338 pages (9 corrections applied: 1 word, 8 markup; 0 skipped, 0 unapplied, 1 `[[cont]]` change on `p0029`, 6 unjudged inline markup edits on `p0022`, `p0044`, `p0063`, `p0098`, `p0136`, `p0179`, 0 length outliers).
- Blind Pro judge: 1 spot on 1 page (`p0014`), settled and checked against scan crops alongside `p0029` and the 6 unjudged markup edits.
- Completeness: `tools/worddiff.py` against IA `_djvu.txt` showed 0 dropped body lines (all 12 flags are running heads/ads/front matter/OCR noise).
- Word count: 66,459 reading words (66,781 total); 1 `[[corr]]` mark; 0 waivers; `keep_hyphens`: `p0073`.
- HTML preview checked: 28 HTML pages (cover, summary, title page, Chapter I, and Chapter XXVI all rendered cleanly with `showpb` control).
- Carousel: `site/carousel/leaven-of-love-burnham.jpg` (`283×450`, `--kind cover`).
- Preflight stamp: `preflight PASS: leaven-of-love-burnham v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 3, accents 2, rare-forms 1, serial-commas 2, missing-stop 8 — tools@118a290bb 2026-12-28`


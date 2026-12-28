# Taken by Siege — Jeannette L. Gilder (1897)

Status: **published** v1 (2026-12-27; 331st novel)

## Eligibility
Re-checked 2026-12-27 against `notes/selection.md` §“Before starting” (initial check in `data/queue.json`, 2026-12-27):
- Complete 650 ppi UIUC scan on IA (`takenbysiegenove00gild`, 312 leaves, `_jp2.zip`, zero Delete leaves, zero pagination gaps).
- Original English novel first serialized in *Lippincott’s Magazine* and published anonymously in 1886, here in the 1897 signed Charles Scribner’s Sons edition with Prefatory Note dated September 1897.
- Web search (`"Taken by Siege" "Jeannette L. Gilder" gutenberg OR ebook OR reprint` and `"taken by siege" "Rush Hurlstone"`) confirms no free digital reading edition and no post-1914 trade/scholarly print edition (only 1889 newspaper serialization archives).
- Author Jeannette Leonard Gilder (1849–1916); published before 1914 (Rule 5).

## Leaf / page map (`takenbysiegenove00gild`, 312 leaves: `p0000`–`p0311`)
- `p0000`: color card (hidden)
- `p0001`: front cover (blank green cloth, no readable title; hidden)
- `p0002`: University of Illinois library bookplate (hidden)
- `p0003`–`p0006`: blank endpapers/leaves (hidden)
- `p0007`: half-title (*TAKEN BY SIEGE*; JSON only)
- `p0008`: blank (hidden)
- `p0009`: title page (`TAKEN BY SIEGE / A NOVEL / BY / JEANNETTE L. GILDER / NEW YORK / CHARLES SCRIBNER’S SONS / 1897`; also used for `images/cover.jpg`)
- `p0010`: copyright notice (1886 Lippincott / 1897 Scribner’s; JSON only)
- `p0011`: dedication (Edmund Clarence Stedman)
- `p0012`: blank (hidden)
- `p0013`–`p0014`: Prefatory Note (pp. iii–iv, signed `J. L. G.`, `Larchmont, N. Y., September, 1897.`)
- `p0015`–`p0304`: novel text, printed pp. 5–294 (continuous, zero gaps; `p0304` ends `THE END.`)
  - Ch. I: `p0015` (p. 5)
  - Ch. II: `p0024` (p. 14)
  - Ch. III: `p0048` (p. 38)
  - Ch. IV: `p0068` (p. 58)
  - Ch. V: `p0082` (p. 72)
  - Ch. VI: `p0094` (p. 84)
  - Ch. VII: `p0104` (p. 94)
  - Ch. VIII: `p0126` (p. 116)
  - Ch. IX: `p0140` (p. 130)
  - Ch. X: `p0152` (p. 142)
  - Ch. XI: `p0165` (p. 155)
  - Ch. XII: `p0175` (p. 165)
  - Ch. XIII: `p0187` (p. 177)
  - Ch. XIV: `p0198` (p. 188)
  - Ch. XV: `p0208` (p. 198)
  - Ch. XVI: `p0220` (p. 210)
  - Ch. XVII: `p0239` (p. 229)
  - Ch. XVIII: `p0249` (p. 239)
  - Ch. XIX: `p0258` (p. 248)
  - Ch. XX: `p0268` (p. 258)
  - Ch. XXI: `p0277` (p. 267)
  - Ch. XXII: `p0286` (p. 276)
  - Ch. XXIII: `p0294` (p. 284)
- `p0305`–`p0309`: blank (hidden)
- `p0310`: back cover with UIUC barcode (hidden)
- `p0311`: color card (hidden)

## Inspection notes
- All 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`) and 12 full-size leaves (`p0007`, `p0009`, `p0010`, `p0011`, `p0013`, `p0014`, `p0015`, `p0024`, `p0100`, `p0150`, `p0200`, `p0304`) inspected: crisp, flat, evenly lit, zero missing, clipped, torn, or obscured text leaves.
- Pixel-extent height scan: all 312 prepared leaves are 1800 px tall; text-leaf ink heights range cleanly from 1575 to 1620 px (no short/torn corners).
- No illustrations or ornaments in the volume.
- `images/cover.jpg`: 630×1000 JPEG cropped from full-size RGB `p0009` (title page, since front cover is blank cloth); visually verified.
- Note for drafting/verifying: omit printed printer’s signatures at the foot of pages (e.g. `1*` on `p0015`, `2` on `p0039`, etc.).
- Google Drive cache: 11 zip parts uploaded to subfolder `taken-by-siege-gilder` (`1hQqj4rlPis0i_bhH6eM2QHTSkpJu6Ctd`).

## Transcription, verification, and publication
- Drafting: 113 pages drafted directly by Gemini Pro; 183 pages blocked by recitation filter and transcribed via local Tesseract OCR + Gemini Pro JSONL corrections (`tools/ocr_fallback.py`, 0 skipped patches).
- Verification: independent Gemini Flash second-pass proofreading across all 296 pages (8 corrections applied: 5 markup, 3 punctuation; 0 skipped, 0 unapplied, 1 `[[cont]]` change on `p0050`, 3 unjudged inline markup edits on `p0041`, `p0081`, `p0083`, 0 length outliers).
- Blind Pro judge: 3 spots on 3 pages, settled and checked against scan crops alongside `p0050` and the 3 unjudged markup edits.
- Completeness: `tools/worddiff.py` against IA `_djvu.txt` showed 0 dropped body lines (2 flags are IA stamp + `p0191` OCR split).
- Word count: 76,502 reading words (76,537 total); 3 `[[corr]]` marks; 0 waivers; `keep_hyphens`: `p0087`.
- HTML preview checked: 27 HTML pages (cover/title page, summary, dedication, Prefatory Note, Chapter I drop-cap, and Chapter XXIII all rendered cleanly with `showpb` control).
- Carousel: `site/carousel/taken-by-siege-gilder.jpg` (`283×450`, `--kind title`).
- Preflight stamp: `preflight PASS: taken-by-siege-gilder v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, joins 1, verse-joins 1, accents 2, rare-forms 3, catchwords 1 — tools@5053dfa39 2026-12-28`


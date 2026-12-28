# When Leaves Were Green — Sydney Hodges (1896)

Status: **published** v1 (2026-12-27; 334th novel)

## Eligibility
Re-checked 2026-12-27 against `notes/selection.md` §“Before starting” (initial check in `data/queue.json`, 2026-12-27):
- Complete 500 ppi UIUC scans of all 3 volumes on IA with `_jp2.zip` (`whenleavesweregr01hodg`, `whenleavesweregr02hodg`, `whenleavesweregr03hodg`).
- Original English novel published in 1896 (London: Chatto & Windus, 3 vols., first ed.).
- Web search (`"When Leaves Were Green" "Sydney Hodges" gutenberg OR ebook OR reprint` and `"When Leaves Were Green" "Laura Byng" OR "Eyncourt"`) confirms no free digital reading edition and no post-1914 trade/scholarly print edition (only Hansebooks / Forgotten Books POD scan replicas).
- Author Sydney Hodges (1829–1900); published before 1914 (Rule 5).

## Leaf / page map (800 leaves across 3 volumes)
- **Vol. I** (`whenleavesweregr01hodg`, offset 0: `p0000`–`p0257`, 258 leaves):
  - `p0000`–`p0004`: color card, cover, endpapers, bookplate, return slip (hidden)
  - `p0005`: half-title (JSON only)
  - `p0006`: publisher’s ad leaf (hidden)
  - `p0007`: Vol. I title page (`VOL. I.`; also used for `images/cover.jpg`)
  - `p0008`: blank (hidden)
  - `p0009`: dedication (*To the Baroness Burdett-Coutts*)
  - `p0010`: blank (hidden)
  - `p0011`–`p0012`: Contents of Vol. I (Ch. I–XVIII)
  - `p0013`–`p0248`: Vol. I text, printed pp. [1]–236 (continuous, zero gaps; `p0248` ends `END OF VOL. I.`)
  - `p0249`–`p0257`: blanks, barcode, back cover, color card (hidden)
- **Vol. II** (`whenleavesweregr02hodg`, offset 1000: `p1000`–`p1267`, 268 leaves):
  - `p1000`–`p1004`: color card, cover, endpapers, bookplate, return slip (hidden)
  - `p1005`: half-title (JSON only)
  - `p1006`: publisher’s ad leaf (hidden)
  - `p1007`: Vol. II title page (`VOL. II.`; JSON only)
  - `p1008`: blank (hidden)
  - `p1009`–`p1010`: Contents of Vol. II (JSON only)
  - `p1011`–`p1257`: Vol. II text, printed pp. [1]–247 (continuous, zero gaps; `p1257` ends `END OF VOL. II.`)
  - `p1258`–`p1267`: blanks, barcode, back cover, color card (hidden)
- **Vol. III** (`whenleavesweregr03hodg`, offset 2000: `p2000`–`p2273`, 274 leaves):
  - `p2000`–`p2004`: color card, cover, endpapers, bookplate, return slip (hidden)
  - `p2005`: half-title (JSON only)
  - `p2006`: publisher’s ad leaf (hidden)
  - `p2007`: Vol. III title page (`VOL. III.`; JSON only)
  - `p2008`: blank (hidden)
  - `p2009`–`p2010`: Contents of Vol. III (JSON only)
  - `p2011`–`p2057`, `p2060`–`p2264`: Vol. III text, printed pp. [1]–252 (continuous, zero gaps; `p2058`–`p2059` are duplicate scan leaves of pp. 46–47, marked Delete in scandata and hidden; `p2264` ends `THE END.`)
  - `p2265`–`p2273`: blanks, barcode, back cover, color card (hidden)

## Inspection notes
- All 20 contact sheets (`sheet-01.jpg`–`sheet-20.jpg`) and 5 key full-size leaves (`p0007`, `p0009`, `p1007`, `p2007`, `p2264`) inspected: crisp, flat, evenly lit, zero missing/clipped/torn/blank text leaves.
- Pixel-extent & blank scan across all 800 leaves: zero blank body leaves; smallest ink heights correspond cleanly to short chapter ends or drop openings.
- No illustrations or ornaments in any volume.
- `images/cover.jpg`: 623×1000 JPEG from full-size RGB `p0007` (Vol. I title page, since cloth cover is blank/blind-stamped); visually verified.
- Note for drafting/verifying: omit printed footer signatures (`VOL. I. 1`, etc.).
- Google Drive cache: 23 zip parts uploaded to subfolder `when-leaves-were-green-hodges` (`1awQplNOnDWkmBE94JTrZeczYz1x-CVnL`).

## Transcription, verification, and publication
- Drafting: 4 front-matter pages drafted directly by Gemini Pro (`p0005`, `p0007`, `p0009`, `p0011`); 744 pages (`p0012`–`p0248`, `p1005`–`p1257`, `p2005`–`p2057`, `p2060`–`p2264`) blocked by recitation filter and transcribed via local Tesseract OCR + Gemini Pro JSONL corrections (`tools/ocr_fallback.py`, 0 skipped patches).
- Verification: independent Gemini Flash second-pass proofreading across all 748 pages (21 corrections applied: 5 words, 8 markup, 8 punctuation; 0 skipped, 0 unapplied, 0 `[[cont]]` changes, 5 unjudged inline markup edits on `p0046`, `p0240`, `p1007`, `p1091`, `p1130`, 0 length outliers).
- Blind Pro judge: 13 spots on 13 pages, settled and checked against scan crops alongside the 5 unjudged markup edits.
- Completeness: `tools/worddiff.py` across all 3 volumes showed 0 dropped body lines across 123,689 words (all flags are running heads/ads/library stamps/OCR noise).
- Word count: 124,434 reading words (125,104 total); 3 `[[corr]]` marks; 0 waivers.
- HTML preview checked: 66 HTML pages across 3 volume parts (cover/Vol. I title page, summary, dedication, `Volume I` part page, Chapter I, and final chapter after Ch. LIX all rendered cleanly with `showpb` control).
- Carousel: `site/carousel/when-leaves-were-green-hodges.jpg` (`280×450`, `--kind title`).
- Preflight stamp: `preflight PASS: when-leaves-were-green-hodges v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, joins 1, folios 3, quote-balance 2, openings 3, accents 3, serial-commas 3, lowercase-after-stop 2, catchwords 2 — tools@3fea26c91 2026-12-28`


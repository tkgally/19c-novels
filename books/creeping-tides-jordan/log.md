# The Creeping Tides — Kate Jordan (1913)

Status: **published** v1 (2026-12-27; 330th novel)

## Eligibility
Re-checked 2026-12-27 against `notes/selection.md` §“Before starting” (initial check in `data/queue.json`, 2026-12-27):
- Complete 300 ppi Thomas Fisher Rare Book Library (University of Toronto) scan on IA (`creepingtidesrom00verm`, 376 leaves, `_jp2.zip`, zero Delete leaves, zero pagination gaps).
- Original English novel published in May 1913 (copyright Little, Brown, and Company, Boston; Toronto issue by McClelland & Goodchild, Limited).
- Web search (`"The Creeping Tides" "Kate Jordan" gutenberg OR ebook OR reprint` and `"The Creeping Tides" "Miss Onderdonk" OR "Greenwich Village" "Jordan"`) confirms no free digital reading edition and no post-1914 trade/scholarly print edition.
- Author Kate Jordan (1862–1926); published before 1914 (Rule 5).

## Leaf / page map (`creepingtidesrom00verm`, 376 leaves: `p0000`–`p0375`)
- `p0000`: color card (hidden)
- `p0001`: front cover (decorated green/orange/gilt cloth; hidden; used for `images/cover.jpg`)
- `p0002`–`p0004`: endpapers and IA digitization stamp (hidden)
- `p0005`: half-title (*THE CREEPING TIDES*; JSON only)
- `p0006`: epigraph (*The Tragedy of Nan*, by John Masefield)
- `p0007`: blank (hidden)
- `p0008`: frontispiece by Lucius Wolcott Hitchcock (`images/p0008-1.jpg`)
- `p0009`–`p0010`: tissue guard (hidden)
- `p0011`: title page (Toronto: McClelland & Goodchild, Limited)
- `p0012`: copyright notice (1913 Little, Brown, and Company; JSON only)
- `p0013`: dedication (To John Masefield)
- `p0014`: blank (hidden)
- `p0015`: contents (Chapters I–XXVI)
- `p0016`: blank (hidden)
- `p0017`–`p0370`: novel text, printed pp. [1]–354 (continuous, zero gaps; `p0370` ends `THE END.`)
  - Note: leaf number − 16 = printed page number (`p0017` = p. 1, `p0370` = p. 354).
- `p0371`–`p0373`: blank (hidden)
- `p0374`: back cover (hidden)
- `p0375`: color card (hidden)

## Inspection notes
- All 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`) and 12 full-size leaves (`p0001`, `p0006`, `p0008`, `p0011`, `p0012`, `p0013`, `p0015`, `p0017`, `p0036`, `p0100`, `p0200`, `p0370`) inspected: crisp, flat, evenly lit, zero missing, clipped, torn, or obscured text leaves.
- Pixel-extent height scan: all 376 prepared leaves are 1800 px tall; smallest ink heights on text leaves correspond cleanly to short chapter-ending pages (`p0081`, `p0035`, `p0324`, `p0142`, `p0057`, `p0105`, `p0272`, etc.).
- `images/cover.jpg`: 646×1000 JPEG from full-size RGB `p0001` (decorated cloth cover with readable title/author); visually verified.
- `images/p0008-1.jpg`: 770×1000 greyscale JPEG crop of frontispiece by Lucius Wolcott Hitchcock; visually verified.
- Note for drafting/verifying: the book is printed by The Colonial Press with spaced contractions (e.g. `would n’t`, `it ’s`); follow standard text/normalization policy.
- Google Drive cache: 8 zip parts uploaded to subfolder `creeping-tides-jordan` (`1RM8QecDvbKDqAMeJ66ET90vjsu41zkwT`).

## Transcription, verification, and publication
- Drafting: 15 pages drafted directly by Gemini Pro (`p0060`–`p0064`, `p0085`–`p0094`); 346 pages (`p0005`–`p0059`, `p0065`–`p0084`, `p0095`–`p0370`) blocked by recitation filter and transcribed via local Tesseract OCR + Gemini Pro JSONL corrections (`tools/ocr_fallback.py`, 0 skipped patches).
- Verification: independent Gemini Flash second-pass proofreading across all 361 pages (29 corrections applied: 24 markup, 1 word, 4 punctuation; 0 skipped, 0 unapplied, 0 `[[cont]]` changes, 8 unjudged inline markup edits, 0 length outliers).
- Blind Pro judge: 5 spots on 5 pages (`p0049`, `p0125`, `p0130`, `p0191`, `p0280`), settled and checked against scan crops alongside the 8 unjudged markup edits.
- Completeness: `tools/worddiff.py` against IA `_djvu.txt` showed 0 dropped body lines (all 29 flags are running heads/IA stamp).
- Word count: 81,981 reading words (82,285 total); 0 `[[corr]]` marks; 0 waivers; `keep_hyphens`: `p0258`.
- HTML preview checked: 29 HTML pages (cover, summary, title page, dedication, Chapter I drop-cap, and Chapter XXVI all rendered cleanly with `showpb` control).
- Carousel: `site/carousel/creeping-tides-jordan.jpg` (`291×450`, `--kind cover`).
- Preflight stamp: `preflight PASS: creeping-tides-jordan v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 2, caption-tail 1, rare-forms 2, lowercase-after-stop 1 — tools@121ee2dec 2026-12-27`


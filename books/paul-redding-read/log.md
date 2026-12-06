# Paul Redding: A Tale of the Brandywine — Thomas Buchanan Read (1845)

IA: `paulreddingtaleo00read` (The Library of Congress; 160 leaves; Second Edition; E. Ferrett & Co., New York & Philadelphia, 1845).
Eligibility: re-checked 2026-12-06 (and 2026-12-05 in queue): Rule 1: complete 300 ppi `_jp2.zip` scan with zero missing, duplicated, torn, clipped, or illegible text leaves; Rule 2: original English novel published 1845 (`1700 <= year <= 1913`); Rule 3: no free digital reading edition elsewhere; Rule 4: no post-1914 non-POD print edition; Rule 5: published before 1914 (author 1822–1872).

## Status
Stage reached: Stage 5 complete (blind audit 30/30 recall, 0 candidates / 0 real errors; `preflight PASS`; HTML preview verified) | Next step: Publish (`@coordinator`).

## Page map
- `p0000` colour card (`hidden_leaves`)
- `p0001` plain Library of Congress buckram front cover
- `p0002` front pastedown (LC bookplate)
- `p0003`–`p0006` blank front flyleaves
- `p0007` bound-in original 1845 printed paper wrapper front cover (used for `images/cover.jpg`; `front`, JSON only)
- `p0008` wrapper verso (`MUSIC FOR THE MILLION.` E. Ferrett & Co. music advertisement; `front`, JSON only)
- `p0009` half-title (`Paul Redding.`, p. [1]; `front`, JSON only)
- `p0010` blank verso of half-title (p. [2])
- `p0011` title page (`PAUL REDDING: A Tale OF THE BRANDYWINE. BY T. B. READ. SECOND EDITION. ... 1845.`, p. [3]; `titlepage`)
- `p0012` blank verso of title page (p. [4]; LC pencil call number & stamp)
- `p0013` Dedication to Nicholas Longworth, Esq., of Cincinnati (p. [5]; `dedication`)
- `p0014` blank verso of Dedication (p. [6])
- `p0015` Preface in verse (6 quatrains, p. [7]; `preface`)
- `p0016` blank verso of Preface (p. [8])
- `p0017`–`p0144` Novel text, Chapters I–XVI, pp. [9]–136 (128 leaves; drop-head `PAUL REDDING.` above `CHAPTER I.` on `p0017`; ends with closing quatrain on `p0144` = p. 136)
- `p0145`–`p0151` Publisher's advertisements (`BOOKS PUBLISHED BY ABEL TOMPKINS, Bookseller and Publisher, 38 CORNHILL, BOSTON.`, 7 unnumbered pages; `advertisements`, JSON only)
- `p0152`–`p0157` blank back flyleaves and pastedown (Bookkeeper sticker on `p0156`)
- `p0158` plain back cover (LC barcode)
- `p0159` colour card (`hidden_leaves`)

Scan check: all 4 contact sheets (`sheet-01.jpg`–`sheet-04.jpg`) and 16 full-size leaves (`p0007`, `p0008`, `p0009`, `p0011`, `p0013`, `p0015`, `p0017`, `p0023`, `p0029`, `p0043`, `p0063`, `p0079`, `p0092`, `p0137`, `p0144`, `p0145`) visually checked 2026-12-06, plus programmatic check across all 128 text leaves (`p0017`–`p0144`) for scandata continuity, short/torn pages, and left/right margin clipping; problems: none. Continuous printed pagination pp. [9]–136 confirmed (`scandata.xml` mis-numbered the 7 unnumbered Abel Tompkins ad pages and trailing blanks as 137–149). No illustrations or decorative ornaments.

## Decisions
- `images/cover.jpg`: cropped from the bound-in original 1845 printed paper wrapper (`p0007`, box `0.01,0.01,0.95,0.99`, JPEG quality 75, longest side ≤ 1000 px) because the outer library buckram cover (`p0001`) is untitled while the original wrapper has an ornamental border and clear title. Visually verified with `view_file`.
- Transcription range: `p0007-p0151` (145 leaves = 6 batches of 25), keeping the original 1845 wrapper/music ad (`p0007`–`p0008`), half-title (`p0009`–`p0010`), and 7-page Abel Tompkins book list (`p0145`–`p0151`) in JSON only (`front` / `advertisements`), while the reading editions open with the title page (`p0011`), Dedication (`p0013`), verse Preface (`p0015`), and Chapters I–XVI (`p0017`–`p0144`).
- Typography notes for drafters:
  - Genuine small capitals on opening words of Preface (`N<sc>ot</sc>`) and chapters (e.g. `T<sc>he</sc> B<sc>randywine</sc>` on `p0017`, `M<sc>ynheer</sc> G<sc>otlieb</sc> S<sc>peckuncrout</sc>` on `p0026`), and on epigraph attributions (`W<sc>ordsworth</sc>.`).
  - Verse epigraphs on every chapter opening, plus inset verse quotations and the 4-stanza poem "THE BRANDYWINE." (`p0022`–`p0023`) and verse Preface (`p0015`).
  - Footnotes on several pages (e.g. `p0071`).
  - German-English ("Dutch") dialect (`Gotlieb Speckuncrout`, `vy just step this vay`, `Vell`, `yaw`, `mine frau`, `der pictur`, `vas`) and American/period spellings (`armor`, `favor`, `labors`, `agoing`, `acmé`, `pussy` [meaning stout/pursy on `p0144`]) — keep exact spellings as printed; close up spaced contractions (`do n't` → `don’t`, `that ’s` → `that’s`, `who ’s` → `who’s`, `I ’ll` → `I’ll`) per `prompts/transcribe.md`.
  - Omit handwritten owner inscriptions (`George W. Hawley's Book` on `p0009`, `p0013`, `p0017`), pencil shelfmarks (`4/765` on `p0011`, LC call number/stamp on `p0012`), running heads (`PAUL REDDING.`), drop-head `PAUL REDDING.` above `CHAPTER I.` on `p0017`, and printer signature numbers (`1`, `2`, etc. at the foot of pages).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch & cache | 2026-12-06 | — | 160 leaves | Cached in Drive subfolder `paul-redding-read` (`1UHnd3CwrOZtOPJyfljy9OXzjWfVxsgcI`, 4 parts, 24.7 MB) |
| Draft | 2026-12-06 | Gemini Pro | 145 (`p0007`–`p0151`) | 6 batches; 145/145 drafted directly, 0 recitation blocks; `normalize.py` updated 19 files |
| Verify | 2026-12-06 | Gemini Flash | 145 (`p0007`–`p0151`) | 6 batches; 3 corrections applied, 0 skipped, 0 unjudged `[[cont]]`/inline-markup changes |
| Judge | 2026-12-06 | Gemini Pro | 3 spots (3 pages) | 2 verified (`p0115`/`p0125` `[[page ?]]`), 1 draft (`p0139` `countenence`); 2× crop showed `p0139` actually prints `countenance.`, fixed directly |
| Stage 4 QA | 2026-12-06 | — | 145 | `worddiff.py` 0 dropped words/lines; fixed uniform-cap `<sc>` on `p0007`/`p0011`; marked 6 crop-verified printer errors (`p0008`, `p0027`, `p0039`, `p0069`, `p0103`, `p0132`); added `keep_hyphens: ["p0055"]`; HTML preview inspected |
| Blind audit | 2026-12-06 | Gemini Pro | 6 (`p0033`, `p0034`, `p0052`, `p0104`, `p0107`, `p0117`) | 30/30 (100%) planted-error recall; 0 candidates / 0 real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-06 | `preflight PASS: paul-redding-read v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 2, verse-joins 2, rare-forms 6, catchwords 1 — tools@88348218 2026-12-06` | 6 pages, 30/30 recall, 0 real errors | First publication; `epubcheck` 0/0/0; LibreOffice ODT OK; HTML preview verified |

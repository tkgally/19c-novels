# The Recording Angel: A Novel — Edwin Arnold Brenholtz (1905)

IA: `recordingangelno00bren` (Duke University Libraries; 400 ppi; 300 leaves in scan, `imagecount` 298).
Eligibility: re-checked 2026-12-28 — original English novel published 1905 (Chicago: Charles H. Kerr & Company, 1 vol., first ed.). Complete 400 ppi Duke scan with `_jp2.zip`, zero scandata gaps or internal Delete leaves. Not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or A Celebration of Women Writers; NDLI/World eBook Library hosts only a scan PDF; Google quoted-phrase and title/author searches found no free digital reading edition and only POD scan reprints since 1914. Published before 1914 (Rule 5 met).

## Status
Stage reached: **published** v1 (2026-12-28; 335th novel; carousel `site/carousel/recording-angel-brenholtz.jpg` 294×450 `--kind cover`).

## Page map
- `p0000` dark board / Delete (hidden)
- `p0001` front cover (cloth with decorative black border, clearly readable title and author; cropped to `images/cover.jpg`, 654×1000 px)
- `p0002` inside front cover (bookplate: Meyer I. Berman, M. D.)
- `p0003` title page (`THE RECORDING ANGEL / A NOVEL / BY / EDWIN ARNOLD BRENHOLTZ / Chicago / CHARLES H. KERR & COMPANY / 56 Fifth Avenue / 1905`)
- `p0004` title verso (Copyright, 1905, By Charles H. Kerr & Company; All rights reserved; John F. Higgins, Printer, Binder, union printer’s label #80 cropped to `images/p0004-1.jpg` as ornament, 196-198 Clark St., Chicago, Illinois)
- `p0005` dedication (“This book is respectfully dedicated / To the World’s Workingmen / (At present rich and poor) / By their fellow-laborer—E. A. B.”)
- `p0006` epigraph (five-line poem attributed `—Mrs. Hemans.`)
- `p0007` Preface
- `p0008` blank verso
- `p0009` Contents (Chapters I–XXIV, pp. 9–279; preserved in JSON only)
- `p0010` blank verso (IA/Duke digitization notice)
- `p0011`–`p0289` body text, printed pp. 9–287 (24 chapters: Ch. I p. 9 `p0011`, Ch. II p. 19 `p0021`, Ch. III p. 22 `p0024`, Ch. IV p. 30 `p0032`, Ch. V p. 36 `p0038`, Ch. VI p. 46 `p0048`, Ch. VII p. 57 `p0059`, Ch. VIII p. 75 `p0077`, Ch. IX p. 89 `p0091`, Ch. X p. 98 `p0100`, Ch. XI p. 107 `p0109`, Ch. XII p. 118 `p0120`, Ch. XIII p. 127 `p0129`, Ch. XIV p. 133 `p0135`, Ch. XV p. 144 `p0146`, Ch. XVI p. 169 `p0171`, Ch. XVII p. 181 `p0183`, Ch. XVIII p. 195 `p0197`, Ch. XIX p. 211 `p0213`, Ch. XX p. 223 `p0225`, Ch. XXI p. 232 `p0234`, Ch. XXII p. 242 `p0244`, Ch. XXIII p. 264 `p0266`, Ch. XXIV p. 279 `p0281`, ending `THE END.` on p. 287 `p0289`)
- `p0290`–`p0292` blank endpapers
- `p0293` Duke University Library bookplate
- `p0294` back cover
- `p0295`–`p0299` Delete, Color Cards, White Cards (hidden)

Scan check: all 8 contact sheets, 14 full-size leaves (`p0003`–`p0007`, `p0009`, `p0011`, `p0050`, `p0100`, `p0146`, `p0197`, `p0225`, `p0266`, `p0289`), scandata pagination check, and pixel-extent height scan across all 279 body leaves completed 2026-12-28. Problems: none; all 18 shorter leaves correspond to chapter-end pages; no illustrations or ornaments in body text.

## Decisions
- Cover image: front cover (`p0001`), cropped to `images/cover.jpg` (654×1000 px), visually verified cleanly framed with full black ornamental border intact and readable title/author. Carousel `--kind cover`.
- Ornament: Chicago Allied Printing Trades Council union label #80 on copyright verso (`p0004`), cropped tightly to `images/p0004-1.jpg` (207×64 px, greyscale) and listed in `book.json` `ornaments`.
- Front matter divisions: `p0003` (`titlepage`), `p0005` (`dedication`), `p0006` (`front`, `reading: true`, `title: "Epigraph"`), `p0007` (`preface`), `p0009` (`contents`, JSON only).
- Drop-head title `THE RECORDING ANGEL` above `CHAPTER I.` on `p0011` omitted per house style.
- Stage 3 Flash italic check: all 16 unjudged Flash `<i>` changes inspected on magnified crops (`crop_spot.py`); all 16 were false Flash edits (14 falsely stripped real italics, 1 wrongly extended `<i>` over roman `, mostly`, 1 falsely italicized roman `“Il Trovatore”`), all 16 reverted to match the scans.
- Stage 4 magnified-crop verification (`scale=3`):
  - 5 confirmed letter typos marked `[[corr]]`: `p0024` `[[corr vou|you]]`, `p0050` `[[corr he|be]]`, `p0189` `[[corr consumation|consummation]]`, `p0215` `[[corr unwitingly|unwittingly]]`, `p0232` `[[corr succeeed|succeed]]`.
  - 10 confirmed quotation-mark compositor typos marked `[[corr]]`: `p0035` `[[corr God!|God!”]]`, `p0040` `[[corr cold|cold”]]`, `p0047` `[[corr possible.|possible.”]]`, `p0156` `[[corr I|“I]]`, `p0157` `[[corr ‘I’ll|“I’ll]]`, `p0162` `[[corr “|]]`, `p0163` `[[corr “But|But]]`, `p0164` `[[corr My|“My]]`, `p0211` `[[corr I|“I]]` and `[[corr car.”|car.]]`.
  - 10 broken-glyph / ink-speck / hyphen items verified on magnified crops and corrected without `[[corr]]`: broken `l`s (`p0054` `will`, `p0056` `clean`, `p0060` `willing`, `p0089` `illegal`, `p0097` `Clyde`, `p0276` `left`), faint `i` (`p0144` `articles`), line-end compound `hand-bag` (`p0144`, matching `p0107`/`p0119`), ink specks (`p0100` `Doctor, pile`, `p0205` `to attend to,`), broken-tailed comma (`p0206` `incredulous, and`).
  - Remaining preflight `observe` items verified clean: `hyphen-joins` (`multitude`, `deputized`, `reappear`), `quote-balance` (`p0042` post-verse speech resume, `p0262` multi-paragraph confession with flush-right signatures), `contents` (24 epigraph-derived TOC titles in printed Contents vs `# Chapter I.`..`# Chapter XXIV.` body headings), `rare-forms` (`p0045` `banding`), `missing-stop` (`p0063` `has His`, `p0242` `all His`).
- Rendered preview HTML (`index.html`, `01.html`, `02.html`, `04.html`, `05.html`, `28.html`) visually verified via headless Chrome screenshots.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (IA fetch, prep, scan check, Drive cache, crops) | 2026-12-28 | — | 300 leaves | Clean 400 ppi Duke scan; 10 zip parts (76.6 MB) cached in Drive folder `1fCgYfWfUIc1S2Dk7-0e3IptHNtWRmT2u`; `cover.jpg` + `p0004-1.jpg` verified |
| Stage 2 (Draft — direct Pro) | 2026-12-28 | Gemini Pro (`gemini-4-neon-high`) | 62 (`p0003`–`p0010`, `p0053`–`p0084`, `p0103`–`p0123`, `p0153`) | Fast-bailed on consecutive recitation blocks |
| Stage 2 (Draft — `ocr_fallback.py`) | 2026-12-28 | Tesseract + Gemini Pro (`gemini-4-neon-high`) | 225 (`p0011`–`p0052`, `p0085`–`p0102`, `p0124`–`p0152`, `p0154`–`p0289`) | 5 Pro JSONL batches; 0 skipped patches; 287/287 complete & normalized |
| Stage 3 (Second pass — Flash) | 2026-12-28 | Gemini Flash (`gemini-3.8-flash-tiered`) | 287 (`p0003`–`p0289`) | 12 batches in 5-page groups; 45 corrections applied, 0 skipped; 16/16 unjudged `<i>` edits confirmed false on crops and reverted |
| Stage 3 (Blind judge — Pro) | 2026-12-28 | Gemini Pro (`gemini-4-neon-high`) | 23 pages (29 spots) | `{'draft': 24, 'verified': 4, 'neither': 1}`; all non-dust spots & broken glyphs verified on 3× crops |
| Stage 4 (worddiff + preflight + HTML check) | 2026-12-28 | — | 287 pages | `worddiff`: 0 dropped lines (108,744 words); `preflight`: PASS (`0 to fix`, `epubcheck` 0/0/0, ODT OK); 6 HTML screenshots inspected |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-28 | `preflight PASS: recording-angel-brenholtz v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 4, contents 24, rare-forms 1, serial-commas 5, missing-stop 2 — tools@2bf0aca0d 2026-12-28` | — | Published v1 (335th novel) |

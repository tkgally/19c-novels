# Charteris: A Romance — Mary M. Meline (1874)

IA: `charterisromance00meli` (Library of Congress; 278 leaves; 300 ppi).
Eligibility: re-checked 2026-12-28: original English novel published in 1874 (Philadelphia: J. B. Lippincott & Co., 1 vol., 260 pp., by Mary Miller Meline, d. 1898). Complete scan on IA (`_jp2.zip` present, zero internal Delete leaves or pagination gaps in `_scandata.xml`). No free digital reading edition in Project Gutenberg (only an 1874 Catholic World review mention), Standard Ebooks, Wikisource, Faded Page, Online Books Page, or Celebration of Women Writers. No post-1914 print edition (only 1967 Lost Cause Press microfiche and 1970 Wright American Fiction microfilm). Rule 5 satisfied.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, ready for `@verifier`) | Next step: `@verifier` review and `@publisher` publication

## Page map
- `p0000`: colour card (`addToAccessFormats="false"`, hidden)
- `p0001`: front cover (plain library buckram rebinding, no title)
- `p0002`–`p0006`: blank endpapers / flyleaves
- `p0007`: title page (unnumbered p. [1]; source for `images/cover.jpg`)
- `p0008`: copyright page (unnumbered p. [2])
- `p0009`: dedication “To My Friend.” (unnumbered p. [3])
- `p0010`: blank verso (unnumbered p. [4])
- `p0011`–`p0266`: novel text, pp. 5–260 (Books First through Ninth and Last, ending “THE END.”)
  - `p0011`: Book First, Chapter I (p. 5)
  - `p0057`: Book Second, Chapter I (p. 51)
  - `p0097`: Book Third, Chapter I (p. 91)
  - `p0123`: Book Fourth, Chapter I (p. 117)
  - `p0146`: Book Fifth, Chapter I (p. 140)
  - `p0167`: Book Sixth, Chapter I (p. 161)
  - `p0199`: Book Seventh, Chapter I (p. 193)
  - `p0242`: Book Eighth, Chapter I (p. 236)
  - `p0258`: Book Ninth and Last, Chapter I (p. 252)
- `p0267`–`p0270`: publisher’s advertisements (“Popular Works published by J. B. Lippincott & Co.”, 4 pp.)
- `p0271`–`p0275`: blank endpapers / flyleaves
- `p0276`: back cover (LC barcode/label)
- `p0277`: colour card (`addToAccessFormats="false"`, hidden)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`) and 14 full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0010`, `p0011`, `p0055`, `p0057`, `p0097`, `p0123`, `p0146`, `p0223`, `p0266`, `p0267`) checked 2026-12-28; problems: none. Zero missing, duplicated, torn, clipped, or obscured pages.

Drive cache: subfolder `charteris-meline` (`1YowpIdO8rKO9ZViNWkIKLxqcEuRApHBe`), 7 parts, 50.1 MB.

## Decisions
- `source.hidden_leaves`: `[0, 277]` (strictly IA `_scandata.xml` `addToAccessFormats="false"` leaves).
- `images/cover.jpg`: cropped from `--full` colour `p0007` (title page), since the front cover (`p0001`) is a plain library buckram rebinding with no title.
- No printed table of contents; no illustrations or ornaments (only plain horizontal rules).
- Publisher’s advertisements (`p0267`–`p0270`) transcribed for JSON (`kind: "advertisements"`) and omitted from reading editions.
- Drop-head title `CHARTERIS.` above `# Book First.` on `p0011` omitted.
- `keep_hyphens: ["p0220"]` (`to-night`).
- Inline markup changes from Flash verify checked on scans: restored italic `<i>speak</i>` (`p0091`) and roman `dramatis personæ` (`p0136`), `Cela va sans dire.` (`p0184`), `ornée` (`p0189`); kept `soul?</i>”` (`p0253`).
- Paper specks removed after magnified crop inspection: `p0014` `taíl` → `tail`, `p0215` `indéscribable` → `indescribable`, `p0035` `rowed. to` → `rowed to`.
- Genuine printed errors marked (6 total): `p0119` `[[corr lmost|almost]]` (plus `‘’cute’` → `‘cute’`), `p0177` `[[corr acount|account]]`, `p0221` `[[corr tête-á-tête|tête-à-tête]]`, `p0250` `[[corr tête-á-tête|tête-à-tête]]`, `p0250` `[[corr water|water.]]`, `p0261` `[[corr hankerchief|handkerchief]]`.
- `worddiff.py` (`charterisromance00meli_djvu.txt`): `djvu=79544 ours=77960 flagged=11` — all front/back endpaper OCR speckles, running headers, or Lippincott two-column ad blurbs; 0 dropped lines in the novel text.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-28 | Pro (`gemini-helium-medium`) | `p0007`–`p0267` (261) | 0 recitation blocks across entire novel |
| Draft fallback | 2026-12-28 | Tesseract + Pro JSONL | `p0268`–`p0270` (3 ads) | 1 skipped patch on `p0270` fixed cleanly from scan |
| Verify | 2026-12-28 | Flash (`gemini-3.8-flash-tiered`) | `p0007`–`p0270` (264) | 21 corrections applied, 16 spots sent to judge, 5 markup changes checked on scan |
| Judge | 2026-12-28 | Pro (`gemini-helium-medium`) | 16 spots / 16 pages | `verified`: 10, `draft`: 5, `draft (edit by hand)`: 1 (`p0250` `tête-á-tête` → `[[corr]]`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-28 | `preflight PASS: charteris-meline v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, quote-balance 3, accents 2, misprints 2, rare-forms 3, serial-commas 2, missing-stop 2, catchwords 1 — tools@0539ccad2 2026-12-28` | pending | Initial publication candidate; epubcheck 0/0/0, ODT OK |

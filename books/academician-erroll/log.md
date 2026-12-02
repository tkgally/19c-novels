# The Academician — Henry Erroll (1888)

IA: `academician01erro`, `academician02erro`, `academician03erro` (University of Illinois Urbana-Champaign; 302 + 290 + 306 = 898 prepared leaves; 400/400/500 ppi).
Eligibility: re-checked 2026-12-01: original English novel published in 1888 (London: Richard Bentley and Son, 3 vols., first ed.; pseudonym of Henry Charles Zerffi, 1851–1915). Complete UIUC scans with `_jp2.zip` for all 3 volumes; zero pagination gaps and zero internal `Delete` leaves. Not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page; no post-1914 non-POD print edition (only BL Historical Print / Creative Media Partners POD scan replicas). Author died 1915 (>70 years ago).

## Status
Stage reached: Published v1 (2026-12-02) | Next step: none

## Page map
- **Volume I (`academician01erro`, `p0000`–`p0301`, 302 leaves; transcribe `p0009`–`p0289` = 281 leaves):**
  - `p0000` black (`Delete`) · `p0001` plain dark cloth cover · `p0002`–`p0008` bookplate/slip/endpapers/inscribed flyleaf
  - `p0009` Title page (with Bentley crest `p0009-1`) · `p0010` blank verso · `p0011` Contents of Vol. I · `p0012` blank verso
  - `p0013`–`p0289` Chapters I–XII (printed pp. `1`–`277`, `END OF VOL. I.` + Clowes colophon; `leaf = 12 + folio`; signatures `VOL. I. 1`–`18`)
  - `p0290`–`p0301` blank verso/flyleaves/barcode/back cover/targets
- **Volume II (`academician02erro`, `p1000`–`p1289`, 290 leaves; transcribe `p1007`–`p1276` = 270 leaves):**
  - `p1000` black (`Delete`) · `p1001` plain dark cloth cover · `p1002`–`p1006` bookplate/slip/flyleaves
  - `p1007` Title page (with Bentley crest `p1007-1`) · `p1008` blank verso · `p1009` Contents of Vol. II · `p1010` blank verso
  - `p1011`–`p1276` Chapters I–XIII (printed pp. `1`–`266`, `END OF VOL. II.` + Clowes colophon; `leaf = 1010 + folio`; signatures `VOL. II. 19`–`35`)
  - `p1277`–`p1289` blank flyleaves/barcode/back cover/targets
- **Volume III (`academician03erro`, `p2000`–`p2305`, 306 leaves; transcribe `p2007`–`p2291` = 285 leaves):**
  - `p2000` black (`Delete`) · `p2001` plain dark cloth cover · `p2002`–`p2006` bookplate/slip/flyleaves
  - `p2007` Title page (with Bentley crest `p2007-1`) · `p2008` blank verso · `p2009` Contents of Vol. III · `p2010` blank verso
  - `p2011`–`p2291` Chapters I–XIII (printed pp. `1`–`281`, `THE END.` + Clowes colophon; `leaf = 2010 + folio`; signatures `VOL. III. 36`–`53`)
  - `p2292`–`p2305` blank verso/flyleaves/barcode/back cover/targets/trailing blanks

Total leaves transcribed: **836** (`p0009`–`p0289`, `p1007`–`p1276`, `p2007`–`p2291`, including 6 blank versos `p0010`, `p0012`, `p1008`, `p1010`, `p2008`, `p2010`).

Scan check: all 23 contact sheets (`sheet-01.jpg`–`sheet-23.jpg`) and 127 full-size leaves (covers, all front matter, all 38 chapter openings, all 38 chapter endings, volume endings, and mid-volume samples) visually checked 2026-12-01; problems: none (zero missing, duplicated, clipped text pages, or obscured lines, aside from a 2-letter ink blot on Vol. II p. 98 `p1108` and 8 single initial letters clipped at the left scan edge of Vol. III p. 259 `p2269`, all unambiguously supplied and marked with `[[supplied …]]`).

## Decisions
- Plain dark library-rebound cloth cover (`p0001.jpg`) has no readable lettering; used full-colour Volume I title page (`p0009.jpg`) as `images/cover.jpg` and carousel thumbnail.
- Cropped and visually verified all 70 woodcut ornaments (3 Bentley title-page crests, 38 chapter headpieces, 29 chapter tailpieces) in `images/` and `book.json` `ornaments`.
- Magnified scan crops confirmed uniform capitals (not tall-initial small caps) on `AUTHOR OF “AN UGLY DUCKLING.”` (`p0009`/`p1007`/`p2007`), `THE END.` (`p2291`), and all three William Clowes & Sons colophons (`p0289`/`p1276`/`p2291`), overturning the blind judge on `p0289` and `p2291`.
- Marked 4 unmistakable printer’s errors with `[[corr]]`: `p1099` (`[[corr madame,|madame.]]`), `p2157` (`[[corr him-|himself.]]`, compositor dropped widow `self.` at page turn Vol. III pp. 147–148), `p2163` (`[[corr ’|”]]`), and `p2198` (`[[corr aud|and]]`).
- Restored flush-left continuation `[[cont]]` on `p1060` (caught by `quote-balance`), kept intentional capitalized `She` on `p2154`, and added 4 `keep_hyphens` (`p0060`, `p1137`, `p2027`, `p2074`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-01 | Gemini Pro | 512 | 34 batches (fast-bail on 2 consecutive recitation blocks) |
| Draft (`ocr_fallback.py`) | 2026-12-01 | Tesseract + Gemini Pro | 324 | 13 parallel Pro JSONL chunks; 0 skipped patches, 0 blocks |
| Second pass (`verify`) | 2026-12-02 | Gemini Flash | 836 | 34 batches; 15 corrections applied, 0 skipped, 0 `[[cont]]` diffs |
| Blind judge | 2026-12-02 | Gemini Pro | 10 spots (10 pp) | 2 draft / 8 verified; magnified crops overturned 2 colophon/`THE END.` cap-height picks (`p0289`, `p2291`) |
| `worddiff.py` & scan checks | 2026-12-02 | Main + scans | 836 | 107,812 words vs. `_djvu.txt` (`0` dropped lines); fixed `p1060` `[[cont]]`, `p1007` italic brackets, 42 missing blank lines after `[[page N]]`, 4 `[[corr]]`, 10 `[[supplied]]` letters (`p1108`, `p2269`) |
| Blind sampled audit | 2026-12-02 | Gemini Pro | 6 (`p0031`, `p0063`, `p0117`, `p0220`, `p1114`, `p1225`) | `29/29` planted errors (`100%`), `0` candidates, `0` real errors (includes 3 fallback pages) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-02 | `preflight PASS: academician-erroll v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, folios 2, quote-balance 1, accents 5, rare-forms 4, serial-commas 1, missing-stop 1, catchwords 2 — tools@8abfb7ee 2026-12-02` | 6 pp (3 fallback), `29/29` (`100%`), `0` real errors | First publication (42 reading divisions, 70 ornaments, 4 `[[corr]]`, 10 `[[supplied]]` letters) |

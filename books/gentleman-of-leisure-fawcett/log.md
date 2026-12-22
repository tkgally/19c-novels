# A Gentleman of Leisure — Edgar Fawcett (1881)

IA: `gentlemanofleisu00fawc` (Boston Public Library; 338 leaves, 500 ppi).
Eligibility: re-checked 2026-12-22: original English novel by Edgar Fawcett (1847–1904), published 1881 (Boston: Houghton, Mifflin and Company, Seventh Edition); complete scan (`_jp2.zip`, pp. [1]–323); no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page; no post-1914 trade/scholarly print edition.

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, `worddiff.py` 0 dropped lines, HTML visually inspected) | Next step: `@publisher` to publish.

## Page map
p0000 colour card · p0001 front cover (forest-green stamped cloth, title clearly readable) · p0002–p0003 patterned endpaper · p0004 blank flyleaf (BPL stamp) · p0005 blank · p0006 front advertisement (*A Hopeless Case*) · p0007 title page (with Houghton Mifflin shield device `images/p0007-1.jpg`) · p0008 copyright & Riverside Press imprint · p0009–p0019 Ch. I (pp. [1]–11, tail-piece p0019) · p0020–p0039 Ch. II (pp. [12]–31) · p0040–p0052 Ch. III (pp. [32]–44) · p0053–p0079 Ch. IV (pp. [45]–71) · p0080–p0097 Ch. V (pp. [72]–89) · p0098–p0117 Ch. VI (pp. [90]–109) · p0118–p0141 Ch. VII (pp. [110]–133, tail-piece p0141) · p0142–p0161 Ch. VIII (pp. [134]–153) · p0162–p0182 Ch. IX (pp. [154]–174) · p0183–p0210 Ch. X (pp. [175]–202) · p0211–p0218 Ch. XI (pp. [203]–210) · p0219–p0246 Ch. XII (pp. [211]–238, tail-piece p0246) · p0247–p0255 Ch. XIII (pp. [239]–247) · p0256–p0287 Ch. XIV (pp. [248]–279) · p0288–p0302 Ch. XV (pp. [280]–294) · p0303–p0314 Ch. XVI (pp. [295]–306) · p0315–p0331 Ch. XVII (pp. [307]–323, tail-piece p0331) · p0332–p0334 blank flyleaves · p0335 back pastedown (BPL barcode) · p0336 back cover · p0337 colour card.
Scan check: all 9 contact sheets and 12 full-size leaves (`p0001`, `p0006`, `p0007`, `p0008`, `p0009`, `p0020`, `p0040`, `p0098`, `p0162`, `p0211`, `p0256`, `p0331`) plus programmatic pagination & vertical text-extent scan checked 2026-12-22; problems: none.

## Decisions
- Text pages transcribed: `p0006`–`p0331` (326 pages; 19 divisions, 18 reading divisions, 60,097 reading words).
- Drive cache: 8 zip parts (56.7 MB) uploaded to `19C Novels/gentleman-of-leisure-fawcett` (`1dz_cYnaKO85yWAQMFG7fO08CxzhmNgC_`), recorded in `source.json`.
- Cover image: front cloth cover `p0001` (`images/cover.jpg`, 711×1000, carousel `--kind cover`); title-page publisher’s shield device cropped as `images/p0007-1.jpg` (400×393, listed in `ornaments`).
- Chapter openings use an ornate drop initial followed by full capitals (`ONE`, `WAINWRIGHT`, `MR. BINGHAMTON`, etc.), transcribed in full capitals per `notes/lessons.md`.
- Recitation filter fallback: 9 pages (`p0006`, `p0007`, `p0008`, `p0010`, `p0031`, `p0082`, `p0083`, `p0084`, `p0085`) drafted directly by Gemini Pro; remaining 317 pages (`p0009`, `p0011`–`p0030`, `p0032`–`p0081`, `p0086`–`p0331`) routed through `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 7 Pro JSONL correction batches, 0 skipped patches).
- Unjudged Flash markup/`[[cont]]` edits: all 9 inspected on scan crops; 7 false Flash removals restored (`p0008` `B<sc>y</sc>`, `p0115` `<i>young</i>`, `p0218` `<i>are</i>`, `p0266` `<i>are</i>`, and `[[cont]]` on `p0151`, `p0194`, `p0196`); 2 confirmed (`p0205`, `p0222`).
- Confirmed printer’s errors (`[[corr]]`, 16 total, all verified on magnified scan crops): `p0020` (`blonde.`→`blonde,`), `p0049` (`to`→`“to`), `p0059` (`searcely`→`scarcely`), `p0073` (`impatien`→`impatient`), `p0083` (`‘If`→`“If`), `p0096` (`blocks`→`blocks.`), `p0111` (`Mr,`→`Mr.`), `p0147` (`spoke`→`spoke.`, `‘It`→`“It`), `p0178` (`that.`→`that.”`), `p0184` (`this`→`this.`), `p0223` (`no”`→`no.”`), `p0226` (`temptation`→`temptation.`), `p0248` (`society.’`→`society.”`), `p0269` (`solution`→`solution.`), `p0303` (`receptions`→`receptions.`), `p0313` (`thankfulness`→`thankfulness.`). Also restored dropped page-end hyphen `dif-` on `p0268`.
- `worddiff.py` vs `_djvu.txt`: 0 dropped lines/sentences (all 49 flagged spans verified as running headers, woodcut OCR noise, or `_djvu.txt` misalignment on taped `p0053`).
- Rendered HTML preview (`index.html`, `01.html` Title Page, `02.html` Ch. I, `18.html` Ch. XVII) inspected and clean.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct + fallback) | 2026-12-22 | `gemini-4-neon-medium` | 326 (9 direct, 317 `ocr_fallback.py`) | 0 skipped patches; `check-draft` 326/326 complete |
| Second pass (verify) | 2026-12-22 | `gemini-3.8-flash-tiered` | 326 | 64 edits applied (37 word, 17 punct, 10 markup), 0 skipped |
| Blind judge | 2026-12-22 | `gemini-4-neon-medium` | 48 (54 spots) | 50 draft, 3 verified, 1 manual (`p0111` `Mr,`); all report & observe spots checked on zoomed crops |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-22 | `preflight PASS: gentleman-of-leisure-fawcett v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, accents 1, serial-commas 3, catchwords 1 — tools@1915fd425 2026-12-22` | — | `epubcheck` 0/0/0; LibreOffice ODT OK; 60,097 reading words; 16 `[[corr]]` |

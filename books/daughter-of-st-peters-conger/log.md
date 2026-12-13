# A Daughter of St. Peter’s — Janet C. Conger (1889)

IA: `daughterofstpete00cong` (Fisher - University of Toronto; 210 leaves, 500 ppi).
Eligibility: re-checked 2026-12-13 via `ia.py meta daughterofstpete00cong` and `data/queue.json`: original English novel published in 1889 (Montreal: John Lovell & Son, 1 vol.; also issued in New York by J. W. Lovell in 1889); complete 500 ppi scan with `_jp2.zip` (120.5 MB), `_djvu.txt`, and `_scandata.xml`; no free digital reading edition elsewhere; no post-1914 print edition (only 1889 editions and a 1981 CIHM microform record); published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 4 complete (`preflight.py --skip-epubcheck --skip-odt`: 0 to fix, 0 waived; 18 `[[corr]]`; 0 dropped lines) | Next step: Ready for coordinator final preflight (epubcheck + LibreOffice ODT) + HTML check + publish

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (dark green cloth with gilt title `A DAUGHTER OF ST. PETER’S.` and blind-stamped double-rule frame) → `images/cover.jpg` (634×1000)
- `p0002`: front pastedown (University of Toronto Library bookplate)
- `p0003`: front decorative endpaper
- `p0004`: blank front flyleaf
- `p0005`: title page (`A Daughter of St. Peter’s.`, engraved vignette of St. Peter’s Basilica and Piazza San Pietro → `images/p0005-1.jpg` 1000×900, `BY JANET C. CONGER.`, `MONTREAL. / JOHN LOVELL & SON, PRINTERS. / 23 AND 25 ST. NICHOLAS ST.`)
- `p0006`: title verso (Canadian copyright notice, 1889, Ottawa)
- `p0007`: Dedication (`TO THE PEOPLE OF THE DOMINION…`; author’s handwritten presentation inscription at top right excluded from transcription)
- `p0008`: blank verso of Dedication (`[[blank]]`)
- `p0009`: Preface (`PREFACE.`, signed `WINDSOR HOTEL, MONTREAL, Sept. 3rd, 1889.`)
- `p0010`: blank verso of Preface (`[[blank]]`)
- `p0011`–`p0204`: body text, pp. [3]–196 (`printed_page = leaf - 8`, 194 leaves, 30 chapters, `THE END.` on `p0204` / p. 196):
  - Ch. I `p0011` (p. [3]) · Ch. II `p0020` (p. 12) · Ch. III `p0025` (p. 17) · Ch. IV `p0034` (p. 26) · Ch. V `p0044` (p. 36)
  - Ch. VI `p0050` (p. 42) · Ch. VII `p0056` (p. 48) · Ch. VIII `p0064` (p. 56) · Ch. IX `p0072` (p. 64) · Ch. X `p0078` (p. 70)
  - Ch. XI `p0081` (p. 73) · Ch. XII `p0085` (p. 77) · Ch. XIII `p0092` (p. 84) · Ch. XIV `p0097` (p. 89) · Ch. XV `p0101` (p. 93)
  - Ch. XVI `p0107` (p. 99) · Ch. XVII `p0115` (p. 107) · Ch. XVIII `p0118` (p. 110) · Ch. XIX `p0127` (p. 119) · Ch. XX `p0131` (p. 123)
  - Ch. XXI `p0135` (p. 127) · Ch. XXII `p0143` (p. 135) · Ch. XXIII `p0151` (p. 143) · Ch. XXIV `p0156` (p. 148) · Ch. XXV `p0167` (p. 159)
  - Ch. XXVI `p0169` (p. 161) · Ch. XXVII `p0173` (p. 165) · Ch. XXVIII `p0187` (p. 179) · Ch. XXIX `p0189` (p. 181) · Ch. XXX `p0199` (p. 191)
- `p0205`: blank rear flyleaf
- `p0206`–`p0207`: rear decorative endpapers
- `p0208`: back cover
- `p0209`: colour card (`hidden_leaves`)

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), automated pixel-extent & row-intensity corner/height scans across all 194 body leaves (`p0011`–`p0204`), `scandata.xml` pagination check (0 mismatches from p. 4 to p. 196), and 23+ full-size leaves checked 2026-12-13; problems: none (crisp 500 ppi scan, continuous pagination pp. [3]–196, zero missing/duplicated/torn/obscured leaves).

## Decisions
- Title on the Montreal title page (`p0005`) and front cover (`p0001`) is *A Daughter of St. Peter’s* (without the “: A Novel” subtitle found in catalogue records for the New York J. W. Lovell issue).
- `images/cover.jpg` cropped from the full-size colour front cover (`p0001`, gilt title clearly legible); title-page wood engraving of St. Peter’s Basilica cropped to `images/p0005-1.jpg` (`--gray --max 1000`, rendered as a standard illustration on the title page, not an ornament). Both crops visually verified with `view_file`.
- Handwritten presentation inscription at top right of `p0007` (Dedication) excluded from transcription; drop-head title on `p0011` omitted.
- Drive cache uploaded to subfolder `daughter-of-st-peters-conger` (`1WJowt2hWH1hUkyUyrJn2PNE3ezl1RD9Z`), 7 parts (52.1 MB).
- Unjudged Flash inline-markup edits verified on 2× crops: `p0175` (`<i>Elena’s</i>` → `Elena’s`) confirmed roman and kept; `p0203` (`Elena` → `<i>Elena</i>`) confirmed roman and reverted.
- Judge & crop-check findings (all verified on 3× magnified scan crops):
  - Compositor frequently set 1-em dashes as two abutted en-dashes/hyphens (`--`, exact width of solid `—`, contrasting with genuine long solid 2-em dashes `d——d!`, `mean——”`, `if——”`); 16 split-dash `——` edits introduced by Flash/judge on 9 pages (`p0012`, `p0014`, `p0015`, `p0022`, `p0028`, `p0159`, `p0160`, `p0165`, `p0179`) reverted to `—`, preserving all genuine solid 2-em dashes (`——`).
  - `p0098` (`Italy,`) confirmed period `.` (no tail) and reverted; `p0184` (`feel well!”`) confirmed period `.` with foxing speck above it and reverted to `feel well.”`.
  - Chapter openings audited across all 30 chapters: `p0044` (Ch. V) and `p0064` (Ch. VIII) genuinely print lowercase `As` (kept); `p0156` (Ch. XXIV) prints small-caps `H<sc>ow</sc>` (fixed).
- **18 confirmed `[[corr printed|corrected]]` printer’s errors** (every one confirmed on 3× magnified scan crops):
  - `p0014` `could’nt` → `couldn’t` (misplaced apostrophe)
  - `p0018` `family.` → `family,` (period before lowercase `but`)
  - `p0034` `iu` → `in` (turned `n`)
  - `p0035` `sameship` → `same ship` (omitted word space)
  - `p0039` `I` → `“I` (omitted opening quote on continuing speech paragraph)
  - `p0039` `voung` → `young` (wrong sort `v` for `y`)
  - `p0043` `ànd` → `and` (wrong-sort French accented `à`)
  - `p0108` `oI` → `of` (wrong-sort x-height small-cap `I` for `f`)
  - `p0112` `wordly` → `worldly` (dropped `l`)
  - `p0116` `walked.away.` → `walked away.` (period sort set for word space)
  - `p0129` `them.` → `them,` (period before lowercase `then`)
  - `p0129` `vour` → `your` (wrong sort `v` for `y`)
  - `p0169` `Reformation` → `Reformation.` (missing full stop before new sentence `Now`)
  - `p0178` `Eugenio?’` → `Eugenio?”` (single closing quote on double-quoted speech)
  - `p0181` `plusn` → `plush` (wrong sort `n` for `h`)
  - `p0188` `accidents.` → `accidents,` (period before lowercase `always`)
  - `p0193` `pebb!es` → `pebbles` (literal `!` sort set for `l`)
  - `p0199` `wordly` → `worldly` (dropped `l`)
- Preserved verbatim: variant accents (`Trinitâ` `p0026` vs `Trinità` `p0200`), authorial name variants (`Gratiani` `p0203` vs `Grantini` elsewhere; `Danile de Volterra` `p0056`), dialect/malapropisms (`sickoffice`/`sickoffices`, `Fattykin`, `Boneyparte’s`, `’preciate`, `wa’nt`, `warn’t`, etc.), and 19c spellings (`timbre`, `etherialized`, `turretted`, `portier`, `swithering`/`swailing`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, check, cache, crops, batch prep) | 2026-12-13 | main (`st-peters`) | p0000–p0209 (210 leaves; transcribe p0005–p0204) | 200 transcription leaves → 8 draft batches (`batch-01.md`–`batch-08.md`, 25 leaves each) |
| Stage 2 (draft, check, normalize) | 2026-12-13 | Gemini Pro (`pro`) | p0005–p0204 (200 leaves) | 200/200 complete, 0 missing, 0 recitation blocks; `normalize.py` updated 65 files; 8 Flash verify batches prepared |
| Stage 3 (second pass, review, blind judge) | 2026-12-13 | Gemini Flash (`flash`) + Gemini Pro (`pro`) | p0005–p0204 (200 leaves) | 22 Flash corrections applied (0 skipped, 0 length outliers); 2 inline-markup edits crop-checked (`p0175` keep, `p0203` revert); blind Pro judge on 20 spots (15 pages): `{'verified': 18, 'neither': 2}` |
| Stage 4 (crop checks, spot-reads, worddiff, preflight) | 2026-12-13 | main (`st-peters`) | p0005–p0204 (200 leaves) | 16 makeshift `--` dashes reverted to `—`; `p0098`/`p0184`/`p0203` false edits reverted; `p0156` `<sc>` fixed; 18 `[[corr]]` confirmed on 3× crops; `worddiff.py` 0 dropped lines/words (43,874 words); all front matter, chapter openings, footnote, blockquotes, letters, headlines, and verse spot-read; `preflight.py --skip-epubcheck --skip-odt`: 0 to fix, 0 waived |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-13 | `preflight PASS: daughter-of-st-peters-conger v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, accents 2, rare-forms 1, catchwords 3 — tools@33978def2 2026-12-13` | periodic corpus audit | First publication (145th novel); 43,874 words, 18 `[[corr]]`, carousel cover added, HTML preview & engraving verified |

# Almost a Heroine — Elizabeth Sara Sheppard (1860)

IA: `almostheroine00shep` (Boston Public Library; 434 total leaves in `_jp2.zip` / `_scandata.xml`, 432 access leaves excluding color cards `p0000` and `p0433`, 360 ppi).
Eligibility: checked 2026-12-08: complete 1-volume 360 ppi Boston Public Library scan on IA (`_jp2.zip`, `_scandata.xml`, `_djvu.txt`; Boston: Ticknor and Fields, 1860, “Author’s Edition,” stereotyped and printed by H. O. Houghton and Company; first published London: Hurst and Blackett, 1859, 3 vols., as “By the Author of ‘Charles Auchester,’ ‘Counterparts,’ etc., etc.”); original English novel, 1860 (`<= 1913`); not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Celebration of Women Writers, or Online Books Page; no post-1914 non-POD print edition; Elizabeth Sara Sheppard (1830–1862) died over 70 years ago.

## Status
Stage reached: published v1 (108th novel, 2026-12-09) | Next step: none (periodic corpus audit cadence).

## Page map
- `p0000` color card (`hidden`)
- `p0001` plain blind-stamped dark cloth front cover (Ticknor & Fields monogram only, no readable title; omitted)
- `p0002`–`p0010` front pastedown with Boston Public Library bookplate (`p0002`), endpapers, and blank flyleaves (omitted)
- `p0011`–`p0012` Half-title (`ALMOST A HEROINE.`) and blank verso (`reading: false`)
- `p0013`–`p0014` Title page (`M DCCC LX.`, source for `images/cover.jpg`; ignore pencilled “Elizabeth S. Sheppard.” and perforated BPL stamp) and verso (`AUTHOR’S EDITION.` + Riverside, Cambridge / H. O. Houghton and Company imprint; ignore stamped 1900 BPL gift notice)
- `p0015`–`p0413` Body text, Chapters I–XXIII, printed pp. `[1]`–`399` (`leaf = page + 14`), ending cleanly `THE END.` on `p0413`:
  - `p0015` Ch. I (p. `[1]`) · `p0021` Ch. II (p. `[7]`) · `p0034` Ch. III (p. `[20]`) · `p0046` Ch. IV (p. `[32]`) · `p0061` Ch. V (p. `[47]`) · `p0071` Ch. VI (p. `[57]`) · `p0095` Ch. VII (p. `[81]`) · `p0116` Ch. VIII (p. `[102]`) · `p0130` Ch. IX (p. `[116]`) · `p0140` Ch. X (p. `[126]`) · `p0155` Ch. XI (p. `[141]`) · `p0176` Ch. XII (p. `[162]`) · `p0198` Ch. XIII (p. `[184]`) · `p0234` Ch. XIV (p. `[220]`) · `p0258` Ch. XV (p. `[244]`) · `p0274` Ch. XVI (p. `[260]`) · `p0289` Ch. XVII (p. `[275]`) · `p0300` Ch. XVIII (p. `[286]`) · `p0321` Ch. XIX (p. `[307]`) · `p0338` Ch. XX (p. `[324]`) · `p0356` Ch. XXI (p. `[342]`) · `p0372` Ch. XXII (p. `[358]`) · `p0394` Ch. XXIII (p. `[380]`, ends p. `399` on `p0413`)
- `p0414` blank verso of p. 399 (omitted)
- `p0415`–`p0428` separately numbered August 1859 Ticknor & Fields publisher’s catalogue (`A LIST OF BOOKS PUBLISHED BY TICKNOR AND FIELDS.`, pp. `[1]`–`11`, `14`–`16`, lacking its own pp. 12–13; excluded from transcription as a standalone publisher’s catalogue)
- `p0429`–`p0431` rear flyleaves (pencil sketch on `p0429`) and rear endpaper (omitted)
- `p0432` plain blind-stamped rear board (omitted)
- `p0433` rear color card (`hidden`)

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), 17 full-size leaves (`p0001`, `p0011`, `p0013`–`p0015`, `p0021`, `p0071`, `p0115`–`p0116`, `p0160`, `p0220`, `p0257`, `p0320`, `p0372`, `p0413`–`p0415`), `_scandata.xml`, and a Pillow pixel-extent/bounding-box and adjacent-duplicate check across all 434 leaves verified 2026-12-09; problems: none (0 missing pages, 0 duplicates, 0 internal Deletes, 0 torn corners or clipped text; all 25 short-height body leaves verified as chapter openings or chapter endings).

## Decisions
- `images/cover.jpg` (`582 × 1000` px, 39 KB) cropped from full-size colour title page `p0013` (box `0.02,0.01,0.98,0.99`), because front cloth cover `p0001` is plain blind-stamped dark cloth with no readable title. No illustrations or ornaments exist in the volume. Recommend `carousel.py add almost-a-heroine-sheppard --kind title`.
- Excluded the standalone, separately numbered August 1859 Ticknor & Fields publisher’s catalogue (`p0415`–`p0428`, lacking pp. 12–13 in this binding) after the novel’s `THE END.` (`p0413`) and blank verso (`p0414`). Transcription range is `p0011`–`p0413` (403 leaves).
- Working leaves (434 JPEGs + `leaves.json`) cached in Google Drive subfolder `almost-a-heroine-sheppard` (`1wSB6tBBXeeEjIvqpzC81da-JlTGrpSNs`, 12 zip parts, 92.1 MB).
- Preserved American 1860 Ticknor & Fields spellings (`paralyzed`, `honorable`, `recognize`, `labor`), period variants (`patchiouly`, `parodise`, `innoculated`, `unnoticable`, `mothery`, `virtu`), Sheppard’s coinages (`adoress`, `silkly-burnished`, `unfiguresque`), and French/Italian/German terms (`à la Russe`, `tête-à-têtes`, `ancien regime` on `p0298`, `régime` on `p0411`, `moderateur-lamp` on `p0275`). Omitted drop-head `ALMOST A HEROINE.` + rule on `p0015`, running heads, numeric printer’s signatures (`1`, `3*`, etc.), and Boston Public Library pencilled/perforated/stamped markings on `p0013`–`p0014`.
- `keep_hyphens: ["p0016", "p0055", "p0136", "p0174"]` (`cradle-breeding`, `exquisitely-chased`, `caudle-cup`, `over-interested`), matching the book’s consistent hyphenation of `over-` (16×) and `-ly-` (17×) compounds.
- Stage 4 magnified scan-crop verification of all 6 judge spots and all 10 unjudged Flash inline-markup edits yielded:
  - **3 judge overrides:** `p0160` `still——amused` → `still—amused` (broken single em-dash), `p0343` `““Midsummer` → `“Midsummer` (single opening double quote), `p0413` `T<sc>he</sc> E<sc>nd</sc>.` → `THE END.` (all 6 letters equal height). (`p0111` `was not`, `p0227` `indefinite and delicate`, `p0242` printed `nobity` confirmed.)
  - **7 unjudged Flash inline-markup overrides** (restored genuine italics removed by Flash): `p0285` `<i>certain</i>`, `p0294` `<i>seem</i>`, `p0303` `<i>constant</i>`, `p0313` `<i>buried</i>`, `p0392` `<i>body</i>`, `p0393` `<i>felt</i>`, `p0394` `<i>coddle!</i>`. (`p0303` `<i>learned</i>`, `p0360` `<i>not</i>` + `<sc>not</sc>`, `p0374` `<i>now? I</i>` verified correct.)
  - **3 scan-verified transcription/layout fixes:** `p0199` `one. volume` → `one volume` (ink speck), `p0259` `Rossini’s luscious lamentation,` converted from `[[center]]` to `<verse>` (flush-left continuation below), `p0408` `since ——”` → `since——”`.
  - **18 confirmed unmistakable printer’s errors marked `[[corr printed|corrected]]`** (all verified on 2× magnified crops): 8 word/spacing typos (`p0078` `lookng`, `p0125` `request sone`, `p0155` `critticism`, `p0199` `extraordinay`, `p0216` `delared`, `p0242` `nobity`, `p0267` `perquisities`, `p0403` `momont`) and 10 quote-mark errors (`p0101` ×2 missing `“` / stray `”`, `p0150` stray `”`, `p0151` stray `”`, `p0158` stray `”`, `p0190` stray `”`, `p0193` missing `“`, `p0204` missing `“`, `p0273` stray `”`, `p0368` missing `“`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-09 | Gemini Pro | 403 (`p0011`–`p0413`) | 403/403 Pro direct, 0 recitation blocks |
| Second pass | 2026-12-09 | Gemini Flash | 403 | 16 corrections applied (0 skipped) |
| Blind judge | 2026-12-09 | Gemini Pro | 6 (6 spots) | 4 draft, 2 verified |
| Stage 4 checks | 2026-12-09 | Gemini Pro + tools | 403 | 3 judge overrides, 7 Flash italic overrides, 3 transcription/layout fixes, 18 scan-verified `[[corr]]`, 4 `keep_hyphens`; `worddiff.py` 0 dropped words/lines across 138,460 tokens; `preflight.py --skip-epubcheck --skip-odt -v`: `0 to fix, 0 waived` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-09 | `preflight PASS: almost-a-heroine-sheppard v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 4, accents 2, rare-forms 4, serial-commas 4, missing-stop 2, catchwords 1 — tools@b66e7edb 2026-12-09` | Corpus sampled audits (`data/audits.json`) | First publication (108th novel; 24 reading divisions, 135,199 reading words, carousel `--kind title`). |

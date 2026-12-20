# The Adventures of Miss Lucy Watson: A Novel — Anonymous (1768)

IA: `bim_eighteenth-century_the-adventures-of-miss-l_1768` (Internet Archive / British Library Eighteenth-Century Collections; 243 leaves, 800 ppi).
Eligibility: Checked 2026-12-19: original English epistolary novel published anonymously in 1768 (London: Printed for W. Nicoll, at the Paper Mill, No. 51, in St. Paul’s Church Yard). Complete, crisp 800 ppi scan (pp. [1]–227, ending cleanly with `FINIS.` signed `P. Thomas`). No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, A Celebration of Women Writers, or Penn Online Books Page; no post-1914 print edition (only 1768 and Gale ECCO POD scan replicas). Pre-1914 publication satisfies Rule 5.

## Status
Stage reached: Stage 4 complete (`preflight PASS: adventures-of-miss-lucy-watson-anon v1 — 0 to fix, 10 waived; to look at: hyphen-joins 7, accents 2, rare-forms 6, serial-commas 1, lowercase-after-stop 2, catchwords 2 — tools@473fbd32c 2026-12-20`) | Next step: Stage 5 publish (`tools/publish.py`, handled by coordinator).

## Page map
- `p0000`: Half-title (*The Adventures of Miss Lucy Watson.*)
- `p0001`: Blank verso of half-title
- `p0002`: Title page (*The Adventures of Miss Lucy Watson. A Novel. London, Printed for W. Nicoll, at the Paper Mill, No. 51, in St. Paul’s Church Yard. MDCCLXVIII.*)
- `p0003`: Blank verso of title page
- `p0004`–`p0084`: Printed pp. [1]–81 (`page = leaf - 3`; 81 leaves; Letter I opens on `p0004`)
- `p0085`–`p0086`: Duplicate scan of pp. 80–81 (identical to `p0083`–`p0084`; excluded from transcription)
- `p0087`–`p0126`: Printed pp. 82–121 (`page = leaf - 5`; 40 leaves)
- `p0127`–`p0128`: Duplicate scan of pp. 120–121 (identical to `p0125`–`p0126`; excluded from transcription)
- `p0129`–`p0186`: Printed pp. 122–179 (`page = leaf - 7`; 58 leaves)
- `p0187`–`p0188`: Duplicate scan of pp. 178–179 (identical to `p0185`–`p0186`; excluded from transcription)
- `p0189`–`p0202`: Printed pp. 180–193 (`page = leaf - 9`; 14 leaves)
- `p0203`–`p0204`: Duplicate scan of pp. 192–193 (identical to `p0201`–`p0202`; excluded from transcription)
- `p0205`–`p0218`: Printed pp. 194–207 (`page = leaf - 11`; 14 leaves)
- `p0219`–`p0220`: Duplicate scan of pp. 206–207 (identical to `p0217`–`p0218`; excluded from transcription)
- `p0221`–`p0240`: Printed pp. 208–227 (`page = leaf - 13`; 20 leaves; `p0240` ends cleanly with `FINIS.`)
- `p0241`: Blank verso of p. 227 (British Library date stamp `18 JU 70`)
- `p0242`: Blank rear flyleaf

Scan check: All 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), 16 full-size leaves (`p0000`, `p0002`, `p0004`, `p0025`, `p0059`, `p0083`, `p0085`, `p0101`, `p0125`, `p0127`, `p0153`, `p0185`, `p0201`, `p0205`, `p0217`, `p0240`), and a Python pixel-extent height/width scan across all 243 leaves checked 2026-12-19. Problems: none in the text — all 227 printed pages (pp. [1]–227) are present, crisp, unclipped, and continuously paginated once the 5 duplicate-scanned spreads (`p0085`–`p0086`, `p0127`–`p0128`, `p0187`–`p0188`, `p0203`–`p0204`, `p0219`–`p0220`) are excluded. `_scandata.xml` has `addToAccessFormats="true"` on all 243 leaves (`hidden_leaves: []`).

## Decisions
- **Cover image:** Cropped `images/cover.jpg` (570×1000, 59 KB) from full-colour title page `p0002` (no binding/board scan in this IA item). No pictorial ornaments or illustrations (only standard typographic rules and printer's-flower borders on the half-title).
- **18th-century typography:** Uses long `ſ` (normalize to modern `s` per `prompts/_rules.md`, and run `f↔s` rare-word/proper-name sweep before publishing), bottom-right catchwords (omit), printer's signatures (`B`, `B2`, etc.; omit), running heads (`The ADVENTURES of` / `Miss LUCY WATSON.`; omit), and drop initials followed by a full-capital second letter at letter openings (e.g. `IT`, `BY`, `WE`).
- **Duplicate spreads:** Excluded the 5 duplicate-scanned spreads (`p0085`–`p0086`, `p0127`–`p0128`, `p0187`–`p0188`, `p0203`–`p0204`, `p0219`–`p0220`) and blank leaves (`p0001`, `p0003`, `p0241`, `p0242`) from transcription; exact draft range is `p0000,p0002,p0004-p0084,p0087-p0126,p0129-p0186,p0189-p0202,p0205-p0218,p0221-p0240` (229 leaves).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, inspect, Drive cache, cover, draft prep) | 2026-12-19 | — | 243 scanned / 229 to transcribe | 7 zip parts (55.3 MB) uploaded to Drive subfolder `1VAf3dM0d1SE4SIiduAxW97xtQC1hYzXo`; 10 draft batches (`batch-01.md`–`batch-10.md`) prepared |
| Stage 2 (Pro draft, normalize, verify prep) | 2026-12-20 | Gemini Pro | 229/229 | 0 missing, 0 recitation blocks; `normalize.py` updated 200 files; 10 verify batches (`batch-01.md`–`batch-10.md`) prepared |
| Stage 3 (Flash verify + blind Pro judge) | 2026-12-20 | Gemini Flash / Pro | 229/229 | 19 Flash edits applied (0 skipped); 1 unjudged `[[cont]]` removal (`p0238`) verified on scan; 13 spots judged (`verified`: 8, `draft`: 4, `neither`: 1); all 8 `report.txt` spots verified on magnified crops; 4 edits applied to `pages/` (`p0121` chipped `l` -> `will,`, `p0175` `[[corr e|a]]`, `p0191` `[[corr :|.]]`, `p0235` `[[corr Proeeed|Proceed]]`) |
| Stage 4 prep (`worddiff.py`, `f↔s` sweep, `book.json`, `compile_book.py`) | 2026-12-20 | — | 229/229 | `worddiff.py`: 0 dropped lines/sentences (all large flags are the 5 excluded duplicate spreads or long-`ſ` `_djvu.txt` noise); `f↔s` sweep: 0 errors; `compile_book.py`: 39 divisions (half-title, title page, 37 letters I–XXVII & XXIX–XXXVIII) |
| Stage 4 (`preflight.py` + observe crop checks + HTML inspection) | 2026-12-20 | — | 231 page files (229 text + 2 blank versos) | Added `p0001.txt`/`p0003.txt` (`[[blank]]`) and 10 duplicate-spread `leaves` waivers; fixed `p0233` italic-brackets; verified all 11 observe spots on magnified crops and marked 3 more 1768 printer's errors (`p0023` `th ng`→`thing`, `p0161` `youself`→`yourself`, `p0164` `ean`→`can`; 6 total `[[corr]]`); `epubcheck` 0/0/0, LibreOffice ODT OK, `preflight PASS`; inspected rendered `index.html`, `01.html`, `02.html`, `38.html` (49,732 reading words) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-20 | `preflight PASS: adventures-of-miss-lucy-watson-anon v1 — 0 to fix, 10 waived; to look at: hyphen-joins 7, accents 2, rare-forms 6, serial-commas 1, lowercase-after-stop 2, catchwords 2 — tools@473fbd32c 2026-12-20` | — | Ready to publish (49,732 words, 37 letters, 6 `[[corr]]`) |

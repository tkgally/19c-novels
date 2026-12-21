# Marty — John Strange Winter (1903)

IA: `martynovel00wint` (University of California Libraries / CDL; 334 scan leaves, 328 access images, 400 ppi).
Eligibility: re-checked 2026-12-21: Rule 1: complete 400 ppi University of California (CDL) scan on IA with `_jp2.zip` (`martynovel00wint`: 334 leaves, 0 internal `_scandata.xml` Deletes, continuous printed pp. [1]–302 with 0 gaps, 0 missing/duplicated/clipped/torn text pages, ending cleanly with “THE END” on p. 302 followed by F. V. White ads). Rule 2: original English novel published in 1903 (London: F. V. White & Co. Ltd., 5th ed.; by Henrietta Eliza Vaughan Stannard writing as John Strange Winter, 1856–1911). Rule 3: no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, A Celebration of Women Writers, or Penn Online Books Page. Rule 4: no post-1914 trade or scholarly print edition found (only 1903 editions and modern POD scan replicas). Rule 5: published before 1914.

## Status
Stage reached: Stage 4/5 complete — READY TO PUBLISH | Next step: `tools/publish.py marty-winter` and `tools/carousel.py add marty-winter --kind cover`

## Page map
- `p0000`: scan backdrop (`Delete`, `access=false`)
- `p0001`: front cover (navy and crimson cloth with gilt title *MARTY*, facsimile signature *John Strange Winter.*, crossed-flags JSW emblem, and “AUTHOR OF / ‘THE TRUTH-TELLERS’ / ‘A NAME TO CONJURE WITH’ / &c. &c.”)
- `p0002`: UCLA library bookplate (inside front cover)
- `p0003`: blank endpaper
- `p0004`: IA / Microsoft digitization notice
- `p0005`: half-title (*MARTY*, with manuscript author inscription: “To Heather. / in remembrance of / John Strange Winter / Aug. 1903.”)
- `p0006`: blank verso
- `p0007`: title page (*MARTY / A Novel / BY / JOHN STRANGE WINTER / ... / FIFTH EDITION / LONDON / F. V. WHITE & CO. LTD. / 14 BEDFORD STREET, STRAND, W.C. / 1903 / [All Rights Reserved]*)
- `p0008`: blank verso (`[[blank]]`)
- `p0009`: dedication (*To / MY GODCHILD / SHEILA BETTY HUMFREY DEELEY / I AFFECTIONATELY DEDICATE / THE STORY OF / “MARTY”*)
- `p0010`: blank verso (`[[blank]]`)
- `p0011`–`p0012`: printed Contents (pp. vii–viii; Chapters I–XXXVIII; JSON only)
- `p0013`–`p0314`: novel text, printed pp. [1]–302 (38 chapters: Ch. I `p0013` p. [1], Ch. II `p0020` p. 8, Ch. III `p0027` p. 15, Ch. IV `p0035` p. 23, Ch. V `p0043` p. 31, Ch. VI `p0051` p. 39, Ch. VII `p0059` p. 47, Ch. VIII `p0067` p. 55, Ch. IX `p0075` p. 63, Ch. X `p0084` p. 72, Ch. XI `p0092` p. 80, Ch. XII `p0101` p. 89, Ch. XIII `p0109` p. 97, Ch. XIV `p0117` p. 105, Ch. XV `p0125` p. 113, Ch. XVI `p0133` p. 121, Ch. XVII `p0141` p. 129, Ch. XVIII `p0148` p. 136, Ch. XIX `p0156` p. 144, Ch. XX `p0163` p. 151, Ch. XXI `p0171` p. 159, Ch. XXII `p0178` p. 166, Ch. XXIII `p0186` p. 174, Ch. XXIV `p0194` p. 182, Ch. XXV `p0202` p. 190, Ch. XXVI `p0210` p. 198, Ch. XXVII `p0218` p. 206, Ch. XXVIII `p0226` p. 214, Ch. XXIX `p0234` p. 222, Ch. XXX `p0242` p. 230, Ch. XXXI `p0250` p. 238, Ch. XXXII `p0258` p. 246, Ch. XXXIII `p0266` p. 254, Ch. XXXIV `p0274` p. 262, Ch. XXXV `p0282` p. 270, Ch. XXXVI `p0290` p. 278, Ch. XXXVII `p0298` p. 286, Ch. XXXVIII `p0306` p. 294; ends “THE END” and printer colophon “Colston & Coy. Limited, Printers, Edinburgh.” on `p0314` p. 302)
- `p0315`–`p0322`: publisher’s advertisements (8 pp.: List of Works by John Strange Winter, press notices of *A Blaze of Glory*, *Connie the Actress*, *Uncle Charles*, *A Name to Conjure With*, and Sixpenny Edition list)
- `p0323`–`p0325`: blank rear endpapers
- `p0326`–`p0327`: UCLA library date-due slip and barcode
- `p0328`: back cover (F. V. White & Co. monogram)
- `p0329`–`p0333`: scan backdrop, colour cards, white cards (`access=false`)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), PIL pixel-extent/dark-border height scan across all 302 body leaves (`p0013`–`p0314`: 0 dimension/dark-corner anomalies, all 26 short pages are clean chapter-ending pages), and 14 full-size leaves (`p0001`, `p0005`, `p0007`, `p0009`, `p0011`, `p0012`, `p0013`, `p0048`, `p0101`, `p0163`, `p0226`, `p0282`, `p0314`, `p0315`) checked 2026-12-21; problems: none (continuous printed pp. [1]–302, crisp 400 ppi scan, no missing, duplicated, clipped, or torn text pages).

## Decisions
- Page files: `p0007`–`p0314` (308 page files including blank versos `p0008.txt` and `p0010.txt`; 306 transcribed pages: title page `p0007`, dedication `p0009`, printed contents `p0011`–`p0012`, novel body `p0013`–`p0314`).
- Cover image: `images/cover.jpg` (635×1000 px, cropped from full-colour navy-and-crimson cloth front cover `p0001`, visually verified). Carousel kind: `cover`. No interior illustrations or ornaments.
- Omitted repeated drop-head title `MARTY` above `# Chapter I` on `p0013`.
- `keep_hyphens`: `["p0154", "p0244"]` (`brandy-and-soda` at `p0153`→`p0154`; `writing-table` at `p0243`→`p0244`).
- Five scan-verified unmistakable printer’s errors marked `[[corr printed|corrected]]`:
  - `p0048` (p. 36): `yowling”` → `yowling.”` (missing period)
  - `p0079` (p. 67): `approval.` → `approval,` (period printed for comma before lowercase `you`, verified on 2× zoomed crop)
  - `p0160` (p. 148): `overdone.` → `overdone,` (period printed for comma before lowercase `and`, verified on 2× zoomed crop)
  - `p0228` (p. 216): `Now,` → `“Now,` (missing reopening quotation mark after `said Dr Chauncé.`)
  - `p0269` (p. 257): `‘Well,` → `“Well,` (single opening quotation mark paired with closing double quotation mark)
- All remaining preflight `look` items and judge/verify spots verified on scans and kept as printed: `p0108` `“<i>Mother!</i>”` (already italicised in draft), `p0308` `child-like`, `p0038` `pretties`, `p0272` `ricked`, `p0118` interrupted letter reading quotes, `p0104` `but He` / `p0212` `loveth He` (reverential capitals), `p0171`/`p0177` `à`, `p0185` `curé`, and `p0076`→`p0077` prose `mother. | “Mother,”`.
- Spot-read front matter (`p0007`, `p0009`), verse (`p0047`–`p0048`), and letters (`p0118`, `p0156`, `p0308`) against scans.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (prep) | 2026-12-21 | — | 334 leaves (306 to transcribe) | IA fetch, prep, contact sheets + pixel-extent + 14 full-size leaf check, Drive cache (`1tNXnp3Ov_4GTwP-FPz2Y-X6sN9YEhdNH`, 10 parts), cover crop (635×1000), 13 draft batches prepared |
| Stage 2 (draft) | 2026-12-21 | Gemini Pro + `ocr_fallback.py` | 306 (19 direct Pro; 287 fallback across 8 parallel Pro tasks) | Fixed 6 `.corr` find-string mismatches on `p0304`/`p0308`; 287/287 applied, 0 skipped; `check-draft` 306/306; normalized (8 files) |
| Stage 3 (verify + judge) | 2026-12-21 | Gemini Flash + blind Gemini Pro | 306 | Flash verify 306/306, 9 corrections applied, 1 skipped (`p0108` already right); blind Pro judge 8/8 (`verified`: 6, `draft`: 2) |
| Stage 4/5 (spot-reads + preflight) | 2026-12-21 | — | 308 (`p0007`–`p0314`) | Checked all judge/verify/preflight items + front matter/verse/letters on scans & zoomed crops; marked 5 `[[corr]]`; `worddiff.py` 80,365 words (0 dropped lines/words/sentences); rendered HTML checked in `/tmp/novels/marty-winter/html_check`; `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: marty-winter v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 2, accents 2, rare-forms 2, serial-commas 3, missing-stop 2, catchwords 1 — tools@5013c2f6d 2026-12-21` | — | Ready to publish (76,509 reading words, 5 `[[corr]]`, 40 reading divisions) |

# Grace Cassidy; or, The Repealers: A Novel — Marguerite, Countess of Blessington (1833)

IA: `gracecassidyorre01bles` (Vol. I, 336 leaves), `gracecassidyorre02bles` (Vol. II, 370 leaves), `gracecassidyorre03bles` (Vol. III, 342 leaves) — University of Illinois Urbana-Champaign (500 ppi); 1,048 total leaves.
Eligibility: checked 2026-12-06 (see `data/queue.json`): complete 3-volume UIUC scan of London: Richard Bentley, 1833 first edition; original English novel; no free digital reading edition elsewhere; no post-1914 print edition (only POD scan reprints); author died 1849 (>70 years ago).

## Status
Stage reached: Stage 1 complete (scans fetched, prepped, inspected, Drive-cached, cover cropped) | Next step: Stage 2 Pro drafting.

## Page map
- **Volume I (`gracecassidyorre01bles`, offset 0, 336 leaves: `p0000`–`p0335`)**
  - `p0000`: black Delete
  - `p0001`: marbled front board (untitled)
  - `p0002`–`p0006`: pastedown, UIUC bookplate, blank endpapers, handwritten owner flyleaf
  - `p0007`: Title page (`VOL. I.`, London: Richard Bentley, 1833) — used for `images/cover.jpg`
  - `p0008`: blank verso
  - `p0009`–`p0324`: pp. [1]–316, Chapters I–XXIV (ends `END OF THE FIRST VOLUME.` + Samuel Bentley colophon)
  - `p0325`–`p0330`: blank endpapers, back board
  - `p0331`–`p0335`: Delete, colour cards, white cards
- **Volume II (`gracecassidyorre02bles`, offset 1000, 370 leaves: `p1000`–`p1369`)**
  - `p1000`: black Delete
  - `p1001`: marbled front board (untitled)
  - `p1002`–`p1006`: pastedown, UIUC bookplate, endpapers, flyleaf
  - `p1007`: Title page (`VOL. II.`)
  - `p1008`: blank verso
  - `p1009`–`p1189`: pp. [1]–181
  - `p1190`–`p1191`: Delete retakes of pp. 180–181 (uncropped duplicates; excluded from transcription and listed in `hidden_leaves`)
  - `p1192`–`p1358`: pp. 182–348, Chapters I–XXVI (ends `END OF THE SEOND VOLUME.` + Samuel Bentley colophon)
  - `p1359`–`p1364`: blank endpapers, back board
  - `p1365`–`p1369`: Delete, colour cards, white cards
- **Volume III (`gracecassidyorre03bles`, offset 2000, 342 leaves: `p2000`–`p2341`)**
  - `p2000`: black Delete
  - `p2001`: marbled front board (untitled)
  - `p2002`–`p2008`: pastedown, UIUC bookplate, endpapers, flyleaf
  - `p2009`: Title page (`VOL. III.`)
  - `p2010`: blank verso
  - `p2011`–`p2330`: pp. [1]–320, Chapters I–XVII (ends `THE END.` + Samuel Bentley colophon)
  - `p2331`–`p2336`: blank endpapers, back board
  - `p2337`–`p2341`: Delete, colour cards, white cards

Transcribed leaves (`--pages`): `7,9-324,1007,1009-1189,1192-1358,2009,2011-2330` (317 + 349 + 321 = 987 pages).

Scan check: all 27 contact sheets (`sheet-01.jpg`–`sheet-27.jpg`), 13 full-size leaves across all 3 volumes (`p0001`, `p0007`, `p0008`, `p0009`, `p0100`, `p0324`, `p1007`, `p1009`, `p1189`, `p1190`, `p1191`, `p1192`, `p1358`, `p2009`, `p2011`, `p2200`, `p2330`), and a pixel-extent height check across all 1,048 leaves checked 2026-12-07; problems: none (0 dimension outliers; all short-extent pages are genuine chapter endings; `p1190`–`p1191` confirmed uncropped Delete retakes between continuous pp. 181 and 182).

## Decisions
- Cover image (`images/cover.jpg`, 606×1000) cropped from full-colour Vol. I title page (`p0007`, top 3% trimmed to remove cropped-off pencil marks) because the marbled front board (`p0001`) has no title.
- No illustrations or decorative ornaments in the book (plain typographic rules only).
- Multi-volume layout: Vol. I title page opens reading editions; Vol. II (`p1007`) and Vol. III (`p2009`) title pages marked `reading: false` (JSON only); Volumes I–III grouped via `parts` before `p0009`, `p1009`, `p2011`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (scan check, Drive, cover) | 2026-12-07 | Pro | 1,048 | 27 contact sheets + 13 full-size leaves + height scan clean; 21 zip parts cached in Drive (`1YqTYGEsgLXbjO56ccoyoJ60ykHR23P4h`); Vol. I title page `p0007` cropped to `cover.jpg` |
| Stage 2 (draft) | 2026-12-07 | Pro | 987 | 987/987 Pro direct, 0 recitation blocks, 0 fallback pages; normalized |
| Stage 3 (verify) | 2026-12-07 | Flash | 987 | 17 corrections (0 skipped); all unjudged markup/`[[cont]]` edits verified on scans |
| Stage 3 (blind judge) | 2026-12-07 | Pro | 14 | 14 spots on 14 pp (`6` draft / `8` verified) |
| Stage 4 (crops, worddiff, preflight, HTML) | 2026-12-07 | Pro | 990 | `worddiff.py` across all 3 vols (147,980 words) confirmed 0 dropped lines; 13 `[[corr]]` + 2 `[[supplied]]` on `p1272` paper tear; 4 `keep_hyphens`; 72 HTML files verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-07 | `preflight PASS: grace-cassidy-blessington v1 — 0 to fix, 0 waived; to look at: hyphen-joins 18, folios 2, quote-balance 7, accents 25, rare-forms 17, serial-commas 1, missing-stop 2 — tools@05126916 2026-12-07` | Corpus sampled audits (`data/audits.json`) | First publication (85th novel, 3 vols. combined into one digital volume, 71 reading divisions, 142,651 reading words) |

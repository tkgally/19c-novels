# So Near Akin — M. A. Bengough (1891)

IA: `sonearakinnovel00beng` (Vol. I, 318 leaves), `sonearakinnovel00beng_0` (Vol. II, 328 leaves), `sonearakinnovel00beng_1` (Vol. III, 294 leaves) — Harry Ransom Center / University of Texas at Austin (Wolff Collection, 360 ppi; 940 total leaves).
Eligibility: re-checked 2027-01-01; `check_duplicate.py` PASS across 441 published novels (max 0.01%, 13/124375 shared 8-word sequences vs `in-london-town-jenner`).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, `worddiff.py` verified on all 3 volumes) | Next step: Publish (`@publisher`)

## Page map
- **Vol. I** (`sonearakinnovel00beng`, offset 0, `hidden_leaves: [0, 317]`):
  `p0000` colour card · `p0001` front cover (untitled dark green cloth) · `p0002` W. H. Smith label · `p0003` flyleaf signature · `p0004` blank · `p0005` title page (VOL. I.) · `p0006` `[[blank]]` (IA 2025 stamp) · `p0007` Contents of Vol. I (`reading: false`) · `p0008` `[[blank]]` · `p0009`–`p0310` text pp. 1–302 (Chapters I–XI, `END OF VOL. I.` + William Clowes imprint on `p0310`) · `p0311`–`p0315` blank endleaves · `p0316` back cover · `p0317` colour card.
- **Vol. II** (`sonearakinnovel00beng_0`, offset 1000, `hidden_leaves: [0, 327]`):
  `p1000` colour card · `p1001` front cover · `p1002` W. H. Smith label · `p1003` blank · `p1004` IA 2025 stamp · `p1005` title page (VOL. II., `reading: false`) · `p1006` `[[blank]]` · `p1007`–`p1322` text pp. 1–316 (Chapters I–XI, `END OF VOL. II.` + William Clowes imprint on `p1322`) · `p1323`–`p1325` blank endleaves · `p1326` back cover · `p1327` colour card.
- **Vol. III** (`sonearakinnovel00beng_1`, offset 2000, `hidden_leaves: [0, 293]`):
  `p2000` colour card · `p2001` front cover · `p2002` W. H. Smith label · `p2003`–`p2004` blank · `p2005` title page (VOL. III., `reading: false`) · `p2006` `[[blank]]` (IA 2025 stamp) · `p2007` Contents of Vol. III (`reading: false`) · `p2008` `[[blank]]` · `p2009`–`p2287` text pp. 1–279 (Chapters I–XI, `THE END.` + William Clowes imprint on `p2287`) · `p2288`–`p2291` blank endleaves · `p2292` back cover · `p2293` colour card.

Scan check: all 24 contact sheets (`sheet-01.jpg`–`sheet-24.jpg`), full-volume pixel-extent height scan (median 1488 px, 0 short/damaged body leaves), and 15 full-size samples checked 2027-01-01; problems: none.

## Decisions
- Volume numbering verified on actual title pages (`p0005` VOL. I, `p1005` VOL. II, `p2005` VOL. III).
- `images/cover.jpg` uses full-colour Vol. I title page (`p0005`, 623×999 px, JPEG q=75) because the front cover (`p0001`) is plain untitled blind-stamped dark green cloth. Recommended carousel `--kind title`.
- Direct Pro drafting hit 2 consecutive recitation blocks after 15 pages (`p0005`, `p0007`, `p0009`–`p0021`); remaining 887 pages (`p0022`–`p0310`, `p1005`, `p1007`–`p1322`, `p2005`, `p2007`, `p2009`–`p2287`) transcribed via `ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + Gemini Pro JSONL corrections, 0 blocks; 5 skipped warnings inspected and fixed: `p1129`, `p1145`, `p2081`; `p2103`/`p2175` already normalized).
- Omitted all 59 repeated decorative stock printer’s headpieces/tailpieces and Bentley monogram device placeholders uniformly (noted in `notes_on_text` and `omitted_from_reading`).
- Removed redundant drop-head titles (`SO NEAR AKIN.`) above Ch. I of Vols. I–III (`p0009`, `p1007`, `p2009`); set `[[page 1]]` on `p2009`.
- Kept roman parentheses outside `<i>…</i>` on `p0005`, `p1005`, `p2005` per house rule (`(<i>All rights reserved.</i>)`).
- Confirmed `p0309`→`p0310` “what Lady Mary’s expectations had been had dawned upon her” is grammatical English (not a dittography!).
- Marked 4 genuine printed misprints on magnified crops: `p0223` `[[corr qualites|qualities]]`, `p1042` `[[corr fianceé|fiancée]]`, `p1092` `[[corr shaby|shabby]]`, `p1111` `[[corr frighened|frightened]]`.
- Fixed broken-tailed comma on `p2050` (`he. too` → `he, too`) confirmed on magnified crop.
- Added `keep_hyphens`: `["p0027", "p0304", "p1100", "p1295", "p1317", "p2104"]` (`good-bye`, `large-mindedness`, `mulberry-tree`, `go-to-meeting`, `Good-night`, `storm-signal`).
- Unjudged inline markup/cont checks: `p0071` (no `[[cont]]`), `p0075` (no `[[cont]]`), `p1301` (`[[cont]]`), `p0119` (`<i>are!</i>”`), `p0142` (`G<sc>eorge’s</sc>`), `p1158` (roman `you`), `p1298` (roman `ignored`).
- Judge report items verified on crops: `p0007` (removed dot-leader `...`), `p0068` (`come out—because`), `p0173` (`heart-breaking`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2027-01-01 | Gemini Pro | 15 | `p0005`, `p0007`, `p0009`–`p0021`; fast-bailed after 2 recitation blocks |
| Draft (fallback) | 2027-01-02 | Tesseract + Gemini Pro JSONL | 887 | 30 batches, 0 recitation blocks; 5 skipped warnings resolved |
| Verify | 2027-01-02 | Gemini Flash | 902 | 37 batches, 31 corrections applied, 0 skipped, 0 length outliers |
| Judge | 2027-01-02 | Gemini Pro | 5 | 5 spots on 5 pages (`{'draft': 2, 'verified': 3}`); 3 report items checked on crops |
| Worddiff | 2027-01-02 | `worddiff.py` | 902 | Vol. I `djvu=44416 ours=43138 flagged=11`, Vol. II `djvu=47123 ours=45848 flagged=21`, Vol. III `djvu=40756 ours=39599 flagged=9`; 0 dropped lines |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-02 | `preflight PASS: so-near-akin-bengough v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, folios 2, quote-balance 4, accents 1, rare-forms 3, serial-commas 4, catchwords 1 — tools@0df40c89c 2027-01-02` | — | First publication; `epubcheck`: 0/0/0; ODT: OK; Drive `15OQnbXpJkLDY91iGB9FyA99ROcpZHeP7` |

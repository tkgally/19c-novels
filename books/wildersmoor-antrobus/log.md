# Wildersmoor: A Novel — C. L. Antrobus (1895)

IA: `wildersmoornovel00antr` (vol. 1, 276 leaves), `wildersmoornovel00antr_0` (vol. 2, 296 leaves), `wildersmoornovel00antr_1` (vol. 3, 298 leaves) — Harry Ransom Center, University of Texas at Austin (Wolff collection); 870 leaves total.
Eligibility: re-checked 2026-12-31. `check_duplicate.py --ia wildersmoornovel00antr wildersmoornovel00antr_0 wildersmoornovel00antr_1`: PASS (0 matches ≥ 10.0% across 411 published novels; highest: `brandon-tiffany` 0.01%, 8/84286 shared 8-word sequences). Pre-1914 English novel in three volumes (London: Richard Bentley and Son, 1895); complete scans of all three volumes; no free digital reading edition and no post-1914 print edition (per `data/queue.json`).

## Status
Stage reached: Stage 4 complete — `preflight PASS` | Next step: `@publisher` to publish `wildersmoor-antrobus` v1.

## Page map
### Volume I (`p0000`–`p0275`, 276 leaves, `hidden_leaves: [0, 275]`)
- `p0000`: colour card (hidden)
- `p0001`: front cover (deep crimson cloth, blind-stamped `WILDERSMOOR` / `C. L. ANTROBUS`)
- `p0002`–`p0004`: blank endpapers
- `p0005`: half-title (`WILDERSMOOR.`, `VOL. I.`)
- `p0006`: blank verso (`[[blank]]`)
- `p0007`: Vol. I title page (`WILDERSMOOR / A Novel / By C. L. ANTROBUS / ... / LONDON / RICHARD BENTLEY AND SON / 1895`)
- `p0008`: IA digitization stamp (`[[blank]]`)
- `p0009`: dedication (`TO MY COUSIN / ALICE HANSLIP, ...`)
- `p0010`: blank verso (`[[blank]]`)
- `p0011`–`p0270`: text, pp. [1]–260 (Chapters I–XI; ends `END OF VOL. I.`)
  - Ch. I `p0011` · Ch. II `p0032` · Ch. III `p0062` · Ch. IV `p0091` · Ch. V `p0109` · Ch. VI `p0132` · Ch. VII `p0152` · Ch. VIII `p0175` · Ch. IX `p0213` · Ch. X `p0232` · Ch. XI `p0258`
- `p0271`–`p0273`: blank endpapers
- `p0274`: back cover
- `p0275`: colour card (hidden)

### Volume II (`p1000`–`p1295`, 296 leaves, `hidden_leaves: [0, 295]`)
- `p1000`: colour card (hidden)
- `p1001`: front cover
- `p1002`–`p1004`: blank endpapers
- `p1005`: half-title (`WILDERSMOOR. / VOL. II.`)
- `p1006`: IA digitization stamp (`[[blank]]`)
- `p1007`: Vol. II title page
- `p1008`: blank verso (`[[blank]]`)
- `p1009`–`p1290`: text, pp. [1]–282 (Chapters XII–XXV; ends `END OF VOL. II.`)
  - Ch. XII `p1009` · Ch. XIII `p1030` · Ch. XIV `p1057` · Ch. XV `p1080` · Ch. XVI `p1101` · Ch. XVII `p1116` · Ch. XVIII `p1136` · Ch. XIX `p1163` · Ch. XX `p1185` · Ch. XXI `p1206` · Ch. XXII `p1223` · Ch. XXIII `p1240` · Ch. XXIV `p1253` · Ch. XXV `p1268`
- `p1291`–`p1293`: blank endpapers
- `p1294`: back cover
- `p1295`: colour card (hidden)

### Volume III (`p2000`–`p2297`, 298 leaves, `hidden_leaves: [0, 297]`)
- `p2000`: colour card (hidden)
- `p2001`: front cover
- `p2002`–`p2004`: blank endpapers
- `p2005`: half-title (`WILDERSMOOR. / VOL. III.`)
- `p2006`: IA digitization stamp (`[[blank]]`)
- `p2007`: Vol. III title page
- `p2008`: blank verso (`[[blank]]`)
- `p2009`–`p2287`: text, pp. [1]–279 (Chapters XXVI–XLII; ends `THE END.`)
  - Ch. XXVI `p2009` · Ch. XXVII `p2039` · Ch. XXVIII `p2059` · Ch. XXIX `p2074` · Ch. XXX `p2083` · Ch. XXXI `p2091` · Ch. XXXII `p2099` · Ch. XXXIII `p2119` · Ch. XXXIV `p2141` · Ch. XXXV `p2157` · Ch. XXXVI `p2175` · Ch. XXXVII `p2190` · Ch. XXXVIII `p2202` · Ch. XXXIX `p2227` · Ch. XL `p2243` · Ch. XLI `p2264` · Ch. XLII `p2278`
- `p2288`: blank verso
- `p2289`–`p2292`: publisher's advertisements (Bentley's Favourite Novels, Cheap Editions of Standard Works, The Temple Bar Magazine — omitted)
- `p2293`–`p2295`: blank endpapers
- `p2296`: back cover
- `p2297`: colour card (hidden)

Scan check: all 22 contact sheets (`sheet-01.jpg`–`sheet-22.jpg`) and 17 full-size leaves inspected 2026-12-31. Dimension scan across all 870 prepared leaves: w=[1053..1200], h=[1800..1800], 0 outliers. `scandata.xml` page numbering continuous with 0 gaps in all 3 volumes. Problems: none.

## Decisions
- Text leaves drafted: 828 leaves (`p0005,p0007,p0009,p0011-p0270,p1005,p1007,p1009-p1290,p2005,p2007,p2009-p2287`) + 7 internal blank versos/IA stamps (`p0006,p0008,p0010,p1006,p1008,p2006,p2008`) = 835 page files.
- Fallback pages (named in `notes_on_text`): 803 pages (`p0011`–`p0233`, `p0239`, `p0245`, `p0258`–`p0270`, `p1005`–`p1290`, `p2005`–`p2287`) drafted via `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 33 Pro JSONL correction tasks); 25 pages (`p0005`, `p0007`, `p0009`, `p0234`–`p0238`, `p0240`–`p0244`, `p0246`–`p0257`) drafted directly by Pro.
- Cover crop: `images/cover.jpg` from colour `p0001.jpg` (blind-stamped crimson cloth; title readable full-size; note Vol. I title page may be crisper for small carousel thumbnails).
- Ornaments: retained Bentley monogram seal `images/p0007-1.jpg` on Vol. I title page (`p0007`); omitted decorative floral headpieces/tailpieces across chapters (`p0011-1.jpg` and `p0131-1.jpg` removed).
- Confirmed printed typos marked `[[corr]]` (3): `p0066` `youself.`→`yourself.`, `p1069` `“Oh, yes,” I have,”`→`“Oh, yes, I have,”`, `p2133` `servítude`→`servitude`.
- Dialect/rare forms verified on scan and kept unmarked: `waeful` (`p0044`), `cloas` & `elsewheer` (`p1216`), `sool` (`p2011`).
- Unjudged verify edits verified on scans: `p0033`, `p0035`, `p1013`, `p1176`, `p1281`, `p2048` kept; `p0070` `<i>that</i>` restored to roman `that`.
- Drop-head titles `WILDERSMOOR.` removed above `# Chapter I.`, `# Chapter XII.`, `# Chapter XXVI.` (`p0011`, `p1009`, `p2009`).
- `worddiff.py` across all 3 volumes (120k+ words): v1 `djvu=38983 ours=38616 flagged=6`, v2 `djvu=41447 ours=40943 flagged=1`, v3 `djvu=42269 ours=40676 flagged=5` — **0 dropped lines/sentences** (`p0053` checked on scan and present verbatim).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-31 | gemini-pro | 25 | `p0005,p0007,p0009`, 22 from B10; B01/B02/B10 hit recitation blocks |
| Draft (fallback) | 2026-12-31 | tesseract + gemini-pro JSONL | 803 | 33 task files (`task-01`–`task-33`), 0 blocks; 5 skipped-patch warnings (4 already matched normalized text, 1 fixed on `p0066`) |
| Verify | 2026-12-31 | gemini-flash | 828 | 34 batches, 33 corrections applied, 0 skipped, 0 length outliers |
| Judge | 2026-12-31 | gemini-pro (blind) | 11 | 12 spots (`verified`: 10, `draft`: 2); 4 high, 8 medium; all 9 `report.txt` items verified on scans |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-31 | `preflight PASS: wildersmoor-antrobus v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, folios 2, quote-balance 5, accents 1, rare-forms 6, missing-stop 4, catchwords 1 — tools@6666ce719 2026-12-31` | — | `epubcheck` 0/0/0, ODT OK |

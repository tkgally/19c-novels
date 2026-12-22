# Baron Stiegel — Milton H. Stine (1903)

IA: `baronstiegelanov00stin` (The Library of Congress; 342 leaves, 300 ppi).
Eligibility: re-checked 2026-12-22: original English historical novel by Milton Henry Stine (1853–1940), published in 1903 (Philadelphia, Pa.: Lutheran Publication Society; The John Rung Prize Series). Complete 300 ppi Library of Congress scan on IA (`baronstiegelanov00stin`: 342 leaves, `_jp2.zip` present, continuous printed pp. iii–vi, 7–331 ending with `THE END.`). No free digital reading edition elsewhere; no post-1914 non-POD print edition; published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 4 complete (`preflight.py PASS`, `worddiff.py` clean, HTML checked) | Next step: Publication by coordinator (`publish.py`, `carousel.py`)

## Page map
- `p0000`: front cover (plain dark cloth with IA colour card; no readable title)
- `p0001`–`p0003`: marbled endpapers and flyleaf
- `p0004`: blank leaf
- `p0005`: title page (*Baron Stiegel.* / By Rev. M. H. Stine, Ph. D. / The John Rung Prize Series seal / Philadelphia, Pa.: Lutheran Publication Society.)
- `p0006`: copyright verso (*Copyright, 1903, by the Lutheran Publication Society.*, plus Library of Congress stamp)
- `p0007`–`p0008`: Preface (pp. iii–iv)
- `p0009`–`p0010`: Contents (pp. v–vi)
- `p0011`–`p0335`: Novel text, Chapters I–XXVI (printed pp. 7–331, formula `page = leaf - 4`; ends cleanly with `THE END.` on `p0335` / p. 331)
  - Ch. I (`p0011`, p. 7), Ch. II (`p0017`, p. 13), Ch. III (`p0028`, p. 24), Ch. IV (`p0039`, p. 35), Ch. V (`p0045`, p. 41), Ch. VI (`p0054`, p. 50), Ch. VII (`p0061`, p. 57), Ch. VIII (`p0078`, p. 74), Ch. IX (`p0089`, p. 85), Ch. X (`p0103`, p. 99), Ch. XI (`p0111`, p. 107), Ch. XII (`p0122`, p. 118), Ch. XIII (`p0131`, p. 127), Ch. XIV (`p0142`, p. 138), Ch. XV (`p0156`, p. 152), Ch. XVI (`p0166`, p. 162), Ch. XVII (`p0175`, p. 171), Ch. XVIII (`p0186`, p. 182), Ch. XIX (`p0201`, p. 197), Ch. XX (`p0211`, p. 207), Ch. XXI (`p0232`, p. 228), Ch. XXII (`p0248`, p. 244), Ch. XXIII (`p0264`, p. 260), Ch. XXIV (`p0278`, p. 274), Ch. XXV (`p0296`, p. 292), Ch. XXVI (`p0309`, p. 305)
- `p0336`–`p0337`: blank rear leaves
- `p0338`–`p0340`: rear marbled endpapers and LC barcode
- `p0341`: rear cover with IA colour card

Scan check: all 9 contact sheets, 12 full-size leaves (`p0005`, `p0006`, `p0007`, `p0009`, `p0011`, `p0046`, `p0105`, `p0109`, `p0136`, `p0197`, `p0231`, `p0335`), and full pixel-dimension + ink-bbox height scan across all 342 leaves checked 2026-12-22; problems: none (0 missing, 0 duplicated, 0 torn/clipped pages; only 3 short text blocks `p0077`, `p0088`, `p0210` are natural chapter endings).

## Decisions
- Front cover (`p0000`) has no readable title; `images/cover.jpg` cropped from the full-colour title page (`p0005`), and the circular John Rung Prize Series seal cropped as `images/p0005-1.jpg` ornament.
- Transcribed leaves `p0005`–`p0335` (331 leaves; omitting blank/endpaper/cover leaves `p0000`–`p0004` and `p0336`–`p0341`).
- Chapter openings use small caps for the first word (`O<sc>ne</sc>` on `p0011`, etc.), matching the print typography.
- Direct Pro drafting hit the automated recitation filter on Wave 1 (`p0006`–`p0007`, `p0037`–`p0041`, `p0069`–`p0073`); fast-bailed after 2 consecutive blocks per batch and drafted the remaining 318 leaves (`p0006`–`p0032`, `p0037`–`p0060`, `p0069`–`p0335`) via `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + Gemini Pro JSONL corrections against the scans, 0 skipped patches).
- Unjudged Flash markup edits (`review.py`): checked all 6 on scans; restored `[[cont]]` on `p0212`, `p0299`, `p0305` (all flush-left continuations) and reverted hallucinated italics on `p0306` and `p0330`.
- Magnified crop checks (`crop_spot.py`, 19 spots covering all 8 `judge/report.txt` items + all preflight `misprints`, `rare-forms`, `lowercase-after-stop`, and `missing-stop`):
  - Marked 10 confirmed printer’s errors with `[[corr]]`: `p0035` (`aud`→`and`), `p0091` (`Her`→`Herr`), `p0101` (`week`→`week.`), `p0110` (`darket`→`darkest`), `p0191` (`princip!e`→`principle`), `p0209` (`private.`→`private,`), `p0224` (`silvrey`→`silvery`), `p0281` (`aud`→`and`), `p0287` (`wokmen`→`workmen`), `p0291` (`swifty`→`swiftly`).
  - Removed faint grey paper speck falsely read as period on `p0325` (`human. body`→`human body`).
  - Confirmed valid printed forms kept unmarked: `p0029` (`Governor Demmy`), `p0129` (`nested`), `p0219` (`helle`, German), `p0256` (`skilfull`), `p0257` (`1 Tim.`), `p0287` (`1 John`), `p0318` (`seered`), `p0322` (`in`).
  - Removed drop-head title `BARON STIEGEL.` above `# Chapter I.` on `p0011`, removed unnecessary `[[cont]]` at stanza break on `p0292`, and added `"p0177"` (`tree-tops`) to `keep_hyphens`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (IA fetch, prep, scan check, Drive cache, cover/ornament) | 2026-12-22 | Pro | 342 | 9 Drive parts (`18cbF3lXVUSacXK6XVIKU6DUD-VRY-fUI`), 0 scan issues |
| Stage 2 (Draft — direct + `ocr_fallback.py`) | 2026-12-22 | Pro | 331 | 13 direct (`p0005`, `p0033`–`p0036`, `p0061`–`p0068`) + 318 via `ocr_fallback.py` (8 Pro batches, 0 skipped patches) |
| Stage 3 (Second pass) | 2026-12-22 | Flash (`gemini-3.8-flash-tiered`) | 331 | 8 batches; 24 corrections applied, 0 skipped |
| Stage 3 (Blind judge) | 2026-12-22 | Pro | 9 | 9 spots on 9 pages (`draft`: 7, `verified`: 2); all 8 report items + 6 unjudged Flash markup edits checked on scans |
| Stage 4 (Spot crops, `worddiff.py`, `preflight.py`, HTML check) | 2026-12-22 | Pro | 331 | 19 magnified crops, 10 `[[corr]]` marked, `worddiff.py` 0 dropped lines/words (72,889 words), `preflight.py PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-22 | `preflight PASS: baron-stiegel-stine v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, rare-forms 4, serial-commas 4, missing-stop 23, lowercase-after-stop 3 — tools@fef3964ca 2026-12-22` | — | Ready for publication |

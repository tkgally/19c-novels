# Mark Everard: A Romance — Knox Magee (1901)

IA: `markeverardroman00mage` (The Library of Congress; 436 leaves, 300 ppi).
Eligibility: re-checked 2026-12-26: original English historical romance published in 1901 (New York: R. F. Fenno & Company, 1 vol.; Knox Magee, 1877–1926). Complete, crisp 300 ppi Library of Congress scan with continuous printed pages 3–421 (`p0009`–`p0427`). No free digital reading edition and no post-1914 trade/scholarly print edition found (per `data/queue.json`).

## Status
Stage reached: preflight PASS (ready to publish) | Next step: integrator publishes `mark-everard-magee`

## Page map
- `p0000`: colour card
- `p0001`: front cover (plain black library buckram, no title lettering)
- `p0002`–`p0006`: blank endpapers / flyleaves
- `p0007`: title page (`MARK EVERARD / A Romance / By KNOX MAGEE / ... / R. F. FENNO & COMPANY / 1901`) — used for `images/cover.jpg`
- `p0008`: copyright page (LC stamp, `COPYRIGHT, 1901 / BY / R. F. FENNO & COMPANY`, printed running-head note `Mark Everard`)
- `p0009`–`p0427`: novel text, printed pp. 3–421 (23 chapters; offset = leaf − 6)
  - Ch. I: `p0009` (p. 3) · Ch. II: `p0045` (p. 39) · Ch. III: `p0054` (p. 48) · Ch. IV: `p0070` (p. 64) · Ch. V: `p0090` (p. 84) · Ch. VI: `p0100` (p. 94) · Ch. VII: `p0117` (p. 111) · Ch. VIII: `p0138` (p. 132) · Ch. IX: `p0151` (p. 145) · Ch. X: `p0169` (p. 163) · Ch. XI: `p0180` (p. 174) · Ch. XII: `p0200` (p. 194) · Ch. XIII: `p0213` (p. 207) · Ch. XIV: `p0232` (p. 226) · Ch. XV: `p0261` (p. 255) · Ch. XVI: `p0284` (p. 278) · Ch. XVII: `p0300` (p. 294) · Ch. XVIII: `p0318` (p. 312) · Ch. XIX: `p0329` (p. 323) · Ch. XX: `p0344` (p. 338) · Ch. XXI: `p0367` (p. 361) · Ch. XXII: `p0380` (p. 374) · Ch. XXIII: `p0405` (p. 399)
- `p0428`–`p0433`: blank endpapers / flyleaves
- `p0434`: back cover / barcode
- `p0435`: colour card

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`) and full-size sample leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0100`, `p0200`, `p0300`, `p0405`, `p0427`, `p0428`) inspected 2026-12-26; `scandata.xml` verified zero gaps across leaves 9–433. Problems: none.

## Decisions
- Cover image: cropped from `p0007` (title page) because `p0001` is plain black library binding.
- Title page ornament cropped to `images/p0007-1.jpg`.
- No interior illustrations or chapter ornaments.
- Recitation filter hit direct drafting immediately on `p0008`, `p0010`–`p0011`, `p0037`–`p0041` (only 7 pages drafted directly: `p0007`, `p0009`, `p0032`–`p0036`); switched remaining 414 pages to `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 14 Pro JSONL correction batches, 0 blocks).
- Reverted 47 spurious Flash `—`→`——` dash doublings in `verify/batch-06` and reverted false Flash inline italic removal `<i>So</i>` on `p0154`.
- Fixed `# Mark Everard / ## Chapter I.` drop-head on `p0009` to `# Chapter I.`.
- 7 confirmed unmistakable printer’s errors marked `[[corr]]`: `p0124` (`anxions`→`anxious`), `p0178` (`muttered`→`muttered.`), `p0180` (`attemptng`→`attempting`), `p0273` (`door`→`door.`), `p0275` (`cne`→`one`), `p0348` (`servcie`→`service`), `p0356` (`readily`→`readily.`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-26 | `gemini-helium-medium` (Pro) | 7 | `p0007`, `p0009`, `p0032`–`p0036`; bailed after recitation blocks on `p0008`, `p0010`–`p0011`, `p0037`–`p0041` |
| Draft (fallback) | 2026-12-26 | Tesseract + `gemini-helium-medium` (Pro) JSONL | 414 | 14 batches (`fb-01`–`fb-14`), 0 blocks, 3 skipped quote-direction patches fixed manually; `[[poem]]` normalized to `<verse>` on `p0425`/`p0427` |
| Verify (2nd pass) | 2026-12-26 | `gemini-3.8-flash-tiered` (Flash) | 421 | 17 batches, 96 patches applied after removing 47 spurious 1-em→2-em dash doublings, 0 skipped |
| Judge (blind) | 2026-12-26 | `gemini-helium-medium` (Pro) | 12 | 13 spots (`draft`: 6, `verified`: 7); all flagged spots checked on scan images |
| `worddiff.py` | 2026-12-26 | — | 421 | `djvu=99913 ours=97860 flagged=4` (0 dropped lines/sentences; flags are LC stamp & blank endpaper OCR noise) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-27 | `preflight PASS: mark-everard-magee v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 12, rare-forms 1, serial-commas 1, catchwords 3 — tools@6f775b182 2026-12-27` | — | First publication ready (`epubcheck` 0/0/0, `odt: ok`) |

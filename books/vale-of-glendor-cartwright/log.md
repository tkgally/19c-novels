# The Vale of Glendor; or, Memoirs of Emily Westbrook — Mrs. H. Cartwright (1785)

IA: `valeofglendororm01west` (Vol. I, 256 prepared leaves) and `valeofglendororm02west` (Vol. II, 240 prepared leaves) — University of Illinois Urbana-Champaign, 400 ppi (496 leaves total).
Eligibility: re-checked 2026-12-03: original English novel published anonymously in 1785 (London: Printed for F. Noble, near Middle Row, Holborn, 2 vols.; attributed to Mrs. H. Cartwright, fl. 1776–1787). Complete UIUC scans on IA (`_jp2.zip` present for both). Not in Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, Penn Online Books Page, Celebration of Women Writers, or Chawton House. Open Library and Google Search show only the 1785 edition and POD scan reprints.

## Status
Stage reached: Stage 5 (preflight PASS, blind audit 29/29 = 100%, 0 real errors, HTML preview checked) | Next step: Publish

## Page map
- **Volume I (`p0000`–`p0255`):** `p0000`–`p0004` platen/pastedown/bookplate/IA notice/flyleaf · `p0005`–`p0006` half-title & blank verso · `p0007`–`p0008` Vol. I title page & blank verso · `p0009`–`p0225` body pp. `[1]`–`217` (headpiece `p0009-1`) · `p0226`–`p0227` hand-obscured `Delete` duplicate retakes of pp. 216–217 (cleanly scanned on `p0224`–`p0225`; omitted) · `p0228`–`p0246` body pp. `218`–`236` (`E<sc>nd</sc> of the F<sc>irst</sc> V<sc>olume</sc>.` + 4-item `# Errata.`) · `p0247`–`p0255` rear blanks/pastedown/platen/colour cards.
- **Volume II (`p1000`–`p1239`):** `p1000`–`p1004` platen/pastedown/bookplate/IA notice/flyleaf · `p1005`–`p1006` Vol. II title page & blank verso · `p1007`–`p1010` `TO THE READER.` (`[v]`–`( vii )`) & blank verso (misbound in Vol. II; restored to follow Vol. I title page via `leaf_order`) · `p1011`–`p1229` body pp. `[1]`–`219` (headpiece `p1011-1`; `FINIS.`) · `p1230` F. Noble advertisement leaf · `p1231`–`p1239` rear blanks/pastedown/platen/colour cards.
Scan check: all 13 contact sheets (`sheet-01.jpg`–`sheet-13.jpg`) and 39 full-size leaves checked 2026-12-03; problems: none (once `Delete` duplicates `p0226`–`p0227` are omitted).

## Decisions
- Transcribing `p0005`–`p0225`, `p0228`–`p0246`, and `p1005`–`p1230` (466 leaves).
- Long `ſ` → `s`; catchwords and signatures omitted; running left-margin quotes modernized; misbound Vol. I preface (`p1007`–`p1010`, pp. `[v]`–`vii`) restored after Vol. I title page via `leaf_order`; Vol. I `ERRATA.` on `p0246` split into a JSON-only division; 22 verified printer’s errors (4 from the Vol. I errata + 18 additional typos/missing quotes) marked `[[corr]]`.
- Cover image: Vol. I title page (`p0007`) cropped as `images/cover.jpg`; Vol. I & II printer's-flower headpieces cropped in greyscale as `images/p0009-1.jpg` and `images/p1011-1.jpg`; all 3 visually verified (`view_file`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-03 | Gemini Pro | 466/466 | 19 batches; 0 recitation blocks; `normalize.py` changed 141 files |
| Verify | 2026-12-03 | Gemini Flash | 466/466 | 19 batches; 9 corrections applied, 0 skipped; 1 `[[cont]]` removal (`p0099`) confirmed indented on scan |
| Judge | 2026-12-03 | Gemini Pro | 6 spots / 6 pp | Blind A/B judge confirmed 6/6 verified readings (`p0016`, `p0152`, `p0201`, `p0236`, `p0246`, `p1007`) |
| Editorial & diff | 2026-12-03 | Main | 466 | `worddiff.py` across 53,465 words (`0` dropped lines); long-`ſ` `f↔s` sweep; 3× crops verified 22 `[[corr]]` marks (4 Vol. I errata + 18 typos/quotes); HTML preview checked |
| Audit | 2026-12-03 | Gemini Pro | 6 pp (`--min-chars 450`) | Blind planted-error audit (`p0023`, `p0074`, `p0085`, `p0212`, `p1083`, `p1144`): `29/29` (`100%`), `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-03 | `preflight PASS: vale-of-glendor-cartwright v1 — 0 to fix, 0 waived; to look at: hyphen-joins 15, folios 1, quote-balance 3, accents 1, rare-forms 5, serial-commas 2 — tools@18db1c84 2026-12-03` | 6 pages (`p0023`, `p0074`, `p0085`, `p0212`, `p1083`, `p1144`), recall `29/29` (`100%`), `0` real errors | First publication (38th published novel; 1785 2-volume novel combined; misbound Vol. I preface restored via `leaf_order`) |
| 2 | 2026-12-06 | `preflight PASS: vale-of-glendor-cartwright v2 — 0 to fix, 0 waived; to look at: hyphen-joins 15, folios 1, quote-balance 3, accents 1, rare-forms 2, serial-commas 2 — tools@91d8c5d5 2026-12-06` | Quality audit #1 (`data/audits.json`) | Quality audit #1 (`audit-001`): marked printed wrong-sort `[[corr fake|sake]]!` on `p0084`. |

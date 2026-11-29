# Loyal Traitors: A Story of Friendship for the Filipinos — Raymond L. Bridgman (1903)

IA: `loyaltraitorssto00bridrich` (University of California Libraries / CDL, digitized 2007; 332 leaves, numbered `p0001`–`p0333` with no `p0000` or `p0329` in the jp2 archive; no scandata file).
Eligibility: re-checked 2026-11-28 via web search: only the 1903 Boston edition and modern POD/facsimile reprints (Gyan Books / Facsimile Publisher 2019, Creative Media Partners); no free digital reading edition elsewhere; no post-1914 trade or scholarly print edition; published before 1914 (Rule 5 met; Raymond Landon Bridgman, 1848–1925). Queue-row checks of 2026-11-27 (PG, Standard Ebooks, Wikisource, Faded Page, Online Books Page, Open Library) stand.

## Status
Stage reached: published v1 (2026-11-29). | Next step: none.

## Page map
`p0001` front cover (title readable; used for `images/cover.jpg`) · `p0002` UC Library bookplate · `p0003`–`p0007` flyleaves · `p0008` IA notice · `p0009` half-title · `p0010` blank · `p0011` title page · `p0012` copyright 1903 · `p0013` Rizal verse epigraph [3] · `p0014` Mabini prose epigraph [4] · `p0015`–`p0017` Contents [5]–7 · `p0018` Lecky and Whittier epigraphs [8] · `p0019`–`p0320` body pp. [9]–310 (Chapters I–XXX; no “The End”) · `p0321`–`p0327` rear blanks, checkout slip, barcode · `p0328` back cover · `p0330`–`p0331` colour cards · `p0332`–`p0333` blank padding.
Leaf = printed page + 10 throughout the body.
Scan check: all 9 contact sheets and 12+ full-size leaves checked 2026-11-28 (Pro subagent); problems: none (no missing, duplicated, clipped, or blurred leaves; no plates; head-pieces on `p0015` and `p0019`, fleuron on title page; two-page footnote `p0307`–`p0308`).

## Decisions
- Front cover (`p0001`, gilt flags and wreath) has a clearly readable title and is used as `images/cover.jpg`.
- Leaves outside `p0009`–`p0320` are not transcribed.
- **Recitation filter and draft models (Tom, 2026-11-28).** Gemini Pro drafting was blocked on about a third of pages, and three Pro batches stalled in empty platform retries. On Tom’s instruction, a 7-page Flash test (`p0102`–`p0108`) passed with no blocks. Flash then drafted the pages Pro had refused or not reached, and was blocked on 38 of those too. Those 38 pages went to `ocr_fallback.py`: Tesseract plus Pro JSONL corrections against the scan. They are listed in `draft/fallback.json`: `p0036`, `p0037`, `p0069`, `p0074`, `p0075`, `p0097`, `p0101`, `p0112`, `p0114`–`p0116`, `p0118`, `p0120`, `p0125`, `p0127`, `p0130`–`p0133`, `p0148`, `p0172`, `p0189`, `p0193`, `p0196`, `p0197`, `p0200`, `p0203`, `p0207`, `p0211`, `p0215`, `p0217`, `p0221`, `p0223`, `p0228`, `p0230`, `p0286`, `p0292`, `p0294`. Final draft sources: 210 Pro pages, 64 Flash pages (`verify/pro_verified.json`), and 38 fallback pages. Second pass: Pro on the 64 Flash pages; Flash on the rest. No page has the same model as writer and sole checker.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Scan inspection | 2026-11-28 | Gemini Pro subagent | 332 leaves | no problems |
| Draft | 2026-11-28 | Gemini Pro (13 batches + 1 test) | 210 written | many recitation blocks; 3 batches stalled |
| Draft | 2026-11-28 | Gemini Flash (1 test + 14 batches) | 64 written | 38 blocked |
| OCR fallback | 2026-11-28 | Tesseract + Gemini Pro (4 subagents) | 38 | 0 blocked; 0 skipped patches |
| Second pass | 2026-11-28 | Pro (6 batches) on Flash pages; Flash (18 batches) on others | 312 | 46 corrections applied, 0 skipped; review.py 25 spots on 23 pages |
| Blind judge | 2026-11-28 | Gemini Pro | 25 spots | draft 7, verified 14, neither 4 |
| Crop spot-reads | 2026-11-28 | Gemini Pro | 9 crops | judge wrong on p0164 (printed “darkess”, now `[[corr]]`) |
| IA OCR word diff + crops | 2026-11-28 | main session (Claude) + scan crops | all | 2 real errors both passes missed: p0253 missing “that,”; p0226 “pronunciamiento” normalized (printed “pronunciamento”); also p0097 doubled “the”, p0138 “stubbornnesss”, p0257 stray quote marked `[[corr]]` |
| Chapter openings | 2026-11-28 | main session | 30 | drop initial + full capitals as printed (contact sheet); missing ornaments on p0044, p0052 added |
| Blind audit | 2026-11-28 | Gemini Pro (3 auditors) | 9 (p0115, p0152, p0172, p0188, p0201, p0242, p0254, p0286, p0293; 3 fallback, 1 Flash) | 42/45 planted found; 0 candidates; 0 real errors |
| Preflight | 2026-11-29 | — | — | PASS — tools@27b59f1 2026-11-29; look items checked |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-11-29 | preflight PASS: loyal-traitors-bridgman v1 — tools@27b59f1 2026-11-29 | 42/45, 0 real errors | first publication |

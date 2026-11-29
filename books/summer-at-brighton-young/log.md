# A Summer at Brighton: A Modern Novel — Mary Julia Young (1807)

IA: `summeratbrighton01youn` (Vol. I, 278 prepared leaves), `summeratbrighton02youn` (Vol. II, 280 prepared leaves), `summeratbrighton03youn` (Vol. III, 264 prepared leaves) (University of Illinois Urbana-Champaign; 822 prepared leaves total; 500 ppi).
Eligibility: re-checked 2026-11-28: qualifies under all five rules (1807 English novel by Mary Julia Young, first edition in 3 vols., published anonymously; no digital reading edition in PG, Standard Ebooks, Wikisource, Faded Page, or Celebration of Women Writers; no post-1914 non-POD print edition; complete 500 ppi UIUC scans with `_jp2.zip`).

## Status
Stage reached: Published v1 (`books/summer-at-brighton-young`) | Next step: complete

## Page map
- **Volume I (`p0000`–`p0277`):** `p0000` cover (plain black library binding) · `p0001`–`p0006` marbled endpapers, flyleaves, IA sheet, blank · `p0007` Vol. I title page (used for `cover.jpg`) · `p0008` blank verso · `p0009`–`p0231` text pp. [1]–223 (Ch. I–XI) · `p0232`–`p0233` excluded (blurry finger-obscured duplicate camera captures of pp. 222–223; clean captures on `p0230`–`p0231`, prose continuous `p0231`→`p0234`) · `p0234`–`p0266` text pp. 224–256 (`END OF THE FIRST VOLUME.`) · `p0267`–`p0277` blank endleaves, barcode, colour cards, back cover.
- **Volume II (`p1000`–`p1279`):** `p1000`–`p1006` cover, endpapers, flyleaves, IA sheet, blank · `p1007` Vol. II title page (JSON only) · `p1008` blank verso · `p1009`–`p1049` text pp. [1]–41 · `p1050`–`p1051` excluded (blurry finger-obscured duplicate camera captures of pp. 42–43; clean captures on `p1052`–`p1053`, prose continuous `p1049`→`p1052`) · `p1052`–`p1267` text pp. 42–257 (`END OF THE SECOND VOLUME.`) · `p1268`–`p1279` blank endleaves, barcode, colour cards, back cover.
- **Volume III (`p2000`–`p2263`):** `p2000`–`p2004` cover, endpapers, circulation slip, IA sheet · `p2005` Vol. III title page (JSON only) · `p2006` blank verso · `p2007`–`p2252` text pp. [1]–246 (`THE END.`) · `p2253`–`p2263` blank endleaves, barcode, colour cards, back cover.
- **Transcribed leaves:** 762 text leaves + 3 blank title-page versos (`p0008`, `p1008`, `p2006`) = 765 page files.
- Scan check: all 21 contact sheets and 47 full-size leaves inspected 2026-11-28 by Gemini Pro subagent; problems: none (4 blurry duplicate camera shots excluded with verified prose continuity across them; no illustrations or woodcut ornaments).

## Decisions
- Cover image uses Volume I’s title page (`p0007`) because the library bindings (`p0000`, `p1000`, `p2000`) are plain black with no title.
- IA metadata carries the 1808 four-volume catalog title, but the scanned volumes themselves are the complete 1807 first edition in three volumes (`IN THREE VOLUMES`, ending `THE END.` on Vol. III p. 246).
- Catchword boundary scan across all 762 pages + Pro visual inspection caught and removed 26 accidentally kept bottom-right catchwords (16 in Batch 6 plus 10 overturned by the blind judge because catchwords appear at the foot of the scan), restored shifted page-boundary line `p1216`/`p1217`, removed 8 spurious `[[cont]]` marks between complete 4-line stanzas (`p2132`–`p2137`, `p2164`, `p2181`), and verified 40 printer’s errors (`[[corr]]`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-11-28 | Gemini Pro (`pro`) | 762 | 31 batches of 25 pp.; 0 recitation blocks; `check-draft` 762/762; normalized (`222` files changed) |
| Verify | 2026-11-28 | Gemini Flash (`flash`) | 762 | 31 batches; 51 corrections applied, 0 skipped; 3 `[[cont]]` changes all confirmed on scans |
| Judge | 2026-11-28 | Gemini Pro (`pro`) | 35 (41 spots) | `20` draft / `21` verified; visual scan inspection overturned 16 draft picks (catchwords, `p1216`/`p1217` boundary, `p1239` `obserservations`, `p2005`/`p2110` small caps, `p2136` running verse quotes) |
| Spot-reads & diff | 2026-11-28 | Gemini Pro (`pro`) | 75+ pages | Full `_djvu.txt` word-stream diff (0 dropped lines); catchword boundary scan; all preflight observe lists verified on scans; 40 `[[corr]]` marks |
| Audit | 2026-11-28 | Gemini Pro (`pro`) | 6 | `--min-chars 500` (`p0018`, `p1014`, `p1191`, `p1215`, `p2042`, `p2177`); `29/29` planted-error recall (`100%`), `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-11-28 | `preflight PASS: summer-at-brighton-young v1 — 0 to fix, 0 waived; to look at: hyphen-joins 13, folios 2, quote-balance 8, verse-joins 1, accents 2, rare-forms 4, serial-commas 4, lowercase-after-stop 1 — tools@c3b4149 2026-11-29` | 6 pp, `29/29` (`100%`), `0` real errors | First publication (3 vols. combined into 1; 34 reading divisions; 40 `[[corr]]` marks; carousel title thumbnail added) |

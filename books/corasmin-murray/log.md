# Corasmin; or, The Minister: A Romance — Hugh Murray (1814)

IA: `corasminorminist01murr`, `corasminorminist02murr`, `corasminorminist03murr` (University of Illinois Urbana-Champaign; 296 + 268 + 298 = 862 leaves, 500 ppi; London: Printed for Longman, Hurst, Rees, Orme, and Brown, 1814; Walker and Greig, Printers, Edinburgh).
Eligibility: re-checked 2026-12-03: original English epistolary romance published anonymously (“By the Author of The Swiss Emigrants”), attributed to Hugh Murray (1779–1846); complete 500 ppi UIUC scans of all 3 volumes with `_jp2.zip`; not in PG, Standard Ebooks, Wikisource, Faded Page, OBP, Chawton House, or Roy Glashan; Open Library and web search show only 1814 Longman and modern POD replicas.

## Status
Stage reached: Published v1 (`books/corasmin-murray/`) | Next step: none.

## Page map
- **Vol. I (`corasminorminist01murr`, `p0000`–`p0295`):** `p0000` black (`Delete`) · `p0001` untitled marbled board · `p0002`–`p0006` bookplates & blank flyleaves · `p0007`–`p0008` half-title + blank verso · `p0009`–`p0010` Vol. I title page (`images/cover.jpg`) + verso printer imprint · `p0011`–`p0014` `ADVERTISEMENT.` pp. `[i]`–`iii` + blank verso · `p0015`–`p0283` body pp. `[1]`–`269` (`END OF VOLUME FIRST.`) · `p0284`–`p0295` blanks & cards.
- **Vol. II (`corasminorminist02murr`, `p1000`–`p1267`):** `p1000` black (`Delete`) · `p1001`–`p1006` marbled board, bookplates & blank flyleaves · `p1007`–`p1008` half-title + blank verso · `p1009`–`p1010` Vol. II title page + verso imprint · `p1011`–`p1191` body pp. `[1]`–`181` · `p1192`–`p1193` rejected hand-obscured duplicate scans of pp. `180`–`181` (`Delete`, omitted) · `p1194`–`p1255` body pp. `182`–`243` (`END OF VOLUME SECOND.`) · `p1256`–`p1267` blanks & cards.
- **Vol. III (`corasminorminist03murr`, `p2000`–`p2297`):** `p2000` black (`Delete`) · `p2001`–`p2006` marbled board, bookplates & blank flyleaves · `p2007`–`p2008` half-title + blank verso · `p2009`–`p2010` Vol. III title page + verso imprint · `p2011`–`p2285` body pp. `[1]`–`275` (`FINIS.`) · `p2286`–`p2297` blanks & cards.
Scan check: all 22 contact sheets (`sheet-01.jpg`–`sheet-22.jpg`), 49 full-size leaves across all 3 volumes, and all three `*_scandata.xml` files checked 2026-12-03; problems: none (`p1192`–`p1193` confirmed as rejected duplicate scans of clean pp. `180`–`181` on `p1190`–`p1191`, omitted; pencil call numbers ignored).

## Decisions
- Untitled marbled boards -> Vol. I title page `p0009` used for `images/cover.jpg`.
- Transcribe `p0007`–`p0283`, `p1007`–`p1191`, `p1194`–`p1255`, `p2007`–`p2285` (`803` leaves incl. 4 blank front-matter versos).
- Epistolary structure: unnumbered letters headed `# Corasmin <i>to</i> Altuno.` / `# <i>From the Same to the Same.</i>` (all-italic where printed wholly italic; typed in title case, omitting the drop-head `CORASMIN, OR THE MINISTER.` on `p0015`/`p1011`/`p2011` and omitting short plain horizontal rules between letters).
- Modern round `s`, no catchwords, no footnotes, no illustrations or ornaments; no `keep_hyphens` needed.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Scan check | 2026-12-03 | Gemini Pro | 862 leaves (22 sheets + 49 full) | All 3 vols verified in order; `p1192`–`p1193` duplicate retakes omitted; `803` leaves to transcribe |
| Draft | 2026-12-03 | Gemini Pro | 765 direct + 38 `ocr_fallback.py` (`p0011`–`p0036`, `p2011`–`p2022`) | 0 skipped fallback patches; normalized clean (`803/803`) |
| Verify | 2026-12-03 | Gemini Flash | 803 (`21` batches) | 11 corrections applied (`2` markup, `5` words, `4` punctuation), `0` skipped, `0` `[[cont]]` diffs; restored omitted bottom line `p0073` and page-boundary shift `p0189`/`p0190` |
| Judge | 2026-12-03 | Gemini Pro (blind) | 9 spots on 9 pp | `3` draft / `6` verified (`3` flagged in `report.txt`) |
| Spot checks & worddiff | 2026-12-03 | Gemini Pro | `worddiff.py` across 3 vols (`103,150` words) + 40+ magnified crops | `0` dropped lines; overturned 2 judge picks (`p0029` `also an`, `p2180` `received.`); harmonized `p0009` roman `OR,` & `p2009` `<sc>` imprint; fixed `p2215` broken-sort `my` & `p1114` `M<sc>y</sc>`; `8` `[[corr]]` marks (`quote-balance`: `0`, `catchwords`: `0`) |
| Blind audit | 2026-12-03 | Gemini Pro (blind) | 8 pp (`--min-chars 450`, incl. both fallback spans `p0025`, `p2015`: `p0025`, `p0120`, `p0133`, `p0217`, `p0267`, `p1212`, `p2015`, `p2253`) | `37/38` (`97%`) planted-error recall, `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-03 | `preflight PASS: corasmin-murray v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, folios 2, rare-forms 1, serial-commas 4 — tools@9228a3df 2026-12-03` | `37/38` (`97%`), `0` real errors | First publication (35th novel on site; first 1810s novel) |

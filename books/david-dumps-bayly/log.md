# David Dumps; or, The Budget of Blunders — Thomas Haynes Bayly (1838)

IA: `daviddumpsorbudg00bayl` (University of California Libraries / UCLA SRLF; 220 leaves, 400 ppi).
Eligibility: English comic novel (1838, Philadelphia: E. L. Carey and A. Hart), complete readable IA `_jp2.zip` scan.

## Status
Stage reached: Published v1 (2026-12-07) | Next step: —

## Page map
- `p0000`: hidden delete leaf (inside front board)
- `p0001`: front cover (UCLA library buckram, call number & barcode, no printed title)
- `p0002`: UCLA library bookplate
- `p0003`: blank endpaper
- `p0004`: Internet Archive digitization notice
- `p0005`: Title page (`DAVID DUMPS; / OR, / THE BUDGET OF BLUNDERS. / A TALE. / BY / THOMAS HAYNES BAYLY. / IN ONE VOLUME. / PHILADELPHIA: / E. L. CAREY AND A. HART. / 1838.`)
- `p0006`: blank verso of title page
- `p0007`–`p0208`: Novel body (pp. [3]–204; strictly continuous pagination `p0008` = p. 4 through `p0208` = p. 204):
  - Ch. I `p0007` (p. [3]) · Ch. II `p0015` (p. 11) · Ch. III `p0021` (p. 17) · Ch. IV `p0026` (p. 22) · Ch. V `p0029` (p. 25) · Ch. VI `p0031` (p. 27) · Ch. VII `p0039` (p. 35) · Ch. VIII `p0044` (p. 40) · Ch. IX `p0048` (p. 44) · Ch. X `p0051` (p. 47) · Ch. XI `p0055` (p. 51) · Ch. XII `p0059` (p. 55) · Ch. XIII `p0066` (p. 62) · Ch. XIV `p0078` (p. 74) · Ch. XV `p0086` (p. 82) · Ch. XVI `p0108` (p. 104) · Ch. XVII `p0119` (p. 115) · Ch. XVIII `p0125` (p. 121, mid-page) · Ch. XIX `p0133` (p. 129, mid-page) · Ch. XX `p0152` (p. 148, mid-page) · Ch. XXI `p0160` (p. 156, mid-page) · Ch. XXII `p0174` (p. 170, misprinted `CHAPTER XXI.`) · Ch. XXIII `p0185` (p. 181, mid-page) · Ch. XXIV `p0192` (p. 188, mid-page) · Ch. XXV `p0197` (p. 193, mid-page) · Conclusion `p0205` (p. 201, mid-page) · `THE END.` `p0208` (p. 204).
- `p0209`–`p0211`: blank endpapers
- `p0212`–`p0213`: UCLA due-date slip and back barcode/pocket
- `p0214`: back cover
- `p0215`–`p0219`: hidden delete leaf, colour cards, and white cards (`hidden_leaves: [0, 215, 216, 217, 218, 219]`).

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), 24 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0008`, `p0015`, `p0049`, `p0058`, `p0068`, `p0070`, `p0086`, `p0089`, `p0126`, `p0158`, `p0160`, `p0174`, `p0185`, `p0188`, `p0192`, `p0196`, `p0197`, `p0198`, `p0205`, `p0208`), `scandata.xml` pagination continuity (`p0008`–`p0208` = pp. 4–204 with 0 mismatches), and a full-volume pixel-extent/ink-height/corner-darkness/duplicate scan completed 2026-12-07; problems: none (minor crease on `p0008` and faint margin smudge on `p0049` leave every letter completely readable; zero torn corners, zero missing or duplicated leaves).

## Decisions
- `images/cover.jpg`: cropped from full-size colour title page `p0005` (`526×1000`, JPEG q75) because the library rebinding front cover (`p0001`) has no printed title. No plates, illustrations, or ornaments in the volume.
- Drive cache folder `david-dumps-bayly`: `1c--irjSu5zDLI5N0ufpxBUttsP2hlSlM` (6 zip parts, 46.0 MB, all IDs verified exact against `gdrive readonly ls`).
- `keep_hyphens`: `["p0020", "p0068"]` (`whitey-brown`, `twang-lango-dillo`).
- Stage 4 crop inspections (all 9 judged spots + 1 unjudged `[[cont]]` + 3 unjudged inline markup edits + all preflight observe items + full-book unknown-word sweep, all verified on 2.5× zoomed scan crops):
  - **3 judge overturns:** `p0142` (`!”` → `!’`, single closing quote printed), `p0156` (`niglitcap` → `nightcap`, broken-shouldered `h` rather than `li`), `p0208` (`T<sc>he</sc> E<sc>nd</sc>.` → `THE END.`, uniform all-caps).
  - **2 unjudged Flash errors reverted:** `p0093` (`<i>What</i>` → `What`, roman on scan), `p0207` (restored `[[cont]]` — flush-left paragraph continuation from `p0206`). Verified Flash right on `p0060` (`(or <i>himself</i>)`) and `p0181` (`“T<sc>o</sc> D<sc>avid</sc> D<sc>umps</sc>, E<sc>sq</sc>.`).
  - **1 draft markup fix:** `p0031` (`G<sc>eorge arden</sc>` → `G<sc>eorge</sc> A<sc>rden</sc>`, full-cap `A`).
  - **26 printer’s errors marked `[[corr]]`** (all scan-confirmed on zoomed crops): `p0011` (`occupation.[[corr ”|]]`), `p0026` (`posssible`→`possible`), `p0027` (`pleasure;[[corr |”]]`), `p0032` (`[[corr |“]]Mistress`), `p0048` (`David’`→`David’s`), `p0063` (`[[corr “|]]Waterwagtail!`), `p0065` (`offiing`→`offing`), `p0084` (`occured`→`occurred`), `p0098` (`“Indeed![[corr ”|]]`), `p0101` (`proprosed`→`proposed`), `p0116` (`rooms[[corr ,|.]] Once`), `p0127` (`moss-roses.[[corr |”]]`), `p0130` (`addessed`→`addressed`), `p0145` (`talking?[[corr ”|’]]`), `p0157` (`corrobate`→`corroborate`), `p0159` (`ltttle`→`little`), `p0166` (`<i>plain</i>![[corr ”|’]]`), `p0167` (`“[[corr Tis|’Tis]]`), `p0169` (`prepossesion`→`prepossession`), `p0174` (`# Chapter [[corr XXI.|XXII.]]`), `p0178` (`deliverered`→`delivered`), `p0181` (`looked-at`→`looked at`), `p0182` (`asuming`→`assuming`, `biitterly`→`bitterly`), `p0183` (`exclaimedDavid`→`exclaimed David`), `p0199` (`it it`→`it`).
  - **Period spellings retained unmarked:** `visiter`, `dulness`, `deuse`, `suiters`, `reachings` (pun), `basser`, `chainery`/`sealery`, `any thing`, `every body`, `now-a-days`, `bannisters`, `bombasin`, `Hôtel de l’Europe`, `déjeûné à la fourchette`.
  - **Spot-read against scans:** `p0005` title page, `p0006` blank verso, `p0007` Ch. I & verse, `p0068` ballad & footnote, `p0070` gravestone inscription, `p0078` quote, `p0086` Ch. XV ballad, `p0089` playbill, `p0126`–`p0127` song & stanza break, `p0158` ballad, `p0174` Ch. XXII & reward notice, `p0205` Conclusion, `p0208` ending (`THE END.`) — all verified letter-for-letter.

## Metrics summary
- Pages transcribed: 204 (`p0005`–`p0208`; 27 divisions: Title Page, Chapters I–XXV, Conclusion)
- Words: 65,439 (`worddiff.py`: `djvu=66850 ours=65439`, 0 real drops; only UCLA front bookplate/IA notice and back due-date slip flagged)
- Pro direct draft: 204/204 (0 recitation blocks, 0 fallback)
- Flash verify: 13 changes (0 skipped; 9 judged spots + 1 `[[cont]]` + 3 inline markup)
- Blind Pro judge: 9 spots across 9 pages (6 verified, 3 draft) -> 3 overturned on Stage 4 zoomed crops (`p0142`, `p0156`, `p0208`) + 2 unjudged Flash errors reverted (`p0093`, `p0207`) + 1 draft cap fix (`p0031`)
- `[[corr]]` tags: 26 (all scan-verified)
- `keep_hyphens`: 2 (`p0020`, `p0068`)
- Preflight (`--skip-epubcheck --skip-odt`): `0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 1, verse-joins 1, accents 2, rare-forms 2, serial-commas 4, catchwords 1 — tools@1669f496 2026-12-07`

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-07 | — | p0000–p0219 (transcribe p0005–p0208) | Clean scan, 6 Drive parts uploaded, cover.jpg cropped, 9 draft batches prepared |
| Stage 2 draft | 2026-12-07 | gemini-pro | p0005–p0208 (204) | 204/204 direct, 0 blocks |
| Stage 3 verify + judge | 2026-12-07 | gemini-flash / gemini-pro | p0005–p0208 (204) | Flash 13 changes (0 skipped); judge 9 spots (6 verified, 3 draft) |
| Stage 4 verification | 2026-12-07 | — | p0005–p0208 (204) | All 13 judge/verify spots + observe items + typo sweep + 13 special pages scan-verified; 6 text/markup fixes, 26 `[[corr]]`, `worddiff` 0 real drops, `preflight` 0 to fix |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-07 | `preflight PASS: david-dumps-bayly v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 1, verse-joins 1, accents 2, rare-forms 2, serial-commas 4, catchwords 1 — tools@baf3880a 2026-12-07` | Corpus sampled audits (`data/audits.json`) | First publication (87th novel); HTML visual check passed across `index.html`, `01.html`, `02.html`, `23.html`, `27.html`. |

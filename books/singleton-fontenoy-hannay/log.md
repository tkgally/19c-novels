# Singleton Fontenoy: A Naval Novel — James Hannay (1854)

IA: `singletonfonteno00hann` (University of Illinois Urbana-Champaign; 650 ppi; 362 leaves).
Edition: “A New Edition, Revised” (London: George Routledge and Co., Farringdon Street, 1854; 1st ed. 1850 in 3 vols.).
Eligibility: checked by coordinator (1854 English novel, no free digital reading edition elsewhere, no real post-1914 print edition, complete 650 ppi UIUC scan on IA).

## Status
Stage reached: Published v1 (58th novel; `preflight.py` PASS, blind sampled audit 30/30 recall / 0 real errors, HTML preview verified) | Next step: None

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: marbled front board (untitled library binding; omitted from drafting)
- `p0002`: University of Illinois library bookplate (omitted)
- `p0003`: library due-date slip (omitted)
- `p0004`: blank front free endpaper (omitted)
- `p0005`: title page (`SINGLETON FONTENOY. / A NAVAL NOVEL. / BY / JAMES HANNAY, / LATE OF HER MAJESTY’S NAVY. / A NEW EDITION, REVISED. / LONDON: GEORGE ROUTLEDGE AND CO., FARRINGDON STREET. / 1854.`)
- `p0006`: blank verso of title page
- `p0007`–`p0091`: pp. [1]–85 — **Book I. The Dreamer.** (Chapters I–XI: `p0007`, `p0011`, `p0017`, `p0021`, `p0031`, `p0043`, `p0047`, `p0052`, `p0064`, `p0076`, `p0088`)
- `p0092`–`p0174`: pp. 86–168 — **Book II. The Seeker.** (Chapters I–XI: `p0092`, `p0103`, `p0110`, `p0119`, `p0125`, `p0130`, `p0138`, `p0145`, `p0153`, `p0159`, `p0168`)
- `p0175`–`p0254`: pp. 169–248 — **Book III. The Pupil.** (Chapters I–X: `p0175`, `p0183`, `p0192`, `p0195`, `p0201`, `p0209`, `p0219`, `p0227`, `p0238`, `p0247`)
- `p0255`–`p0309`: pp. 249–303 — **Book IV. Home.** (Chapters I–VIII: `p0255`, `p0262`, `p0272`, `p0280`, `p0287`, `p0289`, `p0297`, `p0302`)
- `p0310`–`p0356`: pp. 304–350 — **Book the Last. Rest.** (Chapters I–VIII: `p0310`, `p0318`, `p0326`, `p0335`, `p0340`, `p0348`, `p0349`, `p0355`; ends on p. 350 with `THE END.` and printer colophon `PRINTED BY COX (BROS.) AND WYMAN, GREAT QUEEN STREET.`)
- `p0357`–`p0359`: blank rear endpapers (omitted)
- `p0360`: marbled rear board with library barcode (omitted)
- `p0361`: rear colour card (`hidden_leaves`)

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`) and 18 full-size leaves (`p0001`–`p0007`, `p0009`, `p0052`, `p0092`, `p0128`, `p0175`, `p0210`, `p0255`, `p0280`, `p0310`, `p0335`, `p0356`) checked 2026-12-04; pagination continuous pp. [1]–350 (`p0007`–`p0356`), zero missing, duplicated, clipped, or obscured leaves. Zero illustrations or ornaments.
Drive cache: 17 parts (125.4 MB) uploaded to Drive subfolder `singleton-fontenoy-hannay` (`1dZbU9zO4-wv6UHSZOtRm25u48YBrww9E`).
Cover image: `images/cover.jpg` cropped from full-colour title page `p0005` (`584×1000`, verified visually; front binding is an untitled marbled library cover).

## Decisions
- Draft range: `p0005`–`p0356` (352 leaves: title page, blank verso, and pp. [1]–350; 351 text leaves, 148,408 reading/JSON words).
- Drop-head title `SINGLETON FONTENOY, R.N.` at the top of `p0007` (p. [1]) is omitted (repeats running title/book title).
- Structure: 54 reading divisions — Title Page (`p0005`), five Book `part` divisions (`Book I. The Dreamer`, `Book II. The Seeker`, `Book III. The Pupil`, `Book IV. Home`, `Book the Last. Rest`), and 48 chapters keeping each Book’s own chapter numbering underneath.
- `keep_hyphens`: `["p0213", "p0347"]` (`spy-glass`, `court-martial`, consistently hyphenated elsewhere in the novel); `commonplace` (`p0084`) joined unhyphenated to match 8 other occurrences.
- Mid-page chapter-heading footnotes (`p0088`, `p0110`, `p0153`, `p0272`): footnotes belonging to the chapter before a mid-page `# Chapter` heading are placed immediately before that heading so `compile_book.py` attaches each note to its own chapter; `p0153`/`p0272` `[[fn †]]` notes placed at page end; `p0272` `[[fn *]]` italicized (`<i>Tristram Shandy.</i>`) per scan.
- Unjudged Flash markup edits: all 34 hallucinated roman↔italic edits (plus 1 skipped on `p0281`) were visually verified on scans and restored to match print; broken-ink false positives (`crcature` p0046, `good locking` p0075, `itselt` p0091, `cricd` p0102, `famiiy` p0207, `beèn` p0318, stray ink dash p0330) and a draft quote misread (`p0352` `‘Letter on the Currency,’`) were corrected against scans.
- Rising metal space impressions (`p0258` after `And`, `p0321` after `hovering`, `p0341` after `shot`) omitted per `notes/lessons.md`.
- 52 unmistakable printer’s errors verified on magnified scan crops and marked `[[corr printed|corrected]]` (`was.clever.` p0012, `maufacturing` p0017, `singnlar` p0029, `romantie` p0031, `No` p0033, `spcctacles` p0034, `“It` p0043, `peurile` p0051, `‘Yes,` p0077, `a.relish` p0081, `‘I` p0082, `accordly` p0084, `Emerson,` p0088, `acccount` p0089, `parcel.` / `roughvoice` p0103, `neighbonring` / `brandy-and.water` p0127, `Come` / `here.` p0128, `“At` p0143, `“Viper` p0147, `phosophoric` p0162, `aud` p0164, `prespiration` p0167, `discpline` p0174, `lieutenent` p0187, `bearingup` p0198, `dcck` / `cf` p0204, `asociated` / `Simm’s` p0207, `the` p0208, `plllow` p0236, `Singlaton` p0245, `tnrned` p0252, `father?` p0258, `Aud` p0269, `apperance` p0274, `,”` / `utttered` p0275, `Aagusta` / `Fontonoy` p0286, `xprrss` p0292, `Gemans` p0299, `professon` p0303, `yonngsters` p0311, `Œolus` p0320, `reflectiod` p0328, `beeome` p0332, `Excepting` / `Welwyn.` p0355). Dialect (`stabboard` p0117, `genelemen` p0325), unaccented printed Greek (`p0242`), and printed date `1810` (`p0181` footnote) preserved verbatim.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-04 | Gemini Pro (`gemini-4-neon-high`) | 352 (`p0005`–`p0356`) | 352/352 complete, 0 refused (`p0005`–`p0216` prior wave; `p0217`–`p0279` `sf2-d1`; `p0280`–`p0356` `sf2-d2`); normalized |
| Second pass (verify) | 2026-12-04 | Gemini Flash (`gemini-3.8-flash-tiered`) | 352 (`p0005`–`p0356`) | Strict 5-page groups (`sf3-v1`–`sf3-v5`; prior rogue `gemini-3-flash` run discarded); 94 corrections applied, 1 skipped (`p0281`, checked on scan), 0 `[[cont]]` changes, 0 length outliers; all 34 unjudged italic edits checked on scans and restored |
| Blind judge | 2026-12-04 | Gemini Pro (`gemini-4-neon-high`) | 44 (49 spots) | `sf3-judge` (fresh, un-forked): 32 draft, 16 verified, 1 neither (`p0088` `Emerson,`); all uncertain/report items checked on scans |
| Stage 4 QA | 2026-12-04 | Main worker (`singleton-2`) | 352 | `worddiff.py` vs IA `_djvu.txt` clean (0 dropped lines); full-book A–Z lowercase + capitalized spelling sweep; 59 magnified scan crops across 7 contact strips; 52 `[[corr]]` marked; strict HTML preview built and inspected (`index.html`, `01.html`, `02.html`, `03.html`, `23.html`, `54.html`) |
| Blind sampled audit | 2026-12-04 | Gemini Pro (`gemini-4-neon-high`) | 6 (`p0044`, `p0094`, `p0194`, `p0240`, `p0255`, `p0279`) | `sf3-audit` (fresh, un-forked): 30/30 planted errors found (100% recall), 0 real errors, 0 fixed |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-04 | `preflight PASS: singleton-fontenoy-hannay v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 15, note-tail 4, accents 5, misprints 1, rare-forms 14, serial-commas 3, lowercase-after-stop 1, catchwords 3 — tools@805c1264 2026-12-04` | 6 pp., 30/30 (100%), 0 real errors, 0 fixed | `epubcheck` 0/0/0; LibreOffice ODT OK; 148,408 reading words; 54 divisions; 52 `[[corr]]` |
| 2 | 2026-12-06 | `preflight PASS: singleton-fontenoy-hannay v2 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 15, note-tail 4, accents 5, misprints 1, rare-forms 16, serial-commas 3, lowercase-after-stop 1, catchwords 3 — tools@8a88514b 2026-12-07` | Corpus `audit-002` (5 pp., 1 error fixed) | Included small-capital possessive `s` inside `<sc>` in footnote `*` (`E<sc>merson’s</sc>`) on p. 147 (`p0153`) |

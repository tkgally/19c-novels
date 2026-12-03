# Mr. Warrenne, the Medical Practitioner — Ellen Wallace (1848)

IA: `mrwarrennemedica01wall`, `mrwarrennemedica02wall`, `mrwarrennemedica03wall` (University of Illinois Urbana-Champaign; 980 prepared leaves: 318 + 330 + 332; 917 transcribed leaves incl. 4 blank versos).
Eligibility: re-checked 2026-12-03: original English novel (London: Richard Bentley, 1848, 3 vols., published anonymously as “By the Author of ‘Constance D’Oyley,’ ‘Margaret Capel,’ &c.”); complete 500 ppi UIUC scans on IA (`_jp2.zip` for all 3 vols.); not in PG, Standard Ebooks, Wikisource, Faded Page, Online Books Page, CWW, Chawton House, or Roy Glashan; no post-1914 non-POD print edition (only Forgotten Books POD).

## Status
Stage reached: Stage 5 complete (preflight PASS, blind audit 29/30 = 97%, 0 real errors) | Next step: Publish v1

## Page map
- **Vol. I (`p0000`–`p0317`, 318 leaves):**
  - `p0000`–`p0006`: cover, pastedown, marbled endpaper, blank flyleaves (omitted)
  - `p0007`: Half-title recto (`MR. WARRENNE, / THE MEDICAL PRACTITIONER.`)
  - `p0008`: Blank verso
  - `p0009`: Vol. I title page recto (also cropped for `images/cover.jpg`)
  - `p0010`: Printer imprint verso (`W. OSTELL, PRINTER, HART STREET, BLOOMSBURY SQUARE.`)
  - `p0011`–`p0019`: Introduction, pp. [1]–9
  - `p0020`: Blank verso (p. [10])
  - `p0021`–`p0305`: Body text, Ch. I–XV, pp. [11]–295 (`p0194` misprinted `384` for `184`; ends `END OF VOL I.` + colophon)
  - `p0306`–`p0317`: blank verso, rear flyleaves, marbled endpaper, back board, color targets (omitted)
- **Vol. II (`p1000`–`p1329`, 330 leaves):**
  - `p1000`–`p1006`: cover, pastedown, endpaper, flyleaves (omitted)
  - `p1007`: Half-title recto; `p1008`: Blank verso; `p1009`: Vol. II title page; `p1010`: Printer imprint verso
  - `p1011`–`p1183`: Body text, pp. [1]–173
  - `p1184`–`p1185`: **Omitted** (`scandata` `Delete` — hand-obscured captures of pp. 174–175)
  - `p1186`–`p1317`: Body text, pp. 174–305 (Ch. I–XIV; ends `END OF VOL. II.` + colophon)
  - `p1318`–`p1329`: blank verso, rear flyleaves, endpaper, back cover, color targets (omitted; no rear ads)
- **Vol. III (`p2000`–`p2331`, 332 leaves):**
  - `p2000`–`p2006`: cover, pastedown, endpaper, flyleaves (omitted)
  - `p2007`: Half-title recto; `p2008`: Blank verso; `p2009`: Vol. III title page; `p2010`: Printer imprint verso
  - `p2011`–`p2107`: Body text, pp. [1]–97
  - `p2108`–`p2109`: **Omitted** (`scandata` `Delete` — uncropped captures of pp. 98–99)
  - `p2110`–`p2115`: Body text, pp. 98–103
  - `p2116`–`p2117`: **Omitted** (`scandata` `Delete` — blurry mid-turn captures)
  - `p2118`–`p2319`: Body text, pp. 104–305 (Ch. I–VIII, X [sic], X [sic], XI–XIII; `p2226` Vol. III p. 212 has printer-transposed bottom line printed at top; ends `THE END.` + colophon)
  - `p2320`–`p2331`: blank verso, rear flyleaves, endpaper, back cover, color targets (omitted; no rear ads)

Scan check: all 25 contact sheets (`sheet-01`–`sheet-25`) and 55+ full-size leaves checked 2026-12-03 by two Gemini Pro inspection subagents; problems: none (all 3 `Delete` pairs verified as defective retakes immediately followed by clean scans; zero missing or clipped pages; printer quirks noted on `p0194`, `p2191`/`p2216`, `p2226`).

## Decisions
- Use full-colour Vol. I title page (`p0009`) for `images/cover.jpg` (library binding `p0001` has no book title).
- No illustrations or ornaments.
- Preserve printed Vol. III chapter numbering (`VIII`, `X`, `X`, `XI`–`XIII`) and note in `notes_on_text`.
- Restore compositor drop across `p0202`–`p0203` (`[[corr Courte-|Courtenay, taking]]`) and printer-transposed bottom line on `p2226` (Vol. III p. 212), documenting both in `notes_on_text`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1 Scan check | 2026-12-03 | Gemini Pro (2 subagents) | 980 (25 sheets) | Complete; 3 `Delete` pairs verified as bad retakes; 917 leaves selected for transcription |
| 2 Draft | 2026-12-03 | Gemini Pro (18 subagents) | 917 (direct) | `0` recitation blocks, `0` fallback pages; normalized cleanly |
| 3 Verify & judge | 2026-12-03 | Gemini Flash (10 subagents) + Gemini Pro (blind judge) | 917 | Flash applied `10` changes (`0` skipped, `0` `[[cont]]` diffs, `0` outliers); blind Pro judge settled `7` spots on `7` pages (`4` draft, `3` verified) |
| 4 Spot-check & structure | 2026-12-03 | Gemini Pro (2 subagents) | 917 | `worddiff.py` across 133,159 words: `0` dropped lines; verified all `misprints`, `rare-forms`, `lowercase-after-stop`, `accents`, `judge` spots, front matter, `p0202`–`p0203` drop, `p2226` line transposition, and all 93 `quote-balance` warnings (92 compositor quote errors + 4 bonus scan-verified fixes; 1 genuine `<verse>`-split quote on `p0044`); 4×–10× crops overturned 6 judge/misprint picks; `144` `[[corr]]` marks total; `4` `keep_hyphens` |
| 5 Blind audit | 2026-12-03 | Gemini Pro (fresh blind auditor) | 6 (`p0100`, `p1110`, `p1229`, `p1308`, `p2166`, `p2290`) | `29/30` (`97%`) recall, `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-03 | `preflight PASS: mr-warrenne-wallace v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, folios 2, quote-balance 1, accents 3, rare-forms 6, serial-commas 4, catchwords 3 — tools@53dd11de 2026-12-03` | `6 pp, 29/30 (97%), 0 real errors` | First publication (40th novel) |


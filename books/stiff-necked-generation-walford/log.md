# A Stiff-Necked Generation — Lucy Bethia Walford (1889)

IA: `stiffneckedgener01walf`, `stiffneckedgener02walf`, `stiffneckedgener03walf` (University of Illinois Urbana-Champaign; 994 prepared leaves: 336 + 336 + 322; 926 transcribed leaves incl. 6 blank/IA-stamp versos).
Eligibility: re-checked 2026-12-03: original English novel first serialized in *Blackwood’s Magazine* (1888) and published in 3 volumes by William Blackwood and Sons (Edinburgh and London, 1889); complete 500 ppi UIUC scans on IA (`_jp2.zip` for all 3 vols.); not in PG, Standard Ebooks, Wikisource, Faded Page, Online Books Page, CWW, or VWWP; no post-1914 non-POD print edition.

## Status
Stage reached: Stage 5 complete (preflight PASS, blind audit 29/30 = 97%, 0 real errors) | Next step: Publish v1

## Page map
- **Vol. I (`p0000`–`p0335`, 336 leaves):**
  - `p0000`–`p0004`: dark boards, bookplate, blank flyleaf (omitted)
  - `p0005`: Half-title (`A STIFF-NECKED GENERATION`); `p0006`: IA-stamp blank verso
  - `p0007`: Vol. I title page (also cropped for `images/cover.jpg`); `p0008`: verso (`ORIGINALLY PUBLISHED IN ‘BLACKWOOD’S MAGAZINE’`)
  - `p0009`: `CONTENTS OF THE FIRST VOLUME.` (Ch. I–XIV); `p0010`: blank verso
  - `p0011`–`p0302`: Body text, Ch. I–XIV, pp. [1]–292 (`END OF THE FIRST VOLUME.` + Blackwood colophon)
  - `p0303`–`p0327`: 24-page Blackwood publisher’s catalogue (omitted)
  - `p0328`–`p0335`: rear flyleaf, barcode, boards, color targets (omitted)
- **Vol. II (`p1000`–`p1335`, 336 leaves):**
  - `p1000`–`p1004`: dark boards, bookplate, blank flyleaf (omitted)
  - `p1005`: Half-title; `p1006`: blank verso; `p1007`: Vol. II title page; `p1008`: verso; `p1009`: `CONTENTS OF THE SECOND VOLUME.` (Ch. XV–XXVI); `p1010`: IA-stamp blank verso
  - `p1011`–`p1325`: Body text, Ch. XV–XXVI, pp. [1]–315 (`END OF THE SECOND VOLUME.`)
  - `p1326`: Printer colophon verso (`PRINTED BY WILLIAM BLACKWOOD AND SONS.`)
  - `p1327`–`p1335`: rear flyleaf, endpapers, barcode, boards (omitted; no rear ads)
- **Vol. III (`p2000`–`p2321`, 322 leaves):**
  - `p2000`–`p2004`: dark boards, bookplate, blank flyleaves (omitted)
  - `p2005`: Half-title; `p2006`: IA-stamp blank verso; `p2007`: Vol. III title page; `p2008`: verso; `p2009`: `CONTENTS OF THE THIRD VOLUME.` (Ch. XXVII–XXXVII); `p2010`: blank verso
  - `p2011`–`p2310`: Body text, Ch. XXVII–XXXVII, pp. [1]–300 (`THE END.` + Blackwood colophon)
  - `p2311`–`p2321`: rear flyleaf, endpapers, barcode, boards (omitted; no rear ads)

Scan check: all 25 contact sheets (`sheet-01`–`sheet-25`) and 40+ full-size leaves checked 2026-12-03 by two Gemini Pro inspection subagents; problems: none (zero missing, duplicated, clipped, or obscured pages; zero internal `Delete` leaves).

## Decisions
- Used full-colour Vol. I title page (`p0007`) for `images/cover.jpg` (front board `p0001` is blank dark cloth).
- Excluded the 24-page Blackwood publisher’s catalogue at the end of Vol. I (`p0303`–`p0327`).
- Preserved Blackwood house style (`Mr`, `Mrs`, `Dr`, `MR` without full stops as printed; `All Rights reserved`; hyphenated forms and `-ise` spellings).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1 Scan check | 2026-12-03 | Gemini Pro (2 subagents) | 994 (25 sheets) | Spotless; 926 leaves selected for transcription |
| 2 Draft | 2026-12-03 | Gemini Pro (direct + 23 fallback subagents) | 926 (12 direct + 914 fallback) | 914 pages (`p0012`–`p0104`, `p0110`–`p0302`, `p1005`–`p1326`, `p2005`–`p2310`) via `ocr_fallback.py` (`0` skipped patches after fixing 7 `.corr` matches); normalized cleanly |
| 3 Verify & judge | 2026-12-03 | Gemini Flash (10 subagents) + Gemini Pro (blind judge) | 926 | Flash applied `70` corrections (`1` skipped `p0137` paragraph join fixed manually; both `[[cont]]` additions `p1301`/`p2148` verified flush-left on scans; `0` outliers); blind Pro judge settled `48` spots on `21` pages (`37` draft, `10` verified, `1` `neither`) |
| 4 Spot-check & structure | 2026-12-03 | Gemini Pro | 926 | `worddiff.py` across 151,658 words confirmed `0` dropped lines; 3×–6× crops harmonized all 3 title pages (`p0007`/`p1007`/`p2007`), restored missing `[[cont]]` on `p0298`, verified `p0067` `English`, `p2195` `countenance`, `p2272` 1-em dash (206px), `p2031`/`p2256` `down-stairs`, `p0062` `<sc>Ausonius</sc>`, and marked `8` printer errors with `[[corr]]` (incl. `p0052`, `p0060`, `p1157`, `p1294`, `p2261`); added `5` `keep_hyphens` |
| 5 Blind audit | 2026-12-03 | Gemini Pro (fresh blind auditor) | 6 fallback (`p0114`, `p0254`, `p1079`, `p1115`, `p1244`, `p2253`) | `29/30` (`97%`) recall, `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-03 | `preflight PASS: stiff-necked-generation-walford v1 — 0 to fix, 0 waived; to look at: hyphen-joins 13, folios 2, quote-balance 2, accents 1, rare-forms 4, serial-commas 4, lowercase-after-stop 1, catchwords 4 — tools@f81b9d52 2026-12-03` | `6 fallback pp, 29/30 (97%), 0 real errors` | First publication (43rd novel; `blog_2021` #45) |


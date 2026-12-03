# The Contessa’s Sister: A Novel — Gardner Teall (1911)

IA: `contessassistern00teal` (Boston Public Library; 266 prepared leaves; 254 transcribed leaves incl. 4 blank leaves).
Eligibility: checked and visually verified 2026-12-03: original English-language novel by Gardner Teall (Boston and New York: Houghton Mifflin Company / The Riverside Press, March 1911, 1 vol.); complete 360 ppi BPL scan on IA (`_jp2.zip`); not in PG, Standard Ebooks, Wikisource, Faded Page, or Online Books Page; no post-1914 non-POD print edition.

## Status
Stage reached: Stage 5 complete (preflight PASS, blind audit 29/30 = 97%, 0 real errors) | Next step: Publish v1

## Page map
- `p0000`: color card (omitted)
- `p0001`: front stamped cloth cover (`The Contessa’s Sister`, trees-and-sea vignette, `Gardner Teall`; used for `images/cover.jpg`)
- `p0002`–`p0004`: Houghton Mifflin Reference Library bookplate, Archive Collection stamp, blank verso (omitted)
- `p0005`: Half-title (`The Contessa’s Sister`); `p0006`: blank verso
- `p0007`: Title page (with oval Riverside Press emblem `p0007-1.jpg`); `p0008`: copyright verso (`Published March 1911`)
- `p0009`: Dedication (`To My Mother / That my beautiful island / may be hers likewise`); `p0010`: blank verso
- `p0011`: Epigraph (`Mihi, Musis, et paucis amicis`); `p0012`: blank verso
- `p0013`–`p0256`: Novel body, Ch. I–XXVI, pp. 1–244 (`leaf = page + 12`; chapters headed by Roman numerals `I`–`XXVI`, opening word in cap + small caps; frequent Italian/Neapolitan phrases and verse blocks; no footnotes)
- `p0257`: blank recto; `p0258`: Riverside Press colophon verso
- `p0259`–`p0265`: 2 publisher’s ads (*Enchanted Ground*, *The Right Stuff*), rear endpapers, barcode, back board, color card (omitted)

Scan check: all 7 contact sheets (`sheet-01`–`sheet-07`) and 26 full-size leaves checked 2026-12-03 by a Gemini Pro inspection subagent; problems: none.

## Decisions
- Cropped full-colour `p0001` (front cloth cover) for `images/cover.jpg`; cropped Riverside Press oval emblem on `p0007` as `images/p0007-1.jpg`.
- Excluded the two rear Houghton Mifflin advertisements (`p0259`–`p0260`).
- Closed up Riverside Press negative-contraction spacing (`could n’t` → `couldn’t`) per modern spacing policy (`normalize.py`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1 Scan check | 2026-12-03 | Gemini Pro | 266 (7 sheets) | Spotless; 254 leaves selected for transcription |
| 2 Draft | 2026-12-03 | Gemini Pro (6 direct + 2 fallback subagents) | 254 (208 direct + 46 fallback) | 46 pages (`p0017`, `p0113`–`p0154`, `p0186`, `p0214`, `p0226`) transcribed via `ocr_fallback.py` (`0` skipped patches); normalized cleanly |
| 3 Verify & judge | 2026-12-03 | Gemini Flash (3 subagents) + Gemini Pro (blind judge) | 254 | Flash applied `6` corrections (`0` skipped, `0` `[[cont]]` diffs, `0` outliers); blind Pro judge settled `4` spots on `4` pages (`0` draft, `4` verified) |
| 4 Spot-check & structure | 2026-12-03 | Gemini Pro | 254 | `worddiff.py` across 43,817 words confirmed `0` dropped lines; 3×–10× crops verified all 5 `rare-forms`, front matter/colophon, `keep_hyphens` (`p0059`, `p0113`), and marked 5 printed errors with `[[corr]]` (`p0024`, `p0047`, `p0053`, `p0101`, `p0185`) |
| 5 Blind audit | 2026-12-03 | Gemini Pro (fresh blind auditor) | 6 (`p0015`, `p0102`, `p0127` [fallback], `p0173`, `p0204`, `p0252`) | `29/30` (`97%`) recall, `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-03 | `preflight PASS: contessas-sister-teall v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, accents 1, rare-forms 5, serial-commas 3 — tools@f377a202 2026-12-03` | `6 pp (incl. fallback p0127), 29/30 (97%), 0 real errors` | First publication (41st novel) |


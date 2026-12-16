# Ned Fortescue: or, Roughing It Through Life: A Story Founded on Fact — E. W. Forrest (1869)

IA: `nedfortescueorro00forr` (Fisher - University of Toronto; 252 leaves, 500 ppi).
Eligibility: checked 2026-12-15: original English military adventure novel published in 1869 (Ottawa and Toronto: Hunter, Rose & Company, 1 vol.; by Edmund William Forrest, d. 1880, late of Her Majesty’s Indian Army). Complete, crisp 500 ppi scan on IA (`_jp2.zip`; continuous pp. [1]–232, 0 gaps, 0 internal Deletes); not on PG, Standard Ebooks, Wikisource, Faded Page, or Penn OBP; no post-1914 non-POD print edition.

## Status
Stage reached: Stage 1 complete (scans verified, Drive cached, crops & initial metadata ready) | Next step: Stage 2 Pro drafting (`--pages 7-244`)

## Page map
- `p0000`: colour card (`hidden_leaves`: `[0, 251]`, omitted)
- `p0001`: front cover (plain pebbled cloth, no lettering; omitted)
- `p0002`–`p0006`: front endpapers and blank flyleaves (omitted)
- `p0007`–`p0008`: Half-title (`NED FORTESCUE.`) and blank verso (`reading: false`)
- `p0009`–`p0010`: Title page (with Hunter, Rose & Company monogram `p0009-1`; also source for `images/cover.jpg`) and Copyright verso (`1869`, Ottawa: Hunter, Rose & Co.)
- `p0011`–`p0012`: Preface (`PREFACE.`, signed `THE AUTHOR.`) and blank verso
- `p0013`–`p0244`: Body text, Chapters I–XXI, pp. `[1]`–`232`, ending cleanly on `p0244` with closing paragraph and wavy rule:
  - Ch. I `p0013` (p. `[1]`), Ch. II `p0023` (p. 11), Ch. III `p0034` (p. 22), Ch. IV `p0044` (p. 32), Ch. V `p0055` (p. 43), Ch. VI `p0065` (p. 53), Ch. VII `p0077` (p. 65), Ch. VIII `p0087` (p. 75), Ch. IX `p0100` (p. 88), Ch. X `p0111` (p. 99), Ch. XI `p0123` (p. 111), Ch. XII `p0138` (p. 126), Ch. XIII `p0148` (p. 136), Ch. XIV `p0159` (p. 147), Ch. XV `p0168` (p. 156), Ch. XVI `p0178` (p. 166), Ch. XVII `p0187` (p. 175), Ch. XVIII `p0196` (p. 184), Ch. XIX `p0206` (p. 194), Ch. XX `p0220` (p. 208), Ch. XXI `p0231` (p. 219)
- `p0245`–`p0249`: rear blank flyleaves/endpapers (`p0248` has faint pencil; omitted)
- `p0250`: rear board (omitted)
- `p0251`: colour card (`hidden_leaves`, omitted)

Exact `--pages` range to transcribe: `7-244` (238 leaves: `p0007`–`p0244`).
Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), 14 full-size leaves (`p0007`, `p0009`, `p0010`, `p0011`, `p0013`, `p0034`, `p0065`, `p0100`, `p0124`, `p0136`, `p0168`, `p0196`, `p0220`, `p0244`), and a PIL pixel-extent height/width scan across all 232 body leaves (`median img_h=1800`, `ink_h=1656`, `ink_w=1025`, 0 short/clipped outliers) verified 2026-12-16; problems: none.

## Decisions & Typography notes
- `images/cover.jpg` (`623 × 1000` px, 61 KB) cropped from full-colour title page `p0009` (`0.02,0.048,0.96,0.94`, below top-left crossed-out library pencil mark) because the front cover (`p0001`) has no title lettering.
- Hunter, Rose & Company interlaced monogram cropped from `p0009` as `images/p0009-1.jpg` (`458 × 469` px, 37 KB, `--gray`, listed in `ornaments`). No body illustrations.
- Drive cache uploaded to subfolder `ned-fortescue-forrest` (`1ojPhk-dxxf45BiBX7gvBbJRCFnWQ4Fmd`), 10 zip parts (`pages-001.zip`–`pages-010.zip`, 73.4 MB) recorded in `source.json`.
- **Title page (`p0009`) & Copyright (`p0010`)**: omit handwritten library shelfmarks (`396519 / 25.9.41`, `PS 8461 O74 N4 cop 2`), crossed-out pencil marks, and embossed University of Toronto Library stamp. Note title page reads `LATE HER MAJESTY’S INDIAN ARMY.` (no `OF`).
- **Drop-head & signatures**: omit drop-head title `NED FORTESCUE; / OR, / ROUGHING IT THROUGH LIFE.` and wavy rule above `# CHAPTER I.` on `p0013`; omit bottom-left numeric gathering signatures (`2` on `p0029`, `3` on `p0045`, `4` on `p0061`, etc.) and all running heads/folios (`NED FORTESCUE;` / `OR, ROUGHING IT THROUGH LIFE.`).
- **Chapter & preface openings**: Preface (`p0011`) and most chapters (`p0013` `B<sc>URST</sc>`, `p0065` `T<sc>HE</sc>`, `p0168` `A<sc>FTER</sc>`, `p0196` `T<sc>HE</sc>`, `p0220` `I<sc>T</sc>`) open with the first word in small caps, while some chapters (e.g. Ch. III `p0034` `As soon as`) use ordinary mixed case — transcribe each opening as printed.
- **Spelling, punctuation, verse, & dialect**: 1869 Canadian print mixes `-or` (`endeavored`, `neighboring`, `favorite`, `colors`, `barreled`) with British forms (`shew`, `waggon`, `centre`, `travelling`, `pic-nic`, `cheeta`), Irish dialect (`bedad`, `purtiest`, `Musha`, `sowl`, `dhramed`), Anglo-Indian military terms (`gurrie`, `garrie`, `creeses`, `Rajahpootana`, `Scinde`, `Chillianwalla`, `Ferozashah`), and 2–3-em name blanks (`Captain and Mrs. S——`). Preserve all verbatim; normalize spaced semicolons (` ;` → `;`). Note 4-line Latin epigraph on `p0013` (`pœnâ`, `morâ`) and embedded songs with `C<sc>HORUS</sc>` (`p0124`, `p0136`–`p0137`). Note printed missing-space typo `openingin` on `p0013` (p. 1) for Stage 4 `[[corr]]` verification.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, inspect, cache, crops) | 2026-12-16 | Gemini (worker `ned`) | 252 scanned / 238 to transcribe (`p0007`–`p0244`) | PASS completeness; 7 sheets + 14 full-size leaves + PIL pixel-extent scan (0 outliers); 10 parts uploaded to Drive `1ojPhk-dxxf45BiBX7gvBbJRCFnWQ4Fmd` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

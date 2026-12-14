# Berenice: A Novel — Emily Pierpont De Lesdernier (1856)

IA: `berenicenovel00delerich` (University of California Libraries / UC Davis via CDL; 348 images, 500 ppi).
Eligibility: checked 2026-12-13 (see `data/queue.json`): original English first-person novel published anonymously in 1856 (Boston: Phillips, Sampson & Company, 1 vol., first edition; by Emily Pierpont De Lesdernier, 1819–1875); complete 500 ppi UC Davis scan on Internet Archive with `_jp2.zip`; no free digital reading edition elsewhere; no post-1914 non-POD print edition.

## Status
Stage reached: Published v1 (2026-12-14, 156th novel) | Next step: none.

## Page map
- `p0001`: plain blind-stamped dark cloth front cover with UC-NRLF barcode (untitled; omitted).
- `p0002`: UC Davis Library front pastedown bookplate (omitted).
- `p0003`–`p0006`: blank front flyleaves (omitted).
- `p0007`: half-title (`BERENICE.`).
- `p0008`: blank verso of half-title (`[[blank]]`).
- `p0009`: title page (`BERENICE: / A NOVEL. / BOSTON: / PHILLIPS, SAMPSON & COMPANY, / 1856.`; used for `images/cover.jpg`; manuscript pencil attribution at top and UC Davis stamp at foot omitted from text).
- `p0010`: copyright (1856, Phillips, Sampson & Company) and stereotype imprint (`HOBART & ROBBINS, New England Type and Stereotype Foundery, BOSTON.`) verso.
- `p0011`–`p0338`: novel text, printed pp. `[5]`–`332` (`leaf - 6 = printed page`), Chapters I–XXXIX, concluding cleanly on p. 332 (`p0338`) with “for whom this eventful story has been written.”
  - Ch. I `p0011` (p. `[5]`), Ch. II `p0016` (p. 10), Ch. III `p0036` (p. 30), Ch. IV `p0045` (p. 39), Ch. V `p0052` (p. 46), Ch. VI `p0060` (p. 54), Ch. VII `p0069` (p. 63), Ch. VIII `p0073` (p. 67), Ch. IX `p0085` (p. 79), Ch. X `p0108` (p. 102), Ch. XI `p0121` (p. 115), Ch. XII `p0123` (p. 117), Ch. XIII `p0137` (p. 131), Ch. XIV `p0148` (p. 142), Ch. XV `p0154` (p. 148), Ch. XVI `p0164` (p. 158), Ch. XVII `p0173` (p. 167), Ch. XVIII `p0176` (p. 170), Ch. XIX `p0181` (p. 175), Ch. XX `p0184` (p. 178), Ch. XXI `p0197` (p. 191), Ch. XXII `p0201` (p. 195), Ch. XXIII `p0206` (p. 200), Ch. XXIV `p0209` (p. 203), Ch. XXV `p0217` (p. 211), Ch. XXVI `p0225` (p. 219), Ch. XXVII `p0230` (p. 224), Ch. XXVIII `p0244` (p. 238), Ch. XXIX `p0256` (p. 250), Ch. XXX `p0261` (p. 255), Ch. XXXI `p0280` (p. 274), Ch. XXXII `p0286` (p. 280), Ch. XXXIII `p0293` (p. 287), Ch. XXXIV `p0296` (p. 290), Ch. XXXV `p0306` (p. 300), Ch. XXXVI `p0309` (p. 303), Ch. XXXVII `p0316` (p. 310), Ch. XXXVIII `p0319` (p. 313), Ch. XXXIX `p0322` (p. 316).
- `p0339`–`p0341`: blank rear flyleaves (omitted).
- `p0342`–`p0343`: library due-date slip and rear pastedown pocket (omitted).
- `p0344`: back cover (omitted).
- `p0346`–`p0349`: IA Color Cards (`p0346`–`p0347`) and White Cards (`p0348`–`p0349`), marked `addToAccessFormats=false` in `scandata.xml` (omitted; leaves `0` and `345` do not exist in the archive).
- Transcribed range: `7-338` (`p0007`–`p0338`, 332 leaves including blank verso `p0008`).
- Scan check: all 9 contact sheets (`sheet-01`–`sheet-09`), automated pixel-extent/bottom-line check across all 328 body leaves, and 18 full-size leaves (`p0001`, `p0007`, `p0009`–`p0013`, `p0047`, `p0054`, `p0079`, `p0164`, `p0172`–`p0173`, `p0229`–`p0230`, `p0239`, `p0273`, `p0338`) visually inspected 2026-12-14; problems: none (zero missing, duplicated, clipped, torn, or obscured leaves; darker-toned signatures are sharp and fully legible at 500 ppi).

## Decisions
- `hidden_leaves`: `[0, 345, 346, 347, 348, 349]`. This IA scan is 1-indexed (`p0001` = BookReader `n0`, `p0009` title page = `n8`, `p0011` Ch. I = `n10`, verified directly against IA BookReader), leaf `345` is absent, and leaves `346`–`349` are hidden Color/White Cards (`addToAccessFormats=false` in `scandata.xml`). Including `0` keeps every generated IA `/page/nN/mode/1up` link exact.
- Front cover `p0001` is plain blind-stamped cloth without a printed title; title page `p0009` cropped inside pencil note and library stamp is used for `images/cover.jpg` (`699 × 1000` px; carousel `--kind title`).
- No illustrations or pictorial ornaments (only plain horizontal/swell typographic rules on `p0009` and `p0011`).
- Chapter openings use an initial capital followed by small caps on 37 of 39 chapters (and plain lowercase `Two` on Ch. X `p0108` and Ch. XXX `p0261`, both verified on scans). Drop-head title `BERENICE.` above `CHAPTER I.` on `p0011` omitted.
- `keep_hyphens: ["p0182"]` (`cheap music-masters`); `p0023` (`Grandmanan`, parallel to adjacent `Petitmanan`) and remaining 5 hyphen-joins left closed.
- Scan-crop overrides of blind judge / verify:
  - `p0046`: reverted Flash/judge’s `sure: medium` `frock:` back to `frock;` (4× crop shows faintly inked semicolon descender tail).
  - `p0175`: reverted Flash/judge’s `poor——we` back to single em-dash `poor—we` (4× crop shows identical 1-em dash width to `Poor—very poor` above, with a tiny vertical nick in the metal rule).
  - `p0205`: removed Flash’s `[[cont]]` inside `<verse>` so Stanza 3 of Hood’s *“The Song of the Shirt”* (`O, but to breathe the breath`) remains a separate stanza rather than fusing into Stanza 2 from `p0204`; kept `p0177` `[[cont]]` where a single 7-line stanza splits across `p0176`–`p0177`.
  - `p0241`: kept Flash’s paragraph join (`“Forgive you! O God, what have you done?” He wrung my hand in silent agony.`, confirmed flush-left on `p0241.jpg`).
  - `p0274`: added `[[break]]` between Berthold’s letter signature and Berenice’s reply (verified blank-line gap on `p0274.jpg`).
  - `p0319`: fixed `A L<sc>etter</sc>!` to uniform small caps `A <sc>letter</sc>!` (verified on `p0319.jpg`).
- Seven unmistakable compositor’s errors confirmed on 2×–4× scan crops and marked with `[[corr]]`: `p0045` (`window[[corr .|,]] then[[corr .|,]]`), `p0052` (`farmer[[corr .;|;]]`), `p0279` (`her[[corr .|,]]`), `p0292` (`[[corr and.|and]]`), `p0313` (`“Too late![[corr ’|”]]`), and `p0330` (`[[corr ‘|“]]Tell me,”`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-14 | Gemini Pro | 332 direct (0 fallback) | 14 Pro batches (`batch-01`–`batch-14`), `0` recitation blocks, `check-draft` `332/332` complete, `normalize.py` updated 105 files, `running_quotes.py` 0 hits, all 39 chapters & folios continuous (`0` `〓`/`[[gap]]`/`[[unclear]]`) |
| Verify | 2026-12-14 | Gemini Flash | 332 | 14 Flash batches (`batch-01`–`batch-14`), `8` edits applied, `0` skipped, `0` length outliers, `0` normalize changes |
| Judge & spot checks | 2026-12-14 | Gemini Pro | 6 judge pp. + 16 scan/crop spots | Blind Pro judge adjudicated `6` spots on `6` pp. (`6` verified); 2×–4× crops confirmed `p0016`/`p0261`/`p0280` `[[page ?]]`, reverted `p0046` `;` and `p0175` `—`, marked `7` `[[corr]]` errors (`p0045` ×2, `p0052`, `p0279`, `p0292`, `p0313`, `p0330`), fixed `p0205` verse break, `p0274` `[[break]]`, and `p0319` `<sc>letter</sc>`. `worddiff.py` (`djvu=60445 ours=59527 flagged=3`: 2 running heads + rear library slip) + granular 1-to-1 sweep across 59,052 words confirmed `0` dropped lines/words and `0` misreads |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-14 | `preflight PASS: berenice-de-lesdernier v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 4, verse-joins 1, rare-forms 4, serial-commas 2, catchwords 1 — tools@191cffa31 2026-12-14` | periodic corpus audit | First publication (156th novel; 332 pp., 58,449 reading words; headless Chrome visual review of `index.html`, `01.html`, `02.html`, `20.html` clean; carousel `--kind title` added). |

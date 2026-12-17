# True Charity; or, A Tale of the Year 1800 — Anonymous (1827)

IA: `truecharityortal00londiala` (University of California Libraries; 252 images, `p0001`–`p0253` with `p0249` absent in the JP2 archive).
Eligibility: checked prior to Stage 1; single-volume 1827 London edition printed for Poole and Edwards, 12, Ave Maria Lane (printer colophon on p. 228: Rogerson and Co. Printers, Old Boswell-Court).

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS) | Next step: Stage 5 publication (`publish.py`, `carousel.py`, metrics, site build/deploy) by coordinator.

## Page map
- `p0001`: front cover (dark embossed leather, untitled)
- `p0002`: marbled pastedown with UCLA Children’s Book Collection bookplate
- `p0003`: marbled endpaper
- `p0004`–`p0007`: blank flyleaves (pencil marks on `p0004`, `p0005`)
- `p0008`: engraved frontispiece (“TRUE CHARITY. / Page 200.”; “Drawn by Harvey.” / “Engraved by J. Mᶜ Gahey.”; “London, Published by Poole & Edwards, 12 Ave Maria Lane, 1827.”)
- `p0009`: title page (*TRUE CHARITY: / OR, / A TALE / OF THE YEAR 1800. / BY THE AUTHOR OF / “MORAL TALES.”* / Lord Bacon epigraph / London: Printed for Poole and Edwards, (Successors to Scatcherd and Letterman,) 12, Ave Maria Lane. 1827.)
- `p0010`: blank verso of title page
- `p0011`–`p0013`: Preface (pp. [v], vi, vii)
- `p0014`: blank verso of Preface
- `p0015`–`p0242`: novel body, printed pages [1]–228 continuously (`leaf - 14 = printed page`; p. 142 at `p0156` misnumbered `42` in print):
  - `p0015` (p. [1]): Chapter I — An Introduction
  - `p0021` (p. 7): Chapter II — Family Pride
  - `p0033` (p. [19]): Chapter III — A Dying Request
  - `p0048` (p. [34]): Chapter IV — A Family Sketch
  - `p0061` (p. [47]): Chapter V — A Visit
  - `p0085` (p. [71]): Chapter VI — A Farewell
  - `p0106` (p. [92]): Chapter VII — A Discovery
  - `p0132` (p. [118]): Chapter VIII — Deception
  - `p0163` (p. [149]): Chapter IX — Delusion
  - `p0193` (p. [179]): Chapter X — Reconciliation
  - `p0231` (p. [217]): Chapter XI — Conclusion
  - `p0242` (p. 228): FINIS. + printer colophon (“Rogerson and Co. Printers, Old Boswell-Court.”)
- `p0243`–`p0245`: blank flyleaves
- `p0246`–`p0247`: marbled endpaper and pastedown
- `p0248`: back cover
- `p0250`–`p0251`: colour cards
- `p0252`–`p0253`: blank scan frames

Scan check: all 7 contact sheets, pixel-extent height check across all body leaves (median 998×1800, 0 outliers), and 15 full-size leaves (`p0008`, `p0009`, `p0011`, `p0012`, `p0013`, `p0015`, `p0048`, `p0085`, `p0132`, `p0163`, `p0193`, `p0210`, `p0231`, `p0241`, `p0242`) checked 2026-12-17; problems: none. Printed pages [1]–228 run continuously with zero missing, duplicated, clipped, or obscured text leaves.

## Decisions
- Cover image uses the full-colour title page (`p0009`) because the front board (`p0001`) is untitled dark leather.
- Engraved frontispiece (`p0008`) cropped as `images/p0008-1.jpg` and set as `frontispiece: "p0008-1"` in `book.json`.
- Working page images cached in Drive folder `1Xhy-JsCogOZCbAFWUqodu7-OKnX8bzv7` (8 parts, 59.6 MB).
- Explicit chapter titles (`Chapter I. An Introduction` through `Chapter XI. Conclusion`) configured in `book.json` `divisions` because each chapter’s verse epigraph sits between `# Chapter N.` and `[[subtitle]]`.
- `keep_hyphens: ["p0112"]` set for `deep-drawn`.
- Stage 4 zoomed-crop verification resolved all judge/preflight spots:
  - `p0197`: `lest` confirmed roman (not italic; Flash edit confirmed).
  - `p0214`: `(` before `swiftness` confirmed to be verso bleed-through from `p0213`, removed cleanly (not `[[corr]]`).
  - `p0074`: nested double quote `“...“Lieutenant Charles Fitz-Osborne...to the charge.”` confirmed as printed (kept unmarked).
  - `p0156`: printed folio `42` (for 142) confirmed as printed.
  - `p0193`: `23d inst. after` confirmed abbreviation.
  - 12 unmistakable 1827 printer’s errors confirmed on zoomed crops and marked `[[corr printed|corrected]]`: `p0027` (`abode.` → `abode,`), `p0059` (`energy,” this` → `energy, “this`), `p0068` (`consequences,,` → `consequences,`), `p0089` (`unusally` → `unusually`), `p0167` (`ubdue` → `subdue`), `p0178` (`No;` → `“No;`), `p0200` (`she?` → `she?”`), `p0226` (`have` → `“have`), `p0236` (`L——”` → `L——,`), `p0238` (`Christian.”` → `Christian.`), `p0239` (`of of` → `of`, `Algernón` → `Algernon`).
- Full-volume `_djvu.txt` completeness check (`worddiff.py`): 0 dropped lines/words across body (`flagged=1` on `p0008` frontispiece imprint only).
- Spot-read frontispiece (`p0008`), title page (`p0009`), Preface (`p0011`–`p0013`), embedded letters (`p0141`, `p0179`–`p0180`, `p0220`), and ending (`p0241`–`p0242`) against scans; inspected rendered HTML (`index.html`, `01.html`, `03.html`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (scan check, Drive cache, crops, draft prep) | 2026-12-17 | — | p0008–p0242 | 235 leaves, 100% PASS |
| Stage 2 (Pro draft) | 2026-12-17 | Gemini Pro | p0008–p0242 | 235/235 leaves, 10 batches |
| Stage 3 (Flash verify + blind Pro judge) | 2026-12-17 | Gemini Flash / Pro | p0008–p0242 | 3 Flash edits applied (0 skipped); 2 spots judged |
| Stage 4 (spot-reads, crops, `worddiff.py`, `preflight.py`) | 2026-12-17 | — | p0008–p0242 | 45,037 reading words; 12 `[[corr]]`; 1 bleed-through fix (`p0214`); `preflight.py` PASS |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-17 | `preflight PASS: true-charity-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 10, folios 2, quote-balance 1, serial-commas 2, lowercase-after-stop 1, catchwords 1 — tools@0d6dbe62a 2026-12-17` | — | Ready for publication |

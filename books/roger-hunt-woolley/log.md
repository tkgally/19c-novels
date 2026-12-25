# Roger Hunt — Celia Parker Woolley (1892)

IA: `rogerhuntanovel00wool` (Boston Public Library; 396 leaves, 360 ppi).
Eligibility: checked 2026-12-25 (see `data/queue.json`): original English novel published in 1892 (Boston and New York: Houghton, Mifflin and Company / The Riverside Press, Cambridge; 1 vol., 370 pp.; Wright III, 6099); author Celia Parker Woolley (1848–1918); no free digital reading edition and no post-1914 print edition.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, `0 to fix`, `0 waived`; rendered HTML checked) | Next step: Stage 5 (publish via `tools/publish.py roger-hunt-woolley`, carousel `cover`, metrics/sessions/deploy).

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (navy cloth, gold title `ROGER HUNT` and `CELIA • PARKER • WOOLLEY`) → cropped to `images/cover.jpg` (580×1000, left library spine label removed)
- `p0002`–`p0003`: front endpapers (`p0003` Boston Public Library bookplate)
- `p0004`: IA digitization notice
- `p0005`–`p0007`: blank flyleaves
- `p0008`: publisher’s list (“By Celia P. Woolley.”, 3 titles, Houghton, Mifflin and Company) — omitted
- `p0009`: title page (`ROGER HUNT / BY / CELIA PARKER WOOLLEY … 1892`, with Emerson epigraph and Riverside Press device) → device cropped to `images/p0009-1.jpg` (464×600, greyscale)
- `p0010`: copyright notice (`Copyright, 1892, BY CELIA PARKER WOOLLEY. … The Riverside Press, Cambridge, Mass., U.S.A. Electrotyped and Printed by H. O. Houghton & Co.`) — JSON only (`reading: false`)
- `p0011`: dedication (`To / J. H. W.`)
- `p0012`: blank verso (`[[blank]]`)
- `p0013`–`p0382`: novel text, pp. [1]–370 (numbered pp. 2–370 continuous, zero gaps or duplicates; 23 chapters):
  - `p0013` (p. [1]): Chapter I (`I.`)
  - `p0023` (p. 11): Chapter II
  - `p0037` (p. 25): Chapter III
  - `p0051` (p. 39): Chapter IV
  - `p0066` (p. 54): Chapter V
  - `p0084` (p. 72): Chapter VI
  - `p0104` (p. 92): Chapter VII (ends `p0114`, p. 102)
  - `p0115` (p. 103): Chapter VIII
  - `p0136` (p. 124): Chapter IX (ends `p0147`, p. 135)
  - `p0148` (p. 136): Chapter X
  - `p0167` (p. 155): Chapter XI
  - `p0185` (p. 173): Chapter XII
  - `p0206` (p. 194): Chapter XIII
  - `p0219` (p. 207): Chapter XIV
  - `p0240` (p. 228): Chapter XV
  - `p0251` (p. 239): Chapter XVI
  - `p0270` (p. 258): Chapter XVII
  - `p0291` (p. 279): Chapter XVIII
  - `p0315` (p. 303): Chapter XIX (ends `p0336`, p. 324)
  - `p0337` (p. 325): Chapter XX
  - `p0352` (p. 340): Chapter XXI
  - `p0359` (p. 347): Chapter XXII
  - `p0374` (p. 362): Chapter XXIII (ends `p0382`, p. 370: “He never will.”)
- `p0383`–`p0384`: blank leaves
- `p0385`–`p0389`: publisher’s advertisements (“Books of Fiction selected from the Publications of Houghton, Mifflin & Company.”) — omitted
- `p0390`–`p0392`: blank flyleaves
- `p0393`: rear endpaper (BPL barcode)
- `p0394`: back cover
- `p0395`: colour card (`hidden_leaves`)

Transcribed leaves: `p0009`–`p0382` (374 leaves: 373 printed + 1 blank verso `p0012`).

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), 14 full-size leaves (`p0008`, `p0009`, `p0010`, `p0011`, `p0013`, `p0051`, `p0114`, `p0187`, `p0194`, `p0240`, `p0315`, `p0359`, `p0374`, `p0382`), and automated scandata + PIL ink-extent/dimension scan checked 2026-12-25; problems: none.

## Decisions
- Cover image (`images/cover.jpg`, 580×1000): cropped from `--full` colour leaf `p0001` (front navy cloth cover with crisp gold lettering), trimming the narrow left library spine label (`0.068,0,1,1`). Visually verified; recommended carousel kind: `cover`.
- Title-page publisher’s device (`images/p0009-1.jpg`, 464×600, greyscale): cropped from `--full` leaf `p0009` (The Riverside Press, “Tout bien ou rien”). Visually verified.
- Drive cache: 11 zip parts (81.2 MB, 396 leaves) uploaded to per-book subfolder `roger-hunt-woolley` (`11gJLgeO5dOhNb-aqpzdN01xJTscYqc21`) inside “19C Novels”.
- Stage 4 scan-crop verification & fixes:
  - Added blank verso `p0012.txt` (`[[page ?]]\n\n[[blank]]`) for `leaves` continuity; removed drop-head title `ROGER HUNT.` above `# I.` on `p0013`.
  - Judge spots (all 5 checked on magnified crops): `p0039` confirmed `to fill in the pause.`; `p0071` confirmed printed stray period `for. a` → marked `[[corr for.|for]]`; `p0112` confirmed `test it was Eleanor’s`; `p0229` fixed `think——Need` → `think—Need` (single em-dash followed by wide sentence-break space on scan); `p0332` confirmed `of this kind! He was`.
  - Unjudged inline markup (1): `p0316` confirmed roman `Respectfully,` (not italic).
  - Eight crop-confirmed printer’s errors marked `[[corr]]`: `p0071` `for.`→`for`, `p0075` `wtih`→`with`, `p0116` `undertakn`→`undertaken`, `p0126` `peeople`→`people`, `p0158` `Vigil`→`Virgil`, `p0176` `commerical`→`commercial`, `p0233` `realling`→`recalling`, `p0371` `the`→`she`.
  - `rare-forms` (3): `p0180` `dif’rent`, `p0198` `upsettin’`, `p0361` `cemet’ry` — all 3 confirmed on magnified crops as intentional dialect and kept unmarked.
  - `catchwords` (1): `p0091`→`p0092` `He had | had a foolish hope` — confirmed on magnified crops as grammatical pluperfect (`had had`), not a catchword.
  - `hyphen-joins` (9): all 8 listed joins (`deadened`, `panegyrized`, `resembled`, `overgrown`, `assailing`, `gentleness`, `dominate`, `offending`) verified as solid words.
  - `worddiff.py`: `djvu=92663 ours=89943 flagged=29` — all 29 are IA digitization notice (`p0004`), rear publisher ads (`p0385`–`p0389`), or running headers (`ROGER HUNT.`) / `_djvu.txt` OCR noise; 0 dropped lines or sentences.
  - Rendered HTML preview (`index.html`, `01.html` title page + `p0009-1.jpg`, `02.html` dedication, `03.html` Chapter I, `21.html` Chapter XIX letter, 25 reading divisions, 87,899 reading words / 87,925 total JSON words) inspected and verified.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch/prep/check/cache/crops) | 2026-12-25 | — | 396 leaves (373 to transcribe) | PASS; 11 Drive parts uploaded; cover + title ornament cropped |
| Stage 2 (draft) | 2026-12-25 | Gemini Pro + ocr_fallback | 373 (`p0009`–`p0011`, `p0013`–`p0382`) | 368 direct Pro + 5 `ocr_fallback.py` (`p0090`–`p0094`) |
| Stage 3 (verify + judge) | 2026-12-25 | Gemini Flash + Gemini Pro | 373 | 8 Flash edits; 5 blind Pro judge spots (`draft: 4, verified: 1`) |
| Stage 4 (spot-checks + preflight) | 2026-12-25 | — | 374 (`p0009`–`p0382` incl. blank `p0012`) | `worddiff.py` 0 drops; 8 `[[corr]]`; 0 waivers; `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-25 | `preflight PASS: roger-hunt-woolley v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, rare-forms 3, serial-commas 4, catchwords 1 — tools@8e938f721 2026-12-25` | — | Ready for Stage 5 publication (87,899 reading words; 8 `[[corr]]`) |

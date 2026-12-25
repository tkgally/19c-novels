# Roger Hunt — Celia Parker Woolley (1892)

IA: `rogerhuntanovel00wool` (Boston Public Library; 396 leaves, 360 ppi).
Eligibility: checked 2026-12-25 (see `data/queue.json`): original English novel published in 1892 (Boston and New York: Houghton, Mifflin and Company / The Riverside Press, Cambridge; 1 vol., 370 pp.; Wright III, 6099); author Celia Parker Woolley (1848–1918); no free digital reading edition and no post-1914 print edition.

## Status
Stage reached: Stage 1 complete (scan downloaded, completeness verified PASS, Drive cache uploaded, cover and title-page ornament cropped, initial `book.json`/`source.json`/`log.md` written) | Next step: Stage 2 (Pro drafting of `--pages p0009-p0011,p0013-p0382`, 373 leaves).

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
- `p0012`: blank verso
- `p0013`–`p0382`: novel text, pp. [1]–370 (numbered pp. 2–370 continuous, zero gaps or duplicates; 23 chapters):
  - `p0013` (p. [1]): Chapter I (`ROGER HUNT. / I.`)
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

Transcription range: `--pages p0009-p0011,p0013-p0382` (373 pages total).

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), 14 full-size leaves (`p0008`, `p0009`, `p0010`, `p0011`, `p0013`, `p0051`, `p0114`, `p0187`, `p0194`, `p0240`, `p0315`, `p0359`, `p0374`, `p0382`), and automated scandata + PIL ink-extent/dimension scan checked 2026-12-25; problems: none. Printed page numbers run continuously pp. [1]–370 with zero missing, duplicated, torn, blank, or clipped leaves; the only 3 body pages with ink height span < 0.72 (`p0114`, `p0147`, `p0336`) are normal short chapter-ending pages.

## Decisions
- Cover image (`images/cover.jpg`, 580×1000): cropped from `--full` colour leaf `p0001` (front navy cloth cover with crisp gold lettering), trimming the narrow left library spine label (`0.068,0,1,1`). Visually verified.
- Title-page publisher’s device (`images/p0009-1.jpg`, 464×600, greyscale): cropped from `--full` leaf `p0009` (The Riverside Press, “Tout bien ou rien”). Visually verified.
- Drive cache: 11 zip parts (81.2 MB, 396 leaves) uploaded to per-book subfolder `roger-hunt-woolley` (`11gJLgeO5dOhNb-aqpzdN01xJTscYqc21`) inside “19C Novels”.
- Typography notes for transcription:
  - Chapter openings use initial capital + small caps for the first word (e.g. `I<sc>t</sc>`, `T<sc>here</sc>`), not drop initial + full caps.
  - Classic Riverside Press spaced contractions (`did n’t`, `It ’s`, `He ’s`) appear in dialogue (e.g. `p0359`); follow `prompts/transcribe.md` spacing rules.
  - Contains Emerson verse epigraph on title page (`p0009`) and repeated in body (`p0194`, p. 182), plus embedded letters (e.g. `p0315`–`p0316`). No body illustrations or footnotes observed.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch/prep/check/cache/crops) | 2026-12-25 | — | 396 leaves (373 to transcribe) | PASS; 11 Drive parts uploaded; cover + title ornament cropped |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

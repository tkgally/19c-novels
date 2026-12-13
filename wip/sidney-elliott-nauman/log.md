# Sidney Elliott: A Novel — Mary D. Nauman (1869)

IA: `sidneyelliottnov00naum` (The Library of Congress; 252 leaves, 300 ppi).
Eligibility: re-checked 2026-12-13 (see `data/queue.json`): original English novel published in 1869 (Philadelphia: Claxton, Remsen & Haffelfinger, 1 vol., first ed.; Mary Dummett Nauman, 1839–1920). Complete 300 ppi Library of Congress scan (`_jp2.zip` present), no free digital reading edition elsewhere, no post-1914 print edition (only a 1970 Lost Cause Press microform record), published before 1914.

## Status
Stage reached: Stage 2 complete (231/231 Pro drafts verified & normalized, 0 recitation blocks; 10 Stage 3 Flash verify batches prepared) | Next step: Stage 3 Flash verification (`verify/batches/batch-01.md`–`batch-10.md`).

## Page map
- `p0000`: colour card (`hidden_leaves`, `addToAccessFormats=false`)
- `p0001`: front cover (plain dark library binding, no readable title)
- `p0002`–`p0003`: marbled endpapers (Library of Congress bookplate on `p0002`)
- `p0004`–`p0008`: blank flyleaves
- `p0009`: half-title (“SIDNEY ELLIOTT.”, [i])
- `p0010`: blank ([ii])
- `p0011`: title page (“SIDNEY ELLIOTT: / A NOVEL. / BY / M. D. NAUMAN. / ‘All things come round to him who will but wait.’ — LONGFELLOW. / [C R H publisher shield device] / PHILADELPHIA: / CLAXTON, REMSEN & HAFFELFINGER, / 819 & 821 MARKET STREET, / 1869.”, [iii]; library pencil marks and LC 1869 stamp omitted from text)
- `p0012`: copyright verso (`Entered according to Act of Congress, in the year 1869, by CLAXTON, REMSEN & HAFFELFINGER...`, `STEREOTYPED BY J. FAGAN & SON.`, `PRINTED BY MOORE BROS.`, [iv]; LC call-number pencil mark top right)
- `p0013`: dedication (“TO / The Memory / OF / MY FATHER.”, blackletter display line, [v])
- `p0014`: blank ([vi])
- `p0015`: Preface (`PREFACE.`, signed `M. D. N.`, printed page `vii` at bottom right)
- `p0016`: blank ([viii])
- `p0017`–`p0019`: Contents (`CONTENTS.`, Chapters I–XXVII, printed pages `ix`–`xi`; note Contents prints Ch. XI as p. 65 whereas Ch. XI begins on p. 66 / `p0074`)
- `p0020`: blank ([xii])
- `p0021`–`p0243`: novel text, Chapters I–XXVII, printed pages `13`–`235` (223 pages, continuous, zero gaps or duplicates; leaf = printed page + 8; `THE END.` on `p0243` / p. 235)
- `p0244`–`p0247`: blank flyleaves
- `p0248`–`p0249`: marbled endpapers
- `p0250`: back cover with Library of Congress barcode
- `p0251`: colour card (`hidden_leaves`, `addToAccessFormats=false`)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), adaptive pixel-extent height scan across all 252 leaves (all 20 short body pages verified as chapter endings/book end; zero torn corners, clipped lines, or dimension anomalies outside the two colour cards), and 16 full-size leaves (`p0009`, `p0011`–`p0013`, `p0015`, `p0017`–`p0019`, `p0021`–`p0022`, `p0074`, `p0091`, `p0144`, `p0200`, `p0240`, `p0243`) inspected 2026-12-13; problems: none.

## Decisions
- `images/cover.jpg`: full-colour title page (`p0011`, 611×1000) because the plain dark library binding (`p0001`) has no readable title.
- `images/p0011-1.jpg`: Claxton, Remsen & Haffelfinger `C R H` shield device from title page `p0011` (369×399, greyscale, registered in `ornaments`).
- Non-text leaves (`p0000`–`p0008`, `p0010`, `p0014`, `p0016`, `p0020`, `p0244`–`p0251`) excluded from drafting batches; internal blank versos (`p0010`, `p0014`, `p0016`, `p0020`) will be written as `[[blank]]` leaves in `pages/` before compilation.
- Typography notes observed on scans:
  - Preface (`p0015`) and all 27 chapters open with a 2-line drop initial followed by full capitals (e.g., `GOOD`, `A DARK`, `THE`, `THERE`, `WE`), NOT small capitals.
  - `p0021` (Chapter I) prints a drop-head title (`SIDNEY ELLIOTT.` + rule) above `CHAPTER I.` and signature `2` at bottom left (both omitted per house rules); chapter-opening pages print their folio at bottom right (`vii`, `ix`, `13`, `66`, `192`, `232`, etc.).
  - Spaced contractions printed in text (`I ’m`, `Don ’t`) are closed up per `notes/style.md`.
  - Scattered short verse quotations (`<verse>`) throughout chapters, plus a centered monument epitaph on `p0091` (p. 83).
  - Early printed misprints noted for Stage 4 verification: Contents (`p0018`) lists Ch. XI as p. 65 (actually p. 66, `p0074`); `p0144` (p. 136) prints a single closing quote (`expected.’`) at the end of a double-quoted speech.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (scan & cache) | 2026-12-13 | — | 252 | Drive folder `1HEf_4E1nIE3MAr4zQ7aQMo_mG-DV_37b` (6 parts, 46.7 MB); `cover.jpg` + `p0011-1.jpg` verified; 10 draft batches prepared (`231` text pages) |
| Stage 2 (draft) | 2026-12-13 | Gemini Pro (`pro`) | 231 | `231/231` complete, 0 recitation blocks, 0 folio issues, 0 `〓`, all 29 headings intact; `normalize.py` updated 62 files; 10 Flash verify batches prepared |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

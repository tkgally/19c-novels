# Sidney Elliott: A Novel — Mary D. Nauman (1869)

IA: `sidneyelliottnov00naum` (The Library of Congress; 252 leaves, 300 ppi).
Eligibility: re-checked 2026-12-13 (see `data/queue.json`): original English novel published in 1869 (Philadelphia: Claxton, Remsen & Haffelfinger, 1 vol., first ed.; Mary Dummett Nauman, 1839–1920). Complete 300 ppi Library of Congress scan (`_jp2.zip` present), no free digital reading edition elsewhere, no post-1914 print edition (only a 1970 Lost Cause Press microform record), published before 1914.

## Status
Stage reached: Stage 4 complete (`preflight.py --skip-epubcheck --skip-odt`: `0 to fix, 0 waived`) | Next step: Ready for coordinator final preflight (`epubcheck` + LibreOffice ODT) + HTML visual check + `publish.py` (`--kind title`).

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
- `p0017`–`p0019`: Contents (`CONTENTS.`, Chapters I–XXVII, printed pages `ix`–`xi`; note Contents prints Ch. X as “Friendly Discussions” vs heading “Friendly Discussion” on `p0068`, and lists Ch. XI as p. 65 whereas Ch. XI begins on p. 66 / `p0074`)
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
- Non-text leaves (`p0000`–`p0008`, `p0010`, `p0014`, `p0016`, `p0020`, `p0244`–`p0251`) excluded from drafting batches; the 4 internal blank versos (`p0010`, `p0014`, `p0016`, `p0020`) were written as `[[blank]]` leaves in `pages/` (`235` total page files `p0009`–`p0243`).
- Typography preserved as printed:
  - Preface (`p0015`) and all 27 chapters open with a 2-line drop initial followed by full capitals (`GOOD`, `A DARK`, `THE`, etc.), NOT small capitals.
  - The 1869 printer’s omission of an opening quotation mark before a two-line drop capital in the Preface (`p0015`) and Chapters VII, XII, and XX (`p0048`, `p0083`, `p0165`) is retained as printed and noted in `notes_on_text`.
  - `p0021` (Chapter I) drop-head title (`SIDNEY ELLIOTT.` + rule) and bottom-left signature `2` omitted per house rules.
  - Spaced contractions (`I ’m`, `Don ’t`) closed up; `’t is` / `’T is` retained where spaced as printed (`p0050`, `p0120`, `p0135`).
- Stage 3 & Stage 4 magnified crop verifications:
  - All 3 unjudged Flash markup edits (`p0101` `<i>is</i>`, `p0211` roman `undoubtedly`, `p0242` stanza break inside `<verse>`) verified on 2.5× crops / scan and kept.
  - All 5 judge spots verified on 2.5× crops: `p0113` (`I said, firmly.`), `p0135` (`“You are very`), `p0147` (`matter; to be sure;` — confirmed literal `;` sort, kept as printed), and `p0185` (`to my shy, proud`) confirmed; on `p0103` (`me,.`), 2.5× crop showed the dot below the baseline after `me,` is a paper speck (not a period) — reverted to `me,`.
  - On `p0091` (monument epitaph spot-read), 3× crop confirmed `“sough.”` had a faint paper speck under `”` rather than a printed period — fixed to `“sough”`.
  - Confirmed 3 unmistakable printed single-for-double quotation-mark errors on 2.5× crops and marked with `[[corr]]`: `p0119` (`[[corr ‘What|“What]]`), `p0129` (`[[corr mother?’|mother?”]]`), and `p0144` (`[[corr expected.’|expected.”]]`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (scan & cache) | 2026-12-13 | — | 252 | Drive folder `1HEf_4E1nIE3MAr4zQ7aQMo_mG-DV_37b` (6 parts, 46.7 MB); `cover.jpg` + `p0011-1.jpg` verified; 10 draft batches prepared (`231` text pages) |
| Stage 2 (draft) | 2026-12-13 | Gemini Pro (`pro`) | 231 | `231/231` complete, 0 recitation blocks, 0 folio issues, 0 `〓`, all 29 headings intact; `normalize.py` updated 62 files; 10 Flash verify batches prepared |
| Stage 3 (verify + blind judge) | 2026-12-13 | Gemini Flash (`flash`) + Gemini Pro (`pro`) judge | 231 | 8 Flash corr applied (0 skipped, 0 length outliers); all 3 unjudged markup edits (`p0101`, `p0211`, `p0242`) verified on scans and kept; blind judge settled 5 spots on 5 pages (`verified: 4, draft: 1`); 2.5× crops confirmed 4 verdicts and reverted speck `me,.` → `me,` on `p0103` |
| Stage 4 (preflight + worddiff + spot-reads) | 2026-12-13 | — | 235 | Added 4 internal blank versos (`p0010`, `p0014`, `p0016`, `p0020`); `worddiff.py`: `61,682` words vs `62,783` `_djvu.txt`, 2 flagged (only LC bookplate/barcode), 0 dropped lines/words; all `observe` items checked on scans (3 `[[corr]]` quote typos added, `p0091` speck period removed); `preflight.py --skip-epubcheck --skip-odt`: `0 to fix, 0 waived`; 32 divisions (30 reading + 2 JSON-only) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-13 | `preflight PASS: sidney-elliott-nauman v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 10, contents 1, serial-commas 1 — tools@621fc2ad3 2026-12-13` | periodic corpus audit | First publication (146th novel); 61,682 words, 3 `[[corr]]`, carousel title-page added, HTML preview & shield ornament verified |

# Stanley Huntingdon — Sydney J. Wilson (1886)

IA: `stanleyhuntingdo00wils` (The Library of Congress; 286 leaves).
Eligibility: re-checked 2026-12-21: original English novel by Sydney J. Wilson, published 1886 (Philadelphia: Press of J. B. Lippincott Company). No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, or Faded Page; no post-1914 print edition found via Google Search.

## Status
Stage reached: Published v1 | Next step: —

## Page map
- `p0000` colour card / ruler
- `p0001` front cover ("STANLEY HUNTINGDON")
- `p0002` inside front cover (Library of Congress Copyright Office bookplate)
- `p0003` floral endpaper
- `p0004`–`p0006` misbound duplicate leaves of printed pp. 6–8 (omitted from transcription; pp. 6–8 appear in their proper place at `p0012`–`p0014`)
- `p0007` title page (`STANLEY HUNTINGDON. / A NOVEL. / BY SYDNEY J. WILSON. / ... / PRESS OF J. B. LIPPINCOTT COMPANY, PHILADELPHIA. 1886.`)
- `p0008` copyright page (`Copyright, 1886, by SYDNEY J. WILSON.`)
- `p0009`–`p0010` Preface (pp. 3–4, dated Memphis, August 3, 1886, addressed to Dr. S. A. Rogers)
- `p0011`–`p0275` novel text, printed pp. 5–269 (`printed_page = leaf_num - 6`), Chapters I–XXV (all 25 chapters continuous, including Ch. XIV on `p0132`/p. 126), ending `THE END.` on `p0275` (p. 269)
- `p0276`–`p0281` blank rear leaves
- `p0282`–`p0283` floral endpapers
- `p0284` back cover (Library of Congress barcode)
- `p0285` back colour card / ruler

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), full pixel-extent/corner check across `p0007`–`p0275` (all 269 leaves uniform `1082x1800`, 0 short/torn/clipped pages), and 14 full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0011`, `p0012`, `p0053`, `p0101`, `p0138`, `p0144`, `p0182`, `p0225`, `p0260`, `p0275`) checked 2026-12-21; problems: none (aside from the 3 extra duplicate leaves `p0004`–`p0006` bound before the title page, excluded from transcription).

## Decisions
- Transcribe `p0007`–`p0275` (269 leaves), excluding `p0000`–`p0006` (cards, boards, endpapers, and misbound duplicate pp. 6–8) and `p0276`–`p0285` (blank rear leaves, endpapers, back board, card).
- Front cover `p0001` has clearly readable embossed gilt title lettering; cropped in colour to `images/cover.jpg` (614×1000). No interior illustrations; J. B. Lippincott stereotyper colophon device on copyright page `p0008` omitted.
- Drop-head book title `STANLEY HUNTINGDON.` above Chapter I on `p0011` omitted.
- `keep_hyphens`: `["p0093", "p0151"]` (`bed-post`, `wide-spread`).
- Scan-crop resolution of all 4 judged spots and preflight observe items:
  - `p0051`: `Oh-hé!` confirmed printed with acute accent.
  - `p0052`: `ears,—for` confirmed printed comma + em-dash (reverted Flash/judge `ears,-for`).
  - `p0184`: `poetical` confirmed unaccented (reverted Flash/judge hallucinated `poëtical`).
  - `p0206`: `other shore` confirmed no period (paper speck below baseline; reverted Flash/judge `other. shore`).
  - `p0219`: `supper’s gettin’ cold,—come!` confirmed (Flash caught dropped word `cold`).
  - All `rare-forms` (`shoutin’`, `forty-niner`, `auger`, `lauds`), `missing-stop` (6 reverential `He`/`His`), `quote-balance` (3), `verse-joins` (3), and `misprints` (`May —th`) confirmed genuine.
  - 3 unmistakable printer’s errors confirmed on scan crops and marked: `p0135` `[[corr manhoood|manhood]]`, `p0162` `[[corr contintinued|continued]]`, `p0170` `[[corr dimisses|dismisses]]`.
- `worddiff.py` against `stanleyhuntingdo00wils_djvu.txt`: 0 dropped lines or words across `p0007`–`p0275` (only 4 flagged regions at `p0007`/`p0275` corresponding to endpaper noise and excluded pre-title duplicate leaves).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-21 | Gemini Pro | 269 (`p0007`–`p0275`) | 11 batches, 0 recitation blocks; `normalize.py`: 126 files changed |
| Verify | 2026-12-21 | Gemini Flash | 269 (`p0007`–`p0275`) | 11 batches, 9 corrections applied (5 `[[break]]` confirmed on scan, 4 substantive spots) |
| Judge | 2026-12-21 | Gemini Pro | 4 spots on 4 pages | 4/4 `verified`; scan-crop audit kept `p0219` (`cold`) and reverted 3 false positives (`p0052`, `p0184`, `p0206`) |
| Preflight | 2026-12-21 | tools@7c8f12912 | 269 | `PASS` (0 to fix, 0 waived; EPUBCheck 0 errors, LibreOffice ODT OK; ~52,714 words, 3 `[[corr]]`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: stanley-huntingdon-wilson v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, quote-balance 3, verse-joins 3, accents 1, misprints 1, rare-forms 4, serial-commas 2, missing-stop 6 — tools@528e7f251 2026-12-21` | — | Ready for publication |

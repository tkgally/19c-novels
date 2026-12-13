# The Explanation; or, Agreeable Surprise — Anonymous [A Young Lady] (1773)

IA: `bim_eighteenth-century_the-explanation-or-agr_young-lady_1773_1` (Vol. I, 208 leaves) and `bim_eighteenth-century_the-explanation-or-agr_young-lady_1773_2` (Vol. II, 153 leaves); contributor: Internet Archive (microfilm, 800 ppi); 361 leaves total.
Eligibility: verified in queue before start (1773 English novel, complete 2-volume IA microfilm scans, no free digital reading edition, no post-1914 print edition).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, 0 to fix, 0 waived) | Next step: Publication by coordinator (`tools/publish.py explanation-anon`)

## Page map
- **Volume I (`p0000`–`p0207`, 208 leaves):**
  - `p0000`: Title page (Vol. I)
  - `p0001`: Blank verso (library stamp only)
  - `p0002`–`p0207`: Printed pp. 1–206, Letters I–XXV (`p0002` has ornamental headpiece `p0002-1` + drop-head title; `p0207` ends `THE END OF VOL. I.` with British Museum stamp `4 DE 58`)
- **Volume II (`p1000`–`p1152`, 153 leaves):**
  - `p1000`: Title page (Vol. II)
  - `p1001`: Blank verso (library stamp only)
  - `p1002`–`p1150`: Printed pp. 1–149, Letters XXVI–XLVI (`p1002` has ornamental headpiece `p1002-1` + drop-head title; `p1150` ends `THE END.`)
  - `p1151`: Publisher’s advertisement (`BOOKS Printed for F. and J. NOBLE.`, with British Museum stamp `4 DE 58`)
  - `p1152`: Blank final leaf

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), pixel-extent height scan across all 361 leaves (0 outliers; median 1115×1800, bright bbox 1049×1592), and 12 full-size leaves (`p0000`, `p0002`, `p0089`, `p0181`, `p0185`, `p0207`, `p1000`, `p1002`, `p1040`, `p1090`, `p1150`, `p1151`) checked 2026-12-13; problems: none. Continuous pagination Vol. I pp. 1–206 and Vol. II pp. 1–149, crisp 800-ppi microfilm scans throughout.

## Decisions
- Text leaves drafted: 358 leaves (`p0000`, `p0002`–`p0207`, `p1000`, `p1002`–`p1151`); blank leaves written as `[[blank]]`: `p0001`, `p1001`, `p1152`.
- Recitation fallback (`tools/ocr_fallback.py`): 1 page (`p0170`, Vol. I p. 169) hit a recitation filter during Pro drafting and was drafted via local Tesseract OCR + Gemini Pro JSONL corrections against the scan, then verified in the Flash second pass.
- Letter openings use a drop initial followed by full capitals (`YOU`, `IN`, `AGAIN`, etc.), transcribed in full capitals rather than `<sc>`.
- Omitted bottom-right catchwords, running headers (`The Explanation.`), drop-head titles above Letters I and XXVI, printer’s signatures (`VOL. I. B`, `H 3`, etc.), and British Museum acquisition stamps (`4 DE 58`).
- Cover image (`images/cover.jpg`) cropped from `--full` Vol. I title page (`p0000`), trimmed cleanly inside the microfilm border; headpiece ornaments `p0002-1.jpg` and `p1002-1.jpg` cropped and listed in `book.json` `ornaments`.
- 15 unmistakable printed errors marked `[[corr printed|corrected]]` after scan verification (including doubled words `he he` on `p0087`, `by by` on `p1056`, dropped syllable `bear-` on `p0203`, `a-agreed` on `p1064`, `high-ed` on `p0072`, `of` for `so` on `p0029`, dropped `I` on `p1041` and `p1049`, wrong accented sorts `interést`/`gentlè`/`bréast`/`arè`, and `condecension`/`bewixt`/`pefectly`). Duplicate `LETTER VII.` on `p0074` (Vol. I p. 73) preserved as printed.
- Full-volume `worddiff.py` against IA `_djvu.txt` on both volumes confirmed 0 dropped lines/sentences; `f↔s` rare-word and proper-name sweep confirmed 0 `f↔s` errors.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, inspect, Drive cache) | 2026-12-13 | — | 361 | 11 parts uploaded to Drive folder `1shaqfwYHKE-3SAc4GodDnJgeLFgylQqO`; `cover.jpg`, `p0002-1.jpg`, `p1002-1.jpg` verified |
| Stage 2 (draft) | 2026-12-13 | `gemini-4-neon-medium` (Pro) | 358 | 357 direct + 1 OCR fallback (`p0170`); `normalize.py` changed 157 files |
| Stage 3 (verify) | 2026-12-13 | `gemini-3.8-flash-tiered` (Flash) | 358 | 65 corrections applied, 0 skipped, 0 length outliers |
| Stage 3 (blind judge) | 2026-12-13 | `gemini-4-neon-medium` (Pro) | 35 (54 spots) | `draft: 41, verified: 12, neither: 1`; all 44 report items + 1 `[[cont]]` + 9 italic edits checked on scans |
| Stage 4 (preflight, worddiff, f↔s, HTML check) | 2026-12-13 | — | 361 | `preflight PASS` (0 to fix, 0 waived; `epubcheck` 0/0/0, LibreOffice ODT OK); 0 dropped lines, 0 `f↔s` errors, HTML verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-13 | `preflight PASS: explanation-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, folios 1, quote-balance 2, accents 2, rare-forms 1 — tools@04f50a908 2026-12-13` | — | Ready for publication |

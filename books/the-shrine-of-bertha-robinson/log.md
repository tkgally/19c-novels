# The Shrine of Bertha: A Novel — Mary Elizabeth Robinson (1794)

IA: `bim_eighteenth-century_the-shrine-of-bertha-a-_robinson-mary-elizabeth_1794_1` (243 leaves, 800 ppi microfilm) and `bim_eighteenth-century_the-shrine-of-bertha-a-_robinson-mary-elizabeth_1794_2` (239 leaves, 800 ppi microfilm); 482 leaves total. British Museum copy (stamp on Vol. I p. 232 and Vol. II p. 232).
Eligibility: re-checked 2027-01-01. `check_duplicate.py --ia ...` PASS (0 matches >= 10.0% across 421 published novels; max `matchless-rogue-anon`: 0.01% [2/25267 shared 8-word sequences]). Unrelated to Emma Robinson (`maid-of-orleans-robinson`). No free digital reading edition or post-1914 real print edition found.

## Status
Stage reached: Ready to publish (`preflight PASS`) | Next step: `tools/publish.py the-shrine-of-bertha-robinson` + `carousel.py add`.

## Page map
### Volume I (`p0000`–`p0242`, `hidden_leaves: []`)
- `p0000`: half-title ("SHRINE OF BERTHA, A NOVEL.")
- `p0001`: blank verso (pre-written `draft/p0001.txt`)
- `p0002`: title page Vol. I (used as `images/cover.jpg`)
- `p0003`: blank verso (pre-written `draft/p0003.txt`)
- `p0004`: dedication ("TO THE BEST OF MOTHERS… MARIA ELIZABETH ROBINSON. St. James’s Place, March the 12th, 1794.")
- `p0005`: Errata (Vol. I & Vol. II) — verified against text (`bein`→`bien`, `Mounsieur`→`Monsieur`, `boquets`→`bouquets` marked `[[corr]]`; other errata readings already clean or differed slightly on scan).
- `p0006`–`p0048`: printed pp. [1]–43 (`printed_page = leaf - 5`)
- `p0049`–`p0052`: SKIP (waived in `book.json` — first microfilm shot of pp. 44–47; `p0052` has a black bar obscuring the top of p. 47)
- `p0053`–`p0056`: printed pp. 44–47 (clean re-shot!)
- `p0057`–`p0241`: printed pp. 48–232 (`printed_page = leaf - 9`; ends `END OF THE FIRST VOLUME.` + BM stamp on `p0241`)
- `p0242`: black end leaf (skip)

### Volume II (`p1000`–`p1238`, `hidden_leaves: []`)
- `p1000`: half-title ("SHRINE OF BERTHA, A NOVEL.")
- `p1001`: blank verso (pre-written `draft/p1001.txt`)
- `p1002`: title page Vol. II
- `p1003`: blank verso (pre-written `draft/p1003.txt`)
- `p1004`–`p1228`: printed pp. [1]–225 (`printed_page = leaf - 1003`)
- `p1229`–`p1230`: SKIP (waived in `book.json` — exact duplicate microfilm exposures of `p1227`–`p1228`, printed pp. 224–225)
- `p1231`–`p1237`: printed pp. 226–232 (`printed_page = leaf - 1005`; Letter XLVII [misnumbered for LVII], ends `FINIS.` + BM stamp on `p1237`)
- `p1238`: black end leaf (skip)

Scan check: ALL 13 contact sheets (7 Vol. I + 6 Vol. II), PIL pixel-extent height scan across all 482 leaves (median h=1800, median ink span=1297; only `p0001`, `p1001`, `p1003`, `p1238` flagged), and 18+ full-size leaves inspected 2027-01-01. Continuous printed pagination pp. 1–232 in both volumes, zero missing/torn/clipped body pages. No illustrations or ornaments.

## Decisions
- Typography: uses **long `ſ`** (transcribed as `s`), **catchwords**, **printer's signatures**, and **running titles** (omitted).
- `p0212`: vertical ink streak obscures 8 single characters/pairs — replaced `〓` with `[[supplied …]]` from context.
- Scan-verified judge items: `p0069` `<i>Pere Leonard</i>` (no accent printed), `p0146` `[[corr EITZ-OWEN|FITZ-OWEN]]`, `p0180` `[[break]]` scene breaks, `p0232` `expectation:——`, `p1163` `S<sc>hrine</sc> is <i>yet</i> <sc>holy</sc>.`, `p0037` `DI. PERCIVAL.` kept as printed, `p1144`/`p1145` `"come, come,` kept as authorial repetition.
- 10 `[[corr]]` marks total (`p0043`, `p0081`, `p0093`, `p0121`, `p0146`, `p1022`, `p1055`, `p1067`, `p1140`, `p1152`) and 8 `[[supplied]]` marks on `p0212`.
- 6 `leaves` waivers in `book.json` for skipped rescanned/duplicate microfilm exposures (`p0049`–`p0052`, `p1229`–`p1230`). `source.hidden_leaves` kept strictly `[]`.
- `worddiff.py`: Vol. I `djvu=36402 ours=29136 flagged=168`, Vol. II `djvu=32677 ours=27313 flagged=124` (flags are long-`ſ` OCR noise, running headers, catchwords, and skipped duplicate run `p0049`–`p0052`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2027-01-01 | Gemini Pro | 470 + 4 blanks | 19 batches, 0 recitation blocks; `check-draft` 470/470 |
| Verify | 2027-01-01 | Gemini Flash | 474 | 19 batches; `review.py`: markup 64, words 127, punct 8, 1 unapplied (`p1163`) |
| Judge | 2027-01-01 | Gemini Pro (blind) | 105 (135 spots) | 4 slices; verified 72, draft 57, neither 6 |
| Scan check & preflight | 2027-01-01 | main / crops | 474 | `preflight PASS`, epubcheck 0/0/0, ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: the-shrine-of-bertha-robinson v1 — 0 to fix, 6 waived; to look at: hyphen-joins 10, folios 4, quote-balance 30, verse-joins 7, accents 7, catchwords 1 — tools@2143efc3a 2027-01-01` | corpus audit | 474 pages, ~56,871 words, 10 `[[corr]]`, 8 `[[supplied]]`, 6 `leaves` waivers |

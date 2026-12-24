# The Rencontre: Or, Transition of a Moment — Albinia Gwynn (1785)

IA: `bim_eighteenth-century_the-rencontre-or-trans_gwynn-albinia_1785_1` (Vol. I, 129 leaves), `bim_eighteenth-century_the-rencontre-or-trans_gwynn-albinia_1785_2` (Vol. II, 135 leaves) — Internet Archive Eighteenth Century collection (British Museum copy, 264 leaves total).
Eligibility: checked 2026-12-23 in `data/queue.json` (original 1785 English epistolary novel published anonymously “By a Lady”, attributed to Albinia Gwynn by Halkett & Laing and ESTC T69359; complete 800 ppi `_jp2.zip` scans for both volumes; no free digital reading edition; no post-1914 reset print edition; Rule 5 satisfied).

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, HTML/EPUB/ODT/JSON verified) | Next step: Stage 5 publish (`tools/publish.py rencontre-gwynn` & `tools/carousel.py add rencontre-gwynn --kind title`).

## Page map
- **Volume I (`p0000`–`p0128`, 129 leaves):**
  - `p0000` Vol. I title page (Dublin, 1785; `MDCCLXXXV.`)
  - `p0001` blank verso of title page (`[[blank]]`)
  - `p0002`–`p0006` Preface (pp. [iii]–vii)
  - `p0007` blank verso after Preface (`[[blank]]`)
  - `p0008`–`p0127` Vol. I text, Letters I–XXXII (pp. [1]–120, ending `END OF THE FIRST VOLUME.` with British Museum `25 OCT 52` stamp above)
  - `p0128` blank/black final verso
- **Volume II (`p1000`–`p1134`, 135 leaves):**
  - `p1000` Vol. II title page (Dublin, 1785; `M,DCC,LXXXV.`) — JSON only (`reading: false`)
  - `p1001` blank verso of title page (`[[blank]]`)
  - `p1002`–`p1134` Vol. II text, Letters I–XXIX (pp. [123]–255; title leaf counts as pp. [121]–[122], continuous pagination from Vol. I p. 120; ends cleanly with `MARIA MORDANT.` and `FINIS.`)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), 12 full-size leaves (`p0000`, `p0002`, `p0008`, `p0060`, `p0118`, `p0127`, `p1000`, `p1002`, `p1025`, `p1069`, `p1100`, `p1134`), and automated pixel-extent/dimension scan across all 264 prepared leaves checked 2026-12-24. Widths 1016–1105 px, heights 1800 px. Only 5 pixel-extent anomalies, all expected (`p0001`, `p0007`, `p1001` blank versos; `p0127`, `p1134` short volume-ending pages). Volume order confirmed on title pages; continuous pagination across both volumes; zero missing, duplicated, clipped, torn, or illegible text leaves.

## Decisions
- `images/cover.jpg` cropped from full-size colour Vol. I title page (`p0000`, 521×1000 px, 87 KB RGB) since the microfilm scan begins at the title page with no outer binding. Visually verified. No illustrations or ornaments in either volume (the British Museum stamp on `p0127` is a library stamp, not an ornament).
- Draft transcription covered 260 text leaves (`p0000,p0002-p0006,p0008-p0127,p1000,p1002-p1134`), plus 3 blank-verso page files (`p0001`, `p0007`, `p1001` marked `[[blank]]`) added in Stage 4 = 263 page files total (`p0128` is a trailing black verso frame after the final page of Vol. I).
- 70 pages triggered an automated recitation filter during direct drafting (`p0016`, `p0023`, `p0047`–`p0051`, `p0054`–`p0076`, `p0103`, `p0107`, `p0109`, `p0112`, `p0121`–`p0126`, `p1026`–`p1050`, `p1075`, `p1111`, `p1122`–`p1124`) and were drafted via `tools/ocr_fallback.py` (local Tesseract OCR + Gemini Pro JSONL corrections against scans; 0 skipped patches), then verified by Flash and blindly judged by Pro like all other pages.
- Stage 4 magnified scan-crop verification covered all 7 `judge/report.txt` items, 1 unjudged `[[cont]]` change (`p1012`), 4 unjudged inline-markup edits (`p1006`, `p1020`, `p1118`, `p1133`), all 3 pre-existing `[[corr]]` tags (`p0046`, `p1112`, `p1117`), and all `preflight.py` observe-list items (`accents`, `misprints`, `rare-forms`, `lowercase-after-stop`, `catchwords`, `quote-balance`, `missing-stop`).
  - Fixed 6 real transcription errors: `p0023` (`ïdle`→`idle` speck), `p0083` (`Iquestioned`→`I questioned`), `p1046` (`to do,—`→`to do.—`), `p1050` (`<i>ton</i>.`→`<i>ton</i>` speck), `p1062` (removed kept catchword `to`), `p1118` (`<i>Maria!</i>`→`Maria!` roman on scan).
  - Resolved `p1030` bottom-right dog-ear fold with `co[[supplied m]]pliments` and `my cha[[supplied rmer,]]` (confirmed on zoomed crop and noted in `notes_on_text`).
  - Marked 23 confirmed printer’s errors `[[corr printed|corrected]]` (all verified on zoomed crops): `p0015` `wholy`, `p0046` `mom nt`, `p0067` `uncomforable`, `p0073` `infinte`, `p0082` `fathe`, `p0099` `suceeeded`, `p0101` `hapiness`, `p0104` `lace` & `her.`, `p0125` `exceding`, `p1007` `th`, `p1009` `unreasonable!”`, `p1012` `friend,`, `p1031` `loook`, `p1042` `surpized`, `p1047` `solem`, `p1058` `ompliment` & `ffected`, `p1076` `premptory`, `p1091` `ealled`, `p1112` `returnsng`, `p1117` `enquried`, `p1123` `suplies`.
  - Kept confirmed 18th-century spellings and typography as printed (`tête á tête`, `á la mode`, `surprize`, `cloaths`, `expences`, `intreaties`, `chearful`, `inchanting`, `Maynard’s` / `Maynerd’s`, `variegate`, `if He`).
- Full-volume `worddiff.py` against IA `_djvu.txt` (both volumes) and 18th-century long-`ſ` `f↔s` rare-word/proper-name sweep confirmed zero dropped lines or `f↔s` misreads.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 | 2026-12-24 | — | 264 leaves (260 text) | IA fetch, prep, scan check PASS, Drive cache (11 parts, `1BJmfhWhGsHb5Nq3RJZf_e2T6cOcNHMoB`), cover crop, 11 draft batches |
| Stage 2 | 2026-12-24 | Gemini Pro | 260 | 190 direct + 70 `ocr_fallback.py` (0 skipped patches) |
| Stage 3 | 2026-12-24 | Gemini Flash + Pro judge | 260 | 61 Flash verify edits; 26 blind Pro judge spots on 24 pages (25 verified / 1 draft) |
| Stage 4 | 2026-12-24 | — | 263 | Crop verification, 6 transcription fixes, `p1030` `[[supplied]]`, 23 `[[corr]]`, `worddiff` + `f↔s` sweep, HTML check, `preflight.py` PASS |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | `preflight PASS: rencontre-gwynn v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 6, accents 1, rare-forms 1, serial-commas 2 — tools@09e3267f1 2026-12-24` | — | Ready for publication |

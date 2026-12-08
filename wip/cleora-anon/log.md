# Cleora: or, The Fair Inconstant — Anonymous (1752)

IA: `bim_eighteenth-century_cleora-or-the-fair-inc_1752` (Internet Archive, British Museum microfilm; 319 leaves, 800 ppi).
Eligibility: re-checked 2026-12-08:
- Rule 1: Complete, crisp 1-volume 800 ppi IA BIM microfilm scan (`_jp2.zip`, `_scandata.xml`, `_djvu.txt`, 319 leaves). Zero missing, torn, clipped, or illegible text pages; continuous pagination across front matter (`[i]`–`[xvi]`) and body prose (`[17]`–`316`, ending cleanly with `FINIS.`). Leaves `p0295`–`p0296` are verified identical microfilm duplicate retakes of pp. `294`–`295` (`p0293`–`p0294`).
- Rule 2: Original English novel published in 1752 (`1700 <= 1752 <= 1913`), divided into three Books (36 chapters total).
- Rule 3: No free digital reading edition found (checked Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, A Celebration of Women Writers, and web search).
- Rule 4: No post-1914 non-POD print edition found (cited in scholarship solely in the 1752 London edition).
- Rule 5: Published before 1914 (1752).

## Status
Stage reached: Stage 2 (Pro draft complete & normalized, Flash verify batches prepared) | Next step: Gemini Flash second-pass verification (`wip/cleora-anon/verify/batches/batch-01.md`–`batch-13.md`).

## Page map
- `p0000`: Half-title (`CLEORA: OR, The Fair Inconstant. A Recent and Authentic History.`, unnumbered `[i]`; typographic fleuron rules top and bottom)
- `p0001`: Blank verso of half-title (`[ii]`)
- `p0002`: Title page (`[iii]`, `MDCCLII.`; used for `images/cover.jpg`)
- `p0003`: Blank verso of title page (`[iv]`)
- `p0004`–`p0009`: `THE PREFACE.` — printed pp. `[v]` (unnumbered `p0004`), `vi`–`x` (`p0005`–`p0009`)
- `p0010`–`p0015`: `THE CONTENTS.` — printed pp. `[xi]`–`[xvi]` (unnumbered; lists Books I–III)
- `p0016`–`p0094`: **Book I** (*Our heroine’s adventures, at her first publick appearance on the stage of life.*), pp. `[17]`–`95` (`p0016` unnumbered drop-head `CLEORA: OR, The Fair Inconstant.` + `BOOK I.` + `CHAP. I.`, then `p0017`–`p0094` = pp. `18`–`95`, Chapters I–XI: `p0016`, `p0021`, `p0026`, `p0030`, `p0038`, `p0045`, `p0051`, `p0059`, `p0064`, `p0072`, `p0085`)
- `p0095`–`p0175`: **Book II** (*Adventures in her more advanced years.*), pp. `[ 96 ]`–`176` (`p0095` drop-head `CLEORA: OR, The Fair Inconstant.` + `BOOK II.` + `CHAP. I.`, Chapters I–IX: `p0095`, `p0102`, `p0111`, `p0117`, `p0125`, `p0133`, `p0145`, `p0149`, `p0171`)
- `p0176`–`p0294`, `p0297`–`p0317`: **Book III** (*Adventures in higher life than formerly, and in foreign parts.*), pp. `[ 177 ]`–`316` (`p0176` drop-head `CLEORA: OR, The Fair Inconstant.` + `BOOK III.` + `CHAP. I.`, Chapters I–XVI: `p0176`, `p0183`, `p0188`, `p0194`, `p0202`, `p0206`, `p0213`, `p0218`, `p0225`, `p0232`, `p0238`, `p0247`, `p0254`, `p0264`, `p0271`, `p0305`; ends on `p0317` = p. `316` with `FINIS.` and British Museum stamp `7 DE 71`)
- `p0295`–`p0296`: Excluded microfilm duplicate retakes of pp. `294`–`295` (identical to clean leaves `p0293`–`p0294`; listed in `source.hidden_leaves`)
- `p0318`: Blank rear endpaper (excluded; listed in `source.hidden_leaves`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), strict interior pixel-extent / text-height / ink-density scan across all 319 prepared leaves, `scandata.xml` continuity check, and 21 full-size leaves (`p0000`, `p0002`, `p0004`, `p0010`, `p0016`, `p0056`, `p0058`, `p0059`, `p0068`, `p0095`, `p0135`, `p0176`, `p0215`, `p0217`, `p0250`, `p0293`, `p0294`, `p0295`, `p0296`, `p0317`, `p0318`) inspected 2026-12-08; problems: none (0 missing, torn, clipped, or illegible text leaves; mild paper show-through on darker-contrast leaves such as `p0056`, `p0058`, `p0215`, `p0217` leaves every letter crisp and legible; `p0295`–`p0296` confirmed identical duplicate retakes of `p0293`–`p0294`).

## Decisions
- Transcribed leaf range: `0-294,297-317` (316 leaves total; excludes duplicate microfilm retakes `p0295`–`p0296` and trailing blank `p0318`).
- Typography notes for transcription: 1752 print with long s (`ſ` → `s`), bottom-right catchwords and printer’s signatures (omit), running left-margin single opening quotation marks (`‘` — omit line-start repeats), drop-cap initial followed by full capitals at chapter openings (transcribe in full capitals, not `<sc>`), and repeated drop-head title `CLEORA: OR, The Fair Inconstant.` above `BOOK I.`, `BOOK II.`, and `BOOK III.` (omit repeated drop-head above Books).
- No woodcut illustrations, headpieces, or tailpieces in the volume (only plain horizontal printer’s rules and typographic fleuron bars on the half-title). `images/cover.jpg` cropped from full-resolution title page (`p0002`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-08 | Gemini Pro (`pro`) | 316 (`p0000`–`p0294`, `p0297`–`p0317`) | 13 batches, 0 recitation blocks, 0 missing/refused, 0 bad folios, 0 `〓`, 0 leftover `ſ`; `normalize.py` touched 161 files; all 12 batch boundaries + `p0294`→`p0297` verified continuous |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

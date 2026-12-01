# Antipathy: Or, The Confessions of a Cat-hater (John Ainslie, 1836)

## Status

- **Stage:** Published v1 (2026-12-01)
- **Started:** 2026-12-01
- **Transcribed range:** `p0005`–`p0315` (311 leaves), `p1005`–`p1287` (283 leaves), `p2005`–`p2323` (319 leaves) — **913 leaves total** (including 3 blank title-page versos `p0008`, `p1008`, `p2008`).

## Verification, Audit & Preflight

- **Stage 2 (Gemini Pro draft):** 913/913 leaves drafted directly by Gemini Pro across 37 batches with **0 recitation blocks** and **0 fallback pages**; normalized (`193` files normalized).
- **Stage 3 (Gemini Flash second pass & blind Pro judge):** 913/913 leaves verified independently by Gemini Flash across 37 batches (`31` corrections applied, `0` real skipped; `3` `[[cont]]` removals on `p0280`, `p2055`, `p2135` verified as genuine indented paragraphs on scans). Blind Pro judge settled `15` spots on `15` pages (`11` verified, `4` draft).
- **Stage 4 (Scan inspections & word-stream diff):**
  - Full `_djvu.txt` word-stream diff across all three volumes (160,753 words): **0 dropped lines or sentences**; caught that the second paragraph on `p1107` belongs inside footnote `*` (moved to `[[fn cont]]`).
  - Visually checked all `4` `judge/report.txt` items on scans, overturning `p2031` (omitted running head `ANTIPATHY.`), `p2322` (`cobwebbed` broken across line end), and `p1184` (`First he de-` joining `scribed` on `p1185`), and marking `p0138` `[[corr Monogymia|Monogynia]]`.
  - Visually checked all `28` `quote-balance` items (catching `1` missing `[[cont]]` on `p2198` and marking `26` compositor quotation-mark errors), all `19` `rare-forms`, `accents`, `catchwords`, `verse-joins`, `p1166` folio `.58` → `[[page 158]]`, `p1213` / `p2218` `[[cont]]` after `</verse>`, and `p0209` `one-eyed` (`keep_hyphens`). Total `[[corr]]` marks: `56`.
- **Stage 5 (Blind sampled audit):** `audit_sample.py` on 6 random pages (`p0156`, `p0191`, `p1205`, `p1224`, `p2024`, `p2094`) with fresh Gemini Pro subagent: **30/30 planted errors found (100% recall)** (`capital 1/1`, `dropped word 6/6`, `letter 6/6`, `modernized 5/5`, `punctuation 6/6`, `real word 6/6`), **0 candidates**, **0 real errors**.
- **Preflight stamp:** `preflight PASS: antipathy-ainslie v1 — 0 to fix, 0 waived; to look at: hyphen-joins 15, joins 1, folios 4, verse-joins 2, accents 2, rare-forms 13, serial-commas 5, lowercase-after-stop 2, catchwords 1 — tools@c0f508ed 2026-12-01` (W3C `epubcheck`: 0 fatals / 0 errors / 0 warnings; LibreOffice ODT→PDF: OK; `quote-balance`: 0 warnings).

## Source & Leaf Map

All three 500 ppi UIUC scans on the Internet Archive were downloaded, prepared into working greyscale images (958 total leaves), and visually inspected across all 24 contact sheets plus 200+ full-size leaves. Zero missing leaves, zero duplicated scans, zero clipped or obscured pages, and zero illustrations or ornaments.

### Volume I (`antipathyorconfe01ains`, 326 leaves: `p0000`–`p0325`)
- `p0000`–`p0004`: Front cover, pastedown, UIUC bookplate (`823 / Ai 55a / v. 1`), flyleaves (omitted).
- `p0005`: Half-title (`ANTIPATHY. / VOL. I.`).
- `p0006`: Printer’s imprint (`LONDON: / SCHULZE AND CO. 13, POLAND STREET.`).
- `p0007`: Title page (with presentation ink inscription at top: *“With the Author’s respects”*); used in colour for `images/cover.jpg`.
- `p0008`: Blank verso of title page.
- `p0009`–`p0036`: `EDITOR’S INTRODUCTION.` (printed pp. `v`–`xxxii`).
- `p0037`–`p0041`: `INTRODUCTION.` (printed pp. `[1]`–`5`).
- `p0042`–`p0315`: Novel body, Chapters I–XIII (printed pp. `[6]`–`279`; `p0150` misprinted `141` for `114`; two consecutive chapters printed `CHAPTER XII.` at `p0260` and `p0281`; ends `END OF VOL. I.` + Schulze colophon on `p0315`).
- `p0316`–`p0325`: Blank verso, trailing flyleaves, back cover, calibration cards (omitted).

### Volume II (`antipathyorconfe02ains`, 298 leaves: `p1000`–`p1297`)
- `p1000`–`p1004`: Front cover, pastedown, UIUC bookplate, blank flyleaf (omitted).
- `p1005`: Half-title (`ANTIPATHY. / VOL. II.`).
- `p1006`: Printer’s imprint.
- `p1007`: Title page (`VOL. II.`).
- `p1008`: Blank verso of title page.
- `p1009`–`p1287`: Novel body, Chapters I–XI (printed pp. `[1]`–`279`; `p1060` misprinted `CHAPTER II.` for `CHAPTER IV.`; `p1166` folio printed `.58` for `158`; split footnote across `p1283`–`p1284`; ends `END OF VOL. II.` + Schulze colophon on `p1287`).
- `p1288`–`p1297`: Blank verso, trailing flyleaves, back cover, calibration cards (omitted).

### Volume III (`antipathyorconfe03ains`, 334 leaves: `p2000`–`p2333`)
- `p2000`–`p2004`: Front cover, pastedown, UIUC bookplate, blank flyleaves (omitted).
- `p2005`: Half-title (`ANTIPATHY. / VOL. III.`).
- `p2006`: Printer’s imprint.
- `p2007`: Title page (`VOL. III.`).
- `p2008`: Blank verso of title page.
- `p2009`–`p2323`: Novel body, Chapters I–[XIV] + `CONCLUDING CHAPTER. / BY THE EDITOR.` (printed pp. `[1]`–`315`; original print skips `CHAPTER VII.`, prints `CHAPTER VIII.` twice at `p2144` and `p2175`, and prints `CHAPTER VIII.` at `p2298` after `CHAPTER XIII.`; `p2316` ends `END OF MR. BUTLER’S MANUSCRIPT.`; `p2323` ends `THE END.` + Schulze colophon).
- `p2324`–`p2333`: Blank verso, trailing flyleaves, back cover, calibration cards (omitted).

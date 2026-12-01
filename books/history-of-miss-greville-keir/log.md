# The History of Miss Greville (1787) — digitization log

## Status

- **Stage:** Published (`books/history-of-miss-greville-keir/` v1, 2026-11-30).
- **Preflight stamp:** `preflight PASS: history-of-miss-greville-keir v1 — 0 to fix, 0 waived; to look at: hyphen-joins 13, folios 2, quote-balance 22, verse-joins 2, rare-forms 8, serial-commas 1 — tools@66446292 2026-12-01`
- **Blind sampled audit:** 6 random pages (`p0242`, `p1055`, `p1253`, `p2080`, `p2104`, `p2180`, `--min-chars 450`), recall `29/29` (`100%`), `0` real errors (1 candidate on `p2104` was `# Letter LXXXIX.` title-case heading vs printed all-caps).
- **Started:** 2026-11-30
- **Author:** Elizabeth Keir (née Rae, 1746–1834); published anonymously as “By the Author of Interesting Memoirs” (older catalogues, including pencil notes on the BPL scans, misattributed it to Susanna Harvey Keir, 1747–1802).
- **Source scans:** Boston Public Library 500 ppi scans on Internet Archive:
  - Vol. I: `historyofmissgre00keir` (292 leaves, `p0000`–`p0291`)
  - Vol. II: `historyofmissgre00kei` (328 leaves, `p1000`–`p1327`)
  - Vol. III: `historyofmissgre00ke` (304 leaves, `p2000`–`p2303`)

## Leaf-to-page map (verified across all 24 contact sheets and 50+ full-size leaves)

- **Volume I (`p0000`–`p0291`, 274 transcribed leaves):**
  - `p0000`–`p0006`: color target, untitled gilt-framed leather front board, marbled pastedown/bookplate (Elizabeth Sophia Lawrence, 1826), marbled & blank flyleaves (omit).
  - `p0007`: Volume I title page (transcribe; also used for `images/cover.jpg`).
  - `p0008`: title verso (library marks only; omit).
  - `p0009`–`p0011`: Dedication to the Countess of Glasgow, pp. `[v]`–`vii` (transcribe).
  - `p0012`: blank verso (omit).
  - `p0013`–`p0282`: main text, printed pp. `[1]`–`270` (`END OF VOL. I.`, 270 leaves, continuous 1:1; Letters I–XXXVII including nested Letters I–V enclosed in Letter XXIII on pp. 157–178).
  - `p0283`–`p0291`: blank rear flyleaves, marbled pastedown, back board, spine, duplicate cover, color target (omit).
- **Volume II (`p1000`–`p1327`, 309 transcribed leaves):**
  - `p1000`–`p1006`: color target, front board, pastedown, blank flyleaves (omit).
  - `p1007`: Volume II title page (transcribe; JSON only, `reading: false`).
  - `p1008`: title verso (library marks only; omit).
  - `p1009`–`p1131`: printed pp. `[1]`–`123` (123 leaves; starts with `LETTER XXXVII.`).
  - `p1132`–`p1133`: `Delete` uncropped duplicate scans of pp. 124–125 (omit).
  - `p1134`–`p1217`: printed pp. `124`–`207` (84 leaves).
  - `p1218`–`p1219`: `Delete` uncropped duplicate scans of pp. 208–209 (omit).
  - `p1220`–`p1243`: printed pp. `208`–`231` (24 leaves).
  - `p1244`–`p1245`: `Delete` uncropped duplicate scans of pp. 232–233 (omit).
  - `p1246`–`p1322`: printed pp. `232`–`308` (`END OF VOLUME SECOND.`, 77 leaves; note original printer duplicated `LETTER LXVIII.` on pp. 246 and 252).
  - `p1323`–`p1327`: blank flyleaves, back board, color target (omit).
- **Volume III (`p2000`–`p2303`, 284 transcribed leaves):**
  - `p2000`–`p2006`: color target, front board, pastedown, blank flyleaves (omit).
  - `p2007`: Volume III title page (transcribe; JSON only, `reading: false`).
  - `p2008`: title verso (library marks only; omit).
  - `p2009`–`p2285`: printed pp. `[1]`–`277` (277 leaves; Letters LXXVI–CXXII; note `p2267` p. 259 misprints `LETTER XVII.` for `CXVII.`).
  - `p2286`–`p2287`: `Delete` uncropped duplicate scans of pp. 278–279 (omit).
  - `p2288`–`p2293`: printed pp. `278`–`283` (`FINIS.`, 6 leaves).
  - `p2294`–`p2303`: blank verso, 5 blank flyleaves, marbled flyleaf/pastedown, back board, color target (omit).

**Total transcribed leaves:** `274 + 309 + 284 = 867` leaves. Zero missing printed pages, zero illustrations/ornaments in body text.

## Stage log

- **2026-11-30 (Stage 1):** Re-checked eligibility (no free digital reading edition, no post-1914 print edition; modern scholarship establishes author as Elizabeth Rae Keir, 1746–1834). Downloaded 3 IA `_jp2.zip` archives, built 924 greyscale leaves and 24 contact sheets, visually inspected all 24 contact sheets and 50+ full-size leaves (confirming all 4 `scandata` `Delete` pairs are uncropped duplicates of the immediately following leaves). Extracted `images/cover.jpg` from full-color `p0007`.

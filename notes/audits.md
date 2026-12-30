# Quality audits (sampled re-transcription)

Running log of periodic stratified sampled re-transcription audits across published novels (`tools/quality_audit.py`, machine-readable source in `data/audits.json`).

## Summary table

| Audit | Date | Seed | Corpus | Sample | Words | Confirmed errors | Ambiguous | Rate / 1,000 words (95% CI) | Models |
|---|---|---|---:|---|---:|---:|---:|---|---|
| `audit-001` | 2026-12-06 | `audit-001-2026-12-06` | 70 | 96 pp. (12 books × 8) | 22,320 | 5 (1 reading-text, 1 false `[[corr]]`, 3 unmarked `[[corr]]`) | 8 | **0.22** (0.05–0.52) | Pro (96 pp.) + Flash paired (48 pp.) |
| `audit-002` | 2026-12-06 | `audit-002-2026-12-06` | 80 | 60 pp. (12 books × 5) | 10,347 | 5 (0 word/letter; 4 2-em dashes, 1 `<sc>` possessive) | 3 | **0.48** (0.00–1.26) | Pro (60 pp.) |
| `audit-003` | 2026-12-08 | `audit-003-2026-12-08` | 91 | 60 pp. (12 books × 5) | 9,930 | 1 (1 reading-text dialect letter) | 1 | **0.10** (0.00–0.56) | Pro (60 pp.) |
| `audit-004` | 2026-12-08 | `audit-004-2026-12-08` | 101 | 60 pp. (12 books × 5) | 13,624 | 3 (1 reading-text dialect letter, 1 unmarked `[[corr]]` quote, 1 2-em dash) | 4 | **0.22** (0.00–0.64) | Pro (60 pp.) |
| `audit-005` | 2026-12-09 | `audit-005-2026-12-09` | 111 | 60 pp. (12 books × 5) | 14,302 | 10 (2 reading-text words, 6 unmarked `[[corr]]`, 2 styling) | 8 | **0.70** (0.09–1.56) | Pro (60 pp.) + Flash paired (60 pp.) |
| `audit-006` | 2026-12-11 | `audit-006-2026-12-11` | 121 | 60 pp. (12 books × 5) | 11,631 | 8 (0 word/letter; 2 punctuation, 2 italics, 4 break/`[[cont]]`) | 10 | **0.69** (0.28–1.35) | Pro (60 pp.) |
| `audit-007` | 2026-12-12 | `audit-007-2026-12-12` | 130 | 60 pp. (12 books × 5) | 10,451 | 18 (0 reader-visible word/letter/punct; 12 italics [11 on 1 verse p.], 3 `[[break]]`, 3 JSON-only `[[corr]]`/`[[supplied]]`) | 16 | **1.72** (0.34–4.34) | Pro (60 pp.) |
| `audit-008` | 2026-12-13 | `audit-008-2026-12-13` | 140 | 60 pp. (12 books × 5) | 11,364 | 1 (0 reader-visible word/letter/punct/italics; 1 missing `[[break]]`) | 5 | **0.09** (0.00–0.49) | Pro (60 pp.) |
| `audit-009` | 2026-12-13 | `audit-009-2026-12-13` | 150 | 60 pp. (12 books × 5) | 11,682 | 6 (1 modernized spelling, 1 JSON-only `[[corr]]`, 2 2-em dashes, 2 para breaks) | 0 | **0.51** (0.09–1.12) | Pro (60 pp.) |
| `audit-010` | 2026-12-14 | `audit-010-2026-12-14` | 160 | 60 pp. (12 books × 5) | 12,201 | 4 (0 word/letter; 2 JSON-only `[[corr]]`, 2 minor styling) | 3 | **0.33** (0.08–0.84) | Pro (60 pp.) + Flash paired (60 pp.) |
| `audit-011` | 2026-12-15 | `audit-011-2026-12-15` | 170 | 60 pp. (12 books × 5) | 11,164 | 5 (0 reader-visible word/letter; 1 JSON-only `[[corr]]`, 2 italics, 2 break/`[[cont]]`) | 18 | **0.45** (0.09–1.04) | Pro (60 pp.) |
| `audit-012` | 2026-12-16 | `audit-012-2026-12-16` | 180 | 60 pp. (12 books × 5) | 12,675 | 5 (0 reader-visible word/letter; 2 JSON-only `[[corr]]`, 3 minor styling) | 12 | **0.39** (0.13–0.92) | Pro (60 pp.) |
| `audit-013` | 2026-12-16 | `audit-013-2026-12-16` | 191 | 60 pp. (12 books × 5) | 10,954 | 3 (0 reader-visible word/spelling; 1 punct, 1 `<sc>`, 1 accent) | 1 | **0.27** (0.00–0.80) | Pro (60 pp.) |
| `audit-014` | 2026-12-17 | `audit-014-2026-12-17` | 200 | 60 pp. (12 books × 5) | 11,057 | 2 (0 reader-visible word/spelling; 2 2-em dashes) | 0 | **0.18** (0.00–0.65) | Pro (60 pp.) |
| `audit-015` | 2026-12-21 | `audit-015-2026-12-21` | 224 | 60 pp. (12 books × 5) | 11,884 | 7 (1 word space `hisown`, 2 colons, 1 italic `?`, 3 break/`[[cont]]`) | 12 | **0.59** (0.10–1.22) | Pro (60 pp.) + Flash paired (60 pp.) |
| `audit-020` | 2026-12-24 | `audit-020-2026-12-24` | 270 | 60 pp. (12 books × 5) | 11,955 | 3 (0 reader-visible word/letter/punct; 2 italics, 1 para break) | 16 | **0.25** (0.00–0.73) | Pro (60 pp.) + Flash paired (60 pp.) |
| `audit-022` | 2026-12-25 | `audit-022-2026-12-25` | 290 | 60 pp. (12 books × 5) | 13,143 | 5 (0 word/letter/spelling; 3 2-em dashes, 2 paired italic `;`) | 0 | **0.38** (0.00–1.02) | Pro (60 pp.) |
| `audit-023` | 2026-12-26 | `audit-023-2026-12-26` | 311 | 60 pp. (12 books × 5) | 11,520 | 12 (0 reader-visible word/spelling; 1 unmarked `[[corr]]`, 3 punct, 8 italic boundaries) | 7 | **1.04** (0.18–2.12) | Pro (60 pp.) |
| `audit-024` | 2026-12-26 | `audit-024-2026-12-26` | 311 | 60 pp. (12 books × 5) | 13,072 | 2 (0 reader-visible word/spelling; 2 unmarked original-print punct `[[corr]]`) | 2 | **0.15** (0.00–0.55) | Pro (60 pp.) |
| `audit-025` | 2026-12-27 | `audit-025-2026-12-27` | 324 | 60 pp. (12 books × 5) | 12,068 | 10 (0 reader-visible word/letter/spelling; 2 JSON-only `[[corr]]`, 2 punct/hyphen, 4 italics, 2 `[[cont]]`) | 14 | **0.83** (0.25–1.70) | Pro (60 pp.) + Flash paired (60 pp.) |
| `audit-027` | 2026-12-30 | `audit-027-2026-12-30` | 369 | 60 pp. (12 books × 5) | 12,023 | 1 (0 reader-visible word/letter/spelling; 1 JSON-only soft hyphen in `[[corr]]`) | 0 | **0.08** (0.00–0.46) | Pro (60 pp.) |
| `audit-028` | 2026-12-30 | `audit-028-2026-12-30` | 369 | 60 pp. (12 books × 5) | 11,607 | 2 (0 reader-visible word/letter/spelling; 1 hyphenation, 1 italics) | 0 | **0.17** (0.00–0.62) | Pro (60 pp.) |
| `audit-029` | 2026-12-30 | `audit-029-2026-12-30` | 369 | 60 pp. (12 books × 5) | 12,002 | 4 (3 distinct; 0 word/letter/spelling; 2 punct, 2 paired italic comma) | 10 | **0.33** (0.00–0.85) | Pro (60 pp.) |

---

## Audit #1 (`audit-001`, 2026-12-06)

- **Seed:** `audit-001-2026-12-06` (reproducible via `tools/quality_audit.py sample --id audit-001 --seed audit-001-2026-12-06 --books-per-stratum 2 --pages-per-book 8 --flash-pages-per-book 4`)
- **Sample:** 96 reading pages across 12 of 70 published books (**22,320 words**), stratified across 2 pipeline-age halves (`older` / `newer`) × 3 print/pipeline tiers (`early <1830`, `modern_direct`, `modern_fallback`) and across scan-noise quantiles (5 IA contributor libraries: UIUC, British Library, Library of Congress, UCal, Toronto; visual scan quality: 4 `clean`, 5 `moderate`, 3 `rough`).
- **Headline result:** **5 confirmed published errors** in 22,320 words = **0.22 errors per 1,000 words** (95% CI **0.05–0.52**; exact Poisson `0.07–0.52`, book-level cluster bootstrap `0.05–0.38`).
  - **Reader-visible reading-edition text errors:** **1** (`0.045` per 1,000 words): `onslow-oliver` `p0064` (`wrestling` for printed `wresting`).
  - **Spurious `[[corr]]` entry in JSON / corrections table:** **1**: `castaway-yates` `p2152` (`[[corr ”|’]]` where the scan prints a single closing quote `’`).
  - **Unmarked original printer’s typos silently normalized in JSON:** **3**: `onslow-oliver` `p0093` (missing period after `king`, plus an adjacent stray period in `he had.` spotted on the same crop), `chit-chat-collet` `p0148` (wrong-sort `wantéd`), and `vale-of-glendor-cartwright` `p0084` (wrong-sort `fake!` for `sake!`).
- **Ambiguous spots:** 8 (representing 6 physical spots: 3 line-end compound hyphenations where the published form matched book-wide usage on 2 of 2 multi-occurrence books; 1755 running-quote vs. resumed speech on `chit-chat-collet` `p0213`; round period slant at `<i>chandelle.</i>` on `ernest-carroll-greenough` `p0139`; and 2-line prose dramatic epigraph `<verse>` vs. `<blockquote>` on `onslow-oliver` `p0009`).
- **Errors by scan quality:** `clean` (4 books, 6,761 words): **0**; `moderate` (5 books, 6,953 words): **1** (`0.14`/1k); `rough` (3 books, 8,606 words): **4** (`0.46`/1k).

### Errors by category

| Category | Count | Share | Examples |
|---|---:|---:|---|
| `misread-letter` | 2 | 40% | `chit-chat-collet` `p0148` (`wanted` for printed `wantéd`); `vale-of-glendor-cartwright` `p0084` (`sake!` for printed `fake!`) |
| `punctuation` | 2 | 40% | `castaway-yates` `p2152` (spurious `[[corr ”|’]]`); `onslow-oliver` `p0093` (unmarked missing `.` after `king`) |
| `wrong-word` | 1 | 20% | `onslow-oliver` `p0064` (`wrestling` for printed `wresting`) |

### Per-book results

| Book | Stratum | Scan quality | Pages | Words | Errors | Rate / 1,000 | 95% CI | Fixed in |
|---|---|---|---:|---:|---:|---:|---|---|
| `hermit-minifie` (1769, v1) | `older:early` | moderate | 8 | 952 | 0 | 0.00 | 0.00–3.88 | — |
| `story-of-a-life-sherer` (1825, v1) | `older:early` | moderate | 8 | 1,501 | 0 | 0.00 | 0.00–2.46 | — |
| `anne-sherwood-aikin-kortright` (1857, v1) | `older:modern_direct` | moderate | 8 | 1,457 | 0 | 0.00 | 0.00–2.53 | — |
| `first-of-the-knickerbockers-myers` (1849, v1) | `older:modern_direct` | moderate | 8 | 1,678 | 0 | 0.00 | 0.00–2.20 | — |
| `castaway-yates` (1872, v1) | `older:modern_fallback` | moderate | 8 | 1,365 | 1 | 0.73 | 0.02–4.08 | v2 |
| `romance-of-modern-london-yorke` (1892, v1) | `older:modern_fallback` | clean | 8 | 1,296 | 0 | 0.00 | 0.00–2.85 | — |
| `vale-of-glendor-cartwright` (1785, v1) | `newer:early` | rough | 8 | 921 | 1 | 1.09 | 0.03–6.05 | v2 |
| `chit-chat-collet` (1755, v1) | `newer:early` | rough | 8 | 1,360 | 1 | 0.73 | 0.02–4.10 | v2 |
| `ernest-carroll-greenough` (1858, v1) | `newer:modern_direct` | clean | 8 | 1,517 | 0 | 0.00 | 0.00–2.43 | — |
| `onslow-oliver` (1844, v1) | `newer:modern_direct` | rough | 8 | 6,325 | 2 | 0.32 | 0.04–1.14 | v2 |
| `roderick-campbell-mcilwraith` (1901, v1) | `newer:modern_fallback` | clean | 8 | 1,993 | 0 | 0.00 | 0.00–1.85 | — |
| `brave-hearts-raymond` (1873, v1) | `newer:modern_fallback` | clean | 8 | 1,955 | 0 | 0.00 | 0.00–1.89 | — |

### Paired model comparison: Gemini Pro vs. Gemini Flash (48 paired pages, 11,157 words)

| Metric | Gemini Pro | Gemini Flash |
|---|---|---|
| Pages re-transcribed | 96 total (48 paired) | 48 paired |
| Wall-clock time (incl. fallback) | ~14.5 min for 96 pp. (~10 min excl. 1 batch doc detour) | ~4.5 min for 48 pp. |
| Recitation-filter blocks (routed to `ocr_fallback.py`) | 12 / 96 (12.5%) | 1 / 48 (2.1%) |
| Exact full-markup match pages | 79 / 96 (82.3%) | 39 / 48 (81.3%) |
| Confirmed published errors caught (on 48 paired pp.) | **3 / 3** (2 shared + 1 Pro-only: `fake!`) | **2 / 3** (2 shared + **0** Flash-only) |
| Re-transcription errors (false alarms on 48 paired pp.) | **6** (4 Pro-only + 2 shared; 0.54 / 1k words) | **9** (7 Flash-only + 2 shared; 0.81 / 1k words) |

**Decision:** Keep **Gemini Pro** as the primary audit re-transcriber (better fidelity to period spellings/typography, caught 100% of confirmed errors found in the paired sample, fewer false alarms to adjudicate — Flash silently modernized `millionnaire`→`millionaire`, `'T is`→`'Tis`, and `fake!`→`sake!`). Repeat the paired Flash (or new-model) comparison every 5th audit run (`audit-006`, `audit-011`, …) and whenever Google releases a relevant new model. Note: both Pro and Flash silently dropped the stray compositor period in `he had.` immediately above `king` on `onslow-oliver` `p0093`, illustrating why independent re-transcription is a lower bound on correlated silent normalizations.

### Follow-through
- All 5 confirmed errors (plus adjacent `he had.` on `onslow-oliver` `p0093`) fixed and republished as v2 (`onslow-oliver`, `castaway-yates`, `chit-chat-collet`, `vale-of-glendor-cartwright`), logged in `notes/errata.md`.
- Updated `prompts/_verify-task.md` (and rebuilt `prompts/verify.md`) and `notes/lessons.md` to warn specifically against silent normalization of original printer’s typos (wrong-sort letters/accents, missing sentence-end stops), single-letter real-word swaps (`wresting`/`wrestling`), and unverified `[[corr]]` printed readings.
- Canonicalized equivalent `<sc>` full-cap placement and `</verse> [[right]]` spacing in `tools/quality_audit.py` (with regression test), cutting diff noise by 32% (44 → 30 spots).

---

## Audit #2 (`audit-002`, 2026-12-06)

- **Seed:** `audit-002-2026-12-06` (reproducible via `tools/quality_audit.py sample --id audit-002 --seed audit-002-2026-12-06 --date 2026-12-06 --books-per-stratum 2 --pages-per-book 5`)
- **Sample:** 60 reading pages across 12 of 80 published books (**10,347 words**), stratified across 2 pipeline-age halves (`older` / `newer`) × 3 print/pipeline tiers (`early <1830`, `modern_direct`, `modern_fallback`) and across scan-noise quantiles (5 IA contributor libraries: UIUC, UCal, IA microfilm, Library of Congress, University of Toronto; visual scan quality: 6 `clean`, 3 `moderate`, 3 `rough`). Re-transcription: Gemini Pro (`53/60` direct, `7/60` = `11.7%` recitation-blocked routed cleanly through `ocr_fallback.py` with `0` skipped patches; `51/60` = `85.0%` exact full-markup match pages, up from `82.3%` in Audit #1).
- **Headline result:** **5 confirmed published errors** in 10,347 words = **0.48 errors per 1,000 words** (95% CI **0.00–1.26**; exact Poisson `0.16–1.13`, book-level cluster bootstrap `0.00–1.26`).
  - **Word, letter, spelling, dropped/doubled-word, unmarked-misprint, or spurious-`[[corr]]` errors:** **0** across all 10,347 words.
  - **2-em dashes flattened to single em-dashes:** **4**: `valentine-anon` `p0139` (`Magdeburg?——`, `Staudentz;——`, `Valentine.——`, where the book already distinguishes 248 `——` from 890 `—`), and `hermit-minifie` `p1106` (`Mr.——`, interrupted/redacted surname).
  - **Small-cap possessive outside `</sc>`:** **1**: `singleton-fontenoy-hannay` `p0153` footnote `*` (`E<sc>merson</sc>’s` where the 4× crop confirms small-cap `S`: `E<sc>merson’s</sc>`).
- **Ambiguous spots:** 3 (representing 2 physical spots: borderline comma slant after `<i>Berlin</i>` on `valentine-anon` `p0139`, and a full-width cast printer’s-flower chapter border above `CHAP. II.` on `hermit-minifie` `p0014`).
- **Errors by scan quality:** `clean` (6 books, 5,192 words): **0** (`0.00`/1k); `moderate` (3 books, 2,116 words): **1** (`0.47`/1k); `rough` (3 books, 3,039 words): **4** (`1.32`/1k).
- **Adjudication verification:** 4 blind adjudicator picks were corrected on full-width/4× scan checks: `singleton-fontenoy-hannay` `p0153` `p0009#1` (`[[fn *]]` before `# Chapter IX.` is required by `compile_book.py` to attach footnote `*` to Chapter VIII), `p0009#2` (full-width crop confirmed all 7 spaced periods `. . . . . . .` where the auto-crop had clipped the leftmost 2 dots), `p0009#3` (isolated the genuine small-cap `S` in `E<sc>merson’s</sc>`), and `valentine-anon` `p0139` `p0012#1` (all three lines `ISABELLA, / TO / VALENTINE.` are uniform italic capitals harmonized to plain title-case `# ` headings across all 23 letters).

### Errors by category

| Category | Count | Share | Examples |
|---|---:|---:|---|
| `punctuation` | 4 | 80% | `valentine-anon` `p0139` (×3 `——` flattened to `—`); `hermit-minifie` `p1106` (`Mr.——` flattened to `Mr.—`) |
| `italics-or-sc` | 1 | 20% | `singleton-fontenoy-hannay` `p0153` (`E<sc>merson</sc>’s` for printed `E<sc>merson’s</sc>`) |

### Per-book results

| Book | Stratum | Scan quality | Pages | Words | Errors | Rate / 1,000 | 95% CI | Fixed in |
|---|---|---|---:|---:|---:|---:|---|---|
| `hermit-minifie` (1769, v1) | `older:early` | moderate | 5 | 493 | 1 | 2.03 | 0.05–11.30 | v2 |
| `vale-of-glendor-cartwright` (1785, v2) | `older:early` | rough | 5 | 580 | 0 | 0.00 | 0.00–6.36 | — |
| `john-and-i-betham-edwards` (1862, v1) | `older:modern_direct` | clean | 5 | 575 | 0 | 0.00 | 0.00–6.42 | — |
| `loyal-traitors-bridgman` (1903, v1) | `older:modern_direct` | clean | 5 | 1,059 | 0 | 0.00 | 0.00–3.48 | — |
| `castaway-yates` (1872, v2) | `older:modern_fallback` | moderate | 5 | 935 | 0 | 0.00 | 0.00–3.94 | — |
| `marquis-and-merchant-collins` (1871, v1) | `older:modern_fallback` | clean | 5 | 686 | 0 | 0.00 | 0.00–5.38 | — |
| `times-anon` (1811, v1) | `newer:early` | moderate | 5 | 688 | 0 | 0.00 | 0.00–5.36 | — |
| `valentine-anon` (1790, v1) | `newer:early` | rough | 5 | 557 | 3 | 5.39 | 1.11–15.74 | v2 |
| `ernest-carroll-greenough` (1858, v1) | `newer:modern_direct` | clean | 5 | 962 | 0 | 0.00 | 0.00–3.83 | — |
| `singleton-fontenoy-hannay` (1854, v1) | `newer:modern_direct` | rough | 5 | 1,902 | 1 | 0.53 | 0.01–2.93 | v2 |
| `stiff-necked-generation-walford` (1889, v1) | `newer:modern_fallback` | clean | 5 | 802 | 0 | 0.00 | 0.00–4.60 | — |
| `canadian-jack-mackie` (1913, v1) | `newer:modern_fallback` | clean | 5 | 1,108 | 0 | 0.00 | 0.00–3.33 | — |

### Follow-through
- All 5 confirmed errors fixed and republished as v2 (`hermit-minifie`, `valentine-anon`, `singleton-fontenoy-hannay`; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Updated `prompts/_rules.md` (and rebuilt `prompts/transcribe.md` and `prompts/verify.md`) to distinguish visibly double-length 2-em dashes (`——`) from single em-dashes (`—`) and to include small-capital possessive `’s` inside `<sc>…</sc>`.
- Cumulative corpus audits (`audit-001` + `audit-002`): 10 confirmed errors across 156 pages (32,667 words) = **0.31 / 1,000 words** (only **1** reader-visible word error across 32,667 audited words = **0.031 / 1,000 words**; **0** errors across all 10 clean-scan books / 11,953 words). Next audit (`audit-003`, 60 pp.) due at **90 published novels**.

---

## Audit #3 (`audit-003`, 2026-12-08)

- **Seed:** `audit-003-2026-12-08` (reproducible via `tools/quality_audit.py sample --id audit-003 --seed audit-003-2026-12-08 --date 2026-12-08 --books-per-stratum 2 --pages-per-book 5`)
- **Sample:** 60 reading pages across 12 of 91 published books (**9,930 words**), stratified across 2 pipeline-age halves (`older` / `newer`) × 3 print/pipeline tiers (`early <1830`, `modern_direct`, `modern_fallback`) and across scan-noise quantiles (5 IA contributor libraries: Boston Public Library, British Library, Library of Congress, UIUC, University of Toronto; visual scan quality: 5 `clean`, 5 `moderate`, 2 `rough`). Re-transcription: Gemini Pro (`52/60` direct, `8/60` = `13.3%` recitation-blocked routed cleanly through `ocr_fallback.py` with `0` skipped patches; `56/60` = `93.3%` exact full-markup match pages, up from `82.3%` in Audit #1 and `85.0%` in Audit #2).
- **Headline result:** **1 confirmed published error** in 9,930 words = **0.10 errors per 1,000 words** (95% CI **0.00–0.56**; exact Poisson `0.00–0.56`, book-level cluster bootstrap `0.00–0.32`).
  - **Reader-visible reading-edition text error:** **1** (`0.10` per 1,000 words): `stanley-thorn-cockton` `p1023` (Vol. II p. 13), Cockney dialect `vithout` normalized to `without` (`…yer see, vithout betraying confidence…`, confirmed on 4× crop against `never` on the line below).
  - **Unmarked printer’s typos, spurious `[[corr]]` marks, punctuation/dash, or inline-markup errors:** **0** across all 9,930 words.
- **Ambiguous spots:** 1 (`fashionable-friend-bonhote` `p1091`, blank line vs. no blank line between `# Letter XLIV.` and `[[subtitle]]`, which `compile_book.py` parses identically).
- **Re-transcription errors (false alarms):** 3 (all verified against 4×/8× scan crops: dropped paragraph break on `contessas-sister-teall` `p0055`, `<sc>Why</sc>` for drop-initial + full-height capitals `WHY` on `fashionable-friend-bonhote` `p1091`, and `he` for lightly-inked/worn `b` in `be` on `nelly-armstrong-whitehead` `p0292`).
- **Errors by scan quality:** `clean` (5 books, 3,958 words): **0** (`0.00`/1k); `moderate` (5 books, 4,780 words): **1** (`0.21`/1k); `rough` (2 books, 1,192 words): **0** (`0.00`/1k).
- **Adjudication verification:** All 5 diff spots independently inspected on 4× crops (and 8× zoom for `p0057#1`); 0 adjudicator overrides needed.

### Errors by category

| Category | Count | Share | Examples |
|---|---:|---:|---|
| `misread-letter` | 1 | 100% | `stanley-thorn-cockton` `p1023` (`without` for printed Cockney dialect `vithout`) |

### Per-book results

| Book | Stratum | Scan quality | Pages | Words | Errors | Rate / 1,000 | 95% CI | Fixed in |
|---|---|---|---:|---:|---:|---:|---|---|
| `fashionable-friend-bonhote` (1773, v1) | `older:early` | moderate | 5 | 604 | 0 | 0.00 | 0.00–6.11 | — |
| `story-of-a-life-sherer` (1825, v1) | `older:early` | moderate | 5 | 985 | 0 | 0.00 | 0.00–3.75 | — |
| `loves-old-sweet-song-bingham` (1912, v1) | `older:modern_direct` | clean | 5 | 798 | 0 | 0.00 | 0.00–4.62 | — |
| `stanley-thorn-cockton` (1841, v1) | `older:modern_direct` | moderate | 5 | 971 | 1 | 1.03 | 0.03–5.74 | v2 |
| `mr-salt-payne` (1903, v1) | `older:modern_fallback` | clean | 5 | 928 | 0 | 0.00 | 0.00–3.98 | — |
| `contessas-sister-teall` (1911, v1) | `older:modern_fallback` | clean | 5 | 767 | 0 | 0.00 | 0.00–4.81 | — |
| `strathmay-scott` (1813, v1) | `newer:early` | rough | 5 | 607 | 0 | 0.00 | 0.00–6.08 | — |
| `sentimental-spy-anon` (1773, v1) | `newer:early` | rough | 5 | 585 | 0 | 0.00 | 0.00–6.31 | — |
| `nelly-armstrong-whitehead` (1853, v1) | `newer:modern_direct` | clean | 5 | 717 | 0 | 0.00 | 0.00–5.14 | — |
| `privateer-anon` (1848, v1) | `newer:modern_direct` | moderate | 5 | 736 | 0 | 0.00 | 0.00–5.01 | — |
| `sedgeborough-world-farebrother` (1872, v1) | `newer:modern_fallback` | clean | 5 | 748 | 0 | 0.00 | 0.00–4.93 | — |
| `bluegrass-and-wattle-bayne` (1909, v1) | `newer:modern_fallback` | moderate | 5 | 1,484 | 0 | 0.00 | 0.00–2.49 | — |

### Follow-through
- Confirmed error fixed and republished as v2 (`stanley-thorn-cockton`; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` + `audit-002` + `audit-003`): **11 confirmed errors** across 216 pages (**42,597 words**) = **0.26 / 1,000 words** (only **2** reader-visible word/letter errors across 42,597 audited words = **0.047 / 1,000 words**; **0** errors across all 15 clean-scan books / 15,911 words). Next audit (`audit-004`, 60 pp.) due at **100 published novels**.

---

## Audit #4 (`audit-004`, 2026-12-08)

- **Seed:** `audit-004-2026-12-08` (reproducible via `tools/quality_audit.py sample --id audit-004 --seed audit-004-2026-12-08 --date 2026-12-08 --books-per-stratum 2 --pages-per-book 5`)
- **Sample:** 60 reading pages across 12 of 101 published books (**13,624 words**), stratified across 2 pipeline-age halves (`older` / `newer`) × 3 print/pipeline tiers (`early <1830`, `modern_direct`, `modern_fallback`) and across scan-noise quantiles (6 IA contributor libraries; visual scan quality: 6 `clean`, 3 `moderate`, 3 `rough`). Re-transcription: Gemini Pro (`47/60` direct, `13/60` = `21.7%` routed cleanly through `ocr_fallback.py` with `0` skipped patches; `50/60` = `83.3%` exact full-markup match pages; 13 diff spots across 10 pages).
- **Headline result:** **3 confirmed published errors** in 13,624 words = **0.22 errors per 1,000 words** (95% CI **0.00–0.64**; exact Poisson `0.04–0.64`, book-level cluster bootstrap `0.00–0.39`).
  - **Reader-visible reading-edition word/letter error:** **1** (`0.073` per 1,000 words): `onslow-oliver` `p0139` (p. 135), dialect `wisitation` normalized to `visitation`.
  - **Unmarked original-print stray closing quotation mark (JSON-only):** **1**: `onslow-oliver` `p0139` (p. 135), stray printed closing quote on unquoted narration (`Forest Hill.”`) silently dropped rather than marked `[[corr Forest Hill.”|Forest Hill.]]`.
  - **2-em dash flattened to single em-dash:** **1**: `undercurrents-kimball` `p0125` (p. 119), `him——myself.` flattened to `him—myself.` in a book preserving 21 `——` vs. 479 `—`.
- **Ambiguous spots:** 4 (`transgression-of-terence-clancy-vallings` `p0073` and `p0241` repeating Bentley stock insect headpieces intentionally omitted per `log.md`, following Audit #2 `hermit-minifie` `p0014` precedent; `p1116` line-end `gossip- / mongers`; `charles-and-teresa-white` `p0021` stepped 18c closing `Sincere,`).
- **Re-transcription errors (false alarms):** 6 (4 physical spots: doubled `the` on `contrast-gooch` `p0017`, missed small-cap `Y<sc>ou</sc>` on `charles-and-teresa-white` `p0121`, Shakespeare 1-line verse epigraph tagged `<blockquote>` on `mrs-greville-ursula` `p0224` [3 diffs], `fhe` for long-`ſ` `ſhe` on `masquerade-anon` `p1189`).
- **Errors by scan quality:** `clean` (6 books, 5,240 words): **0** (`0.00`/1k); `moderate` (3 books, 2,860 words): **1** (`0.35`/1k); `rough` (3 books, 5,524 words): **2** (`0.36`/1k).
- **Adjudication verification:** All 13 spots independently verified on magnified scan crops and book logs; 3 overrides applied (`p0001#1` `charles-and-teresa-white` `p0121` 5× zoom confirmed symmetric small-cap `U` in `Y<sc>ou</sc>`; `p0005#1` and `p0023#1` `transgression-of-terence-clancy-vallings` stock headpieces → `ambiguous`).

### Errors by category

| Category | Count | Share | Examples |
|---|---:|---:|---|
| `punctuation` | 2 | 67% | `onslow-oliver` `p0139` (silently dropped stray closing quote `Forest Hill.”`); `undercurrents-kimball` `p0125` (`him——myself.` flattened to `—`) |
| `misread-letter` | 1 | 33% | `onslow-oliver` `p0139` (`visitation` for printed dialect `wisitation`) |

### Per-book results

| Book | Stratum | Scan quality | Pages | Words | Errors | Rate / 1,000 | 95% CI | Fixed in |
|---|---|---|---:|---:|---:|---:|---|---|
| `contrast-gooch` (1795, v1) | `older:early` | moderate | 5 | 445 | 0 | 0.00 | 0.00–8.29 | — |
| `story-of-a-life-sherer` (1825, v1) | `older:early` | moderate | 5 | 982 | 0 | 0.00 | 0.00–3.76 | — |
| `professions-tayleure` (1852, v1) | `older:modern_direct` | clean | 5 | 792 | 0 | 0.00 | 0.00–4.66 | — |
| `onslow-oliver` (1844, v2) | `older:modern_direct` | rough | 5 | 4,146 | 2 | 0.48 | 0.06–1.74 | v3 |
| `transgression-of-terence-clancy-vallings` (1893, v2) | `older:modern_fallback` | clean | 5 | 698 | 0 | 0.00 | 0.00–5.29 | — |
| `lescar-the-universalist-grant` (1874, v1) | `older:modern_fallback` | clean | 5 | 826 | 0 | 0.00 | 0.00–4.47 | — |
| `masquerade-anon` (1769, v1) | `newer:early` | rough | 5 | 686 | 0 | 0.00 | 0.00–5.38 | — |
| `charles-and-teresa-white` (1774, v1) | `newer:early` | rough | 5 | 692 | 0 | 0.00 | 0.00–5.33 | — |
| `mrs-greville-ursula` (1874, v1) | `newer:modern_direct` | clean | 5 | 925 | 0 | 0.00 | 0.00–3.99 | — |
| `undercurrents-kimball` (1864, v1) | `newer:modern_direct` | moderate | 5 | 1,433 | 1 | 0.70 | 0.02–3.89 | v2 |
| `x-jewel-moncreiff` (1896, v1) | `newer:modern_fallback` | clean | 5 | 1,075 | 0 | 0.00 | 0.00–3.43 | — |
| `in-crimes-disguise-milford` (1890, v1) | `newer:modern_fallback` | clean | 5 | 924 | 0 | 0.00 | 0.00–3.99 | — |

### Follow-through
- All 3 confirmed errors fixed and republished (`onslow-oliver` v3, `undercurrents-kimball` v2; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-004`): **14 confirmed errors** across 276 pages (**56,221 words**) = **0.25 / 1,000 words** (only **3** reader-visible word/letter errors across 56,221 audited words = **0.053 / 1,000 words**; **0** errors across all 21 clean-scan books / 21,151 words). Next audit (`audit-005`, 60 pp.) due at **110 published novels** (and next paired multi-model comparison due at `audit-006`).

---

## Audit #5 (`audit-005`, 2026-12-09 — paired Pro + Flash comparison)

- **Seed:** `audit-005-2026-12-09` (reproducible via `tools/quality_audit.py sample --id audit-005 --seed audit-005-2026-12-09 --date 2026-12-09 --books-per-stratum 2 --pages-per-book 5 --flash-pages-per-book 5`)
- **Sample:** 60 reading pages across 12 of 111 published books (**14,302 words**), 100% paired across both **Gemini Pro** (`53/60` direct, `7/60` = `11.7%` routed cleanly through `ocr_fallback.py` with `0` skipped patches; `47/60` = `78.3%` exact full-markup match pages) and **Gemini Flash** (`59/60` direct, `1/60` = `1.7%` routed cleanly through `ocr_fallback.py` with `0` skipped patches; `49/60` = `81.7%` exact full-markup match pages), spanning 6 IA contributor libraries (UIUC, Library of Congress, Boston Public Library, Internet Archive, UCal, Fisher - UofT; visual scan quality: 5 `clean`, 5 `moderate`, 2 `rough`).
- **Headline result:** **10 confirmed published errors** in 14,302 words = **0.70 errors per 1,000 words** (95% CI **0.09–1.56**; exact Poisson `0.34–1.29`, book-level cluster bootstrap `0.09–1.56`).
  - **Reader-visible reading-edition word/letter errors:** **2** (`0.14` per 1,000 words), both in rough double-column 1844 `onslow-oliver`: `p0020` (`on` for printed `upon`) and `p0070` (`prognosticaters` for printed `prognosticators`).
  - **Unmarked original-print compositor typos silently normalized in JSON (0 reader-visible text change):** **6** — five in rough 1796 microfilm `female-gamester-anon` (`p0120` `situation.’` for `situation.”`; `p0176` `amsoul-sick` missing space and two wrong-sort capital `C`s `Ch,` / `Ch!` for `Oh,` / `Oh!`; `p0194` `eyery` for `every`) plus one in `onslow-oliver` (`p0152` stray closing quote `chastisement.”` on indirect speech).
  - **Minor styling/markup errors:** **2** — `hermit-minifie` `p1047` (`A<sc>h</sc>` for full-cap `AH`) and `tremaine-ward` `p2275` (`<i>lucky</i>;` for slanted italic `<i>lucky;</i>`).
- **Ambiguous spots:** 8 (`female-gamester-anon` `p1115` repeating stock wavy rule intentionally omitted per `log.md` and `dell’` vs `Dell’` title-case; `tremaine-ward` `p1300` ×2 single newline vs blank line inside `<blockquote>` which `compile_book.py` compiles identically; `tremaine-ward` `p2275` `p0019#3` paired diff half of the single semicolon counted at `p0019#2`; plus 3 minor spacing/normalization spots).
- **Errors by scan quality:** `clean` (5 books, 4,478 words): **0** (`0.00`/1k); `moderate` (5 books, 4,881 words): **2** (`0.41`/1k); `rough` (2 books, 4,943 words): **8** (`1.62`/1k). **Errors across all 4 fallback-pipeline books (3,763 words): 0 (`0.00`/1k).**
- **Adjudication verification:** All 20 items in `to_verify.json` independently verified on magnified crops and full scans; 7 overrides applied (`hermit-minifie` `p0123` full page `p0014.jpg` confirms Caslon small caps `“Y<sc>ou</sc>` matching `T<sc>he</sc>`/`W<sc>hen</sc>` above; `female-gamester-anon` `p1115` `DEAREST` and `p0176` `WHICH` crops confirm full cap height matching adjacent capitals; `female-gamester-anon` `p1115` wavy rule → `ambiguous`; `tremaine-ward` `p1300` ×2 single-newline `<blockquote>` → `ambiguous`; `tremaine-ward` `p2275` `p0019#3` paired diff half → `ambiguous`).

### Errors by category

| Category | Count | Share | Examples |
|---|---:|---:|---|
| `misread-letter` | 4 | 40% | `onslow-oliver` `p0070` (`prognosticaters`→`prognosticators`); `female-gamester-anon` `p0176` (`Ch,`, `Ch!`) & `p0194` (`eyery`) |
| `punctuation` | 2 | 20% | `female-gamester-anon` `p0120` (unmarked single quote `situation.’`); `onslow-oliver` `p0152` (silently dropped stray quote `chastisement.”`) |
| `italics-or-sc` | 2 | 20% | `hermit-minifie` `p1047` (`A<sc>h</sc>`→`AH`); `tremaine-ward` `p2275` (`<i>lucky</i>;`→`<i>lucky;</i>`) |
| `wrong-word` | 1 | 10% | `onslow-oliver` `p0020` (`on`→`upon`) |
| `hyphenation` | 1 | 10% | `female-gamester-anon` `p0176` (unmarked missing space `amsoul-sick`) |

### Per-book results

| Book | Stratum | Scan quality | Pages | Words | Errors | Rate / 1,000 | 95% CI | Fixed in |
|---|---|---|---:|---:|---:|---:|---|---|
| `hermit-minifie` (1769, v2) | `older:early` | moderate | 5 | 526 | 1 | 1.90 | 0.05–10.59 | v3 |
| `story-of-a-life-sherer` (1825, v1) | `older:early` | moderate | 5 | 941 | 0 | 0.00 | 0.00–3.92 | — |
| `professions-tayleure` (1852, v1) | `older:modern_direct` | clean | 5 | 721 | 0 | 0.00 | 0.00–5.12 | — |
| `onslow-oliver` (1844, v3) | `older:modern_direct` | rough | 5 | 4,094 | 3 | 0.73 | 0.15–2.14 | v4 |
| `poor-people-friedman` (1900, v1) | `older:modern_fallback` | clean | 5 | 1,106 | 0 | 0.00 | 0.00–3.33 | — |
| `by-the-cornish-sea-isabell` (1885, v1) | `older:modern_fallback` | moderate | 5 | 672 | 0 | 0.00 | 0.00–5.49 | — |
| `tremaine-ward` (1825, v1) | `newer:early` | moderate | 5 | 1,186 | 1 | 0.84 | 0.02–4.70 | v2 |
| `female-gamester-anon` (1796, v1) | `newer:early` | rough | 5 | 849 | 5 | 5.89 | 1.91–13.74 | v2 |
| `nelly-armstrong-whitehead` (1853, v1) | `newer:modern_direct` | clean | 5 | 666 | 0 | 0.00 | 0.00–5.54 | — |
| `david-dumps-bayly` (1838, v1) | `newer:modern_direct` | moderate | 5 | 1,556 | 0 | 0.00 | 0.00–2.37 | — |
| `last-of-the-knickerbockers-viele` (1901, v1) | `newer:modern_fallback` | clean | 5 | 985 | 0 | 0.00 | 0.00–3.75 | — |
| `canadian-jack-mackie` (1913, v1) | `newer:modern_fallback` | clean | 5 | 1,000 | 0 | 0.00 | 0.00–3.69 | — |

### Paired model comparison: Gemini Pro vs. Gemini Flash (60 paired pages, 14,302 words)

| Metric | Gemini Pro | Gemini Flash |
|---|---|---|
| Pages re-transcribed | 60 paired | 60 paired |
| Recitation-filter blocks (routed to `ocr_fallback.py`) | 7 / 60 (11.7%) | 1 / 60 (1.7%) |
| Exact full-markup match pages | 47 / 60 (78.3%) | 49 / 60 (81.7%) |
| Confirmed published errors caught (of 10) | **9 / 10** (5 shared + 4 Pro-only: `<i>lucky;</i>`, `amsoul-sick`, `Ch,`, `Ch!`) | **6 / 10** (5 shared + **1 Flash-only**: `situation.’`) |
| Re-transcription errors (false alarms) | **8** (5 Pro-only + 3 shared; 0.56 / 1k words) | **6** (3 Flash-only + 3 shared; 0.42 / 1k words) |

**Decision:** Keep **Gemini Pro** as the primary audit re-transcriber (caught 9/10 confirmed errors including subtle wrong-sort `C`/`O`, missing metal space, and italic semicolon slant that Flash missed), while continuing our two-model Pro + Flash production pipeline (Flash again ran faster with far fewer blocks and caught 1 genuine single-vs-double-quote typo that Pro missed). Next paired multi-model comparison due at `audit-010` (or upon relevant new model releases).

### Follow-through
- All 10 confirmed errors fixed and republished (`onslow-oliver` v4, `female-gamester-anon` v2, `hermit-minifie` v3, `tremaine-ward` v2; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-005`): **24 confirmed errors** across 336 pages (**70,523 words**) = **0.34 / 1,000 words** (only **5** reader-visible word/letter errors across 70,523 audited words = **0.071 / 1,000 words**; **0** errors across all 26 clean-scan books / 25,629 words). Next audit (`audit-006`, 60 pp.) due at **120 published novels**.

---

## Audit #6 (`audit-006`, 2026-12-11)

- **Seed:** `audit-006-2026-12-11` (reproducible via `tools/quality_audit.py sample --id audit-006 --seed audit-006-2026-12-11 --date 2026-12-11 --books-per-stratum 2 --pages-per-book 5`)
- **Sample:** 60 reading pages across 12 of 121 published books (**11,631 words**), stratified across 2 pipeline-age halves (`older` / `newer`) × 3 print/pipeline tiers (`early <1830`, `modern_direct`, `modern_fallback`) and across scan-noise quantiles (5 IA contributor libraries: UIUC, Boston Public Library, British Library, University of California, Thomas Fisher - UofT; visual scan quality: 5 `clean`, 5 `moderate`, 2 `rough`). Re-transcription: Gemini Pro (`58/60` direct, `2/60` = `3.3%` recitation-blocked routed cleanly through `ocr_fallback.py` with `0` skipped patches; `46/60` = `76.7%` exact full-markup match pages; 32 diff spots across 14 pages).
- **Headline result:** **8 confirmed published errors** in 11,631 words = **0.69 errors per 1,000 words** (95% CI **0.28–1.35**; exact Poisson `0.30–1.36`, book-level cluster bootstrap `0.28–1.13`).
  - **Word, letter, spelling, dropped/doubled-word, unmarked-misprint, or spurious-`[[corr]]` errors:** **0** across all 11,631 words.
  - **Paragraph continuation / section-break markup (`structure-or-markup`):** **4** — missing `[[cont]]` on flush-left page tops (`in-crimes-disguise-milford` `p0077`, `history-of-miss-greville-keir` `p0138` and `p1194` [the latter also flattening a 2-em dash]) and 1 missing blank section break `[[break]]` (`eve-of-san-pietro-neri` `p2209`).
  - **Punctuation (`punctuation`):** **2** — `dimplethorpe-tabor` `p2198` (`.` for printed `:`) and `at-daybreak-kimball` `p0281` (2-em dash `——` flattened to `—`).
  - **Italics placement (`italics-or-sc`):** **2** — both on rough 1742 `celenia-and-adrastes-zelis` `p1257` (`said he,` erroneously included inside `<i>…</i>`, and an inverted italic speech span `If the unlucky <i>Iridarchus</i> had not been … prisoners.`).
- **Ambiguous spots:** 10 (2 paired tokens for harmonized letter heading `# Corasmin <i>to</i> Actemad.` on `corasmin-murray` `p1109` per `style.md` §12; 4 paired diff halves of the two physical italic errors on `celenia-and-adrastes-zelis` `p1257`; 4 `<sc>` comma-grouping tokens on `in-crimes-disguise-milford` `p0228`).
- **Errors by scan quality:** `clean` (5 books, 4,034 words): **1** (`0.25`/1k); `moderate` (5 books, 5,116 words): **4** (`0.78`/1k); `rough` (2 books, 2,481 words): **3** (`1.21`/1k). **Errors across both `modern_direct` strata (4 books, 3,485 words): 0 (`0.00`/1k).**
- **Adjudication verification:** All 20 items in `to_verify.json` independently verified on crops and full-page scans (including preceding pages `p0076`, `p0137`, and `p1193` for all three `[[cont]]` checks); 6 overrides applied (`p0003#1`–`#2` harmonized `corasmin-murray` letter heading → `ambiguous`; `p0009#2`, `#7`, `#8`, `#9` paired diff halves on `celenia-and-adrastes-zelis` `p1257` → `ambiguous`).

### Errors by category

| Category | Count | Share | Examples |
|---|---:|---:|---|
| `structure-or-markup` | 4 | 50% | `in-crimes-disguise-milford` `p0077` & `history-of-miss-greville-keir` `p0138`, `p1194` (missing `[[cont]]`); `eve-of-san-pietro-neri` `p2209` (missing `[[break]]`) |
| `punctuation` | 2 | 25% | `dimplethorpe-tabor` `p2198` (`.`→`:`); `at-daybreak-kimball` `p0281` (`—`→`——`) |
| `italics-or-sc` | 2 | 25% | `celenia-and-adrastes-zelis` `p1257` (`said he,` roman; `If the unlucky <i>Iridarchus</i>…` roman) |

### Per-book results

| Book | Stratum | Scan quality | Pages | Words | Errors | Rate / 1,000 | 95% CI | Fixed in |
|---|---|---|---:|---:|---:|---:|---|---|
| `corasmin-murray` (1814, v1) | `older:early` | clean | 5 | 630 | 0 | 0.00 | 0.00–5.86 | — |
| `history-of-miss-greville-keir` (1787, v1) | `older:early` | moderate | 5 | 718 | 2 | 2.79 | 0.34–10.06 | v2 |
| `browns-and-the-smiths-davies` (1863, v4) | `older:modern_direct` | clean | 5 | 682 | 0 | 0.00 | 0.00–5.41 | — |
| `stanley-thorn-cockton` (1841, v2) | `older:modern_direct` | moderate | 5 | 910 | 0 | 0.00 | 0.00–4.05 | — |
| `dimplethorpe-tabor` (1880, v1) | `older:modern_fallback` | clean | 5 | 732 | 1 | 1.37 | 0.04–7.61 | v2 |
| `at-daybreak-kimball` (1884, v1) | `older:modern_fallback` | moderate | 5 | 1,249 | 1 | 0.80 | 0.02–4.46 | v2 |
| `eve-of-san-pietro-neri` (1804, v1) | `newer:early` | rough | 5 | 646 | 1 | 1.55 | 0.04–8.63 | v2 |
| `celenia-and-adrastes-zelis` (1742, v1) | `newer:early` | rough | 5 | 1,835 | 2 | 1.09 | 0.13–3.94 | v2 |
| `grace-cassidy-blessington` (1833, v1) | `newer:modern_direct` | clean | 5 | 750 | 0 | 0.00 | 0.00–4.92 | — |
| `our-first-families-anon` (1855, v1) | `newer:modern_direct` | moderate | 5 | 1,143 | 0 | 0.00 | 0.00–3.23 | — |
| `heart-of-us-sullivan` (1912, v1) | `newer:modern_fallback` | clean | 5 | 1,240 | 0 | 0.00 | 0.00–2.98 | — |
| `in-crimes-disguise-milford` (1890, v1) | `newer:modern_fallback` | moderate | 5 | 1,096 | 1 | 0.91 | 0.02–5.08 | v2 |

### Follow-through
- All 8 confirmed errors fixed and republished across all 6 books (`dimplethorpe-tabor` v2, `in-crimes-disguise-milford` v2, `celenia-and-adrastes-zelis` v2, `at-daybreak-kimball` v2, `history-of-miss-greville-keir` v2, `eve-of-san-pietro-neri` v2; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-006`): **32 confirmed errors** across 396 pages (**82,154 words**) = **0.39 / 1,000 words** (only **5** reader-visible word/letter errors across 82,154 audited words = **0.061 / 1,000 words**). Next audit (`audit-007`, 60 pp.) due at **130 published novels** (next paired multi-model comparison due at `audit-010`).

---

## Audit #7 (`audit-007`, 2026-12-12)

- **Seed:** `audit-007-2026-12-12` (reproducible via `tools/quality_audit.py sample --id audit-007 --seed audit-007-2026-12-12 --date 2026-12-12 --books-per-stratum 2 --pages-per-book 5`)
- **Sample:** 60 reading pages across 12 of 130 published books (**10,451 words**), stratified across 2 pipeline-age halves (`older` / `newer`) × 3 print/pipeline tiers (`early <1830`, `modern_direct`, `modern_fallback`) and across scan-noise quantiles (6 IA contributor libraries: UIUC, British Library, Boston Public Library, Internet Archive, University of California Libraries, Library of Congress; visual scan quality: 6 `clean`, 4 `moderate`, 2 `rough`). Re-transcription: Gemini Pro (`59/60` direct, `1/60` = `1.7%` recitation-blocked routed cleanly through `ocr_fallback.py` on `p0047` with `0` skipped patches; `44/60` = `73.3%` exact full-markup match pages; 85 merged diff spots across 16 pages, of which 57 came from one 1775 italic verse poem on `daughter-cooper` `p0128`).
- **Headline result:** **18 confirmed published errors** in 10,451 words = **1.72 errors per 1,000 words** (95% CI **0.34–4.34**; exact Poisson `1.02–2.72`, book-level cluster bootstrap `0.34–4.34`).
  - **Reader-visible word, letter, spelling, dropped/doubled-word, or punctuation errors:** **0** across all 10,451 words.
  - **Italics placement (`italics-or-sc`):** **12** — 11 spurious roman breaks inside a single 6-stanza 1775 Caslon italic verse poem (`daughter-cooper` `p0128`, verified on 4× vertical-grid crops; only `wit`, `sense.`, `witty`, and `wise.` are upright roman) + 1 slanted italic exclamation mark placed outside `</i>` (`our-first-families-anon` `p0085`).
  - **Missing scene breaks (`structure-or-markup`):** **3** — omitted blank-line `[[break]]` dividers on `was-he-justified-wills` `p0174` (before embedded letter) and `farnorth-kennedy` `p1079` & `p1279`.
  - **Unmarked JSON-only `[[corr]]` / `[[supplied]]` (`misread-letter`, 0 reader-visible change):** **3** — `daughter-cooper` `p0236` (`Ch!` for `Oh!`), `mr-warrenne-wallace` `p0216` (`bc` for `be`), and `haunted-bridal-chamber-augustin` `p0211` (`[[supplied “W]]e` press-dropout).
- **Ambiguous spots:** 16 (including 4 paired split-tag halves on `daughter-cooper` `p0128`, 1 paired half on `our-first-families-anon` `p0085`, `daughter-cooper` `p0040` omitted decorative fleuron rule, `p0188` book-wide `[[center]]` convention, and `p0236` makeshift `--` dash).
- **Errors by scan quality:** `clean` (6 books, 4,987 words): **3** (`0.60`/1k); `moderate` (4 books, 3,585 words): **3** (`0.84`/1k); `rough` (2 books, 1,879 words): **12** (`6.39`/1k, all in `daughter-cooper`).

### Errors by category

| Category | Count | Share | Examples |
|---|---:|---:|---|
| `italics-or-sc` | 12 | 67% | `daughter-cooper` `p0128` (×11 spurious roman breaks in Caslon italic verse); `our-first-families-anon` `p0085` (`<i>matinée musicale!</i>`) |
| `structure-or-markup` | 3 | 17% | `was-he-justified-wills` `p0174` & `farnorth-kennedy` `p1079`, `p1279` (missing `[[break]]`) |
| `misread-letter` | 3 | 17% | `daughter-cooper` `p0236` (`[[corr Ch!|Oh!]]`); `mr-warrenne-wallace` `p0216` (`[[corr bc|be]]`); `haunted-bridal-chamber-augustin` `p0211` (`[[supplied “W]]e`) |

### Per-book results

| Book | Stratum | Scan quality | Pages | Words | Errors | Rate / 1,000 | 95% CI | Fixed in |
|---|---|---|---:|---:|---:|---:|---|---|
| `vargas-dallas` (1822, v1) | `older:early` | clean | 5 | 569 | 0 | 0.00 | 0.00–6.48 | — |
| `daughter-cooper` (1775, v1) | `older:early` | rough | 5 | 801 | 12 | 14.98 | 7.74–26.17 | v2 |
| `professions-tayleure` (1852, v1) | `older:modern_direct` | clean | 5 | 634 | 0 | 0.00 | 0.00–5.82 | — |
| `mr-warrenne-wallace` (1848, v1) | `older:modern_direct` | moderate | 5 | 666 | 1 | 1.50 | 0.04–8.37 | v2 |
| `poor-people-friedman` (1900, v1) | `older:modern_fallback` | clean | 5 | 1,215 | 0 | 0.00 | 0.00–3.04 | — |
| `farnorth-kennedy` (1866, v1) | `older:modern_fallback` | clean | 5 | 858 | 2 | 2.33 | 0.28–8.42 | v2 |
| `smugglers-anon` (1820, v1) | `newer:early` | moderate | 5 | 813 | 0 | 0.00 | 0.00–4.54 | — |
| `mariamne-anon` (1794, v1) | `newer:early` | rough | 5 | 1,078 | 0 | 0.00 | 0.00–3.42 | — |
| `was-he-justified-wills` (1891, v1) | `newer:modern_direct` | clean | 5 | 796 | 1 | 1.26 | 0.03–7.00 | v2 |
| `our-first-families-anon` (1855, v1) | `newer:modern_direct` | moderate | 5 | 1,284 | 1 | 0.78 | 0.02–4.34 | v2 |
| `heart-of-the-doctor-foster` (1902, v1) | `newer:modern_fallback` | clean | 5 | 915 | 0 | 0.00 | 0.00–4.03 | — |
| `haunted-bridal-chamber-augustin` (1902, v1) | `newer:modern_fallback` | moderate | 5 | 822 | 1 | 1.22 | 0.03–6.78 | v2 |

### Follow-through
- All 18 confirmed errors (plus 4 adjacent italic words spotted on the same 4× crop of `daughter-cooper` `p0128`) fixed and republished as v2 across all 6 books (`was-he-justified-wills`, `our-first-families-anon`, `mr-warrenne-wallace`, `farnorth-kennedy`, `haunted-bridal-chamber-augustin`, `daughter-cooper`; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-007`): **50 confirmed errors** across 456 pages (**92,605 words**) = **0.54 / 1,000 words** (still only **5** reader-visible word/letter errors across 92,605 audited words = **0.054 / 1,000 words**). Next audit (`audit-008`, 60 pp.) due at **140 published novels** (next paired multi-model comparison due at `audit-010`).

---

## Audit #8 (`audit-008`, 2026-12-13)

- **Seed:** `audit-008-2026-12-13` (reproducible via `tools/quality_audit.py sample --id audit-008 --seed audit-008-2026-12-13 --books-per-stratum 2 --pages-per-book 5`)
- **Sample:** 60 reading pages across 12 of 140 published books (**11,364 words**), stratified across 2 pipeline-age halves (`older` / `newer`) × 3 print/pipeline tiers (`early <1830`, `modern_direct`, `modern_fallback`). Gemini Pro re-transcribed `53/60` pages directly and routed `7/60` (`11.7%`) recitation-blocked pages cleanly through `ocr_fallback.py` (`0` skipped patches); **`50/60` (`83.3%`)** were exact full-markup matches.
- **Headline result:** **1 confirmed published error** in 11,364 words = **0.09 errors per 1,000 words** (95% CI **0.00–0.49**; exact Poisson `0.002–0.490`, book-level cluster bootstrap `0.000–0.281`).
  - **Reader-visible word, letter, spelling, punctuation, italics/small-caps, or unmarked-`[[corr]]` errors:** **0** across all 11,364 words.
  - **Structure/markup errors:** **1**: `loyal-traitors-bridgman` `p0254` (omitted blank-line scene break `[[break]]` on p. 244).
- **Ambiguous spots:** 5 (4 physical spots: repeating stock floral headpiece intentionally stripped on `netherton-on-sea-alford` `p0140`; worn `:` vs. `.` on `charles-and-teresa-white` `p0045`; line-end `such- / like` matching book-wide `suchlike` on `current-repentance-bulman` `p0234`; paired halves of `<i>F——</i>` vs. `<i>F</i>——` on `anne-sherwood-aikin-kortright` `p1121`).
- **Re-transcription errors (false alarms):** 7.

### Errors by category

| Category | Count | Share | Examples |
|---|---:|---:|---|
| `structure-or-markup` | 1 | 100% | `loyal-traitors-bridgman` `p0254` (missing `[[break]]`) |

### Per-book results

| Book | Stratum | Pages | Words | Errors | Rate / 1,000 | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `vargas-dallas` (1822, v1) | `older:early` | 5 | 564 | 0 | 0.00 | 0.00–6.54 | — |
| `davenels-anon` (1829, v1) | `older:early` | 5 | 721 | 0 | 0.00 | 0.00–5.12 | — |
| `anne-sherwood-aikin-kortright` (1857, v1) | `older:modern_direct` | 5 | 981 | 0 | 0.00 | 0.00–3.76 | — |
| `loyal-traitors-bridgman` (1903, v1) | `older:modern_direct` | 5 | 1,085 | 1 | 0.92 | 0.02–5.14 | v2 |
| `netherton-on-sea-alford` (1869, v1) | `older:modern_fallback` | 5 | 670 | 0 | 0.00 | 0.00–5.51 | — |
| `bush-girls-romance-nisbet` (1895, v1) | `older:modern_fallback` | 5 | 1,396 | 0 | 0.00 | 0.00–2.64 | — |
| `colonel-ormsby-anon` (1781, v1) | `newer:early` | 5 | 339 | 0 | 0.00 | 0.00–10.88 | — |
| `charles-and-teresa-white` (1774, v1) | `newer:early` | 5 | 701 | 0 | 0.00 | 0.00–5.26 | — |
| `charles-vernon-senior` (1849, v1) | `newer:modern_direct` | 5 | 918 | 0 | 0.00 | 0.00–4.02 | — |
| `our-first-families-anon` (1855, v2) | `newer:modern_direct` | 5 | 1,112 | 0 | 0.00 | 0.00–3.32 | — |
| `heart-of-us-sullivan` (1912, v1) | `newer:modern_fallback` | 5 | 1,118 | 0 | 0.00 | 0.00–3.30 | — |
| `current-repentance-bulman` (1886, v1) | `newer:modern_fallback` | 5 | 1,759 | 0 | 0.00 | 0.00–2.10 | — |

### Follow-through
- Confirmed error fixed in `books/loyal-traitors-bridgman/pages/p0254.txt`, republished as v2 (`preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), and logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-008`): **51 confirmed errors** across 516 pages (**103,969 words**) = **0.49 / 1,000 words** (only **5** reader-visible word/letter errors across 103,969 audited words = **0.048 / 1,000 words**). Next audit (`audit-009`, 60 pp.) due at **150 published novels** (next paired multi-model comparison due at `audit-010`).

---

## Audit #9 (`audit-009`, 2026-12-13)

- **Seed:** `audit-009-2026-12-13` (reproducible via `tools/quality_audit.py sample --id audit-009 --seed audit-009-2026-12-13 --date 2026-12-13 --books-per-stratum 2 --pages-per-book 5`)
- **Sample:** 60 reading pages across 12 of 150 published books (**11,682 words**), stratified across 2 pipeline-age halves (`older` / `newer`) × 3 print/pipeline tiers (`early <1830`, `modern_direct`, `modern_fallback`). Gemini Pro re-transcribed `47/60` pages directly and routed `13/60` (`21.7%`) recitation-blocked pages cleanly through `ocr_fallback.py` (`0` skipped patches); **`51/60` (`85.0%`)** were exact full-markup matches.
- **Headline result:** **6 confirmed published errors** in 11,682 words = **0.51 errors per 1,000 words** (95% CI **0.09–1.12**; exact Poisson `0.188–1.118`, book-level cluster bootstrap `0.093–1.099`).
  - **Reader-visible word/spelling error (`modernized-spelling`):** **1** (`0.086` / 1,000 words): `dangerfields-rest-sedley` `p0269` (`haven’t` for printed `havn’t`).
  - **JSON-only unmarked `[[corr]]` (`misread-letter`, 0 reader-visible change):** **1**: `davenels-anon` `p0166` (original-print transposition `certailny` silently normalized to `certainly`).
  - **2-em dashes flattened to `—` (`punctuation`):** **2**: `first-of-the-knickerbockers-myers` `p0123` (`boats——”`) and `silver-cord-brooks` `p0347` (`You mean——”`).
  - **Paragraph structure (`structure-or-markup`):** **2**, both in `davenels-anon`: `p0166` (spurious paragraph break after `<i>Is much concerned that he cannot have the</i>—`) and `p0199` (missing `[[cont]]` on flush-left page top).
  - **Dropped/added/wrong words, italics/small-caps errors, or spurious `[[corr]]` marks:** **0** across all 11,682 words.
- **Ambiguous spots:** **0**.
- **Re-transcription errors (false alarms):** 8 diff tokens (5 physical spots across 4 pages), all verified on magnified crops (`0` adjudicator overrides needed across all 14 diff spots).

### Errors by category

| Category | Count | Share | Examples |
|---|---:|---:|---|
| `punctuation` | 2 | 33% | `first-of-the-knickerbockers-myers` `p0123` (`boats——”`); `silver-cord-brooks` `p0347` (`mean——”`) |
| `structure-or-markup` | 2 | 33% | `davenels-anon` `p0166` (spurious para break) & `p0199` (missing `[[cont]]`) |
| `modernized-spelling` | 1 | 17% | `dangerfields-rest-sedley` `p0269` (`haven’t`→`havn’t`) |
| `misread-letter` | 1 | 17% | `davenels-anon` `p0166` (`certainly`→`[[corr certailny|certainly]]`) |

### Per-book results

| Book | Stratum | Pages | Words | Errors | Rate / 1,000 | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `summer-at-brighton-young` (1807, v1) | `older:early` | 5 | 461 | 0 | 0.00 | 0.00–8.00 | — |
| `davenels-anon` (1829, v1) | `older:early` | 5 | 848 | 3 | 3.54 | 0.73–10.34 | v2 |
| `john-and-i-betham-edwards` (1862, v1) | `older:modern_direct` | 5 | 592 | 0 | 0.00 | 0.00–6.23 | — |
| `first-of-the-knickerbockers-myers` (1849, v1) | `older:modern_direct` | 5 | 1,147 | 1 | 0.87 | 0.02–4.86 | v2 |
| `marquis-and-merchant-collins` (1871, v1) | `older:modern_fallback` | 5 | 705 | 0 | 0.00 | 0.00–5.23 | — |
| `silver-cord-brooks` (1861, v1) | `older:modern_fallback` | 5 | 1,194 | 1 | 0.84 | 0.02–4.67 | v2 |
| `much-to-blame-opie` (1824, v1) | `newer:early` | 5 | 795 | 0 | 0.00 | 0.00–4.64 | — |
| `german-atalantis-anon` (1715, v1) | `newer:early` | 5 | 609 | 0 | 0.00 | 0.00–6.06 | — |
| `was-he-justified-wills` (1891, v2) | `newer:modern_direct` | 5 | 785 | 0 | 0.00 | 0.00–4.70 | — |
| `dangerfields-rest-sedley` (1864, v1) | `newer:modern_direct` | 5 | 1,785 | 1 | 0.56 | 0.01–3.12 | v2 |
| `rachel-armstrong-woolley` (1887, v1) | `newer:modern_fallback` | 5 | 1,086 | 0 | 0.00 | 0.00–3.40 | — |
| `reverend-idol-noble` (1882, v2) | `newer:modern_fallback` | 5 | 1,675 | 0 | 0.00 | 0.00–2.20 | — |

### Follow-through
- All 6 confirmed errors fixed and republished as v2 across all 4 books (`davenels-anon`, `dangerfields-rest-sedley`, `first-of-the-knickerbockers-myers`, `silver-cord-brooks`; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-009`): **57 confirmed errors** across 576 pages (**115,651 words**) = **0.49 / 1,000 words** (only **6** reader-visible word/letter/spelling errors across 115,651 audited words = **0.052 / 1,000 words**). Next audit (`audit-010`, 60 pp., **with periodic paired Pro + Flash multi-model comparison**) due at **160 published novels**.

---

## Audit #10 (`audit-010`, 2026-12-14 — paired Pro + Flash comparison)

- **Seed:** `audit-010-2026-12-14` (reproducible via `tools/quality_audit.py sample --id audit-010 --seed audit-010-2026-12-14 --date 2026-12-14 --books-per-stratum 2 --pages-per-book 5 --flash-pages-per-book 5`)
- **Sample:** 60 reading pages across 12 of 160 published books (**12,201 words**), 100% paired across both **Gemini Pro** (`57/60` direct, `3/60` = `5.0%` routed cleanly through `ocr_fallback.py` with `0` skipped patches; `53/60` = `88.3%` exact full-markup match pages) and **Gemini Flash** (`59/60` direct, `1/60` = `1.7%` routed cleanly through `ocr_fallback.py` with `0` skipped patches; `49/60` = `81.7%` exact full-markup match pages), stratified across 2 pipeline-age halves (`older` / `newer`) × 3 print/pipeline tiers (`early <1830`, `modern_direct`, `modern_fallback`).
- **Headline result:** **4 confirmed published errors** in 12,201 words = **0.33 errors per 1,000 words** (95% CI **0.08–0.84**; exact Poisson `0.089–0.839`, book-level cluster bootstrap `0.082–0.592`).
  - **Reader-visible word, letter, spelling, dropped/added-word, or substantive punctuation errors:** **0** across all 12,201 words.
  - **Unmarked original-print compositor typos silently normalized in JSON (`punctuation`, 0 reader-visible change):** **2** — `within-an-ace-eastwood` `p0084` (printed single closing quote `Eh?’` in double-quoted dialogue) and `constance-brown` `p0061` (printed stray single quote `in—in ’our poverty;`).
  - **Minor inline styling (`italics-or-sc`):** **2** — `ernest-carroll-greenough` `p0212` (slanted italic `?` placed outside `</i>` in `<i>Specola</i>?`) and `chit-chat-collet` `p0109` (erroneous small-caps markup `T<sc>o</sc>` where the scan prints normal lowercase `To`).
- **Ambiguous spots:** **3** (`ernest-carroll-greenough` `p0212` paired diff half of `<i>Specola?</i>`; `chit-chat-collet` `p0109` multi-paragraph letter opening quote per `notes/style.md` §9; `loyal-traitors-bridgman` `p0079` intentional book-wide chapter leaf ornament `[[image]]`).
- **Adjudication verification:** All non-trivial items independently verified on magnified crops, preceding pages, and pixel height measurements; 6 overrides applied (`juliet-grenville-brooke` `p0274` running-quote confirmed against `p0273` → Flash false alarm; `crowned-at-elim-asling` `p0210` `UPERBLY` measured at full cap height 74–80 px → Flash false alarm; `loyal-traitors-bridgman` `p0079` `ALFRED WHEELWRIGHT’S` full-cap check → Pro false alarm; plus 3 `ambiguous` rule/pairing overrides above).

### Errors by category

| Category | Count | Share | Examples |
|---|---:|---:|---|
| `punctuation` | 2 | 50% | `within-an-ace-eastwood` `p0084` (`Eh?[[corr ’|”]]`); `constance-brown` `p0061` (`[[corr ’|]]our poverty;`) |
| `italics-or-sc` | 2 | 50% | `ernest-carroll-greenough` `p0212` (`<i>Specola?</i>`); `chit-chat-collet` `p0109` (`To Sir G<sc>eorge</sc> A<sc>yres</sc>, Bart.`) |

### Per-book results

| Book | Stratum | Pages | Words | Errors | Rate / 1,000 | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `vargas-dallas` (1822, v1) | `older:early` | 5 | 645 | 0 | 0.00 | 0.00–5.72 | — |
| `chit-chat-collet` (1755, v2) | `older:early` | 5 | 788 | 1 | 1.27 | 0.03–7.07 | v3 |
| `ernest-carroll-greenough` (1858, v1) | `older:modern_direct` | 5 | 940 | 1 | 1.06 | 0.03–5.93 | v2 |
| `loyal-traitors-bridgman` (1903, v2) | `older:modern_direct` | 5 | 1,197 | 0 | 0.00 | 0.00–3.08 | — |
| `dailys-of-sodden-fen-venn` (1884, v1) | `older:modern_fallback` | 5 | 795 | 0 | 0.00 | 0.00–4.64 | — |
| `crowned-at-elim-asling` (1903, v1) | `older:modern_fallback` | 5 | 1,352 | 0 | 0.00 | 0.00–2.73 | — |
| `much-to-blame-opie` (1824, v1) | `newer:early` | 5 | 882 | 0 | 0.00 | 0.00–4.18 | — |
| `juliet-grenville-brooke` (1774, v1) | `newer:early` | 5 | 850 | 0 | 0.00 | 0.00–4.34 | — |
| `berenice-de-lesdernier` (1856, v1) | `newer:modern_direct` | 5 | 827 | 0 | 0.00 | 0.00–4.46 | — |
| `constance-brown` (1841, v1) | `newer:modern_direct` | 5 | 940 | 1 | 1.06 | 0.03–5.93 | v2 |
| `marcia-kirk` (1907, v1) | `newer:modern_fallback` | 5 | 1,275 | 0 | 0.00 | 0.00–2.89 | — |
| `within-an-ace-eastwood` (1891, v1) | `newer:modern_fallback` | 5 | 1,710 | 1 | 0.58 | 0.01–3.26 | v2 |

### Paired model comparison: Gemini Pro vs. Gemini Flash (60 paired pages, 12,201 words)

| Metric | Gemini Pro | Gemini Flash |
|---|---|---|
| Pages re-transcribed | 60 paired | 60 paired |
| Recitation-filter blocks (routed to `ocr_fallback.py`) | 3 / 60 (5.0%) | 1 / 60 (1.7%) |
| Exact full-markup match pages | **53 / 60 (88.3%)** | **49 / 60 (81.7%)** |
| Raw diff spots | 9 | 14 |
| Confirmed published errors caught (of 4) | **4 / 4 (100%)** (1 shared + **3 Pro-only**) | **1 / 4 (25%)** (1 shared + **0 Flash-only**) |
| Re-transcription errors (false alarms) | **3** (2 Pro-only + 1 shared; **0.25 / 1k** words) | **11** (10 Flash-only + 1 shared; **0.90 / 1k** words) |

**Decision:** Strongly re-confirms **Gemini Pro** as the primary audit re-transcriber (100% recall on confirmed errors and 3.7× fewer false alarms than Flash), while keeping **Gemini Flash** as the fast, low-block independent second-pass verifier in production. Next paired multi-model comparison due at `audit-015` (210 published novels) or upon relevant new model releases.

### Follow-through
- All 4 confirmed errors fixed and republished across all 4 books (`within-an-ace-eastwood` v2, `constance-brown` v2, `ernest-carroll-greenough` v2, `chit-chat-collet` v3; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-010`): **61 confirmed errors** across 636 pages (**127,852 words**) = **0.48 / 1,000 words** (only **6** reader-visible word/letter/spelling errors across 127,852 audited words = **0.047 / 1,000 words**). Next audit (`audit-011`, 60 pp.) due at **170 published novels** (next paired multi-model comparison due at `audit-015`).

---

## Audit #11 (`audit-011`, 2026-12-15)

- **Seed:** `audit-011-2026-12-15` (reproducible via `tools/quality_audit.py sample --id audit-011 --seed audit-011-2026-12-15 --date 2026-12-15 --books-per-stratum 2 --pages-per-book 5`)
- **Sample:** 60 reading pages across 12 of 170 published books (**11,164 words**), re-transcribed blindly by **Gemini Pro** (`38/60` direct, `22/60` = `36.7%` routed cleanly through `ocr_fallback.py` with `0` skipped patches; `49/60` = `81.7%` exact full-markup match pages; `28` raw diff spots across `11` pages), stratified across 2 pipeline-age halves (`older` / `newer`) × 3 print/pipeline tiers (`early <1830`, `modern_direct`, `modern_fallback`).
- **Headline result:** **5 confirmed published errors** in 11,164 words = **0.45 errors per 1,000 words** (95% CI **0.09–1.04**; exact Poisson `0.145–1.045`, book-level cluster bootstrap `0.089–0.906`).
  - **Reader-visible word, letter, spelling, dropped/added-word, or substantive punctuation errors:** **0** across all 11,164 words.
  - **Unmarked original-print compositor typo silently normalized in JSON (`misread-letter`, 0 reader-visible change):** **1** — `old-house-by-the-boyne-sadlier` `p0259` (crisp printed `Whc` silently normalized to `Who`).
  - **Minor inline styling (`italics-or-sc`):** **2** — `old-house-by-the-boyne-sadlier` `p0078` (slanted italic `?` placed outside `</i>` in `<i>me</i>?`) and `history-of-lavinia-rawlins-gd` `p1120` (upright roman possessive `’s` placed inside `<i>Willoughby’s</i>`).
  - **Paragraph / scene structure (`structure-or-markup`):** **2** — `john-and-i-betham-edwards` `p2237` (missing `[[cont]]` where Vol. III p. 230 ends flush right and p. 231 opens flush left) and `mask-of-fashion-anon` `p0140` (missing `[[break]]` at a full blank-line scene change).
- **Ambiguous spots:** **18** — 14 makeshift three-hyphen `---` dashes on a single page (`mask-of-fashion-anon` `p1213`, intermediate between solid 1-em `—` and solid 2-em `——` [`angry.”——She`] on the same page, normalized to `—` per Audit #7 `daughter-cooper` `p0236` makeshift-dash precedent); 1 makeshift two-hyphen `--` dash on `mask-of-fashion-anon` `p0136`; 2 paired diff halves (`old-house-by-the-boyne-sadlier` `p0078` and `history-of-lavinia-rawlins-gd` `p1120`); and 1 stepped 18c letter closing `[[right]]` (`history-of-lavinia-rawlins-gd` `p1120`, matching book-wide stepped closings per Audit #4 precedent).
- **Adjudication verification:** All 24 `to_verify.json` items independently verified on magnified crops, full scans, and preceding pages; 18 overrides applied (`current-repentance-bulman` `p0202` → `retrans_error` after confirming `p0201` ends with `</verse>` where unindented prose never takes `[[cont]]`; plus 17 `ambiguous` rule/pairing/makeshift-dash overrides above). Re-transcription false alarms: **5** (`0.45`/1k).

### Errors by category

| Category | Count | Share | Examples |
|---|---:|---:|---|
| `italics-or-sc` | 2 | 40% | `old-house-by-the-boyne-sadlier` `p0078` (`<i>me?</i>`); `history-of-lavinia-rawlins-gd` `p1120` (`<i>Willoughby</i>’s`) |
| `structure-or-markup` | 2 | 40% | `john-and-i-betham-edwards` `p2237` (`[[cont]]`); `mask-of-fashion-anon` `p0140` (`[[break]]`) |
| `misread-letter` | 1 | 20% | `old-house-by-the-boyne-sadlier` `p0259` (`[[corr Whc|Who]]`, JSON-only) |

### Per-book results

| Book | Stratum | Pages | Words | Errors | Rate / 1,000 | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `contrast-gooch` (1795, v1) | `older:early` | 5 | 444 | 0 | 0.00 | 0.00–8.31 | — |
| `chit-chat-collet` (1755, v3) | `older:early` | 5 | 856 | 0 | 0.00 | 0.00–4.31 | — |
| `john-and-i-betham-edwards` (1862, v1) | `older:modern_direct` | 5 | 560 | 1 | 1.79 | 0.05–9.95 | v2 |
| `repentance-of-destiny-dinga` (1913, v1) | `older:modern_direct` | 5 | 1,246 | 0 | 0.00 | 0.00–2.96 | — |
| `sedgeborough-world-farebrother` (1872, v1) | `older:modern_fallback` | 5 | 698 | 0 | 0.00 | 0.00–5.29 | — |
| `old-house-by-the-boyne-sadlier` (1865, v1) | `older:modern_fallback` | 5 | 1,332 | 2 | 1.50 | 0.18–5.42 | v2 |
| `mask-of-fashion-anon` (1807, v1) | `newer:early` | 5 | 592 | 1 | 1.69 | 0.04–9.41 | v2 |
| `history-of-lavinia-rawlins-gd` (1756, v1) | `newer:early` | 5 | 748 | 1 | 1.34 | 0.03–7.45 | v2 |
| `was-he-justified-wills` (1891, v2) | `newer:modern_direct` | 5 | 838 | 0 | 0.00 | 0.00–4.40 | — |
| `undercurrents-kimball` (1864, v2) | `newer:modern_direct` | 5 | 1,332 | 0 | 0.00 | 0.00–2.77 | — |
| `scandinavian-ring-pomeroy` (1871, v1) | `newer:modern_fallback` | 5 | 762 | 0 | 0.00 | 0.00–4.84 | — |
| `current-repentance-bulman` (1886, v1) | `newer:modern_fallback` | 5 | 1,756 | 0 | 0.00 | 0.00–2.10 | — |

### Follow-through
- All 5 confirmed errors fixed and republished across all 4 books (`old-house-by-the-boyne-sadlier` v2, `john-and-i-betham-edwards` v2, `history-of-lavinia-rawlins-gd` v2, `mask-of-fashion-anon` v2; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-011`): **66 confirmed errors** across 696 pages (**139,016 words**) = **0.47 / 1,000 words** (only **6** reader-visible word/letter/spelling errors across 139,016 audited words = **0.043 / 1,000 words**). Next audit (`audit-012`, 60 pp.) due at **180 published novels** (next paired multi-model comparison due at `audit-015`).

---

## Audit #12 (`audit-012`, 2026-12-16)

- **Seed:** `audit-012-2026-12-16` (reproducible via `tools/quality_audit.py sample --id audit-012 --seed audit-012-2026-12-16 --date 2026-12-16 --books-per-stratum 2 --pages-per-book 5`)
- **Sample:** 60 reading pages across 12 of 180 published books (**12,675 words**), re-transcribed blindly by **Gemini Pro** (`56/60` direct, `4/60` = `6.7%` routed cleanly through `ocr_fallback.py`; `41/60` = `68.3%` exact full-markup match pages; `32` raw diff spots across `19` pages), stratified across 2 pipeline-age halves (`older` / `newer`) × 3 print/pipeline tiers (`early <1830`, `modern_direct`, `modern_fallback`).
- **Headline result:** **5 confirmed published errors** in 12,675 words = **0.39 errors per 1,000 words** (95% CI **0.13–0.92**; exact Poisson `0.13–0.92`, book-level cluster bootstrap `0.15–0.69`).
  - **Reader-visible word, letter, spelling, dropped/added-word, or substantive punctuation errors:** **0** across all 12,675 words.
  - **Unmarked original-print compositor typos silently normalized in JSON (`misread-letter`, 0 reader-visible change):** **2** — `la-belle-sauvage-lyttleton` `p0239` (wrong-sort `f` in `infight` silently normalized to `insight`) and `old-house-by-the-boyne-sadlier` `p0270` (turned `u` in `yon` silently normalized to `you`).
  - **Minor inline styling (`italics-or-sc`):** **3** — `singleton-fontenoy-hannay` `p0163` (upright roman comma inside `<i>delirium tremens,</i>”`), `history-of-lavinia-rawlins-gd` `p1106` (upright roman possessive `’s` inside `<i>Willoughby’s</i>`), and `john-le-brun-cross` `p0133` (paragraph-opening small cap `M<sc>y</sc>` typed as `My`).
- **Ambiguous spots:** **12** — 4 round-period-dot italic/roman boundary halves (`history-of-lavinia-rawlins-gd` `p1054`, `vargas-dallas` `p1268`), 1 all-caps title-casing choice (`in-shallow-waters-armitt` `p0131` `Good-Bye`/`Good-bye`), 2 paired diff halves (`singleton-fontenoy-hannay` `p0163` and `history-of-lavinia-rawlins-gd` `p1106`), plus 5 minor adjudicator-marked ambiguous spots.
- **Adjudication verification:** All 19 `to_verify.json` items independently verified on magnified crops and book-wide context; 7 overrides applied (`little-people-of-the-dust-egan` `p0175` uniform plain `# Chapter XIV` heading and `p0300` book-consistent `green-houses` → `retrans_error`; `manitoban-bashford` `p0048` 2-spot `<blockquote>` tail continuing Cyril Trevelyan’s letter from `p0046`–`p0047` → `retrans_error`; `old-house-by-the-boyne-sadlier` `p0061` tight justified line `that is amongst the` → `retrans_error`; plus 2 paired diff halves `p0007#2`/`p0055#2` → `ambiguous`). Re-transcription false alarms: **15** (`1.18`/1k).

### Errors by category

| Category | Count | Share | Examples |
|---|---:|---:|---|
| `italics-or-sc` | 3 | 60% | `singleton-fontenoy-hannay` `p0163` (`<i>delirium tremens</i>,”`); `history-of-lavinia-rawlins-gd` `p1106` (`<i>Willoughby</i>’s`); `john-le-brun-cross` `p0133` (`M<sc>y</sc>`) |
| `misread-letter` | 2 | 40% | `la-belle-sauvage-lyttleton` `p0239` (`[[corr infight|insight]]`, JSON-only); `old-house-by-the-boyne-sadlier` `p0270` (`[[corr yon|you]]`, JSON-only) |

### Per-book results

| Book | Stratum | Pages | Words | Errors | Rate / 1,000 | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `vargas-dallas` (1822, v1) | `older:early` | 5 | 661 | 0 | 0.00 | 0.00–5.58 | — |
| `john-le-brun-cross` (1740, v1) | `older:early` | 5 | 981 | 1 | 1.02 | 0.03–5.68 | v2 |
| `grace-cassidy-blessington` (1833, v1) | `older:modern_direct` | 5 | 682 | 0 | 0.00 | 0.00–5.41 | — |
| `singleton-fontenoy-hannay` (1854, v2) | `older:modern_direct` | 5 | 2,098 | 1 | 0.48 | 0.01–2.66 | v3 |
| `in-london-town-jenner` (1884, v1) | `older:modern_fallback` | 5 | 728 | 0 | 0.00 | 0.00–5.07 | — |
| `old-house-by-the-boyne-sadlier` (1865, v2) | `older:modern_fallback` | 5 | 1,238 | 1 | 0.81 | 0.02–4.50 | v3 |
| `la-belle-sauvage-lyttleton` (1803, v1) | `newer:early` | 5 | 656 | 1 | 1.52 | 0.04–8.49 | v2 |
| `history-of-lavinia-rawlins-gd` (1756, v2) | `newer:early` | 5 | 804 | 1 | 1.24 | 0.03–6.93 | v3 |
| `giulio-malatesta-trollope` (1863, v1) | `newer:modern_direct` | 5 | 1,147 | 0 | 0.00 | 0.00–3.22 | — |
| `little-people-of-the-dust-egan` (1913, v1) | `newer:modern_direct` | 5 | 1,002 | 0 | 0.00 | 0.00–3.68 | — |
| `manitoban-bashford` (1904, v1) | `newer:modern_fallback` | 5 | 976 | 0 | 0.00 | 0.00–3.78 | — |
| `in-shallow-waters-armitt` (1886, v1) | `newer:modern_fallback` | 5 | 1,702 | 0 | 0.00 | 0.00–2.17 | — |

### Follow-through
- All 5 confirmed errors fixed and republished across all 5 books (`la-belle-sauvage-lyttleton` v2, `old-house-by-the-boyne-sadlier` v3, `singleton-fontenoy-hannay` v3, `history-of-lavinia-rawlins-gd` v3, `john-le-brun-cross` v2; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-012`): **71 confirmed errors** across 756 pages (**151,691 words**) = **0.47 / 1,000 words** (only **6** reader-visible word/letter/spelling errors across 151,691 audited words = **0.040 / 1,000 words**). Next audit (`audit-013`, 60 pp.) due at **190 published novels** (next paired multi-model comparison due at `audit-015`).

## Audit #13 (`audit-013`, 2026-12-16 — 190-novel milestone, Pro-only)

- **Design:** 60 pages across 12 books (`5` pages × `2` books per stratum across `older`/`newer` × `early`/`modern_direct`/`modern_fallback`, drawn from `191` published books with seed `audit-013-2026-12-16`). Re-transcribed blind by Gemini Pro (`60/60` direct, `0` recitation blocks).
- **Overall result:** **3 confirmed published errors in 10,954 audited words = 0.27 / 1,000 words** (95% CI `0.00–0.80`, Poisson `0.06–0.80`; `54/60` = `90.0%` exact full-markup match; `7` raw spots adjudicated blind with `1` book-wide editorial override on `aureola-mackenzie` `p0257` where `book.json` explicitly documents omitting decorative chapter headpieces, `2` re-transcription errors on `photograph-carmichael`, and `1` ambiguous italic apostrophe on `like-master-like-man-palmer` `p0200`). **0** reader-visible word/spelling/dropped-word errors.
- **By category:** `punctuation` `1` (`ela-delusions-of-the-heart-burke` `p0145` `,` → `;`), `italics-or-sc` `1` (`ela-delusions-of-the-heart-burke` `p0002` `OF THE` → `<sc>of the</sc>`), `misread-letter` `1` (`like-master-like-man-palmer` `p0200` `<i>ha’</i>` → `<i>hà’</i>` grave accent).

| Book | Stratum | Pages | Words | Errors | Rate / 1k | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `vale-of-glendor-cartwright` (1785, v2) | `older:early` | 5 | 580 | 0 | 0.00 | 0.00–6.36 | — |
| `northern-memoirs-woodfin` (1756, v1) | `older:early` | 5 | 557 | 0 | 0.00 | 0.00–6.62 | — |
| `silas-barnstarke-gwynne` (1853, v1) | `older:modern_direct` | 5 | 1,100 | 0 | 0.00 | 0.00–3.35 | — |
| `mr-warrenne-wallace` (1848, v2) | `older:modern_direct` | 5 | 809 | 0 | 0.00 | 0.00–4.56 | — |
| `netherton-on-sea-alford` (1869, v1) | `older:modern_fallback` | 5 | 702 | 0 | 0.00 | 0.00–5.26 | — |
| `silver-cord-brooks` (1861, v2) | `older:modern_fallback` | 5 | 1,242 | 0 | 0.00 | 0.00–2.97 | — |
| `like-master-like-man-palmer` (1811, v1) | `newer:early` | 5 | 912 | 1 | 1.10 | 0.03–6.11 | v2 |
| `ela-delusions-of-the-heart-burke` (1788, v1) | `newer:early` | 5 | 590 | 2 | 3.39 | 0.41–12.25 | v2 |
| `photograph-carmichael` (1910, v1) | `newer:modern_direct` | 5 | 1,067 | 0 | 0.00 | 0.00–3.46 | — |
| `little-people-of-the-dust-egan` (1913, v1) | `newer:modern_direct` | 5 | 1,131 | 0 | 0.00 | 0.00–3.26 | — |
| `aureola-mackenzie` (1871, v1) | `newer:modern_fallback` | 5 | 999 | 0 | 0.00 | 0.00–3.69 | — |
| `haunted-bridal-chamber-augustin` (1902, v2) | `newer:modern_fallback` | 5 | 1,265 | 0 | 0.00 | 0.00–2.92 | — |

### Follow-through
- All 3 confirmed errors fixed and republished across both affected books (`ela-delusions-of-the-heart-burke` v2, `like-master-like-man-palmer` v2; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-013`): **74 confirmed errors** across 816 pages (**162,645 words**) = **0.45 / 1,000 words** (only **6** reader-visible word/letter/spelling errors across 162,645 audited words = **0.037 / 1,000 words**). Next audit (`audit-014`, 60 pp.) due at **200 published novels** (next paired multi-model comparison due at `audit-015`).

## Audit #14 (`audit-014`, 2026-12-17 — 200-novel milestone, Pro-only)

- **Design:** 60 pages across 12 books (`5` pages × `2` books per stratum across `older`/`newer` × `early`/`modern_direct`/`modern_fallback`, drawn from `200` published books with seed `audit-014-2026-12-17`). Re-transcribed blind by Gemini Pro (`33/60` direct + `27/60` `ocr_fallback.py` with `0` skipped patches).
- **Overall result:** **2 confirmed published errors in 11,057 audited words = 0.18 / 1,000 words** (95% CI `0.00–0.65`, Poisson `0.02–0.65`, bootstrap `0.00–0.45`; `47/60` = `78.3%` exact full-markup match; `18` raw spots adjudicated blind with `2` crop/context overrides confirming the published text: `juliet-grenville-brooke` `p0067` `Mrs. Sternhold—` measured `97 px` matching 1-em `sir!—` `95 px` vs. `199 px` 2-em `this.——But`, and `stumbling-block-harper` `p0184` `CHAPTER FIFTEEN` confirmed as a book-wide running header on the closing page of Chapter XV which opens on `p0170`). **0** reader-visible word/spelling/dropped-word errors.
- **By category:** `punctuation` `2` (`sentimental-spy-anon` `p0227` `apology.”——My`, `juliet-grenville-brooke` `p0067` `this.——But`).

| Book | Stratum | Pages | Words | Errors | Rate / 1k | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `barouche-driver-sedley` (1807, v1) | `older:early` | 5 | 386 | 0 | 0.00 | 0.00–9.56 | — |
| `sentimental-spy-anon` (1773, v1) | `older:early` | 5 | 629 | 1 | 1.59 | 0.04–8.86 | v2 |
| `privateer-anon` (1848, v1) | `older:modern_direct` | 5 | 685 | 0 | 0.00 | 0.00–5.39 | — |
| `reginald-hastings-warburton` (1850, v1) | `older:modern_direct` | 5 | 797 | 0 | 0.00 | 0.00–4.63 | — |
| `roderick-campbell-mcilwraith` (1901, v1) | `older:modern_fallback` | 5 | 1,098 | 0 | 0.00 | 0.00–3.36 | — |
| `tarragal-hooley` (1897, v1) | `older:modern_fallback` | 5 | 861 | 0 | 0.00 | 0.00–4.28 | — |
| `freaks-of-fortune-anon` (1790, v1) | `newer:early` | 5 | 674 | 0 | 0.00 | 0.00–5.47 | — |
| `juliet-grenville-brooke` (1774, v1) | `newer:early` | 5 | 947 | 1 | 1.06 | 0.03–5.88 | v2 |
| `at-swords-points-thomas` (1877, v1) | `newer:modern_direct` | 5 | 1,339 | 0 | 0.00 | 0.00–2.76 | — |
| `vic-benrimo` (1879, v1) | `newer:modern_direct` | 5 | 1,343 | 0 | 0.00 | 0.00–2.75 | — |
| `stumbling-block-harper` (1912, v1) | `newer:modern_fallback` | 5 | 993 | 0 | 0.00 | 0.00–3.72 | — |
| `worshippers-berman` (1906, v1) | `newer:modern_fallback` | 5 | 1,305 | 0 | 0.00 | 0.00–2.83 | — |

### Follow-through
- Both confirmed errors fixed and republished (`sentimental-spy-anon` v2, `juliet-grenville-brooke` v2; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-014`): **76 confirmed errors** across 876 pages (**173,702 words**) = **0.44 / 1,000 words** (only **6** reader-visible word/letter/spelling errors across 173,702 audited words = **0.035 / 1,000 words**). Next audit (`audit-015`, 60 pp., paired Pro+Flash multi-model comparison) due at **210 published novels**.

## Audit #15 (`audit-015`, 2026-12-21 — paired Pro + Flash comparison)

- **Design:** 60 pages across 12 books (`5` pages × `2` books per stratum across `older`/`newer` × `early`/`modern_direct`/`modern_fallback`, drawn from `224` published books with seed `audit-015-2026-12-21`), 100% paired across **Gemini Pro** (`49/60` direct + `11/60` = `18.3%` `ocr_fallback.py`, `0` skipped patches; `45/60` = `75.0%` exact full-markup match) and **Gemini Flash** (`54/60` direct + `6/60` = `10.0%` `ocr_fallback.py`, `0` skipped patches; `51/60` = `85.0%` exact full-markup match).
- **Overall result:** **7 confirmed published errors in 11,884 audited words = 0.59 / 1,000 words** (95% CI `0.10–1.22`, Poisson `0.24–1.21`, cluster bootstrap `0.10–1.22`; `28` merged diff spots adjudicated blind with `12` verified crop/context overrides: `emilia-de-st-aubigne-burke` `p0076` preceding short line on `p0075.jpg` → `retrans_error`; `la-belle-sauvage-lyttleton` `p1141` uniform-height `DEAR JANE,` → `retrans_error`; `elizabeth-crane-curtis` `p0184` stepped address + `5` single-newline `<blockquote>` breaks compiled identically → `ambiguous`; `ned-fortescue-forrest` `p0110` wavy rule & `grisel-romney-fraser-tytler` `p0048` stock headpiece intentionally omitted book-wide → `ambiguous`; `smugglers-anon` `p0192` makeshift `---` → `ambiguous`; `old-house-by-the-boyne-sadlier` `p0218` paired diff half → `ambiguous`).
  - **Reader-visible word/letter/spelling error:** **1** (`0.084` / 1k): `ned-fortescue-forrest` `p0048` (`hisown` → `his own`).
  - **Punctuation (`punctuation`):** **2**: `smugglers-anon` `p0192` (`son.` → `son:`) and `p0220` (`Peace.` → `Peace:`).
  - **Structure/markup (`structure-or-markup`):** **3**: `smugglers-anon` `p0220` (missing `[[cont]]`) and `eve-of-san-pietro-neri` `p2050`, `p2161` (missing `[[break]]` before small-caps section openings).
  - **Italics (`italics-or-sc`):** **1**: `old-house-by-the-boyne-sadlier` `p0218` (`<i>them</i>?` → `<i>them?</i>`).
- **Paired model comparison (60 paired pages, 11,884 words):**
  - **Gemini Pro:** caught **7 / 7** confirmed published errors (`2` shared + `5` Pro-only); `7` re-transcription false alarms (`0.59`/1k).
  - **Gemini Flash:** caught **2 / 7** confirmed published errors (`2` shared + **`0` Flash-only**); `7` re-transcription false alarms (`0.59`/1k).
  - **Decision:** Keep **Gemini Pro** as the primary audit re-transcriber and drafter (100% recall of all 7 confirmed errors, including subtle colons, italic `?`, and blank-line scene breaks that Flash missed), with Flash as fast second-pass verifier.

| Book | Stratum | Pages | Words | Errors | Rate / 1k | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `eve-of-san-pietro-neri` (1804, v2) | `older:early` | 5 | 666 | 2 | 3.00 | 0.36–10.85 | v3 |
| `smugglers-anon` (1820, v1) | `older:early` | 5 | 860 | 3 | 3.49 | 0.72–10.20 | v2 |
| `legend-and-romance-le-mottee` (1893, v1) | `older:modern_direct` | 5 | 637 | 0 | 0.00 | 0.00–5.79 | — |
| `loyal-traitors-bridgman` (1903, v2) | `older:modern_direct` | 5 | 1,086 | 0 | 0.00 | 0.00–3.40 | — |
| `poor-people-friedman` (1900, v1) | `older:modern_fallback` | 5 | 1,301 | 0 | 0.00 | 0.00–2.84 | — |
| `old-house-by-the-boyne-sadlier` (1865, v3) | `older:modern_fallback` | 5 | 1,236 | 1 | 0.81 | 0.02–4.51 | v4 |
| `la-belle-sauvage-lyttleton` (1803, v2) | `newer:early` | 5 | 605 | 0 | 0.00 | 0.00–6.10 | — |
| `emilia-de-st-aubigne-burke` (1788, v1) | `newer:early` | 5 | 623 | 0 | 0.00 | 0.00–5.92 | — |
| `charles-vernon-senior` (1849, v1) | `newer:modern_direct` | 5 | 803 | 0 | 0.00 | 0.00–4.59 | — |
| `elizabeth-crane-curtis` (1910, v1) | `newer:modern_direct` | 5 | 1,422 | 0 | 0.00 | 0.00–2.59 | — |
| `grisel-romney-fraser-tytler` (1880, v1) | `newer:modern_fallback` | 5 | 996 | 0 | 0.00 | 0.00–3.70 | — |
| `ned-fortescue-forrest` (1869, v1) | `newer:modern_fallback` | 5 | 1,649 | 1 | 0.61 | 0.02–3.38 | v2 |

### Follow-through
- All 7 confirmed errors fixed and republished across all 4 affected books (`ned-fortescue-forrest` v2, `smugglers-anon` v2, `eve-of-san-pietro-neri` v3, `old-house-by-the-boyne-sadlier` v4; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-015`): **83 confirmed errors** across 936 pages (**185,586 words**) = **0.45 / 1,000 words** (only **7** reader-visible word/letter/spelling errors across 185,586 audited words = **0.038 / 1,000 words**). Next audit (`audit-016`, 60 pp.) due at **230 published novels** (next paired multi-model comparison due at `audit-020`).


## 2026-12-21 · `audit-016` (60 pages, 12 books, Gemini Pro)

- **Design:** 60 pages across 12 books (`5` pages × `2` books per stratum across `older`/`newer` × `early`/`modern_direct`/`modern_fallback`, drawn from `234` published books with seed `audit-016-2026-12-21`), blind **Gemini Pro** re-transcription (`59/60` direct + `1/60` `ocr_fallback.py` on `at-swords-points-thomas` `p0132`, `0` skipped patches; `45/60` = `75.0%` exact full-markup match).
- **Overall result:** **8 confirmed published errors** (representing 6 distinct textual/markup spots across 5 books; italic-tag boundary shifts count as 2 token diffs each) in **12,650 audited words = 0.63 / 1,000 words** (95% CI `0.19–1.25`, Poisson `0.27–1.25`, cluster bootstrap `0.19–1.09`; `26` merged diff spots adjudicated blind with `4` verified full-book-context overrides: `mariamne-anon` `p1067` intentional `<blockquote>` for multi-page letter starting on `p1066`, `daughter-of-a-rebel-tyler` `p0199` repeated drop-head `BOOK II` omitted, and `two-friends-blessington` `p0078` `[[cont]]` after mid-sentence `p0077`; `2` ambiguous on `mariamne-anon` `p0070`; `16` re-transcription errors).
  - **Reader-visible word/letter/spelling error (`dropped-word`):** **1** (`0.079` / 1k): `david-dumps-bayly` `p0104` (restored dropped word `had` in `who was to have had the honour`).
  - **Misread letter / unmarked print typo (`misread-letter`):** **2**: `mariamne-anon` `p1067` (silent misprint correction `wretch` → `[[corr wreteh|wretch]]`) and `p1110` (`M‘Kenzie’s` → `M<sup>c</sup>Kenzie’s`).
  - **Italics (`italics-or-sc`):** **5** (3 distinct spots): `silver-cord-brooks` `p0104` (`<i>there</i>!` → `<i>there!</i>`, 2 token diffs), `some-little-of-the-angel-still-left-clay` `p0183` (`<i>Madame</i>,` → `<i>Madame,</i>`, 2 token diffs), and `ashes-of-incense-cranston` `p0272` (removed spurious italics on `subtle?`).

| Book | Stratum | Pages | Words | Errors | Rate / 1k | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `hermit-minifie` (1769, v3) | `older:early` | 5 | 611 | 0 | 0.00 | 0.00–6.04 | — |
| `mountain-chief-anon` (1811, v1) | `older:early` | 5 | 703 | 0 | 0.00 | 0.00–5.25 | — |
| `at-swords-points-thomas` (1877, v1) | `older:modern_direct` | 5 | 1,267 | 0 | 0.00 | 0.00–2.91 | — |
| `david-dumps-bayly` (1838, v1) | `older:modern_direct` | 5 | 1,577 | 1 | 0.63 | 0.02–3.53 | v2 |
| `rachel-armstrong-woolley` (1887, v1) | `older:modern_fallback` | 5 | 1,192 | 0 | 0.00 | 0.00–3.10 | — |
| `silver-cord-brooks` (1861, v2) | `older:modern_fallback` | 5 | 1,227 | 2 | 1.63 | 0.20–5.89 | v3 |
| `freaks-of-fortune-anon` (1790, v1) | `newer:early` | 5 | 702 | 0 | 0.00 | 0.00–5.26 | — |
| `mariamne-anon` (1794, v1) | `newer:early` | 5 | 1,005 | 2 | 1.99 | 0.24–7.19 | v2 |
| `two-friends-blessington` (1835, v1) | `newer:modern_direct` | 5 | 808 | 0 | 0.00 | 0.00–4.57 | — |
| `ashes-of-incense-cranston` (1912, v1) | `newer:modern_direct` | 5 | 1,048 | 1 | 0.95 | 0.02–5.32 | v2 |
| `daughter-of-a-rebel-tyler` (1913, v1) | `newer:modern_fallback` | 5 | 1,283 | 0 | 0.00 | 0.00–2.88 | — |
| `some-little-of-the-angel-still-left-clay` (1893, v1) | `newer:modern_fallback` | 5 | 1,227 | 2 | 1.63 | 0.20–5.89 | v2 |

### Follow-through
- All 8 confirmed error diffs (6 distinct spots) fixed and republished across all 5 affected books (`mariamne-anon` v2, `silver-cord-brooks` v3, `some-little-of-the-angel-still-left-clay` v2, `david-dumps-bayly` v2, `ashes-of-incense-cranston` v2; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-016`): **91 confirmed errors** across 996 pages (**198,236 words**) = **0.46 / 1,000 words** (only **8** reader-visible word/letter/spelling errors across 198,236 audited words = **0.040 / 1,000 words**). Next audit (`audit-017`, 60 pp.) due at **240 published novels** (next paired multi-model comparison due at `audit-020`).


## 2026-12-22 · `audit-017` (60 pages, 12 books, Gemini Pro)

- **Design:** 60 pages across 12 books (`5` pages × `2` books per stratum across `older`/`newer` × `early`/`modern_direct`/`modern_fallback`, drawn from `244` published books with seed `audit-017-2026-12-21`), blind **Gemini Pro** re-transcription (`20/60` direct + `40/60` `ocr_fallback.py`, `0` skipped patches; `49/60` = `81.7%` exact full-markup match).
- **Overall result:** **6 confirmed published errors** across 4 books in **11,479 audited words = 0.52 / 1,000 words** (95% CI `0.09–1.18`, Poisson `0.19–1.14`, cluster bootstrap `0.09–1.18`; `15` merged diff spots adjudicated blind with `4` verified full-book-context overrides; `5` ambiguous; `4` re-transcription errors). **0** reader-visible word/letter/spelling/dropped-word errors!
  - **Punctuation (`punctuation`):** **3**: `cleora-anon` `p0166` (×2, missing opening `‘` on two paragraphs of a multi-paragraph speech) and `thelamont-anon` `p0111` (printed period misread as comma).
  - **Misread letter / unmarked print typo (`misread-letter`, JSON-only):** **2**: `cleora-anon` `p0173` (`thoroughly` → `[[corr thorougly|thoroughly]]`) and `waldemar-harrison` `p0019` (`connoisseur` → `[[corr connoissieur|connoisseur]]`).
  - **Italics (`italics-or-sc`):** **1**: `netherton-on-sea-alford` `p2184` (`‘<i>la vie d’un homme</i>,’` → `‘<i>la vie d’un homme,</i>’`).

| Book | Stratum | Pages | Words | Errors | Rate / 1k | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `vale-of-glendor-cartwright` (1785, v2) | `older:early` | 5 | 577 | 0 | 0.00 | 0.00–6.39 | — |
| `cleora-anon` (1752, v1) | `older:early` | 5 | 969 | 3 | 3.10 | 0.64–9.05 | v2 |
| `was-he-justified-wills` (1891, v2) | `older:modern_direct` | 5 | 850 | 0 | 0.00 | 0.00–4.34 | — |
| `repentance-of-destiny-dinga` (1913, v1) | `older:modern_direct` | 5 | 1,203 | 0 | 0.00 | 0.00–3.07 | — |
| `netherton-on-sea-alford` (1869, v1) | `older:modern_fallback` | 5 | 670 | 1 | 1.49 | 0.04–8.32 | v2 |
| `reverend-idol-noble` (1882, v2) | `older:modern_fallback` | 5 | 1,483 | 0 | 0.00 | 0.00–2.49 | — |
| `man-of-fashion-gunning` (1815, v1) | `newer:early` | 5 | 598 | 0 | 0.00 | 0.00–6.17 | — |
| `thelamont-anon` (1744, v1) | `newer:early` | 5 | 722 | 1 | 1.39 | 0.04–7.72 | v2 |
| `two-friends-blessington` (1835, v1) | `newer:modern_direct` | 5 | 801 | 0 | 0.00 | 0.00–4.61 | — |
| `waldemar-harrison` (1833, v1) | `newer:modern_direct` | 5 | 1,034 | 1 | 0.97 | 0.02–5.39 | v2 |
| `prophets-landing-dix` (1907, v1) | `newer:modern_fallback` | 5 | 869 | 0 | 0.00 | 0.00–4.25 | — |
| `how-mr-skeltons-sin-found-him-out-harrison` (1888, v1) | `newer:modern_fallback` | 5 | 1,703 | 0 | 0.00 | 0.00–2.17 | — |

### Follow-through
- All 6 confirmed errors fixed and republished across all 4 affected books (`cleora-anon` v2, `netherton-on-sea-alford` v2, `thelamont-anon` v2, `waldemar-harrison` v2; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-017`): **97 confirmed errors** across 1,056 pages (**209,715 words**) = **0.46 / 1,000 words** (only **8** reader-visible word/letter/spelling errors across 209,715 audited words = **0.038 / 1,000 words**). Next audit (`audit-018`, 60 pp.) due at **250 published novels** (next paired multi-model comparison due at `audit-020`).


## 2026-12-22 · `audit-018` (60 pages, 12 books, Gemini Pro)

- **Design:** 60 pages across 12 books (`5` pages × `2` books per stratum across `older`/`newer` × `early`/`modern_direct`/`modern_fallback`, drawn from `251` published books with seed `audit-018-2026-12-22`), blind **Gemini Pro** re-transcription (`52/60` direct + `8/60` `ocr_fallback.py`, `0` skipped patches; `48/60` = `80.0%` exact full-markup match).
- **Overall result:** **11 confirmed published errors** (representing 7 distinct textual/markup spots across 5 books; italic-tag boundary shifts and `<blockquote>` open/close pairs count as 2 token diffs each) in **10,690 audited words = 1.03 / 1,000 words** (95% CI `0.21–1.96`, Poisson `0.51–1.84`, cluster bootstrap `0.21–1.96`; `25` merged diff spots adjudicated blind with `2` verified full-book-context overrides: `woman-in-the-case-turner` `p0055` repeating stock chapter headpiece intentionally omitted per `log.md`, and `frederic-or-the-libertine-potter` `p1096` blank-line normal paragraph spacing matching `p1111`; `8` ambiguous; `6` re-transcription errors). **0** reader-visible word/letter/spelling/dropped-word errors!
  - **Italics (`italics-or-sc`):** **6** (3 distinct spots): `giulio-malatesta-trollope` `p1181` (`<i>Francesca</i>!` → `<i>Francesca!</i>` and `<i>Ecco, Pietro!</i>` → `<i>Ecco</i>, Pietro!`, 2 token diffs each) and `woman-in-the-case-turner` `p0106` (`<i>August 21, 1873</i>.` → `<i>August</i> 21, 1873.`, 2 token diffs).
  - **Structure/markup (`structure-or-markup`):** **3** (2 distinct spots): `woman-in-the-case-turner` `p0055` (missing `<blockquote>...</blockquote>` around embedded `LETTER FROM THE MAYOR.`, 2 token diffs; continuation on `p0056` wrapped alongside) and `loyal-traitors-bridgman` `p0263` (missing `[[break]]` blank-line scene break).
  - **Punctuation (`punctuation`):** **2**: `colonel-ormsby-anon` `p1112` (spurious period after `?`: `imputation?.` → `imputation?`) and `ela-delusions-of-the-heart-burke` `p0186` (printed semicolon misread as comma: `he exclaimed,` → `he exclaimed;`).

| Book | Stratum | Pages | Words | Errors | Rate / 1k | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `colonel-ormsby-anon` (1781, v1) | `older:early` | 5 | 503 | 1 | 1.99 | 0.05–11.08 | v2 |
| `stage-coach-smythies` (1791, v1) | `older:early` | 5 | 673 | 0 | 0.00 | 0.00–5.48 | — |
| `nelly-armstrong-whitehead` (1853, v1) | `older:modern_direct` | 5 | 733 | 0 | 0.00 | 0.00–5.03 | — |
| `loyal-traitors-bridgman` (1903, v2) | `older:modern_direct` | 5 | 1,006 | 1 | 0.99 | 0.03–5.54 | v3 |
| `stiff-necked-generation-walford` (1889, v1) | `older:modern_fallback` | 5 | 862 | 0 | 0.00 | 0.00–4.28 | — |
| `constance-thomson` (1833, v1) | `older:modern_fallback` | 5 | 963 | 0 | 0.00 | 0.00–3.83 | — |
| `frederic-or-the-libertine-potter` (1788, v1) | `newer:early` | 5 | 596 | 0 | 0.00 | 0.00–6.19 | — |
| `ela-delusions-of-the-heart-burke` (1788, v2) | `newer:early` | 5 | 657 | 1 | 1.52 | 0.04–8.48 | v3 |
| `giulio-malatesta-trollope` (1863, v1) | `newer:modern_direct` | 5 | 1,132 | 4 | 3.53 | 0.96–9.05 | v2 |
| `proud-dishonor-holtzmeyer` (1889, v1) | `newer:modern_direct` | 5 | 1,072 | 0 | 0.00 | 0.00–3.44 | — |
| `woman-in-the-case-turner` (1875, v1) | `newer:modern_fallback` | 5 | 1,062 | 4 | 3.77 | 1.03–9.64 | v2 |
| `how-mr-skeltons-sin-found-him-out-harrison` (1888, v1) | `newer:modern_fallback` | 5 | 1,431 | 0 | 0.00 | 0.00–2.58 | — |

### Follow-through
- All 11 confirmed error diffs (7 distinct spots, plus adjacent `p0056` letter continuation in `woman-in-the-case-turner`) fixed and republished across all 5 affected books (`colonel-ormsby-anon` v2, `ela-delusions-of-the-heart-burke` v3, `giulio-malatesta-trollope` v2, `loyal-traitors-bridgman` v3, `woman-in-the-case-turner` v2; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-018`): **108 confirmed errors** across 1,116 pages (**220,405 words**) = **0.49 / 1,000 words** (only **8** reader-visible word/letter/spelling errors across 220,405 audited words = **0.036 / 1,000 words**). Next audit (`audit-019`, 60 pp.) due at **260 published novels** (next paired multi-model comparison due at `audit-020`).

## Audit #19 (`audit-019`, 2026-12-23, 260-novel milestone)

- **Seed:** `audit-019-2026-12-23` · **Sample:** 60 pages across 12 of 260 published books (**12,133 words**; 46/60 exact-match pages before adjudication; 82 merged diff spots; 56 direct Pro + 4 `ocr_fallback.py` pages with 0 skipped) · **Models:** blind Gemini Pro re-transcription + blind Gemini Pro adjudication + magnified crop verification.
- **Confirmed published errors:** **26** (**2.14 / 1,000 words**; bootstrap 95% CI **0.00–6.03**; Poisson 95% CI **1.40–3.14**; 15 ambiguous, 41 re-transcription errors).
- **By error type:** `italics-or-sc`: **23**, `punctuation`: **3** (**0** wrong-word, missing-word, extra-word, spelling, or typo errors across all 12,133 words).
- **By stratum:** `newer:early` 0/1,379w, `newer:modern_direct` 0/2,394w, `newer:modern_fallback` 0/2,420w, `older:modern_fallback` 0/2,134w, `older:modern_direct` 3/1,673w (1.79/1k), `older:early` 23/2,133w (10.78/1k). All 6 newer-half books (6,193 words) and 10 of 12 books overall (10,065 words) had **0** errors.

### Per-book results
| Book | Stratum | Pages | Words | Confirmed | Rate / 1k | Republished |
|---|---|---:|---:|---:|---:|---|
| `story-of-a-life-sherer` (1825, v1) | `older:early` | 5 | 966 | 0 | 0.00 | — |
| `matchless-rogue-anon` (1725, v1) | `older:early` | 5 | 1,167 | 23 | 19.71 | v2 |
| `grace-cassidy-blessington` (1833, v1) | `older:modern_direct` | 5 | 772 | 0 | 0.00 | — |
| `first-of-the-knickerbockers-myers` (1849, v2) | `older:modern_direct` | 5 | 901 | 3 | 3.33 | v3 |
| `marcia-kirk` (1907, v1) | `older:modern_fallback` | 5 | 1,130 | 0 | 0.00 | — |
| `country-houses-moore` (1832, v1) | `older:modern_fallback` | 5 | 1,004 | 0 | 0.00 | — |
| `explanation-anon` (1773, v1) | `newer:early` | 5 | 576 | 0 | 0.00 | — |
| `ostentation-and-liberality-argus` (1821, v1) | `newer:early` | 5 | 803 | 0 | 0.00 | — |
| `dalrymple-francis` (1904, v1) | `newer:modern_direct` | 5 | 1,141 | 0 | 0.00 | — |
| `proud-dishonor-holtzmeyer` (1889, v1) | `newer:modern_direct` | 5 | 1,253 | 0 | 0.00 | — |
| `manitoban-bashford` (1904, v1) | `newer:modern_fallback` | 5 | 994 | 0 | 0.00 | — |
| `worshippers-berman` (1906, v1) | `newer:modern_fallback` | 5 | 1,426 | 0 | 0.00 | — |

### Follow-through
- All 26 confirmed error spots across 6 page files in 2 affected books fixed and republished (`first-of-the-knickerbockers-myers` v3, `matchless-rogue-anon` v2; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-019`): **134 confirmed errors** across 1,176 pages (**232,538 words**) = **0.58 / 1,000 words** (only **8** reader-visible word/letter/spelling errors across 232,538 audited words = **0.034 / 1,000 words**). Next audit (`audit-020`, paired Pro+Flash multi-model comparison, 60 pp.) due at **270 published novels**.

---

## Audit #20 (`audit-020`, 2026-12-24 — 270-novel milestone, paired Pro + Flash comparison)

- **Seed:** `audit-020-2026-12-24` (reproducible via `tools/quality_audit.py sample --id audit-020 --seed audit-020-2026-12-24 --date 2026-12-24 --books-per-stratum 2 --pages-per-book 5 --flash-pages-per-book 5`)
- **Sample:** 60 reading pages across 12 of 270 published books (**11,955 words**), 100% paired across **Gemini Pro** (`60/60` direct, `0` recitation blocks; `47/60` = `78.3%` exact full-markup match; `23` raw spots) and **Gemini Flash** (`58/60` direct + `2/60` = `3.3%` `ocr_fallback.py` on `p0023`/`p0024` with `0` skipped patches; `48/60` = `80.0%` exact full-markup match; `24` raw spots; `30` merged diff spots adjudicated blind by Pro).
- **Overall result:** **3 confirmed published errors** in **11,955 audited words = 0.25 / 1,000 words** (95% CI **0.00–0.73**; exact Poisson `0.05–0.73`, book-level cluster bootstrap `0.00–0.71`; `16` ambiguous, `11` re-transcription errors). **0** reader-visible word, letter, spelling, dropped/added-word, unmarked-`[[corr]]`, or substantive punctuation errors across all 11,955 words; 10 of 12 books (`10,791` words) and all 4 modern strata (`9,127` words) had **0** errors.
  - **Italics (`italics-or-sc`):** **2** — both on 1756 `history-of-lavinia-rawlins-gd` `p1069` (`<i>Robinson’s,</i>` → `<i>Robinson</i>’s,` and `<i>Gentle,</i>` → `<i>Gentle</i>,`).
  - **Structure/markup (`structure-or-markup`):** **1** — `royal-legend-anon` `p0180` (spurious paragraph break and retained margin running quote before `............Still thou sleepest!`).
- **Adjudication verification:** All 21 `to_verify.json` items independently verified on magnified crops, pixel measurements, adjacent pages, and book logs; 10 overrides applied (`history-of-lavinia-rawlins-gd` `p1116` 3× pixel measurement proved `S E N T` = 95 px matching full-cap `A` = 98 px vs. 62–65 px x-height → `retrans_error`; `royal-legend-anon` `p0180` pixel column count confirmed exactly 12 dots matching Pro `""` over Flash’s 13-dot `'.'`; `p0002#2`/`#4` paired italic-tag halves → `ambiguous`; `vestal-gray` `p0229` `[[center]]` single-line Statius quotation matching `p0010`/`p0227`, `p0137` book-wide `<sup>1</sup>`…`<sup>46</sup>` back-of-book endnote markup, `royal-legend-anon` `p0131` intentional `##` inset-tale hierarchy matching `p0115`, and `netherton-on-sea-alford` `p1089`/`p1194` stock floral ornaments omitted per `log.md` → `ambiguous`).

### Paired model comparison: Gemini Pro vs. Gemini Flash (60 paired pages, 11,955 words)

| Metric | Gemini Pro | Gemini Flash |
|---|---|---|
| Pages re-transcribed | 60 paired | 60 paired |
| Recitation-filter blocks (routed to `ocr_fallback.py`) | 0 / 60 (0.0%) | 2 / 60 (3.3%) |
| Exact full-markup match pages | 47 / 60 (78.3%) | 48 / 60 (80.0%) |
| Confirmed published errors caught (of 3) | **3 / 3** (3 shared + 0 Pro-only; exact 12-dot count on `p0180`) | **3 / 3** (3 shared + **0** Flash-only; miscounted 13 dots on `p0180`) |
| Re-transcription errors (false alarms) | **7** (4 Pro-only + 3 shared; 0.59 / 1k words) | **7** (4 Flash-only + 3 shared; 0.59 / 1k words) |

**Decision:** Keep **Gemini Pro** as the primary drafter and primary audit re-transcriber (100% recall of all 3 confirmed errors with zero recitation blocks and exact typography/dot counts; 0 Pro blind spots found), and keep **Gemini Flash** as the fast independent second-pass verifier (matched 3/3 catches and 0.59/1k false alarms). Repeat the paired multi-model comparison at `audit-025` (or upon relevant new model releases).

### Per-book results

| Book | Stratum | Pages | Words | Errors | Rate / 1k | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `vargas-dallas` (1822, v1) | `older:early` | 5 | 636 | 0 | 0.00 | 0.00–5.80 | — |
| `history-of-lavinia-rawlins-gd` (1756, v3) | `older:early` | 5 | 801 | 2 | 2.50 | 0.30–9.02 | v4 |
| `lovers-grave-rowlatt` (1840, v1) | `older:modern_direct` | 5 | 808 | 0 | 0.00 | 0.00–4.57 | — |
| `stanley-thorn-cockton` (1841, v2) | `older:modern_direct` | 5 | 892 | 0 | 0.00 | 0.00–4.14 | — |
| `netherton-on-sea-alford` (1869, v2) | `older:modern_fallback` | 5 | 570 | 0 | 0.00 | 0.00–6.47 | — |
| `shipmates-in-sunshine-moore` (1903, v1) | `older:modern_fallback` | 5 | 1,624 | 0 | 0.00 | 0.00–2.27 | — |
| `royal-legend-anon` (1808, v1) | `newer:early` | 5 | 363 | 1 | 2.75 | 0.07–15.35 | v2 |
| `captain-in-love-anon` (1768, v1) | `newer:early` | 5 | 1,028 | 0 | 0.00 | 0.00–3.59 | — |
| `will-and-the-way-belser` (1900, v1) | `newer:modern_direct` | 5 | 1,063 | 0 | 0.00 | 0.00–3.47 | — |
| `marcelle-burnham` (1905, v1) | `newer:modern_direct` | 5 | 1,207 | 0 | 0.00 | 0.00–3.06 | — |
| `marty-winter` (1903, v1) | `newer:modern_fallback` | 5 | 1,472 | 0 | 0.00 | 0.00–2.51 | — |
| `vestal-gray` (1830, v1) | `newer:modern_fallback` | 5 | 1,491 | 0 | 0.00 | 0.00–2.47 | — |

### Follow-through
- All 3 confirmed errors fixed and republished across both affected books (`history-of-lavinia-rawlins-gd` v4, `royal-legend-anon` v2; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-020`): **137 confirmed errors** across 1,236 pages (**244,493 words**) = **0.56 / 1,000 words** (still only **8** reader-visible word/letter/spelling errors across 244,493 audited words = **0.033 / 1,000 words**). Next audit (`audit-021`, 60 pp., Pro-only) due at **280 published novels** (next paired multi-model comparison due at `audit-025`).

## Audit #21 — `audit-021` (2026-12-24, Pro-only, 280-novel milestone)

- **Seed:** `audit-021-2026-12-24` · **Corpus at draw:** 281 published novels · **Sample:** 60 pages (12 books × 5 pages; **13,479 words**; 55 Pro direct + 5 `ocr_fallback.py`, `missing=0`).
- **Result:** **24 confirmed published errors** = **1.78 / 1,000 words** (cluster bootstrap 95% CI `0.00–5.44`, Poisson CI `1.14–2.65`), `1` ambiguous, `20` re-transcription errors, `49/60` exact-match pages.
- **By category:** `italics-or-sc`: **22** (20 clustered on 1753 `sophia-shakespear-anon` dense italic speech with roman proper-name/punctuation toggles, 1 on `story-of-a-life-sherer`, 1 on `giulio-malatesta-trollope`), `punctuation`: **1** (2-em dash `——` vs `—` on `sophia-shakespear-anon`), `structure-or-markup`: **1** (`[[cont]]` on `giulio-malatesta-trollope`), **0** reader-visible word/letter/spelling/dropped-word/modernized-spelling errors across all 13,479 words!
- **By stratum:** `newer:modern_direct` **0.00/1k** (0/2,293), `newer:modern_fallback` **0.00/1k** (0/2,858), `newer:early` 13.17/1k (20/1,519 — all on 1753 `sophia-shakespear-anon`). **9 of 12 books** had 0 errors of any kind.
- **Cumulative (`audit-001`–`audit-021`):** **161 confirmed errors** across 1,296 pages (**257,972 words**) = **0.62 / 1,000 words**; still only **8** reader-visible word/letter/spelling errors (**0.031 / 1,000 words**). Next audit (`audit-022`, 60 pp., Pro-only) due at **290 published novels**.

## Audit #22 — `audit-022` (2026-12-25, Pro-only, 290-novel milestone)

- **Seed:** `audit-022-2026-12-25` · **Corpus at draw:** 290 published novels · **Sample:** 60 pages (12 books × 5 pages; **13,143 words**; **60/60 Pro direct, 0 recitation blocks**, `missing=0`).
- **Result:** **5 confirmed published errors** = **0.38 / 1,000 words** (cluster bootstrap 95% CI `0.00–1.02`, Poisson CI `0.12–0.89`), `0` ambiguous, `9` re-transcription errors, **`54/60` (90.0%) exact full-markup match pages**.
- **By category:** `punctuation`: **3** (all 2-em dashes `——` flattened to `—` on `valentine-anon`: `p1019` `efface——but`/`heart——I`, `p1096` `Iſabella?——`), `italics-or-sc`: **2** (paired diff halves of the single slanted italic semicolon `<i>here;</i>` on `like-master-like-man-palmer` `p0163`, verified on magnified crop `p0050_1.png`), **0** word/letter/spelling/dropped-word/modernized-spelling errors across all 13,143 words!
- **Per-book highlights:** **10 of 12 books** had **0** errors of any kind across all 5 sampled pages (`confessions-of-sir-henry-longueville-gillies`, `anne-sherwood-aikin-kortright`, `stoner-family-fulton`, `x-jewel-moncreiff`, `at-daybreak-kimball`, `history-of-miss-biddy-farmer-anon`, `will-and-the-way-belser`, `waldemar-harrison`, `true-to-him-ever-rankin`, `beautiful-rebel-campbell`).
- **Cumulative (`audit-001`–`audit-022`):** **166 confirmed errors** across 1,356 pages (**271,115 words**) = **0.61 / 1,000 words**; still only **8** reader-visible word/letter/spelling errors (**0.030 / 1,000 words**). Next audit (`audit-023`, 60 pp., Pro-only) due at **300 published novels** (next paired multi-model comparison due at `audit-025`).


## Audit #23 — `audit-023` (2026-12-26, Pro-only, 300-novel milestone)

- **Seed:** `audit-023-2026-12-26` · **Corpus at draw:** 311 published novels · **Sample:** 60 pages (12 books × 5 pages; **11,520 words**; 53 Pro direct + 7 `ocr_fallback.py`, `missing=0`).
- **Result:** **12 confirmed published errors** = **1.04 / 1,000 words** (cluster bootstrap 95% CI `0.18–2.12`), `7` ambiguous, `42/60` exact-match pages. (5 blind single-page blockquote/spacing spots on multi-page embedded letters in `isabella-gray-anon` `p0072` and `baffled-conspirators-norris` `p0141` verified correct against adjacent pages.)
- **By category:** `italics-or-sc`: **8** (`like-master-like-man-palmer` `p0048` 4 paired halves for two italic `!` in `<i>foint!</i>`; `princess-of-alaska-savage` `p0299` `<i>me</i>`, `p0350` `<i>million dollars</i>` and `“A <i>great</i> statesman! A <i>giant</i> intellect!`), `punctuation`: **3** (`like-master-like-man-palmer` `p1153` `on ’t.`, `duped-guardian-cartwright` `p1115` `;` and `p1026` `fatigue—both`), `misread-letter`: **1** (`photograph-carmichael` `p0128` unmarked original-print typo `[[corr tne|the]]`); **0** reader-visible word/spelling errors across all 11,520 words.
- **Follow-through:** All 12 confirmed errors fixed and republished across all 4 affected books (`photograph-carmichael` v2, `like-master-like-man-palmer` v3, `duped-guardian-cartwright` v2, `princess-of-alaska-savage` v2), logged in `notes/errata.md`.

## Audit #24 — `audit-024` (2026-12-26, Pro-only, 310-novel milestone)

- **Seed:** `audit-024-2026-12-26` · **Corpus at draw:** 311 published novels · **Sample:** 60 pages (12 books × 5 pages; **13,072 words**; 55 Pro direct + 5 `ocr_fallback.py`, `missing=0`).
- **Result:** **2 confirmed published errors** = **0.15 / 1,000 words** (cluster bootstrap 95% CI `0.00–0.55`), `2` ambiguous, **`54/60` (90.0%) exact full-markup match pages**. (2 blind single-page blockquote spots on Perdita’s multi-page letter in `royal-legend-anon` `p0092` verified correct against `p0091`–`p0093`.)
- **By category:** `punctuation`: **2** (both unmarked original-print typos: `stage-coach-smythies` `p1215` `[[corr Miss.|Miss]]` and `one-of-two-friswell` `p0109` `[[corr cane‘|cane,]]`); **0** reader-visible word/letter/spelling/italics/markup errors across all 13,072 words! **10 of 12 books** had **0** errors of any kind.
- **Follow-through:** Both confirmed errors fixed and republished (`stage-coach-smythies` v2, `one-of-two-friswell` v2), logged in `notes/errata.md`.
- **Cumulative (`audit-001`–`audit-024`):** **180 confirmed errors** across 1,476 pages (**295,707 words**) = **0.61 / 1,000 words**; still only **8** reader-visible word/letter/spelling errors across 295,707 audited words (**0.027 / 1,000 words**). Next audit (`audit-025`, 60 pp., paired Pro + Flash multi-model comparison) due at **320 published novels**.

---

## Audit #25 (`audit-025`, 2026-12-27 — 320-novel milestone, paired Pro + Flash comparison)

- **Seed:** `audit-025-2026-12-27` (reproducible via `tools/quality_audit.py sample --id audit-025 --seed audit-025-2026-12-27 --date 2026-12-27 --books-per-stratum 2 --pages-per-book 5 --flash-pages-per-book 5`)
- **Sample:** 60 reading pages across 12 of 324 published books (**12,068 words**), 100% paired across **Gemini Pro** (`gemini-4-neon-high`: `59/60` direct + `1/60` = `1.7%` `ocr_fallback.py` on `p0051` with `0` skipped patches; `48/60` = `80.0%` exact full-markup match; `24` raw diff spots) and **Gemini Flash** (`gemini-3.8-flash-tiered`: `41/60` direct + `19/60` = `31.7%` `ocr_fallback.py` + Flash JSONL with `0` skipped patches after fixing a `find` line on `p0048`; `37/60` = `61.7%` exact full-markup match; `43` raw diff spots; `55` merged diff spots adjudicated blind by fresh Pro).
- **Overall result:** **10 confirmed published errors** in **12,068 audited words = 0.83 / 1,000 words** (95% CI **0.25–1.70**; exact Poisson `0.40–1.52`, book-level cluster bootstrap `0.25–1.70`; `14` ambiguous, `31` re-transcription errors). **0** reader-visible word, letter, spelling, dropped-word, or added-word errors across all 12,068 words; 6 of 12 books (`4,600` words) and the `older:early` stratum (`1,583` words) had **0** errors.
  - **Italics (`italics-or-sc`):** **4** — `grisel-romney-fraser-tytler` `p0234` (spurious italics on upright roman `grateful`), `james-ramble-kimber` `p0073` (×2, upright roman proper names `Rachel` and `Deborah.` left italicized in Chap. IX subtitle) and `p1081` (slanted italic `!` outside `</i>` in `<i>Ramble!</i>`).
  - **Structure/markup (`structure-or-markup`):** **2** — missing `[[cont]]` on flush-left page tops verified against full-measure preceding pages (`john-and-i-betham-edwards` `p1109` vs. `p1108.jpg`, `manitoban-bashford` `p0158` vs. `p0157.jpg`).
  - **Punctuation (`punctuation`):** **2** — `james-ramble-kimber` `p1284` (dropped printed comma `families—you, mourn`, flagged by Pro as `.` and confirmed `,` on 5× crop) and `in-bonds-preston` `p0239` (JSON-only unmarked original-print omitted closing quote `[[corr pleased.|pleased.”]]`).
  - **Misread letter / unmarked print typo (`misread-letter`, JSON-only):** **1** — `james-ramble-kimber` `p0030` (original 1755 wrong-sort `that be` silently normalized to `he` without `[[corr be|he]]`).
  - **Hyphenation (`hyphenation`):** **1** — `beauforts-berkley` `p0118` (`true hearted` → `true-hearted`, faint worn hyphen confirmed on crop and matching `p0125`).
- **Adjudication verification:** All 29 `to_verify.json` items independently verified on magnified crops, full scans, preceding pages, and book logs; 6 overrides applied (`p0014#1` category `wrong-word` → `misread-letter`; `p0025#1`/`#2` 4× crop proved `<i>Tennyson’s “In Memoriam.”</i>` is italic throughout matching all other chapter epigraphs in `in-bonds-preston` → `retrans_error`; `p0039#4`, `p0039#6`, `p0041#4` paired italic-tag diff halves → `ambiguous`).

### Paired model comparison: Gemini Pro vs. Gemini Flash (60 paired pages, 12,068 words)

| Metric | Gemini Pro (`gemini-4-neon-high`) | Gemini Flash (`gemini-3.8-flash-tiered`) |
|---|---|---|
| Pages re-transcribed | 60 paired | 60 paired |
| Recitation-filter blocks (routed to `ocr_fallback.py`) | 1 / 60 (1.7%) | 19 / 60 (31.7%) |
| Exact full-markup match pages | 48 / 60 (80.0%) | 37 / 60 (61.7%) |
| Confirmed published errors caught (of 10) | **10 / 10** (4 shared + 6 Pro-only) | **4 / 10** (4 shared + **0** Flash-only) |
| Re-transcription errors (false alarms) | **4** (0 Pro-only + 4 shared [2 physical italic spots]; 0.33 / 1k words) | **31** (27 Flash-only + 4 shared; 2.57 / 1k words) |

**Decision:** Keep **Gemini Pro** (`gemini-4-neon-high`) as the primary drafter and primary audit re-transcriber (100% recall of all 10 confirmed errors, 0 Pro-only false alarms, and 1.7% recitation rate vs. Flash’s 31.7%), and keep **Gemini Flash** (`gemini-3.8-flash-tiered`) as the independent second-pass verifier in production (with blind Pro judging filtering out Flash’s higher false-alarm rate). Repeat the paired multi-model comparison at `audit-030` (or upon relevant new model releases).

### Per-book results

| Book | Stratum | Pages | Words | Errors | Rate / 1k | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `like-master-like-man-palmer` (1811, v3) | `older:early` | 5 | 684 | 0 | 0.00 | 0.00–5.39 | — |
| `cleora-anon` (1752, v2) | `older:early` | 5 | 899 | 0 | 0.00 | 0.00–4.10 | — |
| `john-and-i-betham-edwards` (1862, v2) | `older:modern_direct` | 5 | 546 | 1 | 1.83 | 0.05–10.20 | v3 |
| `reginald-hastings-warburton` (1850, v1) | `older:modern_direct` | 5 | 699 | 0 | 0.00 | 0.00–5.28 | — |
| `grisel-romney-fraser-tytler` (1880, v1) | `older:modern_fallback` | 5 | 985 | 1 | 1.01 | 0.03–5.66 | v2 |
| `manitoban-bashford` (1904, v1) | `older:modern_fallback` | 5 | 847 | 1 | 1.18 | 0.03–6.58 | v2 |
| `royal-legend-anon` (1808, v2) | `newer:early` | 5 | 432 | 0 | 0.00 | 0.00–8.54 | — |
| `james-ramble-kimber` (1755, v1) | `newer:early` | 5 | 1,338 | 5 | 3.74 | 1.21–8.72 | v2 |
| `fall-of-the-nan-soung-lymburner` (1846, v1) | `newer:modern_direct` | 5 | 740 | 0 | 0.00 | 0.00–4.99 | — |
| `in-bonds-preston` (1867, v1) | `newer:modern_direct` | 5 | 2,736 | 1 | 0.36 | 0.01–2.04 | v2 |
| `true-to-him-ever-rankin` (1874, v1) | `newer:modern_fallback` | 5 | 1,216 | 0 | 0.00 | 0.00–3.03 | — |
| `beauforts-berkley` (1866, v1) | `newer:modern_fallback` | 5 | 946 | 1 | 1.06 | 0.03–5.89 | v2 |

### Follow-through
- All 10 confirmed errors fixed and republished across all 6 affected books (`john-and-i-betham-edwards` v3, `james-ramble-kimber` v2, `beauforts-berkley` v2, `manitoban-bashford` v2, `in-bonds-preston` v2, `grisel-romney-fraser-tytler` v2; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-025`): **190 confirmed errors** across 1,536 pages (**307,775 words**) = **0.62 / 1,000 words**; still only **8** reader-visible word/letter/spelling errors across 307,775 audited words (**0.026 / 1,000 words**). Next audit (`audit-026`, 60 pp., Pro-only) due at **330 published novels** (next paired multi-model comparison due at `audit-030`).


---

## Audit #26 (`audit-026`, 2026-12-27)

- **Corpus:** 329 published novels | **Seed:** `audit-026-2026-12-27` | **Model:** Gemini Pro (`pro`, single-model run)
- **Sample:** 60 pages across 12 books (**12,938 words**; 42/60 exact-match pages; 38 merged diffs adjudicated)
- **Headline rate:** **20 confirmed published errors** / 12,938 words = **1.55 / 1,000 words** (bootstrap 95% CI **0.60–2.86**; Poisson 95% CI 0.94–2.39; 4 ambiguous; 14 `retrans_errors`)
- **By category:** `italics-or-sc` 10, `punctuation` 4, `structure-or-markup` 3, `misread-letter` 1, `modernized-spelling` 1, `dropped-word` 1 (note: on inspection before fixing, `hermit-minifie` `p1190` `them.` proved to be a printed catchword repeated at the top of `p1191` rather than a dropped word, and `hermit-minifie` `p0021` is a decorative fleuron headpiece left uncropped; 18 of 20 items fixed across 8 books).
- **By stratum:**
  - `older:early`: 10 / 1,740 (5.75 / 1k, CI 2.76–10.57)
  - `older:modern_direct`: 1 / 2,121 (0.47 / 1k, CI 0.01–2.63)
  - `older:modern_fallback`: 1 / 2,512 (0.40 / 1k, CI 0.01–2.22)
  - `newer:early`: 3 / 1,039 (2.89 / 1k, CI 0.60–8.44)
  - `newer:modern_direct`: 4 / 2,279 (1.76 / 1k, CI 0.48–4.49)
  - `newer:modern_fallback`: 1 / 3,247 (0.31 / 1k, CI 0.01–1.72)

### Per-book results

| Book | Stratum | Pages | Words | Errors | Rate / 1k | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `hermit-minifie` (1769, v3) | `older:early` | 5 | 571 | 3 | 5.25 | 1.08–15.35 | v4 |
| `constant-lovers-costeker` (1731, v1) | `older:early` | 5 | 1,169 | 7 | 5.99 | 2.41–12.34 | v2 |
| `sidney-elliott-nauman` (1869, v1) | `older:modern_direct` | 5 | 1,266 | 1 | 0.79 | 0.02–4.40 | v2 |
| `antipathy-ainslie` (1836, v1) | `older:modern_direct` | 5 | 855 | 0 | 0.00 | 0.00–4.31 | — |
| `marquis-and-merchant-collins` (1871, v1) | `older:modern_fallback` | 5 | 698 | 1 | 1.43 | 0.04–7.98 | v2 |
| `current-repentance-bulman` (1886, v1) | `older:modern_fallback` | 5 | 1,814 | 0 | 0.00 | 0.00–2.03 | — |
| `libertine-bacon` (1791, v1) | `newer:early` | 5 | 527 | 3 | 5.69 | 1.17–16.64 | v2 |
| `involuntary-inconstant-anon` (1772, v1) | `newer:early` | 5 | 512 | 0 | 0.00 | 0.00–7.20 | — |
| `stolen-child-galt` (1833, v1) | `newer:modern_direct` | 5 | 1,079 | 1 | 0.93 | 0.02–5.16 | v2 |
| `my-early-adventures-bunbury` (1834, v1) | `newer:modern_direct` | 5 | 1,200 | 3 | 2.50 | 0.52–7.31 | v2 |
| `saint-mammon-freeman` (1908, v1) | `newer:modern_fallback` | 5 | 1,211 | 1 | 0.83 | 0.02–4.60 | v2 |
| `fair-saxon-mccarthy` (1890, v1) | `newer:modern_fallback` | 5 | 2,036 | 0 | 0.00 | 0.00–1.81 | — |

### Follow-through
- Fixed and republished across 8 affected books (`constant-lovers-costeker` v2, `libertine-bacon` v2, `hermit-minifie` v4, `my-early-adventures-bunbury` v2, `marquis-and-merchant-collins` v2, `saint-mammon-freeman` v2, `sidney-elliott-nauman` v2, `stolen-child-galt` v2; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- Cumulative corpus audits (`audit-001` through `audit-026`): **210 confirmed errors** across 1,596 pages (**320,713 words**) = **0.65 / 1,000 words**. Next audit (`audit-027`, 60 pp., Pro-only) due at **340 published novels** (next paired multi-model comparison due at `audit-030`).

---

## Audit #27 (`audit-027`, 2026-12-30)

- **Corpus:** 369 published novels | **Seed:** `audit-027-2026-12-30` | **Model:** Gemini Pro (`pro`, single-model run; 2 fallback pages via `ocr_fallback.py`: `miss-archer-archer-burnham` `p0282` and `p0133`)
- **Sample:** 60 pages across 12 books (**12,023 words**; 50/60 exact-match pages)
- **Headline rate:** **1 confirmed published error** / 12,023 words = **0.08 / 1,000 words** (95% CI **0.00–0.46**; Poisson 95% CI 0.00–0.46; cluster bootstrap 95% CI 0.00–0.26; 0 ambiguous; 13 `retrans_errors`, incl. 4 overridden false positives)
- **By category:** `hyphenation` 1 (100%: JSON-only soft line-break hyphen in `[[corr re-ef|relief]]` → `[[corr reef|relief]]` on `stanley-thorn-cockton` `p2070`)
- **By stratum:**
  - `older:early`: 0 / 1,731 (0.00 / 1k, CI 0.00–2.13)
  - `older:modern_direct`: 1 / 1,707 (0.59 / 1k, CI 0.01–3.26)
  - `older:modern_fallback`: 0 / 1,909 (0.00 / 1k, CI 0.00–1.93)
  - `newer:early`: 0 / 2,340 (0.00 / 1k, CI 0.00–1.58)
  - `newer:modern_direct`: 0 / 1,849 (0.00 / 1k, CI 0.00–2.00)
  - `newer:modern_fallback`: 0 / 2,487 (0.00 / 1k, CI 0.00–1.48)

### Per-book results

| Book | Stratum | Pages | Words | Errors | Rate / 1k | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `freaks-of-fortune-anon` (1790, v1) | `older:early` | 5 | 687 | 0 | 0.00 | 0.00–5.37 | — |
| `female-politician-anon` (1733, v1) | `older:early` | 5 | 1,044 | 0 | 0.00 | 0.00–3.53 | — |
| `grace-cassidy-blessington` (1833, v1) | `older:modern_direct` | 5 | 759 | 0 | 0.00 | 0.00–4.86 | — |
| `stanley-thorn-cockton` (1841, v2) | `older:modern_direct` | 5 | 948 | 1 | 1.05 | 0.03–5.88 | v3 |
| `grisel-romney-fraser-tytler` (1880, v2) | `older:modern_fallback` | 5 | 962 | 0 | 0.00 | 0.00–3.83 | — |
| `constance-thomson` (1833, v1) | `older:modern_fallback` | 5 | 947 | 0 | 0.00 | 0.00–3.90 | — |
| `adventures-of-miss-lucy-watson-anon` (1768, v1) | `newer:early` | 5 | 1,139 | 0 | 0.00 | 0.00–3.24 | — |
| `george-barnwell-surr` (1828, v1) | `newer:early` | 5 | 1,201 | 0 | 0.00 | 0.00–3.07 | — |
| `two-friends-blessington` (1835, v1) | `newer:modern_direct` | 5 | 684 | 0 | 0.00 | 0.00–5.39 | — |
| `jean-grant-taylor` (1890, v1) | `newer:modern_direct` | 5 | 1,165 | 0 | 0.00 | 0.00–3.17 | — |
| `miss-archer-archer-burnham` (1897, v1) | `newer:modern_fallback` | 5 | 1,102 | 0 | 0.00 | 0.00–3.35 | — |
| `let-not-man-put-asunder-king` (1910, v1) | `newer:modern_fallback` | 5 | 1,385 | 0 | 0.00 | 0.00–2.66 | — |

### Follow-through
- Fixed and republished `stanley-thorn-cockton` v3 (`p2070`: `[[corr re-ef|relief]]` → `[[corr reef|relief]]`; `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT), logged in `notes/errata.md`.
- 4 blind adjudicator flags overridden to published reading (`retrans_error`): `p0024#1`/`#2` (`two-friends-blessington` `p2082` single newlines inside `<blockquote>`), `p0031#1` (`grisel-romney-fraser-tytler` `p0149` documented stock headpiece ornament), `p0031#2` (`grisel-romney-fraser-tytler` `p0149` full-cap `TEN`).

---

## Audit #28 (`audit-028`, 2026-12-30)

- **Corpus:** 369 published novels | **Seed:** `audit-028-2026-12-30` | **Model:** Gemini Pro (`pro`, single-model run; 2 fallback pages via `ocr_fallback.py`: `sophia-shakespear-anon` `p0189` and `stoner-family-fulton` `p0137`)
- **Sample:** 60 pages across 12 books (**11,607 words**; 54/60 exact-match pages)
- **Headline rate:** **2 confirmed published errors** / 11,607 words = **0.17 / 1,000 words** (95% CI **0.00–0.62**; Poisson 95% CI 0.02–0.62; cluster bootstrap 95% CI 0.00–0.48; 0 ambiguous; 9 `retrans_errors`, incl. 1 overridden false positive)
- **By category:** `hyphenation` 1 (50%), `italics-or-sc` 1 (50%)
- **By stratum:**
  - `older:early`: 1 / 1,366 (0.73 / 1k, CI 0.02–4.08)
  - `older:modern_direct`: 0 / 2,259 (0.00 / 1k, CI 0.00–1.63)
  - `older:modern_fallback`: 0 / 1,911 (0.00 / 1k, CI 0.00–1.93)
  - `newer:early`: 1 / 1,700 (0.59 / 1k, CI 0.01–3.28)
  - `newer:modern_direct`: 0 / 2,105 (0.00 / 1k, CI 0.00–1.75)
  - `newer:modern_fallback`: 0 / 2,266 (0.00 / 1k, CI 0.00–1.63)

### Per-book results

| Book | Stratum | Pages | Words | Errors | Rate / 1k | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `davenels-anon` (1829, v2) | `older:early` | 5 | 861 | 0 | 0.00 | 0.00–4.28 | — |
| `charles-and-teresa-white` (1774, v1) | `older:early` | 5 | 505 | 1 | 1.98 | 0.05–11.03 | v2 |
| `berenice-de-lesdernier` (1856, v1) | `older:modern_direct` | 5 | 890 | 0 | 0.00 | 0.00–4.14 | — |
| `stoner-family-fulton` (1901, v1) | `older:modern_direct` | 5 | 1,369 | 0 | 0.00 | 0.00–2.70 | — |
| `henderson-young` (1904, v1) | `older:modern_fallback` | 5 | 830 | 0 | 0.00 | 0.00–4.44 | — |
| `lescar-the-universalist-grant` (1874, v1) | `older:modern_fallback` | 5 | 1,081 | 0 | 0.00 | 0.00–3.41 | — |
| `english-fashionables-abroad-burdett` (1827, v1) | `newer:early` | 5 | 897 | 0 | 0.00 | 0.00–4.11 | — |
| `sophia-shakespear-anon` (1753, v1) | `newer:early` | 5 | 803 | 1 | 1.25 | 0.03–6.94 | v2 |
| `dalrymple-francis` (1904, v1) | `newer:modern_direct` | 5 | 1,217 | 0 | 0.00 | 0.00–3.03 | — |
| `wayward-hearts-ryan` (1900, v1) | `newer:modern_direct` | 5 | 888 | 0 | 0.00 | 0.00–4.15 | — |
| `leaven-of-love-burnham` (1908, v1) | `newer:modern_fallback` | 5 | 1,039 | 0 | 0.00 | 0.00–3.55 | — |
| `sisters-of-torwood-fleming` (1900, v1) | `newer:modern_fallback` | 5 | 1,227 | 0 | 0.00 | 0.00–3.01 | — |

### Follow-through
- Fixed and republished `sophia-shakespear-anon` v2 (`p0189`: italicized `Louisa,`) and `charles-and-teresa-white` v2 (`p0044`: restored hyphen `in-spight`); `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT, logged in `notes/errata.md`.
- 1 blind adjudicator flag overridden to published reading (`retrans_error`): `p0022#1` (`wayward-hearts-ryan` `p0196` `[[cont]]` confirmed by trailing comma on `p0195.jpg`).

---

## Audit #29 (`audit-029`, 2026-12-30)

- **Corpus:** 369 published novels | **Seed:** `audit-029-2026-12-30` | **Model:** Gemini Pro (`pro`, single-model run; 1 fallback page via `ocr_fallback.py`: `coxheath-camp-anonymous` `p1110`)
- **Sample:** 60 pages across 12 books (**12,002 words**; 44/60 exact-match pages)
- **Headline rate:** **4 confirmed published errors** (3 distinct; `p0011#1` & `#2` are a paired italic-comma move hunk) / 12,002 words = **0.33 / 1,000 words** (95% CI **0.00–0.85**; Poisson 95% CI 0.09–0.85; cluster bootstrap 95% CI 0.00–0.83; 10 ambiguous trailing periods after italic words; 27 `retrans_errors`, incl. 6 overridden spots)
- **By category:** `punctuation` 2 (50%), `italics-or-sc` 2 (50%; 1 distinct paired hunk)
- **By stratum:**
  - `older:early`: 1 / 1,432 (0.70 / 1k, CI 0.02–3.89)
  - `older:modern_direct`: 0 / 2,087 (0.00 / 1k, CI 0.00–1.77)
  - `older:modern_fallback`: 0 / 1,476 (0.00 / 1k, CI 0.00–2.50)
  - `newer:early`: 1 / 1,176 (0.85 / 1k, CI 0.02–4.74)
  - `newer:modern_direct`: 2 / 3,467 (0.58 / 1k, CI 0.07–2.08; 1 distinct error)
  - `newer:modern_fallback`: 0 / 2,364 (0.00 / 1k, CI 0.00–1.56)

### Per-book results

| Book | Stratum | Pages | Words | Errors | Rate / 1k | 95% CI | Fixed in |
|---|---|---:|---:|---:|---:|---|---|
| `fine-lady-briscoe` (1772, v1) | `older:early` | 5 | 725 | 0 | 0.00 | 0.00–5.09 | — |
| `generous-guardian-anon` (1767, v1) | `older:early` | 5 | 707 | 1 | 1.41 | 0.04–7.88 | v2 |
| `anne-sherwood-aikin-kortright` (1857, v1) | `older:modern_direct` | 5 | 940 | 0 | 0.00 | 0.00–3.92 | — |
| `loyal-traitors-bridgman` (1903, v3) | `older:modern_direct` | 5 | 1,147 | 0 | 0.00 | 0.00–3.22 | — |
| `transgression-of-terence-clancy-vallings` (1893, v2) | `older:modern_fallback` | 5 | 622 | 0 | 0.00 | 0.00–5.93 | — |
| `contessas-sister-teall` (1911, v1) | `older:modern_fallback` | 5 | 854 | 0 | 0.00 | 0.00–4.32 | — |
| `precipitate-choice-anon` (1772, v1) | `newer:early` | 5 | 559 | 0 | 0.00 | 0.00–6.60 | — |
| `coxheath-camp-anonymous` (1779, v1) | `newer:early` | 5 | 617 | 1 | 1.62 | 0.04–9.03 | v2 |
| `maids-of-honour-williams` (1845, v1) | `newer:modern_direct` | 5 | 820 | 2 | 2.44 | 0.30–8.81 | v2 |
| `in-bonds-preston` (1867, v2) | `newer:modern_direct` | 5 | 2,647 | 0 | 0.00 | 0.00–1.39 | — |
| `roydenhurst-hope` (1878, v1) | `newer:modern_fallback` | 5 | 800 | 0 | 0.00 | 0.00–4.61 | — |
| `vestal-gray` (1830, v1) | `newer:modern_fallback` | 5 | 1,564 | 0 | 0.00 | 0.00–2.36 | — |

### Follow-through
- Fixed and republished `generous-guardian-anon` v2 (`p0256`: `countenance;` semicolon), `maids-of-honour-williams` v2 (`p2079`: `<i>countenance,</i>”`), and `coxheath-camp-anonymous` v2 (`p1167`: single em-dash `brother.—“My`); `preflight.py` PASS incl. `epubcheck` + LibreOffice ODT, logged in `notes/errata.md`.
- 6 blind adjudicator spots overridden to published reading (`retrans_error`): `p0010#1` (`coxheath-camp-anonymous` `p1035` catchword), `p0019#1` (`transgression-of-terence-clancy-vallings` `p0134` documented tailpiece), `p0032#1`/`#2` (`in-bonds-preston` `p0154` `DeGrey` soft hyphen), `p0048#1` (`fine-lady-briscoe` `p1254` letter-header rule), `p0056#1` (`fine-lady-briscoe` `p0175` new paragraph after full stop).
- Cumulative corpus audits (`audit-001` through `audit-029`): **217 confirmed errors** across 1,776 pages (**356,345 words**) = **0.61 / 1,000 words**. Next audit (`audit-030`, 60 pp., paired Pro+Flash multi-model comparison) due at **370 published novels**.

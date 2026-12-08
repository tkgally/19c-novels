# Quality audits (sampled re-transcription)

Running log of periodic stratified sampled re-transcription audits across published novels (`tools/quality_audit.py`, machine-readable source in `data/audits.json`).

## Summary table

| Audit | Date | Seed | Corpus | Sample | Words | Confirmed errors | Ambiguous | Rate / 1,000 words (95% CI) | Models |
|---|---|---|---:|---|---:|---:|---:|---|---|
| `audit-001` | 2026-12-06 | `audit-001-2026-12-06` | 70 | 96 pp. (12 books × 8) | 22,320 | 5 (1 reading-text, 1 false `[[corr]]`, 3 unmarked `[[corr]]`) | 8 | **0.22** (0.05–0.52) | Pro (96 pp.) + Flash paired (48 pp.) |
| `audit-002` | 2026-12-06 | `audit-002-2026-12-06` | 80 | 60 pp. (12 books × 5) | 10,347 | 5 (0 word/letter; 4 2-em dashes, 1 `<sc>` possessive) | 3 | **0.48** (0.00–1.26) | Pro (60 pp.) |
| `audit-003` | 2026-12-08 | `audit-003-2026-12-08` | 91 | 60 pp. (12 books × 5) | 9,930 | 1 (1 reading-text dialect letter) | 1 | **0.10** (0.00–0.56) | Pro (60 pp.) |
| `audit-004` | 2026-12-08 | `audit-004-2026-12-08` | 101 | 60 pp. (12 books × 5) | 13,624 | 3 (1 reading-text dialect letter, 1 unmarked `[[corr]]` quote, 1 2-em dash) | 4 | **0.22** (0.00–0.64) | Pro (60 pp.) |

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

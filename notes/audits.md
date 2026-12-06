# Quality audits (sampled re-transcription)

Running log of periodic stratified sampled re-transcription audits across published novels (`tools/quality_audit.py`, machine-readable source in `data/audits.json`).

## Summary table

| Audit | Date | Seed | Corpus | Sample | Words | Confirmed errors | Ambiguous | Rate / 1,000 words (95% CI) | Models |
|---|---|---|---:|---|---:|---:|---:|---|---|
| `audit-001` | 2026-12-06 | `audit-001-2026-12-06` | 70 | 96 pp. (12 books × 8) | 22,320 | 5 (1 reading-text, 1 false `[[corr]]`, 3 unmarked `[[corr]]`) | 8 | **0.22** (0.05–0.52) | Pro (96 pp.) + Flash paired (48 pp.) |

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

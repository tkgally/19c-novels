# A Soldier of Valley Forge — log

- **Slug**: `soldier-of-valley-forge-stephens`
- **Title**: *A Soldier of Valley Forge: A Romance of the American Revolution*
- **Authors**: Robert Neilson Stephens (1867–1906) and Theodore Goodridge Roberts (printed on title page as *G. E. Theodore Roberts*, 1877–1953)
- **Edition**: Boston: L. C. Page & Company, MDCCCCXI (1911); First Impression, April, 1911
- **IA identifier**: `soldierofvalleyf00step` (Fisher - University of Toronto; 366 leaves, 500 ppi; `hidden_leaves: [0, 365]` strictly from `_scandata.xml` `addToAccessFormats="false"`)
- **Drive cache**: `19C Novels/soldier-of-valley-forge-stephens` (`1QuOO2qEm36UNXpmJYu5M0GK6HKaI1FEo`), 13 parts (96.1 MB, incl. `ia_metadata.json`, `_scandata.xml`, `_djvu.txt`)
- **Status**: Stage 4 complete — `preflight PASS` (`STAGE4_PASS`)
- **Preflight stamp**: `preflight PASS: soldier-of-valley-forge-stephens v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, quote-balance 1, rare-forms 4, catchwords 1 — tools@728eb5a2e 2026-12-30`

## Stage 4 summary

- **Page files**: 335 (`p0008`–`p0342`; 331 transcribed + `p0008` frontispiece plate + blank placeholders `p0009`, `p0010`, `p0014`).
- **OCR fallback**: 306 pages (`p0037`–`p0342`) drafted via local Tesseract (`OMP_THREAD_LIMIT=1`, `--psm 4 -l eng`) + Gemini Pro visual JSONL corrections after recitation blocks on batch 02, then independently checked letter by letter in the Gemini Flash second pass.
- **Worddiff**: `worddiff (p0): djvu=77765 ours=70811 flagged=22` — all 22 flags are front ad list/caption (`p0011`), running heads, or trailing publisher's ads (`p0342`, 4,751 words); 0 dropped lines.
- **Checks resolved on magnified scan crops**:
  - `to-morrow` house style: 18 `to-morrow`, 3 `To-morrow`, 0 `tomorrow` (100% consistent).
  - `p0088` (`please take post in front`): upright roman on scan — removed spurious `<i>…</i>`.
  - `p0330` (`Oh! but business, business!`): both upright roman on scan — removed spurious `<i>…</i>`.
  - `p0134`→`p0135` (`as happy as—` / `as some of us.`): printed stammer across page break, not a catchword; kept as printed.
  - `p0059` (`“Then if the fight’s already begun…`): mid-sentence continuation across page break; kept as printed.
  - `p0053` (`crawlin’`), `p0054` (`admirin’`), `p0117` (`liffs`), `p0162` (`campin’`): dialect spellings kept as printed.
  - `p0097` (`He minimized the act.`), `p0226` (`famous derelict`), `p0253` (`strong bed`): odd but real English words; kept as printed.
  - `keep_hyphens: ["p0143"]` (`Major-|General`, matching `major-general` / `Major-General` elsewhere).
  - Removed uncropped `[[image: publisher’s coat-of-arms device]]` on `p0011.txt` and repeating drop-head title `A SOLDIER OF VALLEY FORGE` above Chapter I on `p0015.txt`.
  - Fixed `"marveled"` → `"marvelled"` in `notes_on_text`.
- **Corrections (`[[corr]]`)**: **4** unmistakable printer's errors marked:
  - `p0192`: `[[corr exchange.|exchange.”]]` (missing closing double quote)
  - `p0231`: `[[corr oftened|often]]`
  - `p0282`: `[[corr Briitsh|British]]`
  - `p0303`: `[[corr Barnbaas|Barnabas]]`
- **Images (both full colour, ≤1000 px, verified)**:
  - `images/cover.jpg` (675×1000, 145 KB) from `p0001` (decorated cloth front cover with gilt eagle, star lattice, sword, title, and author) — **strongly recommended for the cover carousel**.
  - `images/p0008-1.jpg` (662×1000, 78 KB) from `p0008` (full-colour frontispiece painting by Frank T. Merrill; tissue guard `p0009` caption placed in `p0008.txt`).
- **Divisions**: `p0008` (`front`, `reading: false`), `p0011` (`titlepage`), `p0012` (`front`, `reading: false`), `p0013` (`contents`, `reading: false`).
- **Outputs**: `epubcheck` 0 fatals / 0 errors / 0 warnings; LibreOffice ODT conversion OK.

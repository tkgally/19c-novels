# White Magic: A Novel — M. McDonnell Bodkin (1897)

IA: `whitemagicnovel00bodk` (Harry Ransom Center, University of Texas at Austin, Wolff collection; 418 leaves).
Eligibility: re-checked 2026-12-31: English/Irish novel in one volume (London: Chapman and Hall, Ld., 1897). Complete IA scan (418 leaves, `_jp2.zip` 124.7 MB, `_scandata.xml` and `_djvu.txt` present, `hidden_leaves: [0, 417]`). `check_duplicate.py` PASS: 0 matches >= 10.0% across 411 published novels (highest: `grain-of-madness-churchill`: 0.04%, 23/55687 shared 8-word sequences). Pre-1914 publication satisfies public domain.

## Status
Stage reached: Stage 4 complete (`preflight.py PASS`, `worddiff.py` 0 dropped lines) | Next step: Publish (`@publisher`)

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (crimson cloth, gilt `WHITE MAGIC / M. McD. BODKIN, Q.C.`)
- `p0002`–`p0007`: endpapers / blanks / IA digitization notice (`p0006`)
- `p0008`: frontispiece plate (rotated 90° CCW facsimile Bank of England cheque for £1,000,000; rotated 90° CW into `images/p0008-1.jpg`)
- `p0009`: title page (`WHITE MAGIC / A NOVEL / BY / M. MᶜD. BODKIN, Q.C.`)
- `p0010`: printer’s imprint verso (`Richard Clay & Sons, Limited, London & Bungay.`)
- `p0011`–`p0012`: contents (pp. [vii]–viii, Chapters I–XXX)
- `p0013`–`p0410`: text pp. 1–398 (Chapters I–XXX, ending `THE END` on `p0410`)
- `p0411`: final printer’s imprint (`Richard Clay & Sons, Limited, London & Bungay.`)
- `p0412`–`p0416`: blank endpapers / back cover
- `p0417`: colour card (`hidden_leaves`)

Scan check: all 11 contact sheets and 12 full-size leaves (`p0001`, `p0008`, `p0009`, `p0010`, `p0011`, `p0012`, `p0013`, `p0100`, `p0201`, `p0300`, `p0410`, `p0411`) checked 2026-12-31; dimension scan confirmed 0 short/narrow leaves across all 418 working leaves; problems: none.

## Decisions
- Frontispiece `p0008` is printed sideways (rotated 90° CCW in scan); rotated 90° CW and cropped into `images/p0008-1.jpg` (1000×722, q=75). Set `"frontispiece": "p0008-1"` in `book.json` and `{"at": "p0008", "kind": "front", "reading": false}`.
- Cover `images/cover.jpg` cropped from full-res colour `p0001` (651×1000, q=75, crimson cloth with crisp gilt title -> recommend `--kind cover`).
- OCR fallback pages (`p0012`–`p0033`, 22 leaves) hit recitation filter in B01; drafted via parallel `OMP_THREAD_LIMIT=1` Tesseract + Gemini Pro JSONL corrections (`0` skipped patches). Named in `notes_on_text`.
- Removed drop-head `WHITE MAGIC` above `# Chapter I` on `p0013.txt`.
- Removed bogus `<i>…</i>` on `(“Go on, father.”)` (`p0187.txt`, confirmed roman on magnified crop).
- Removed bogus `[[cont]]` on `p0400.txt` (`p0399` ends a complete sentence and paragraph).
- Kept `p0097` without `[[cont]]` (new indented paragraph after `p0096` period).
- Kept `p0173` `nothing on here to-day.` (confirmed on crop; Flash skip was because draft already matched).
- Fixed `throbed` → `throbbed` on `p0109.txt` (confirmed on magnified crop).
- Removed stray mid-x-height ink speck after `cry` on `p0285.txt` (confirmed on magnified crop).
- Marked two missing line-end full stops: `p0332` `[[corr sight|sight.]]` and `p0409` `[[corr morning|morning.]]` (both confirmed on magnified crops).
- Confirmed printed rare forms on magnified crops (kept unmarked): `p0040` `feater`, `p0185` `democratie`, `p0191` `cowing`, `p0211` `totting`, `p0333` `lazed`, `p0384` `peached`.
- Confirmed judge spots on magnified crops: `p0221` `“no,”` (comma) and `p0338` `who—”` (single em-dash).
- Added `keep_hyphens: ["p0131", "p0151"]` (`water-colour`, `half-yearly`).
- `worddiff.py` against `whitemagicnovel00bodk_djvu.txt`: `djvu=98089 ours=96357 flagged=30` (all running heads, frontispiece/title/contents/colophon OCR noise, or punctuation around em-dash on `p0062`; 0 dropped lines/sentences).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-31 | Gemini Pro | 381 (+1 pre-drafted `p0008`) | B02–B17 clean, 0 blocks |
| Draft (fallback) | 2026-12-31 | Tesseract + Gemini Pro JSONL | 22 (`p0012`–`p0033`) | B01 recitation block fallback, 0 skipped patches |
| Verify | 2026-12-31 | Gemini Flash | 404 | 9 applied, 1 skipped (already matched), 0 length outliers |
| Judge | 2026-12-31 | Gemini Pro (blind) | 2 spots (`p0221`, `p0338`) | Both `verified` chosen, both confirmed on magnified crops |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-31 | `preflight PASS: white-magic-bodkin v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, rare-forms 6, serial-commas 2, lowercase-after-stop 3, catchwords 3 — tools@1e38298ae 2026-12-31` | — | Ready to publish |

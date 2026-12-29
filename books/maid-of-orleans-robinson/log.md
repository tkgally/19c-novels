# The Maid of Orleans: A Romantic Chronicle — Emma Robinson (1858)

IA: `maidoforleansrom00robi` (Fisher - University of Toronto; 418 leaves, `_jp2.zip`).
Eligibility: re-checked 2026-12-29 (from `data/queue.json`): complete through `THE END.` and Cox and Wyman printer colophon on `p0403` (printed p. 391); no free digital reading edition or reset post-1914 print edition found; pre-1914 English novel.

## Status
Stage reached: Stage 4 complete (`preflight PASS: 0 to fix, 0 waived`; ready for `@verifier`) | Next step: independent verification by `@verifier`

## Page map
- `p0000`: colour card (`addToAccessFormats="false"`, hidden)
- `p0001`: front cover (illustrated, Railway Library, Two Shillings — used for `images/cover.jpg`, 609×1000)
- `p0002`–`p0003`: front endpaper publisher's advertisements
- `p0004`: inscribed flyleaf (pencil note)
- `p0005`: title page (`kind: "titlepage"`)
- `p0006`: blank verso of title page (`[[blank]]`)
- `p0007`–`p0008`: Preface (`kind: "preface"`)
- `p0009`–`p0012`: Contents (`kind: "contents"`, pp. [v]–viii)
- `p0013`–`p0403`: Novel text, Chapters I–XL, printed pp. [1]–391 (ends `THE END.` + Cox and Wyman colophon)
- `p0404`: blank verso of p. 391
- `p0405`–`p0415`: publisher's catalogue / advertisements (omitted)
- `p0416`: back cover (ads)
- `p0417`: colour card (`addToAccessFormats="false"`, hidden)

Scan check: all 11 contact sheets and 13+ full-size leaves checked 2026-12-29; pixel-extent height scan across all 418 leaves confirmed only `p0006` and `p0404` blank and only `p0004` (flyleaf note) and `p0008` (short Preface end) short; zero numeric gaps in `_scandata.xml` from p. 2 (`p0014`) to p. 403 (`p0415`). Some lines sit close to the tight scan edge (noted in `notes_on_text`).

## Decisions
- `source.hidden_leaves`: `[0, 417]` (strictly IA `_scandata.xml` `addToAccessFormats="false"` leaves).
- Transcribed `p0005`–`p0403` (399 leaves: title page through `THE END.` and Cox and Wyman colophon); `p0006` is `[[blank]]`.
- `keep_hyphens: ["p0221"]` (`Beauté-sur-Marne`).
- Reverted Flash's incorrect `<i>Shakspeare.</i>` on `p0253` to roman `Shakspeare.` and removed stray `’` before `”` in `light.’”—<i>Byron.</i>` on `p0205`.
- Removed redundant drop-head title `THE MAID OF ORLEANS.` above `# Chapter I.` on `p0013`.
- Restored dropped clause on `p0372` (`and concluding his task, he folded his arms around her,`) caught by `worddiff.py`.
- Marked 26 confirmed printed typos with `[[corr printed|corrected]]` (`p0029`, `p0042`, `p0046`, `p0068`, `p0088`, `p0095`, `p0105`, `p0110`, `p0142`, `p0163`, `p0191`, `p0192`, `p0195`, `p0199`, `p0209`, `p0211`, `p0219`, `p0277`, `p0300`, `p0319`, `p0331`, `p0344`, `p0347`, `p0351`, `p0365`, `p0391`). Verified non-errors kept unmarked: `p0297` `sharest` (archaic 2nd-person verb), `p0341` `bloodthirst`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-29 | Gemini Pro | 399 (`p0005`–`p0403`) | 16 direct Pro batches, 0 recitation blocks |
| Verify | 2026-12-29 | Gemini Flash | 399 (`p0005`–`p0403`) | 28 corrections applied, 1 skipped (`p0043` no-op); 4-page retry for `p0360`–`p0363` |
| Judge | 2026-12-29 | Gemini Pro (blind) | 19 (22 spots) | `verified: 12, draft: 9, neither: 1`; all key spots checked on magnified crops |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: maid-of-orleans-robinson v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 9, verse-joins 1, accents 8, rare-forms 10, serial-commas 2, missing-stop 15 — tools@7add911a0 2026-12-29` | — | Ready for `@verifier` clearance |

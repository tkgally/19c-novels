# A Reverend Idol: A Novel — Lucretia Gray Noble (1882)

IA: `reverendidolnove00nobl` (Boston Public Library; 466 leaves, 360 ppi), with missing title-page recto `p0005a` supplied from `areverendidol00noblrich` (University of California Libraries; leaf `0007.jp2`, IA viewer `n6`, same 1882 plates).
Eligibility: re-checked 2026-12-09 (originally vetted 2026-12-08): original English (American) novel published in 1882 (copyright 1882 by James R. Osgood and Company); no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, or A Celebration of Women Writers (listed only in the 1893 Woman’s Building Library catalogue, no e-text); no post-1914 trade or scholarly print edition (only modern POD scan replicas such as Hansebooks / Classic Reprint).

## Status
Stage reached: Stage 1 complete (IA fetch, completeness check, supplied title page, Drive cache, cover & ornament crops, draft batch prep) | Next step: Stage 2 Gemini Pro drafting.

## Page map
- `p0000` colour card (`hidden_leaves`)
- `p0001` front cloth cover (`·A·REVEREND·IDOL·`, extracted `--full` for `images/cover.jpg`)
- `p0002`–`p0003` dark front pastedown and free endpaper
- `p0004` blank verso
- `p0005` blank flyleaf recto stamped “REFERENCE LIBRARY * HOUGHTON MIFFLIN CO. * BOSTON, MASS. / Archive Collection”
- `p0005a` title page (supplied from `areverendidol00noblrich` `n6` — `A REVEREND IDOL / A NOVEL / [Ticknor shield ornament p0005a-1.jpg] / FIFTEENTH EDITION / BOSTON / TICKNOR AND COMPANY / 211 Tremont Street`)
- `p0006` copyright verso (`COPYRIGHT, 1882, BY JAMES R. OSGOOD AND COMPANY. / All rights reserved.`)
- `p0007`–`p0008` `CONTENTS.` (pp. iii–iv, Chapters I–XXX)
- `p0009`–`p0458` novel body, printed pp. 1–450 (Chapters I–XXX; every chapter matches Contents to the exact page number):
  - Ch. I (`p0009`, p. 1) · Ch. II (`p0026`, p. 18) · Ch. III (`p0042`, p. 34) · Ch. IV (`p0058`, p. 50) · Ch. V (`p0076`, p. 68) · Ch. VI (`p0095`, p. 87) · Ch. VII (`p0109`, p. 101) · Ch. VIII (`p0129`, p. 121) · Ch. IX (`p0140`, p. 132) · Ch. X (`p0150`, p. 142) · Ch. XI (`p0170`, p. 162) · Ch. XII (`p0193`, p. 185) · Ch. XIII (`p0214`, p. 206) · Ch. XIV (`p0235`, p. 227) · Ch. XV (`p0243`, p. 235) · Ch. XVI (`p0258`, p. 250) · Ch. XVII (`p0275`, p. 267) · Ch. XVIII (`p0287`, p. 279) · Ch. XIX (`p0297`, p. 289) · Ch. XX (`p0303`, p. 295) · Ch. XXI (`p0321`, p. 313) · Ch. XXII (`p0345`, p. 337) · Ch. XXIII (`p0364`, p. 356) · Ch. XXIV (`p0383`, p. 375) · Ch. XXV (`p0395`, p. 387) · Ch. XXVI (`p0406`, p. 398) · Ch. XXVII (`p0418`, p. 410) · Ch. XXVIII (`p0425`, p. 417) · Ch. XXIX (`p0436`, p. 428) · Ch. XXX (`p0445`, p. 437; ends cleanly `p0458`, p. 450: “it will be seen that the *parish* was satisfied. That is enough.”)
- `p0459`–`p0461` blank rear flyleaves
- `p0462`–`p0464` dark rear endpapers/pastedown (BPL barcode on `p0463`) and rear board
- `p0465` rear colour card (`hidden_leaves`)

Scan check: all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`), 16+ full-size leaves (`p0001`, `p0004`, `p0005`, `p0006`, `p0007`, `p0008`, `p0009`, `p0080`, `p0150`, `p0192`, `p0225`, `p0300`, `p0375`, `p0440`, `p0458`, `p0460`, `p0461`, `p0463`), and a full PIL pixel-extent / text-height scan across all 450 body leaves checked 2026-12-09. Problems found:
- Primary scan `reverendidolnove00nobl` skipped the recto of the title page between `p0005` (flyleaf with Houghton Mifflin stamp) and `p0006` (copyright verso, which shows faint reverse bleed-through of the missing title page). Resolved by supplying `p0005a` from the UC Berkeley IA scan of the same 1882 plates (`areverendidol00noblrich`, leaf `0007.jp2` / `n6`; note that `areverendidol00noblrich` itself lacks pp. 447–450 at the end, so `reverendidolnove00nobl` remains the primary scan).
- Body pp. 1–450 (`p0009`–`p0458`): 100% complete, continuous printed page numbers, zero missing/duplicated/clipped/torn/illegible leaves. Every short body leaf in the pixel-extent scan (21 leaves with span < 0.68) is a clean chapter-ending page; zero narrow or dimension-outlier body leaves.

## Decisions
- **Supplied title page (`p0005a`):** Added via `source.extra_leaves` (`areverendidol00noblrich`, `n: 6`) and included in the Drive cache (`pages-001.zip`) and draft batches (`p0005`–`p0458`). `p0005` (library stamp only) will transcribe as `[[blank]]` and remain JSON-only before `titlepage`.
- **Cover & ornaments:** `images/cover.jpg` cropped from full-colour `p0001` (deep brown Aesthetic cloth cover with clear gold `·A·REVEREND·IDOL·` title); `images/p0005a-1.jpg` cropped greyscale from `p0005a` (Ticknor & Co. shield monogram). No illustrations or decorative headpieces/tailpieces in the body.
- **Typography note for drafting:** Chapter openings use a drop initial followed by FULL CAPITALS (`THE`, `MONNY’S`, `THERE`, etc.) — transcribe in full capitals, not `<sc>…</sc>` (`notes/lessons.md`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (prep) | 2026-12-09 | — | `p0005`–`p0458` (455 leaves incl. `p0005a`) | IA fetch, full scan check, supplied `p0005a`, Drive cache, cover & ornament crops, draft batch prep |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

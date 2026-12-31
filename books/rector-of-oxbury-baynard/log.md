# The Rector of Oxbury: A Novel — James B. Baynard (1877)

IA:
- Vol. I: `rectorofoxburyno00bayn` (Harry Ransom Center, University of Texas at Austin; 270 leaves, `WOLFF 352 v.1`)
- Vol. II: `rectorofoxburyno00bayn_0` (Harry Ransom Center, University of Texas at Austin; 276 leaves, `WOLFF 352 v.2`)
- Vol. III: `rectorofoxburyno00bayn_1` (Harry Ransom Center, University of Texas at Austin; 274 leaves, `WOLFF 352 v.3`)

## Status
Stage reached: Preflight PASS (ready to publish) | Next step: `@coordinator` runs `tools/publish.py rector-of-oxbury-baynard` and updates `notes/metrics.md` / `data/queue.json`

## Page map

### Volume I (`p0000`–`p0269`, IA `hidden_leaves: [0, 269]`)
- `p0000`: colour card (`addToAccessFormats="false"`)
- `p0001`: front cover (blind-stamped, no readable title)
- `p0002`–`p0004`: blank endpapers/flyleaves
- `p0005`: title page (Vol. I; handwritten owner mark “Fisher” at top right; Samuel Tinsley circular monogram emblem)
- `p0006`: blank verso of title page (IA digitization stamp) — skipped from drafting
- `p0007`: contents (`CONTENTS OF VOL. I.`, unnumbered `iii`)
- `p0008`: contents continuation (`iv`)
- `p0009`–`p0264`: body text, pp. 1–256 (Chapters I–XVI; `p0264` ends `END OF VOL I.` and printer’s imprint `BILLING AND SONS, PRINTERS, GUILDFORD, SURREY.`)
- `p0265`–`p0267`: blank endpapers/flyleaves (note: IA `_scandata.xml` mis-asserted page numbers 257–259 on these blank leaves)
- `p0268`: back cover
- `p0269`: colour card (`addToAccessFormats="false"`)

### Volume II (`p1000`–`p1275`, IA `hidden_leaves: [0, 275]`)
- `p1000`: colour card (`addToAccessFormats="false"`)
- `p1001`: front cover (blind-stamped, no readable title)
- `p1002`–`p1004`: blank endpapers/flyleaves
- `p1005`: title page (Vol. II; handwritten “Fisher” at top right; Samuel Tinsley emblem)
- `p1006`: blank verso of title page (IA digitization stamp) — skipped from drafting
- `p1007`: contents (`CONTENTS OF VOL. II.`, unnumbered `iii`)
- `p1008`: contents continuation (`iv`)
- `p1009`–`p1250`: body text, pp. 1–242 (Chapters I–XVI; `p1250` ends `END OF VOL. II.` and printer’s imprint `BILLING AND SONS, PRINTERS, GUILDFORD, SURREY.`)
- `p1251`–`p1273`: publisher’s catalogue (`SAMUEL TINSLEY’S PUBLICATIONS`, July 1877, 24 pp., omitted from reading and drafting; `p1268` advertises *The Rector of Oxbury*)
- `p1274`: back cover
- `p1275`: colour card (`addToAccessFormats="false"`)

### Volume III (`p2000`–`p2273`, IA `hidden_leaves: [0, 273]`)
- `p2000`: colour card (`addToAccessFormats="false"`)
- `p2001`: front cover (blind-stamped, no readable title)
- `p2002`–`p2004`: blank endpapers/flyleaves
- `p2005`: title page (Vol. III; handwritten “Fisher” at top right; Samuel Tinsley emblem)
- `p2006`: blank verso of title page (IA digitization stamp) — skipped from drafting
- `p2007`: contents (`CONTENTS OF VOL. III.`, unnumbered `iii`)
- `p2008`: contents continuation (`iv`)
- `p2009`–`p2267`: body text, pp. 1–259 (Chapters I–XVIII; `p2267` ends `THE END.` and printer’s imprint `BILLING AND SONS, PRINTERS, GUILDFORD, SURREY.`)
- `p2268`–`p2271`: blank endpapers/flyleaves
- `p2272`: back cover
- `p2273`: colour card (`addToAccessFormats="false"`)

Scan check: all 21 contact sheets (`sheet-01.jpg`–`sheet-21.jpg`), full-leaf aspect/ink-extent scan across all 820 leaves, and 14 full-size leaves (`p0005`, `p0007`, `p0009`, `p0123`, `p0264`, `p1005`, `p1009`, `p1129`, `p1250`, `p2005`, `p2009`, `p2129`, `p2229`, `p2267`) inspected 2026-12-31. Problems: none. Every volume is complete and continuous with crisp Victorian printing.

## Observations & Typography
- No catchwords, no long `ſ` (1877 Victorian roman type).
- No body-text illustrations or plates; publisher’s circular monogram emblem (`MIND • IS • STRONGER • THAN • MATTER`, `ST`) appears on all three title pages (`images/emblem.jpg` cropped from Vol. I `p0005`).
- Front covers are blind-stamped with no readable title, so `images/cover.jpg` is cropped from the full-colour Vol. I title page (`p0005`, cropping out the top handwritten “Fisher” signature).
- Chapter openings use a small-caps opening word (`O<sc>xbury</sc>`, `W<sc>hile</sc>`, `O<sc>n</sc>`, `S<sc>heltered</sc>`, `M<sc>rs</sc>.`, etc.).
- Printer’s signatures appear at the foot of gathering leaves (`VOL. I.   I`, `8—2`, `VOL. II.   17`, `VOL. III.   33`, etc.) — to be omitted.
- Running heads give chapter title on recto (and book title *The Rector of Oxbury.* on verso) with thin rule below — to be omitted.
- Letters/correspondence, occasional dialect/colloquial speech (e.g. `nowt`, `mayhap`), and italics appear in body prose (e.g., *was* on Vol. I p. 256).
- Printer’s imprint `BILLING AND SONS, PRINTERS, GUILDFORD, SURREY.` at the foot of `p0264`, `p1250`, and `p2267`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-31 | Pro | 635 | 31 batches; 131 Vol. I pages recitation-blocked/unattempted |
| Draft (fallback) | 2026-12-31 | Tesseract + Pro | 131 | `OMP_THREAD_LIMIT=1` Tesseract + 6 Pro JSONL correction tasks; 0 skipped patches after `p0033` fix |
| Blank versos | 2026-12-31 | — | 3 | `p0006`, `p1006`, `p2006` written as `[[blank]]` |
| Second pass | 2026-12-31 | Flash | 769 | 31 batches; 11 corrections applied, 1 skipped (`p0244` fixed on scan crop) |
| Blind judge | 2026-12-31 | Pro | 6 | 6 spots on 6 pages (`{'verified': 5, 'draft': 1}`); `p2138` `platforn` confirmed on crop |
| Worddiff & preflight | 2026-12-31 | — | 769 | 0 dropped lines across Vols. I–III; 5 `[[corr]]`; `p1149` `commissioned`, `p0219` `married`, `p0095`/`p0165` `[[cont]]`, `p0111` roman `;`, `p0244` `<i>or out of it</i>.` fixed on scan crops |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-31 | `preflight PASS: rector-of-oxbury-baynard v1 — 0 to fix, 2 waived; to look at: hyphen-joins 9, folios 2, quote-balance 1, openings 2, accents 1, rare-forms 7, serial-commas 3, missing-stop 7, catchwords 1 — tools@fe8306472 2026-12-31` | — | Ready to publish; 121,677 words, 5 `[[corr]]`, 1 waived (`spacing` on `p1213` table ditto marks) |

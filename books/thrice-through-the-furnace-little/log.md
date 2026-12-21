# Thrice Through the Furnace — Sophia L. Little (1852)

IA: `thricethroughfur00littiala` (University of California Libraries; 208 leaves, 400 ppi, no scandata file; leaf filenames `p0001`–`p0204`, `p0206`–`p0209`).
Eligibility: checked 2026-12-21 (see `data/queue.json`): original English abolitionist novel by Sophia Louise Robbins Little (1799–1893), published 1852 (Pawtucket, R.I.: A. W. Pearce, Printer); no free digital reading edition and no post-1914 print edition.

## Status
Stage reached: Stage 5 preflight PASS | Next step: publish (`publish.py thrice-through-the-furnace-little`)

## Page map
- `p0001`: front cloth cover (black blind-stamped cloth with gilt title “THRICE THROUGH / THE FURNACE” and large white UC Southern Regional Library Facility barcode sticker in top-left corner) — omitted
- `p0002`–`p0006`: blank front endpapers/flyleaves (`p0002` with pencilled “1852”) — omitted
- `p0007`: title page (`THRICE THROUGH / THE FURNACE: / A TALE OF THE TIMES / OF THE / IRON HOOF. / [Daniel epigraph] / PAWTUCKET, R. I.: / A. W. PEARCE, PRINTER. / 1852.`) — unnumbered [1]; cropped for `images/cover.jpg` (600×1000, colour)
- `p0008`: copyright verso (`Entered according to Act of Congress, in the year 1852, by Mrs. SOPHIA L. LITTLE, In the Clerk’s office of the District Court of Rhode Island.`) — unnumbered [2], JSON only (`kind: "front", reading: false`)
- `p0009`–`p0010`: “TO THE READER.” (preface, unnumbered pp. [3]–[4]; `p0009` has library accession stamp “2090687” at bottom)
- `p0011`–`p0196`: novel text, Chapters I–XXX, pp. [5]–190 (`printed_page = leaf_num - 6`):
  - `p0011` Ch. I ([5]) · `p0016` Ch. II (10) · `p0018` Ch. III (12) · `p0027` Ch. IV (21) · `p0035` Ch. V (29) · `p0039` Ch. VI (33) · `p0042` Ch. VII (36) · `p0049` Ch. VIII (43) · `p0055` Ch. IX (49) · `p0062` Ch. X (56) · `p0068` Ch. XI (62) · `p0074` Ch. XII (68) · `p0080` Ch. XIII (74) · `p0084` Ch. XIV (78) · `p0091` Ch. XV (85) · `p0102` Ch. XVI (96) · `p0106` Ch. XVII (100) · `p0115` Ch. XVIII (109) · `p0120` Ch. XIX (114) · `p0126` Ch. XX (120) · `p0130` Ch. XXI (124) · `p0147` Ch. XXII (141) · `p0150` Ch. XXIII (144) · `p0155` Ch. XXIV (149) · `p0159` Ch. XXV (153) · `p0163` Ch. XXVI (157) · `p0168` Ch. XXVII (162) · `p0175` Ch. XXVIII (169) · `p0185` Ch. XXIX (179) · `p0191` Ch. XXX (185) · `p0196` end of novel (190: “Twice, thrice through the Furnace past, / Happy and free, and saved at last.”)
- `p0197`–`p0203`: blank rear endpapers (`p0203` has UC barcode sticker) — omitted
- `p0204`: back cloth cover — omitted
- `p0206`–`p0207`: colour target cards (`p0205` absent from IA archive) — omitted
- `p0208`–`p0209`: blank white sheets — omitted

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), 13 full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0011`, `p0035`, `p0061`, `p0084`, `p0115`, `p0137`, `p0162`, `p0185`, `p0196`), and a PIL pixel-extent height scan across all 208 prepared leaves checked 2026-12-21; problems: none. Printed page numbers run continuously [5]–190 with zero missing, duplicated, torn, clipped, or obscured leaves.

## Decisions
- `images/cover.jpg`: cropped from full-size colour title page `p0007` (600×1000 px) rather than front cloth cover `p0001`, because `p0001` carries a prominent white library barcode sticker across the upper-left corner of the embossed frame while `p0007` is clean and complete.
- No illustrations or pictorial ornaments in the volume (only standard printer’s swell/wavy rules on `p0007`–`p0009`).
- Transcribable leaf range: `7-196` (190 leaves -> 8 draft batches of 25 pages; 190/190 direct Pro, 0 recitation blocks).
- `keep_hyphens`: `["p0093"]` (`To-|morrow`, matching `to-morrow` elsewhere in the book).
- Scan-verified `[[corr]]` printer’s errors (14): `p0028` `monntains`→`mountains`, `p0062` `cf`→`of`, `p0072` `mnch`→`much`, `p0073` `the.`→`the`, `p0087` `wouuded`→`wounded`, `p0110` `yonng`→`young`, `p0115` `weded`→`wedded`, `p0138` `ehair`→`chair`, `p0142` `stiteh`→`stitch`, `p0144` `this.`→`this,`, `p0150` `Judus`→`Judas`, `p0164` `pertubation`→`perturbation`, `p0182` `danties`→`dainties`, `p0191` `wilingness`→`willingness`.
- Scan-verified non-errors kept as printed: `p0156` `once` & `declare` (heavy-ball-terminal `c` sort confirmed on 4× crops), `p0166` `haling` (Acts 8:3 quotation), `p0180` `sightly` (19c English), and the printer’s occasional irregular quotation marks (`p0083`, `p0086`, `p0168`, `p0187`, etc.).
- Markup fixes from scan crops: restored `M<sc>rs.</sc>` on `p0008`, removed spurious `<i>` from reader-underlined `and never will` on `p0183`, wrapped continued letter paragraph on `p0032` in `<blockquote>`, removed space after `[[fnref *]]` on `p0150`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-21 | book3 | p0001–p0209 | IA fetch, prep_pages (208 leaves, 48.5 MB), 6 contact sheets + 13 full-size leaves + PIL extent scan verified clean; Drive cache uploaded (7 parts, folder `10qaPFEjJZenheYJpZkd5ICsH-e3meKGn`); `cover.jpg` cropped from `p0007`; 8 draft batches (`7-196`) prepared |
| Stage 2 draft | 2026-12-21 | Gemini Pro | 190 | 190/190 direct Pro, 0 recitation blocks; 102 files normalized |
| Stage 3 verify & judge | 2026-12-21 | Gemini Flash + Pro | 190 | Flash applied 12 corrections (0 skipped); 7 spots on 6 pages judged by blind Pro (`verified`: 5, `draft`: 2); all 3 report items + 2 `[[cont]]` + 3 inline markup edits verified on crops |
| Stage 4–5 checks | 2026-12-21 | book3 + tools | 190 | All `misprints`, `rare-forms`, `lowercase-after-stop`, `verse-joins`, `hyphen-joins`, and sample `quote-balance` items verified on 2×–4× crops; 14 `[[corr]]` marked; `worddiff.py` `djvu=51467 ours=50868 flagged=0`; HTML rendered and checked |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: thrice-through-the-furnace-little v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 38, verse-joins 2, rare-forms 2 — tools@692ec0658 2026-12-21` | — | 32 reading divisions (Title Page, To the Reader, Chapters I–XXX), 49,018 reading words |

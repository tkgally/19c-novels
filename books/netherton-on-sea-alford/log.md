# Log: *Netherton-on-Sea: A Story* (`netherton-on-sea-alford`)

## Status

- **Stage:** 5 complete — ready to publish (`v1`, `2026-11-30`)
- **Preflight:** `preflight PASS: netherton-on-sea-alford v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, folios 2, quote-balance 5, contents 1, accents 5, rare-forms 7, serial-commas 3, missing-stop 6, catchwords 1 — tools@ed8db5c 2026-11-30` (`epubcheck`: 0 fatals / 0 errors / 0 warnings; LibreOffice ODT conversion OK)
- **Blind sampled audit (`audit_sample.py`, fresh Gemini Pro):** `30/30` (100% recall across 6 random pages `p0070`, `p1022`, `p1110`, `p1199`, fallback `p2156`, `p2192`; `0` candidates, `0` real errors)
- **Draft (Stage 2):** 631/631 leaves (`560` Gemini Pro direct + `71` `ocr_fallback.py` via `OMP_THREAD_LIMIT=1` Tesseract + Gemini Pro JSONL visual corrections with `0` skipped patches). Fallback pages: `p2008`, `p2070`–`p2089`, `p2098`, `p2100`–`p2114`, `p2145`, `p2148`–`p2164`, `p2170`, `p2175`–`p2189`.
- **Second pass & blind judge (Stage 3):** 631/631 leaves independently verified by Gemini Flash (`41` corrections applied, `0` skipped); blind Gemini Pro judge on `20` spots across `19` pages (`16` verified, `4` draft); full-volume word-stream diff against IA `_djvu.txt` confirmed `0` dropped lines across `88,453` words.
- **Scan-crop spot checks & corrections (Stage 4):** Stripped 12 partial decorative headpiece/tailpiece image tags and Vol. II–III monogram tags; cropped crisp Tinsley Brothers title-page emblem (`images/p0005-1.jpg`); fixed 5 unnumbered chapter-opening `[[page ?]]` headers (`p0023`, `p0064`, `p0078`, `p1051`, `p1146`); visually verified all judge spots, `quote-balance`, `rare-forms`, verse, and footnotes on scans, marking `12` unmistakable 1869 printer’s errors with `[[corr]]` (`p0033`, `p0034`, `p0049`, `p0141`, `p0143`, `p1090`, `p1095`, `p1168`, `p2111`, `p2121`, `p2135`, `p2212`) and keeping 3 compound page-break hyphens (`p2015`, `p2180`, `p2203`).
- **Started:** 2026-11-30
- **Source:** Three-volume first edition (London: Tinsley Brothers, 1869), University of Illinois Urbana-Champaign scans on Internet Archive:
  - Vol. I: `nethertononseast01alfo` (230 leaves, `p0000`–`p0229`, offset `0`)
  - Vol. II: `nethertononseast02alfo` (214 leaves, `p1000`–`p1213`, offset `1000`)
  - Vol. III: `nethertononseast03alfo` (230 leaves, `p2000`–`p2229`, offset `2000`)

## Completeness & Leaf Map (verified 2026-11-30)

All 17 contact sheets (`sheet-01.jpg`–`sheet-17.jpg`) and 100+ full-size leaves across all three volumes were visually inspected by three Gemini Pro subagents. Zero missing, duplicated, clipped, blurred, or rotated body leaves.

- **Volume I (`p0000`–`p0229`):**
  - `p0000`–`p0004`: scanner backing, blind-stamped front board (no printed title), Chapman & Hall Lever/Trollope ad endpapers, UIUC bookplate (`823 / Al25n / v.1`)
  - `p0005`: Title page (`NETHERTON-ON-SEA. / A Story. / IN THREE VOLUMES. / VOL. I. / LONDON: TINSLEY BROTHERS, 18 CATHERINE ST. STRAND. / [All rights reserved.]`; circular `TB` monogram)
  - `p0006`: Title page verso (imprint: `LONDON: ROBSON AND SONS, PRINTERS, PANCRAS ROAD, N.W.`)
  - `p0007`: `CONTENTS OF VOL. I.` (Ch. I–XI)
  - `p0008`: Blank verso of Contents
  - `p0009`–`p0220`: Body text, printed pp. `[1]`–`212` (`scan_index = printed_page + 8`), Ch. I–XI, ending `END OF VOL. I.` + printer colophon
  - `p0221`–`p0229`: blank verso, Dickens/Lever rear endpaper ads, back board with barcode, scanner backing/target
- **Volume II (`p1000`–`p1213`):**
  - `p1000`–`p1004`: scanner backing, blind-stamped front board, Lever/Trollope ad endpapers, UIUC bookplate (`v. 2`)
  - `p1005`: Title page (`VOL. II.`)
  - `p1006`: Title page verso (Robson & Sons imprint)
  - `p1007`: `CONTENTS OF VOL. II.` (Ch. I–XII)
  - `p1008`: Blank verso of Contents
  - `p1009`–`p1203`: Body text, printed pp. `[1]`–`195` (`scan_index = printed_page + 1008`), Ch. I–XII, ending `END OF VOL. II.` + printer colophon
  - `p1204`–`p1213`: blank verso, blank flyleaf, Dickens/Lever rear endpaper ads, back board, scanner backing/target
- **Volume III (`p2000`–`p2229`):**
  - `p2000`–`p2004`: scanner backing, blind-stamped front board, Lever/Trollope ad endpapers, UIUC bookplate (`v. 3`)
  - `p2005`: Title page (`VOL. III.`)
  - `p2006`: Title page verso (Robson & Sons imprint)
  - `p2007`: `CONTENTS OF VOL. III.` (Ch. I–XIII)
  - `p2008`: Blank verso of Contents
  - `p2009`–`p2220`: Body text, printed pp. `[1]`–`212` (`scan_index = printed_page + 2008`), Ch. I–XIII, ending `THE END.` + printer colophon
  - `p2221`–`p2229`: blank verso, Dickens/Lever rear endpaper ads, back board, scanner backing/target

- **Transcribed leaf ranges:** `p0005`–`p0220` (216 leaves), `p1005`–`p1203` (199 leaves), `p2005`–`p2220` (216 leaves) = **631 leaves** (628 printed leaves + 3 blank Contents versos `p0008`, `p1008`, `p2008`).
- **Cover:** Front board (`p0001`) has no printed title, so Volume I’s title page (`p0005`, full colour) is used for `images/cover.jpg`.
- **Special features noted:** Ornamental headpieces, drop caps, and tailpieces on chapter openings/closings (no narrative illustrations); 3 footnotes in Vol. III (`p2054`, `p2076`, `p2104`); short quoted verse excerpts (`p0074`, `p1063`, `p1064`, `p2053`, `p2055`); spaced Victorian punctuation (`;`, `:`, `?`, `!`); West Country dialect; Italian/French/Latin phrases; sterling currency (`l. s. d.`).

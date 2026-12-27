# Spectre Gold: A Romance of Klondyke — Headon Hill (1898)

IA: `spectregoldroman00hill` (Thomas Fisher Rare Book Library, University of Toronto; 356 leaves, 500 ppi).
Eligibility: re-checked 2026-12-26: original English novel published 1898 (London: Cassell and Company, Limited; 1 vol., Headon Hill [Francis Edward Grainger], 1857–1927). Complete 500 ppi scan with `_jp2.zip`. Not in PG, Standard Ebooks, Wikisource, Faded Page, or free reading sites. No post-1914 trade print edition. Publication before 1914 satisfies Rule 5.

## Status
Stage reached: preflight PASS — ready to publish | Next step: `integrator` runs `publish.py` and `carousel.py`

## Page map
- `p0000` colour card
- `p0001` front cover (cloth with small stamped vignette, no title text)
- `p0002` inside front cover / library bookplate
- `p0003`–`p0004` blank endpapers
- `p0005` half-title (`SPECTRE GOLD`)
- `p0006` `BY THE SAME AUTHOR.` (`BY A HAIR’S-BREADTH.`)
- `p0007` IA digitization card (hidden)
- `p0008` frontispiece plate (`images/p0008-1.jpg`, verso, facing title page; Fred Pegram)
- `p0009`–`p0010` blank tissue/flyleaves
- `p0011` title page (recto; used as `images/cover.jpg`)
- `p0012` blank verso of title page
- `p0013`–`p0014` Contents (Ch. I–XVI, pp. [v]–vi)
- `p0015` List of Illustrations (8 listed, p. [vii])
- `p0016` blank verso (p. [viii])
- `p0017`–`p0058` printed pp. [1]–42 (Ch. I p. 1, Ch. II p. 23)
- `p0059` plate facing p. 42 (`images/p0059-1.jpg`) · `p0060` blank verso
- `p0061`–`p0120` printed pp. 43–102 (Ch. III p. 50, Ch. IV p. 62, Ch. V p. 78)
- `p0121` plate facing p. 102 (`images/p0121-1.jpg`) · `p0122` blank verso
- `p0123`–`p0150` printed pp. 103–130 (Ch. VI p. 103, Ch. VII p. 119)
- `p0151` plate facing p. 130 (`images/p0151-1.jpg`, caption prints “shield” vs. List of Illustrations “screen”) · `p0152` blank verso
- `p0153`–`p0168` printed pp. 131–146 (Ch. VIII p. 132)
- `p0169` plate facing p. 147 (`images/p0169-1.jpg`) · `p0170` blank verso
- `p0171`–`p0176` printed pp. 147–152 (Ch. IX p. 151)
- `p0177` plate facing p. 153 (`images/p0177-1.jpg`) · `p0178` blank verso
- `p0179`–`p0268` printed pp. 153–242 (Ch. X p. 162, Ch. XI p. 183, Ch. XII p. 201, Ch. XIII p. 228)
- `p0269` plate facing p. 242 (`images/p0269-1.jpg`) · `p0270` blank verso
- `p0271`–`p0316` printed pp. 243–288 (Ch. XIV p. 251, Ch. XV p. 268, Ch. XVI p. 284)
- `p0317` plate facing p. 289 (`images/p0317-1.jpg`) · `p0318` blank verso
- `p0319`–`p0334` printed pp. 289–304 (ends `THE END.` + Cassell colophon)
- `p0335`–`p0353` publisher’s advertisements (“A Selected List of Cassell & Company’s Publications”, dated 6 G—3.98; 19 leaves, hidden)
- `p0354` back cover · `p0355` colour card

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), dimension outlier check (356 images, median 1108×1800, 0 outliers), and sample full-size leaves checked 2026-12-26. All 8 listed Fred Pegram plates are present and cropped cleanly (`images/p0008-1.jpg`…`images/p0317-1.jpg`); all text pages are present, sharp, and continuous.

## Decisions
- `images/cover.jpg` taken from the title page (`p0011`), because the cloth front cover (`p0001`) carries only a stamped vignette and no title text.
- Google Drive cache uploaded to subfolder `spectre-gold-hill` (`1UVfathzDSLJtBlsxtAUzQq-5CDSBsqcz`, 9 parts, 63.7 MB).
- `p0020`–`p0334` (301 pages) hit recitation blocks during direct Pro drafting; routed immediately to `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + Pro JSONL correction chunks, 0 skipped patches, 0 recitation blocks).
- Restored all 12 genuine italic spans falsely stripped by Flash (`p0008`, `p0037`, `p0044`×2, `p0055`, `p0073`, `p0130`, `p0131`, `p0132`, `p0151`, `p0167`, `p0248`) after verifying every one on the scan.
- Added 14 `[[corr]]` marks for unmistakable printer’s errors confirmed on scan crops (`p0036`, `p0087`, `p0097`, `p0135`×3, `p0141`, `p0142`, `p0165`, `p0182`, `p0186`, `p0250`, `p0285`, `p0303`).
- `keep_hyphens: ["p0141"]` (`fellow-feeling`).
- Removed drop-head title `SPECTRE GOLD.` on `p0017` above `# Chapter I.`.
- Fixed multi-page `<blockquote>` tags across `p0160`–`p0162` (Hank Devine’s letter).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-26 | `gemini-helium-medium` (Pro) | 17 | 10 front/Ch. I (`p0005`–`p0019`) + 7 interior plates (`p0059`…`p0317`); bailed at `p0020`/`p0035` on recitation blocks |
| Draft (fallback) | 2026-12-26 | Tesseract + `gemini-helium-medium` (Pro JSONL) | 301 | `p0020`–`p0334`, 13 chunks, 0 skipped patches, 0 blocks |
| Verify (2nd pass) | 2026-12-26 | `gemini-3.8-flash-tiered` (Flash) | 318 | 13 batches of 25 (strict 5-page groups), 40 patches (19 markup, 7 words, 14 punct), 0 skipped |
| Judge | 2026-12-26 | `gemini-helium-medium` (Pro, blind) | 20 (21 spots) | `{'draft': 15, 'verified': 6}`; all 12 Flash italic-removals checked on scan & reverted; zoomed crops checked for `p0036`, `p0097`, `p0135`, `p0165`, `p0184`, `p0186`, `p0190`, `p0254`, `p0285`, `p0303`, `p0309` |
| Worddiff | 2026-12-26 | `tools/worddiff.py` | 318 | `djvu=66396 ours=55906 flagged=14`; 0 dropped lines/sentences (flags are pencil marks, IA card, plate art, running heads, colophon, and 9,407 words of hidden Cassell ads) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-26 | `preflight PASS: spectre-gold-hill v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 4, accents 2, rare-forms 5 — tools@3efdf1a27 2026-12-27` | — | First publication (ready for `integrator`). |

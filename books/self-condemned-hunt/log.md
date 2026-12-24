# Self-Condemned: A Novel — Margaret Raine Hunt (1884)

IA: `selfcondemnednov00hunt` (Fisher - University of Toronto; 388 leaves; 360 ppi; `_jp2.zip`).
Eligibility: re-checked 2026-12-23:
- Rule 1 (IA scan): Complete 360 ppi University of Toronto Fisher Library scan (`selfcondemnednov00hunt_jp2.zip`, 388 leaves). Zero Delete leaves; strictly continuous printed pagination `pp. [1]–339` across `p0009`–`p0347` (offset 8) with zero gaps, duplicates, torn corners, or clipped text.
- Rule 2 (English novel 1700–1913): Original English novel by Margaret Raine Hunt (Mrs. Alfred W. Hunt, 1831–1912), first published in 3 vols. in 1883, here in the 1884 single-volume “New Edition” (London: Chatto and Windus).
- Rule 3 (no free digital reading edition): Checked Project Gutenberg, Standard Ebooks (hosts only her Grimm’s *Household Tales* translation), English Wikisource, Faded Page, Penn Online Books Page, A Celebration of Women Writers, and quoted-phrase Google searches (`"rapidly surrounded by collieries, and the fine country"`, `"search far away amid the blue haze for a group of chimneys"` — 0 hits).
- Rule 4 (no post-1914 print edition): Open Library (`OL7893928W`, `OL39440098W`) and Google searches show only the 1883–1884 Chatto and Windus editions.
- Rule 5 (public domain): Published 1884 (pre-1914); author died 1912 (> 70 years ago).

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, 0 to fix, 0 waived; ready to publish) | Next step: `@publisher` independent verification and publication.

## Page map
- `p0000`: colour card (`hidden_leaves: [0]`)
- `p0001`: front cover (yellowback illustrated boards: “Self-Condemned / By Mrs Alfred W. Hunt / Chatto & Windus, Piccadilly”; extracted as `images/cover.jpg`)
- `p0002`–`p0004`: inside front cover (Mellin’s Food ad with University of Toronto Library bookplate) and front commercial ads (Beecham’s Pills, Keating’s Powder, Rowlands’, Ewart’s, Edwards’) — omitted
- `p0005`–`p0006`: front publisher ads (Chatto & Windus “Cheap Editions of Popular Novels”) — omitted
- `p0007`: title page (`SELF-CONDEMNED / A NOVEL / BY / MRS. ALFRED W. HUNT / [publisher’s device ornament: images/p0007-1.jpg] / A NEW EDITION / LONDON / CHATTO AND WINDUS, PICCADILLY / 1884 / [All rights reserved]`)
- `p0008`: title-page verso — epigraph (“‘Our acts our angels are, or good or ill, / Our fatal shadows that walk by us still.’ Beaumont.”)
- `p0009`–`p0347`: novel body, printed `pp. [1]–339` (`printed_page = leaf - 8`), Chapter I (`p0009`) through Chapter XLI (`p0337`), ending cleanly on `p0347` (p. 339) with “THE END.” and “BILLING AND SONS, PRINTERS, GUILDFORD.”
- `p0348`: blank verso — omitted
- `p0349`–`p0350`: illustrated Eno’s Fruit Salt commercial advertisement — omitted
- `p0351`–`p0382`: 32-page Chatto & Windus publisher catalogue (`[March 1896.`, pp. [1]–32) — omitted
- `p0383`–`p0386`: back endpaper commercial advertisements (Birkbeck Bank, Lorimer’s, Jackson’s) and Pears’ Soap back cover — omitted
- `p0387`: colour card

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), 14 full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0040`, `p0085`, `p0130`, `p0175`, `p0220`, `p0265`, `p0310`, `p0347`, `p0348`, `p0351`), and full-volume pixel-extent height/width scan checked 2026-12-23; problems: none (median body leaf 1141×1800, 0 dimension anomalies, 0 clipped/torn leaves, continuous pagination pp. [1]–339).

## Decisions
- Transcribe `p0007`–`p0347` (341 leaves: title page, epigraph verso, and body pp. [1]–339; 42 reading divisions: Title Page + Chapters I–XLI; 168,923 words). Commercial advertisements (`p0002`–`p0006`, `p0349`–`p0350`, `p0383`–`p0386`) and the 32-page Chatto & Windus publisher catalogue (`p0351`–`p0382`, dated March 1896) are excluded from transcription and documented in `omitted_from_reading`.
- Use the illustrated yellowback front cover (`p0001`) for `images/cover.jpg` (`carousel.py` kind: `cover`).
- Crop the Chatto & Windus publisher’s device on `p0007` as `images/p0007-1.jpg` and register `"p0007-1"` in `ornaments` (verified `<figure class="ornament">` in rendered `01.html`).
- Removed drop-head running title `SELF-CONDEMNED.` above `# Chapter I.` and spurious italics on `R. B<sc>rowning</sc>.` on `p0009`.
- Fixed 2 false Flash unjudged edits on scans (`p0054` restored `[[cont]]`, `p0022` reverted bogus `<i>quite</i>`), and fixed misread `Katherine?”` → `Katherine?’` on `p0073` verified on zoomed crop.
- Marked 12 scan-confirmed printer’s errors with `[[corr]]`: `p0124` `I’ll`→`‘I’ll`, `p0141` `about`→`about.’`, `p0141` `m`→`my`, `p0141` `himse`→`himself`, `p0169` `Nice,`→`‘Nice,`, `p0171` `soothingly`→`soothingly.`, `p0171` `auswer`→`answer`, `p0182` `misdemeanonrs`→`misdemeanours`, `p0268` `say. don’t`→`say. I don’t`, `p0268` `m`→`my`, `p0284` `it?`→`it?”`, `p0301` `hookwink`→`hoodwink`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-23 | Gemini Pro | 14 | `p0007`, `p0008`, `p0010`, `p0011`, `p0032`–`p0041`; batches 1–6 hit consecutive recitation blocks and fast-bailed |
| Draft (`ocr_fallback.py`) | 2026-12-24 | Tesseract + Gemini Pro | 327 | `p0009`, `p0012`–`p0031`, `p0042`–`p0347` in 10 chunks (`task-01`–`task-10`); 0 skipped patches, 0 blocks; 341/341 complete & normalized (6 files changed) |
| Verify (second pass) | 2026-12-24 | Gemini Flash | 341 | 14 batches; 61 corrections applied, 0 skipped, 0 length outliers; all 8 unjudged `[[cont]]`/inline-markup edits checked on scans (reverted `p0054` `[[cont]]` removal & `p0022` `<i>quite</i>`) |
| Judge (blind A/B) | 2026-12-24 | Gemini Pro | 39 | 44 spots (41 verified, 3 draft; 41 high, 3 medium); all 6 `judge/report.txt` spots checked on scans/crops (`p0124` & `p0169` marked `[[corr]]` for printer-omitted opening single quotes) |
| Spot-reads, sweeps, `worddiff`, HTML preview | 2026-12-24 | Main + tools | 341 | 4-gram anchored full-volume `worddiff` vs IA `_djvu.txt` (58 chunks, min-net 3): 0 dropped lines/words; missing-stop, lone-letter, and 269-book corpus rare-word sweeps surfaced `p0141`, `p0171`, `p0182`, `p0268`, `p0301` printer’s errors (all confirmed on scans/crops); HTML preview (`index.html`, `01.html`, `02.html`, `42.html`) built and inspected |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | `preflight PASS: self-condemned-hunt v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, quote-balance 2, accents 1, rare-forms 2, serial-commas 2, catchwords 2 — tools@51fcbf398 2026-12-24` | — | First publication (`epubcheck` 0/0/0, LibreOffice ODT ok, 168,923 words, 42 reading divisions, 12 `[[corr]]`) |

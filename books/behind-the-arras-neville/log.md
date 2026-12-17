# Behind the Arras: A Novel — Constance Maude Neville (1877)

IA: `behindarrasnovel00nevirich` (University of California Libraries / Bancroft Library; 276 leaves, `p0001`–`p0272`, `p0274`–`p0277`).
Eligibility: checked 2026-12-16 (complete 500 ppi UC Libraries scan on IA; 1877 English novel published in San Francisco by A. L. Bancroft and Company; no free digital reading edition elsewhere; no post-1914 print edition; pre-1914 author).

## Status
Stage reached: Stage 4 complete (`preflight.py --skip-odt` 0 to fix / 0 waived, W3C `epubcheck` 0/0/0, `worddiff` 0 dropped lines/words) | Next step: Final `preflight.py` (with LibreOffice ODT check) and publication by coordinator.

## Page map
- `p0001`: library rebinding front cover (plain dark cloth)
- `p0002`: Bancroft Library bookplate
- `p0003`–`p0006`: blank endpapers
- `p0007`: original pictorial front paper wrapper (blue-on-buff drapery, "BEHIND The ARRAS. / By C. M. Neville", left edge trimmed in rebinding)
- `p0008`: verso of wrapper (Bancroft Library stamp)
- `p0009`: title page (`BEHIND THE ARRAS. / A Novel. / BY / CONSTANCE MAUDE NEVILLE. / [Hamlet epigraph] / SAN FRANCISCO: / A. L. BANCROFT AND COMPANY, / 721 MARKET STREET. / 1877.`)
- `p0010`: copyright notice (`Copyright, 1877, by CONSTANCE MAUDE NEVILLE.`) + pencil call number
- `p0011`: dedication (`TO THE MANY FRIENDS WHO HAVE ENCOURAGED ITS PUBLICATION, THIS BOOK IS GRATEFULLY INSCRIBED.`) + Bancroft Library stamp
- `p0012`: blank verso
- `p0013`: half-title (`BEHIND THE ARRAS.`)
- `p0014`: blank verso
- `p0015`–`p0084`: Book First, Chapters I–XV (printed pp. [7]–76; formula `printed = leaf - 8`)
- `p0085`–`p0211`: Book Second, Chapters I–XIX (printed pp. 77–203; `p0211` is naturally short end of Book Second)
- `p0212`–`p0259`: Book Third, Chapters I–VI (printed pp. 204–251; `p0259` ends cleanly with `"…had no unseen observer stood and listened thus— / BEHIND THE ARRAS?"`)
- `p0260`–`p0265`: blank leaves / back endpapers
- `p0266`: original pictorial back paper wrapper (blue-on-buff drapery, untrimmed `"BEHIND The ARRAS."`; extracted at full colour and cropped to `images/cover.jpg`, 578×1000)
- `p0267`–`p0271`: blank endpapers
- `p0272`: library rebinding back cover
- `p0274`–`p0277`: scanner targets / blank (`p0273` absent from archive numbering)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), dark-pixel vertical/horizontal extent check across all body leaves, and 15 full-size leaves (`p0007`, `p0009`, `p0010`, `p0011`, `p0013`, `p0015`, `p0052`, `p0085`, `p0125`, `p0169`, `p0211`, `p0212`, `p0258`, `p0259`, `p0266`) checked 2026-12-17; problems: none. Continuous printed pagination pp. [7]–251 with zero missing, duplicated, clipped, or obscured text leaves.

## Decisions
- Used the untrimmed pictorial back paper wrapper (`p0266`) as `images/cover.jpg` (578×1000, full colour) because the title `"BEHIND The ARRAS."` is completely intact and crisp, whereas the front wrapper (`p0007`) was trimmed along the left margin in library rebinding.
- No interior plates, illustrations, or tailpiece ornaments (only standard decorative drop-cap chapter initials).
- Book is structured into three printed Books (`# Book First.` on `p0015`, `# Book Second.` on `p0085`, `# Book Third.` on `p0212`), each restarting chapter numbering at `# Chapter I.` (40 chapters total: 15 + 19 + 6). Because the `# Book …` headings live in the page files, `"parts"` is omitted from `book.json` to avoid duplicate `part` divisions (47 divisions total: 45 reading + 2 JSON-only front divisions for Copyright `p0010` and Half-title `p0013`).
- Drive cache subfolder: `1Ty7to5qeq4KEqP0cuEnLJ5lYYV_GdT_x` (12 parts, 89.9 MB).
- Eighteen leaves (`p0016`–`p0033`) hit an automated recitation filter during direct drafting and were drafted via `tools/ocr_fallback.py` (Tesseract + Gemini Pro JSONL verification against scans), then verified in the standard Gemini Flash second pass.
- Stage 4 zoomed-crop verification:
  - Confirmed 2 unjudged Flash italic edits (`p0033` `<i>fété</i>-day`, `p0161` `<i>How could you</i>`) and judge decisions (`p0020` `single-handed`, `p0109` `aw’`, `p0037` `fété` vs `p0035` `fête` kept as printed).
  - Fixed `p0037` `ocupied` → `occupied` directly (crop showed `oc-cupied` across line break, not a printer’s error); fixed `--Hamlet:` → `—Hamlet:` on `p0009`; removed repeated drop-head title `BEHIND THE ARRAS.` on `p0015`; standardized 9 `<sc>` chapter openings (`p0059`, `p0065`, `p0069`, `p0074`, `p0082`, `p0137`, `p0143`, `p0149`, `p0157`) to FULL CAPITALS matching the printed drop-cap openings across all 40 chapters; added `keep_hyphens: ["p0145"]` (`Britannia-ware`).
  - Marked 21 confirmed printer’s errors with `[[corr printed|corrected]]`: `p0048` (`snch`→`such`), `p0049` (`Berkshire`→`“Berkshire`, `“`→``, `A`→`“A`), `p0061` (`follows.”`→`follows.`), `p0063` (`Ah,`→`“Ah,`), `p0083` (`knitting.”`→`knitting.`), `p0097` (`againt`→`against`), `p0118` (`effort.”`→`effort.`), `p0125` (`yonr`→`your`), `p0153` (`down.”`→`down.`), `p0156` (`auntie.’”`→`auntie.”`), `p0170` (`.`→`.”` after `Parchmente`), `p0173` (`glace`→`glance`), `p0198` (`Lane.`→`Lane.”`), `p0199` (`unintelligble`→`unintelligible`), `p0225` (`“‘si-lence!”`→`“si-lence!”`), `p0230` (`be`→`he`), `p0241` (`‘Good`→`“Good`), `p0247` (`hurridly`→`hurriedly`), `p0257` (`Oh,`→`“Oh,`).
  - `worddiff.py` against `_djvu.txt`: 0 dropped lines/words (`flagged=1` on `p0047` epigraph only because `_djvu.txt` OCR’d `bold` as `bol`; verified intact on scan).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Prep & Drive cache | 2026-12-17 | — | p0001–p0277 (276) | IA fetch, greyscale prep, 7 contact sheets, 12 zip parts uploaded to Drive (`1Ty7to5qeq4KEqP0cuEnLJ5lYYV_GdT_x`), `prepare-draft` for `p0009`–`p0259` (251 leaves, 11 batches) |
| Draft | 2026-12-17 | gemini-pro | p0009–p0259 (251) | 233 direct + 18 via `ocr_fallback.py` (`p0016`–`p0033`) |
| Verify & Judge | 2026-12-17 | gemini-flash / gemini-pro | p0009–p0259 (251) | 22 Flash edits applied (0 skipped); 18 spots judged on 17 pages |
| Stage 4 QA | 2026-12-17 | — | p0009–p0259 (251) | Zoomed crops checked, 21 `[[corr]]`, `worddiff` 0 drops, `preflight.py --skip-odt` 0 to fix / 0 waived, W3C `epubcheck` 0/0/0 |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

| 1 | 2026-12-17 | `preflight PASS: behind-the-arras-neville v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, joins 1, quote-balance 11, accents 1, misprints 2, rare-forms 15, serial-commas 1 — tools@3077137a2 2026-12-17` | corpus audit cadence | First publication (202nd novel). |

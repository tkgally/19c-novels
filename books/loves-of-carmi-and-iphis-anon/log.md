# The Loves of Carmi and Iphis — Anonymous (1762)

IA: `bim_eighteenth-century_the-loves-of-carmi-and-i_1762` (Internet Archive microfilm scan; 800 ppi; 146 leaves).
Eligibility: re-checked 2026-12-13 (vetted 2026-12-13 in `data/queue.json`, confirmed via Google Search): original English novel published anonymously in London in 1762 (Printed for J. Denham: and Sold by T. Field, Pater-noster Row, Cheapside; 1 vol.); complete readable IA scan (`_jp2.zip` present, 146 leaves); no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or elsewhere; no post-1914 print edition; published before 1914 (Rule 5 met).

## Status
Stage reached: Published v1 (2026-12-13) | Next step: none (periodic corpus quality audit in rotation)

## Page map
- `p0000`: Title page (unnumbered: *THE LOVES OF CARMI AND IPHIS; A NOVEL FOUNDED ON THE STORY OF JEPHTHA’s VOW.*, Shakespeare epigraph, London: Printed for J. Denham: and Sold by T. Field, M DCC LXII.)
- `p0001`: Blank verso of title page (pencil library mark `+65-1270` in top-left corner, show-through only)
- `p0002`: Book 1 opening, p. `[1]` (drop-head title `THE LOVES OF CARMI AND IPHIS.` omitted + `# Book 1.`, drop-initial full caps `CARMI`, signature `A`)
- `p0003`–`p0067`: Book 1 continued, pp. 2–66 (`p0067` ends *The End of the first BOOK.*)
- `p0068`: Book 2 opening, unnumbered p. `[67]` (drop-head title omitted + `# Book 2.`, drop-initial full caps `AGREEABLE`, signature `I2`)
- `p0069`–`p0118`: Book 2 continued, pp. 68–117 (`p0075`–`p0076` have a continued footnote on *The Death of Abel*; `p0118` ends *The End of the Second BOOK.*)
- `p0119`: Book 3 opening, unnumbered p. `[118]` (drop-head title omitted + `# Book 3.`, drop-initial full caps `JEPHTHA`)
- `p0120`–`p0144`: Book 3 continued, pp. 119–143 (`p0132`–`p0137` include verse choruses; `p0122`–`p0124` and `p0143`–`p0144` have running left-margin quotation marks removed per `notes/style.md`; `p0144` ends *FINIS.*)
- `p0145`: Unnumbered Errata leaf (`ERRATA.`, 23 printed errata entries; preserved in JSON only via `kind: "errata", reading: false`)

Scan check: all 4 contact sheets (`sheet-01.jpg`–`sheet-04.jpg`), a pixel-extent vertical-span scan across all 146 leaves (median 1652 px, zero anomalous truncated/torn leaves), `scandata.xml` pagination continuity (pp. [1]–143 with zero gaps or duplicates), and 16 full-size leaves (`p0000`, `p0001`, `p0002`, `p0022`, `p0046`, `p0067`, `p0068`, `p0075`, `p0076`, `p0096`, `p0118`, `p0119`, `p0131`, `p0132`, `p0144`, `p0145`) checked 2026-12-13; problems: none. Even the heaviest show-through leaves (`p0022`, `p0046`) are completely legible. No woodcut illustrations or ornaments.

## Decisions
- `images/cover.jpg` cropped from full-resolution title page (`p0000`, 596×1000, verified visually).
- Drive cache uploaded to subfolder `loves-of-carmi-and-iphis-anon` (`1jB17MRPxMaQ11ONUh8mHXuD39RB4kzrj`, 5 zip parts, 31.9 MB).
- 18th-century typography: long `ſ` transcribed as modern `s`; drop-head titles above Books 1–3, running heads, printer’s signatures, and repeated left-margin quotation marks (`p0122`–`p0124`, `p0143`–`p0144`) omitted; 18th-century spellings (`knowlege`, `landskip`, `chearful`, `injoy`, `hight`, `hightened`, `unsetled`, `regreted`, `ruffins`, `sensless`, `satisfie`, `sooth`, `exhilerating`, `Camus`, etc.) preserved as printed.
- Printed Errata leaf (`p0145`, 23 entries): inspected every target page on the scan; 11 entries had already been corrected in press in the scanned copy (`p. 1 l. 3 Reuben’s`, `p. 7 l. 6/10/20`, `p. 10 l. 2/5/7`, `p. 11 l. 11/12`, `p. 14 l. 12/24`, `p. 17 l. 17`), and the remaining 12 entries (including `p. [3]2 l. 24 secret -> secretly`, where the tens digit dropped out on the errata leaf, and `p. 58 l. 11 nor -> or`, where the errata leaf misprints `not` for `nor`) were applied via `[[corr]]`.
- Stage 4 magnified-crop verification (114+ magnified crops + 15 full-page inspections):
  - Checked all 4 unjudged Flash inline-markup edits (`review.py`): kept 1 (`p0092` `Who`), reverted 3 erroneous Flash italicizations (`p0075` `the`, `p0102` `different`, `p0132` `Israel`).
  - Checked all 48 `judge/report.txt` spots, all `preflight.py` observe lists (`accents 2`, `misprints 7`, `rare-forms 32`, `lowercase-after-stop 7`, `quote-balance 1`, `verse-joins 1`, `hyphen-joins 5`), `worddiff.py` against IA `_djvu.txt` (0 dropped lines or sentences), full `f↔s` rare-word & real-word sweep, and repeated-word/punctuation sweep.
  - Applied 17 direct scan-verified transcription fixes (including 3 long-`ſ` `f↔s` fixes: `p0041` `difcourse`→`discourse`, `p0061` `fake`→`sake`, `p0063` `fake`→`sake`; plus ink specks mistaken for accents/periods on `p0011`, `p0020`, `p0029`, `p0052`, `p0058`, `p0062` and broken-ink letters on `p0026`, `p0032`, `p0044`, `p0059`, `p0090`, `p0106`, `p0112`).
  - Marked 95 crop-verified printer’s errors (12 from the Errata leaf + 83 unmistakable compositor typos: turned letters `aud`/`coutinued`/`thonsand`/`sonls`/`yonr`, foul-case `eàsy`, repeated words `of of`/`him him`/`there there`, dropped letters `po p`/`s ell`/`gl am`/`she s`/`thin`/`evrlasting`/`pesence`/`hatre`/`greaness`/`wates`/`fne`/`feelin s`/`tre`/`fowing`/`’aughing`/`hear`, doubled/wrong punctuation `,,`/`,.`/`..`/`,;`/`.;`/`Summer,s`/missing closing `”` on `p0124`, etc.) via `[[corr printed|corrected]]`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (Fetch, scan check, Drive cache, cover) | 2026-12-13 | `gemini-4-neon-high` | 146 | 0 scan defects; Drive `1jB17MRPxMaQ11ONUh8mHXuD39RB4kzrj`; `images/cover.jpg` (596×1000) |
| Stage 2 (Draft) | 2026-12-13 | `gemini-4-neon-high` | 146 | 6 batches (`carmi-d01`–`carmi-d06`), 146/146 direct Pro, 0 recitation blocks; `normalize.py` (128 files) |
| Stage 3 (Second pass) | 2026-12-13 | `gemini-3.8-flash-tiered` | 146 | 6 batches (`carmi-v01`–`carmi-v06`, strict 5-page groups); 93 corrections applied, 0 skipped, 0 length outliers |
| Stage 3 (Blind judge) | 2026-12-13 | `gemini-4-neon-high` | 61 | 2 fresh blind judges (`carmi-j01`, `carmi-j02`), 87 spots: 40 draft / 45 verified / 2 neither |
| Stage 4 (Spot checks, Errata, `f↔s`, `worddiff`, preflight) | 2026-12-13 | `gemini-4-neon-high` | 146 | 114+ magnified crops; 3/4 unjudged Flash markup edits reverted; 17 transcription fixes; 95 `[[corr]]` markers; 25,003 words; `preflight.py --skip-epubcheck --skip-odt`: `0 to fix, 0 waived` (`tools@dce5528c1`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-13 | `preflight PASS: loves-of-carmi-and-iphis-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, verse-joins 1, rare-forms 8, serial-commas 4 — tools@9503669a2 2026-12-13` | Corpus audit rotation | First publication (151st novel); 146 transcribed leaves, 25,003 reading words, 95 `[[corr]]` marks (incl. 12 Errata entries), HTML preview & IA links visually verified |

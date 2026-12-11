# O’er Moor and Fen: A Novel — Charlotte Walsingham (1876)

IA: `oermoorfennovel00wals` (The Library of Congress, 300 ppi; 434 leaves).
Eligibility: re-checked 2026-12-11 via web search: only the 1876 first edition (Philadelphia: Claxton, Remsen & Haffelfinger, copyright 1875; stereotyped by J. Fagan & Son, printed by Selheimer & Moore) and 1970 Wright American Fiction microfilm; no free digital reading edition elsewhere; no post-1914 trade or scholarly print edition; published before 1914 (Rule 5 met). Queue-row checks of 2026-12-09 (PG `pg_catalog.csv`, Standard Ebooks, Wikisource, Faded Page, Celebration of Women Writers, Online Books Page, quoted-phrase Google search, Open Library) stand.

## Status
Stage reached: Stage 4 complete (2026-12-11) — all 420 leaves drafted (Pro), proofread (Flash), blind-judged (Pro, 11 spots), verified on magnified scan crops (3 unjudged Flash markup edits, 11 judge spots, all preflight observe items, and drafter notes), checked against IA `_djvu.txt` (`worddiff.py`, 0 dropped lines), and passing `preflight.py --skip-epubcheck --skip-odt` with 0 to fix / 0 waived. | Next step: Coordinator serialized full `preflight.py` (epubcheck + LibreOffice ODT), HTML visual inspection, and `publish.py`.

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: plain maroon library buckram front cover (unlettered; title page `p0009` used for `images/cover.jpg`)
- `p0002`–`p0006`: front pastedown and blank endpapers
- `p0007`: half-title `O’ER MOOR AND FEN.` [iii] (JSON only)
- `p0008`: blank verso [iv]
- `p0009`: title page [v] (`1876.`, with epigraph “O’er moor and fen, / O’er crag and torrent till / The night is gone.” and faint LC 1875 copyright stamp)
- `p0010`: copyright notice (`1875`), stereotyper device (`J. FAGAN & SON, STEREOTYPERS, PHILAD’A.`), and printer imprint (`Selheimer & Moore, Printers, 501 Chestnut Street.`) [vi] (JSON only)
- `p0011`–`p0014`: Contents, pp. vii–x (Book First–Book Fourth)
- `p0015`: `BOOK FIRST.` half-title, p. 11
- `p0016`: blank verso [12]
- `p0017`–`p0125`: Book First, Chapters I–XIII, pp. 13–121 (`p0017` has drop-title `O’ER MOOR AND FEN.` above `CHAPTER I.`)
- `p0126`: blank verso [122]
- `p0127`: `BOOK SECOND.` half-title, p. 123
- `p0128`: blank verso [124]
- `p0129`–`p0221`: Book Second, Chapters I–X, pp. 125–217
- `p0222`: blank verso [218]
- `p0223`: `BOOK THIRD.` half-title, p. 219
- `p0224`: blank verso [220]
- `p0225`–`p0327`: Book Third, Chapters I–XIII, pp. 221–323
- `p0328`: blank verso [324]
- `p0329`: `BOOK FOURTH.` half-title, p. 325
- `p0330`: blank verso [326]
- `p0331`–`p0426`: Book Fourth, Chapters I–XII, pp. 327–422 (ends `FINIS.`)
- `p0427`–`p0431`: blank rear endpapers/pastedown (note: `_scandata.xml` auto-extrapolated page numbers 423–427 onto these five blank leaves; the printed text ends cleanly on `p0426` = p. 422 `FINIS.`)
- `p0432`: rear cover (LC barcode)
- `p0433`: rear colour card (`hidden_leaves`)

Leaf = printed page + 4 throughout the body (`p0015` = p. 11 through `p0426` = p. 422).
Exact transcription range: `--pages p0007-p0426` (420 leaves; 17 draft batches of 25).
Hidden leaves: `[0, 433]`.
Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), full-volume pixel-extent width/height/bottom-ink scan across all 410 body leaves (`p0017`–`p0426`), and 14 full-size leaves (`p0007`, `p0009`, `p0010`, `p0011`, `p0014`, `p0015`, `p0017`, `p0127`, `p0223`, `p0225`, `p0329`, `p0375`, `p0419`, `p0426`, plus full-colour `p0001` and `p0009`) checked 2026-12-11; problems: none (clean 300 ppi LC scan, continuous pp. 13–422, zero missing, duplicated, torn, clipped, or obscured leaves; no internal illustrations or ornaments beyond standard rules).

## Decisions
- Front cover (`p0001`) is a plain unlettered library rebinding, so the title page (`p0009`) is cropped in colour to `images/cover.jpg`.
- The four printed part half-titles (`BOOK FIRST.`, `BOOK SECOND.`, `BOOK THIRD.`, `BOOK FOURTH.`) are configured as `kind: "part"` divisions in `book.json`, grouping the 48 chapters (53 reading divisions total including title page; 3 non-reading JSON-only divisions: half-title, copyright/imprint leaf, printed contents).
- Chapter openings use a drop initial followed by full capitals (`IT`, `THE`, `ROBERTA STEVENSON`), transcribed in full capitals (not `X<sc>…</sc>`) per `notes/lessons.md`. Five chapter openings with 2-line drop initials omit an opening quotation mark in print (`p0034` `ROY!”`, `p0158` `AH!`, `p0169` `LETTERS!`, `p0297` `I NEVER`, `p0331` `WHAT`); retained as printed.
- Drop-head title `O’ER MOOR AND FEN.` above `CHAPTER I.` on `p0017` omitted; LC copyright stamp and pencil marks on `p0009`–`p0010` omitted.
- All 3 unjudged Flash inline-markup edits (`p0090` `‘wife,’`, `p0097` `<i>Trifles</i>`, `p0174` `<i>Yours truly,</i>`) were refuted on magnified scan crops and reverted to the printed typography (`‘<i>wife</i>,’`, roman `Trifles`, roman `Yours truly,`).
- Two judge verdicts were overridden on magnified scan crops: `p0010` (`STEREOTYPERS, PHILAD’A.` is uniform capitals, not `<sc>`) and `p0281` (scan prints `portress`, not `fortress`); also `p0009` `AUTHOR OF “ANNETTE, OR THE CHRONICLES OF BELLEVUE.”` corrected from `<sc>` to uniform capitals, `p0114` restored omitted printed opening `“` (`[[cont]]“or deliberately`), `p0232` wrapped Eleanor’s continued letter in `<blockquote>…</blockquote>`, and `p0411` removed a paper fleck misread as a period (`sullenly,.` → `sullenly,`).
- Twenty-two unmistakable printer’s errors confirmed on magnified scan crops are marked `[[corr]]` across 17 leaves: `p0031` (`half-hour.’`→`half-hour.”`), `p0112` (`do.’`→`do.”`), `p0130` (`be’`→`be`), `p0136` (`It’s`→`“It’s`), `p0153` (`s berly`→`soberly`, `afternoon`→`afternoon.`, `d sguise`→`disguise`, `himself;,`→`himself;`), `p0166` (`burden?’`→`burden?”`), `p0184` (`murmurmed`→`murmured`), `p0302` (`well”`→`well.”`, `nd`→`and`), `p0350` (`punishment”`→`punishment.”`), `p0353` (`a’l`→`all`), `p0361` (`mad?’`→`mad?”`), `p0365` (`‘we`→`“we`), `p0378` (`grave?”`→`grave?`), `p0382` (`herself,”`→`herself,’`), `p0383` (`‘Man`→`“Man`), `p0418` (`‘I`→`“I`), `p0424` (`confusion`→`confusion.`, `pocket,,`→`pocket,`).
- One initial letter obscured by the inner gutter/paper edge on `p0405` (p. 401) is supplied from context as `[[supplied t]]han`.
- Retained as printed after crop checks: `p0125` `had became`, `p0375` `childrens’`, `p0299` `<i>chere oncle</i>`, `p0171` `<i>tables d’hotes</i>`, `p0321` Scots `wilfu`, `p0390` Irish `hurryin’`, `p0157` `droned`, and `p0104` post-verse dialogue continuations.
- All 25 page-break hyphen joins (including `p0234` `unfore-|seen`, `p0254` `un-|wisely`, `p0342` `school-|boy`) close cleanly to single words (`keep_hyphens` empty).
- Fixed character name in `book.json` summary (`Annida De Luce`, 261 occurrences vs. 0 `Armida`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep & scan check | 2026-12-11 | main (`stage1-ab`) | 434 leaves | All 11 contact sheets, pixel-extent scan, 14 full-size leaves clean; title page cropped for cover; Drive cached; 17 draft batches prepared (`p0007-p0426`) |
| Stage 2–3 draft, verify & judge | 2026-12-11 | Pro + Flash + Pro judge | 420 leaves | All 420 leaves drafted directly (0 fallback), Flash second pass, blind Pro judge (11 spots on 11 leaves: 7 draft / 4 verified) |
| Stage 4 crops, worddiff & preflight | 2026-12-11 | `stage4-walsingham` | 420 leaves | Checked all 3 unjudged Flash markup edits (all 3 reverted), all 11 judge spots (2 overridden on crops), 38+ magnified scan crops, front matter/parts/letters/verse/French/closing spot-reads, `worddiff.py` default & `--min-net 3` (0 dropped lines across 118,908 reading words); 22 `[[corr]]` + 1 `[[supplied]]`; `preflight.py --skip-epubcheck --skip-odt` 0 to fix / 0 waived |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-11 | `preflight PASS: oer-moor-and-fen-walsingham v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, quote-balance 7, verse-joins 2, accents 4, rare-forms 3, serial-commas 4, missing-stop 8 — tools@19f06a058 2026-12-11` | Corpus sampled audits (`data/audits.json`) | First publication (123rd novel); 118,908 reading words, 53 reading divisions, 22 crop-verified `[[corr]]` marks + 1 `[[supplied]]`, title-page `cover.jpg` + carousel (`title`) |


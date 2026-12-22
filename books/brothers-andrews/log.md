# The Brothers: A Novel, for Children — Eliza Andrews (1794)

IA: `brothersnovelfor00andriala` (University of California Libraries / UCLA; 204 leaves, numbered `p0001`–`p0205` with `p0201` absent in the IA JP2 archive).
Eligibility: re-checked 2026-12-22: original English novel published in 1794 (Henley: Printed and Sold by G. Norton; sold also by London booksellers). Complete, readable 600 ppi UCLA scan (`brothersnovelfor00andriala_jp2.zip`). No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or A Celebration of Women Writers; no post-1914 trade/scholarly print edition (only POD scan replicas). Published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 4 complete (preflight PASS, worddiff clean, HTML visually checked) | Next step: Publish (`@publisher`)

## Page map
- `p0001`: front cover board (unlettered dark binding)
- `p0002`: inside front cover (UCLA Children’s Book Collection bookplate and pencil notes)
- `p0003`–`p0006`: blank front flyleaves (`p0005` has handwritten ownership signature)
- `p0007`: Title page (p. [i]) — used for `images/cover.jpg`
- `p0008`: blank verso of title page (p. [ii])
- `p0009`: Dedication, “To the QUEEN.” (p. [iii])
- `p0010`: blank verso of dedication (p. [iv])
- `p0011`–`p0012`: “Address to Parents.” (pp. [v]–vi)
- `p0013`–`p0032`: Chapter I (“THE BROTHERS, &c.”, pp. [7]–26)
- `p0033`–`p0041`: Chapter II (pp. [27]–35)
- `p0042`–`p0063`: Chapter III (pp. [36]–57; `p0052` misnumbered `( 45 )` in print)
- `p0064`–`p0084`: Chapter IV (pp. [58]–78)
- `p0085`–`p0109`: Chapter V (pp. [79]–103)
- `p0110`–`p0125`: Chapter VI (pp. [104]–119)
- `p0126`–`p0133`: Chapter VII (pp. [120]–127)
- `p0134`–`p0142`: Chapter VIII (pp. [128]–136)
- `p0143`–`p0158`: Chapter IX (pp. [137]–152)
- `p0159`–`p0183`: Chapter X (pp. [153]–177)
- `p0184`–`p0194`: Chapter XI (pp. [178]–188, ending “THE END.”)
- `p0195`–`p0199`: blank rear endpapers
- `p0200`: back cover board
- `p0202`–`p0203`: colour target cards
- `p0204`–`p0205`: blank scanner frames

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`) and 14 full-size leaves (`p0007`, `p0009`, `p0011`, `p0013`, `p0033`, `p0051`, `p0085`, `p0099`, `p0110`, `p0134`, `p0143`, `p0159`, `p0184`, `p0194`) inspected 2026-12-22, plus dimension outlier scan across all 204 leaves (0 outliers); problems: none (light thin-paper show-through on several leaves, all text clearly legible; printed pagination continuous pp. [i]–vi, [7]–188 except duplicate folio 45 on `p0052`).

## Decisions
- Transcription range: `p0007`–`p0194` (188 leaves, including 2 blank versos `p0008` and `p0010`).
- Cover image: `p0007` (title page, since `p0001` is an unlettered binding board); carousel `--kind title`.
- Chapter openings use a 2-line drop initial followed by full capitals (`IN`, `MRS.`, `WE`, `IT`, `ABOUT`, `SEVERAL`, `EACH`, `TOO`) — transcribed in full capitals per `notes/lessons.md`.
- 1794 typography: long `ſ` → `s`, omit bottom-right catchwords and printer’s signatures; `f↔s` rare-word sweep confirmed 0 misreads.
- `keep_hyphens`: `["p0121", "p0137"]` (`ball-room`, `ill-judging`).
- `source.hidden_leaves`: `[0]` (archive starts at `p0001`, so `p0007` maps to IA `n6`).
- 17 confirmed printer’s errors marked with `[[corr]]` after magnified scan-crop verification (`p0053` `himlelf`→`himself`, `p0090`/`p0098`/`p0100` missing closing `”`, `p0112` `aud`→`and`, `p0116`/`p0132` missing sentence-end `.`, `p0118` `Psalm.`→`Psalm,`, `p0136` `manner.`→`manner,`, `p0139` `affecttion`→`affection`, `p0168` `i`→`in`, `p0171` `’`→`”`, `p0173` `againt`→`against`, `p0184` `evi!`→`evil`, `p0187` `recieved`→`received`, `p0194` `Qr`→`Or` and `ltonour`→`honour`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Drive cache | 2026-12-22 | — | 204 leaves | 6 zip parts (44.9 MB) uploaded to `19C Novels/brothers-andrews` (`1xHBhObFGydlhtjw7mlNTvQCP4lmlbgZk`) |
| Draft | 2026-12-22 | Gemini Pro (`gemini-4-neon-medium`) | 188/188 | 188 direct, 0 fallback/refused; `normalize.py` changed 17 files |
| Verify | 2026-12-22 | Gemini Flash (`gemini-3.8-flash-tiered`) | 188/188 | 33 edits applied (22 word, 9 punct, 2 markup), 0 skipped |
| Blind judge | 2026-12-22 | Gemini Pro (`gemini-4-neon-medium`) | 24 (31 spots) | 21 draft / 10 verified; 22 report items + all preflight observe items checked on zoomed scan crops |
| Worddiff | 2026-12-22 | — | 188 | 0 dropped lines/sentences (17 flagged items all DjVu show-through/bookplate noise) |
| Visual HTML | 2026-12-22 | — | `index`, `01`, `04`, `14` | Verified title page, headings, verse, `[[corr]]`, and IA leaf offsets; reading word count: 16,362 |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-22 | `preflight PASS: brothers-andrews v1 — 0 to fix, 0 waived; to look at: hyphen-joins 10, folios 1, verse-joins 3, serial-commas 2 — tools@ee904e7a7 2026-12-22` | — | 16,362 reading words, 17 `[[corr]]`, carousel `--kind title` |

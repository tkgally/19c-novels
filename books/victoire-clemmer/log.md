# Victoire: A Novel — Mary Clemmer (1864)

IA: `victoirenovel00clemiala` (University of California Libraries; 404 leaves: `p0001`–`p0400`, `p0402`–`p0405`; no `p0000` or `p0401` in IA JP2 archive).
Eligibility: checked 2026-12-16 (complete 400 ppi UC Libraries scan with `_jp2.zip`; original English novel published 1864 by Carleton, New York; no free digital reading edition elsewhere; no post-1914 trade/scholarly print edition; pre-1914 public domain rule met, author Mary Clemmer Ames 1839–1884).

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, 0 to fix, 0 waived) | Next step: Stage 5 (publish via `@coordinator`).

## Page map
- `p0001`: front cover / dark library binding (no readable title)
- `p0002`: front flyleaf with pencil writing
- `p0003`–`p0005`: blank front endpapers
- `p0006`: publisher’s advertisement facing title page (“IN PRESS. A New Novel By the Author of this Volume ENTITLED TASHLENE.”)
- `p0007`: title page (`VICTOIRE. / A Novel.` — Carleton, New York, 1864; Carleton publisher monogram cropped to `images/p0007-1.jpg`; pencil “Ames” and “INV. 1898.” library stamp omitted)
- `p0008`: copyright notice (Geo. W. Carleton, 1864) and printer imprint (R. Craighead, Caxton Building)
- `p0009`–`p0010`: printed `CONTENTS.` (pp. [iii]–iv)
- `p0011`–`p0396`: novel text, printed pp. [7]–392 (`leaf_num - 4 = printed_page`; continuous with zero gaps or duplicates, ending “THE END.” on `p0396` = p. 392; bottom line of `p0042` = p. 38 clipped at bottom edge of IA scan, marked `[[gap]]`)
- `p0397`: Carleton’s “NEW BOOKS” back advertisement (1 leaf)
- `p0398`–`p0400`: blank back endpapers
- `p0402`–`p0403`: colour cards
- `p0404`–`p0405`: blank leaves

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), 14 full-size leaves (`p0006`–`p0011`, `p0055`, `p0140`, `p0210`, `p0281`, `p0340`, `p0395`–`p0397`), and a row-based pixel-extent height scan across all 386 body leaves (`p0011`–`p0396`) checked 2026-12-17. During Stage 2 drafting, the final line of `p0042` (printed p. 38, end of “A Love Letter”) was found physically clipped off at the bottom edge of `victoirenovel00clemiala_0042.jp2`. IA and Google searches (`ia.py search`, `site:archive.org`) confirmed `victoirenovel00clemiala` is the only scan of *Victoire* (1864) on IA, so `[[gap]]` (`[…]`) is kept and documented in `notes_on_text`.

## Decisions
- `images/cover.jpg`: full colour title page (`p0007`, 628×1000 px), because `p0001` is a plain dark library binding with no readable title. Carousel recommendation: `--kind title`.
- `images/p0007-1.jpg`: Carleton publisher’s monogram device (222×151 px, greyscale), listed in `ornaments` in `book.json`. Monogram tag omitted from non-reading rear advertisement `p0397`.
- `p0011`: drop-head title `VICTOIRE.` above `# The Parting.` omitted.
- `keep_hyphens`: `["p0042", "p0180"]` (`longed-for`, `sugar-plums`).
- `p0042` (p. 38): clipped final line marked `[[gap]]` and documented in `notes_on_text`.
- Printed Contents (`p0010`) lists `Jealousy and Conquest, 364` while the body heading (`p0366`, p. 362) prints `# Jealousy—Conquest.`; both preserved as printed.
- All 8 `judge/report.txt` items, all 3 unjudged Flash edits (`p0154`, `p0170`, `p0198`), all 7 drafter-added `[[corr]]` markers, and all `preflight.py` `observe` items checked on zoomed scan crops:
  - Fixed transcription errors: `p0077` (`LORELEI.` → `L<sc>orelei.</sc>`), `p0274` (`day..` → `day.`), `p0337` (`step. and` → `step, and`), and removed two bogus drafter `[[corr]]`s (`p0070` broken `l` → `talked`, `p0079` speck next to semicolon → `Orsino;`).
  - Refined `p0064` to `[[corr ‘Oh!|“Oh!]]` (opening single quote closed by `”`).
  - Verified and marked 21 confirmed printer’s errors (`[[corr]]`): `p0013` (`Frederick,”`→`Frederick,`), `p0033` (`comforter?`→`comforter?”`, `fnture`→`future`), `p0038` (`ones?`→`ones?”`, `downand`→`down and`), `p0061` (`object.`→`object.”`), `p0064` (`‘Oh!`→`“Oh!`), `p0067` (`warm`→`warm.`), `p0070` (`check`→`cheek`), `p0077` (`Henirich`→`Heinrich`), `p0121` (`conceivd`→`conceived`), `p0130` (`yès`→`yes`), `p0164` (`hnman`→`human`), `p0170` (`snfficient`→`sufficient`), `p0171` (`couse`→`course`), `p0181` (`’em.’`→`’em.’”`), `p0213` (`aud`→`and`), `p0235` (`fragance`→`fragrance`), `p0236` (`happy.”`→`happy.`), `p0239` (`“I`→`I`), `p0299` (`ànd`→`and`).
- Full-volume `worddiff.py` against `victoirenovel00clemiala_djvu.txt`: 29 flagged items, all 29 are long running headers (6–8 words); 0 dropped lines or sentences.
- Rendered HTML preview (`index.html`, `01.html`, `02.html`, `07.html`) inspected and verified.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, check, Drive cache, cover, prepare-draft) | 2026-12-17 | book1 | 6–397 | 404 leaves cached in Drive (`1vaLcmzcCHDWce3WxDDeDPL2OSCmMnM4Z`); 16 draft batches prepared |
| Stage 2 (draft) | 2026-12-18 | gemini-pro | 6–397 | 392 pages drafted across 16 batches, normalized |
| Stage 3 (verify + blind judge) | 2026-12-18 | gemini-flash / gemini-pro | 6–397 | 22 judged spots (15 verified, 7 draft); 3 unjudged Flash edits |
| Stage 4 (spot-reads, crops, worddiff, preflight) | 2026-12-18 | book1 | 6–397 | 168,249 reading words; 37 reading divisions (title page + 36 chapters); 21 `[[corr]]`; `worddiff` 0 real drops; `preflight` PASS |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-17 | `preflight PASS: victoire-clemmer v1 — 0 to fix, 0 waived; to look at: hyphen-joins 1, quote-balance 5, contents 1, accents 6, rare-forms 33, serial-commas 1, missing-stop 5 — tools@2262c4d5f 2026-12-18` | pending | First publication (ready for Stage 5) |

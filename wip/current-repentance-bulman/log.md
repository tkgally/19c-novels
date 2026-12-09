# Current Repentance: A Novel — Albert Bulman (1886)

IA: `currentrepentanc00bulm` (Fisher - University of Toronto; 394 leaves, 360 ppi; London: John & Robert Maxwell, [1886], 1-vol. cheap yellowback edition; first published 1885 in 3 vols.).
Eligibility: checked 2026-12-08 (queue): complete 360 ppi Thomas Fisher scan with `_jp2.zip`, `_scandata.xml`, and `_djvu.txt`; original English novel (1886, first ed. 1885; title page confirmed to print “By ALBERT BULMAN” despite IA metadata “Bulman, Alfred”); no free digital reading edition elsewhere; no post-1914 print edition; published before 1914.

## Status
Stage reached: Stage 1 complete (fetched, verified, cached in Google Drive, crops created, initial `book.json` and `log.md` written, 16 draft batches prepared) | Next step: Stage 2 Pro drafting (`wip/current-repentance-bulman/draft/batches/batch-01.md`–`batch-16.md`).

## Page map
`p0000` colour card (`hidden_leaves: [0, 393]`) · `p0001` pictorial yellowback front cover (`PRICE TWO SHILLINGS / CURRENT REPENTANCE / LONDON: J. & R. MAXWELL.`, cropped as `images/cover.jpg`) · `p0002` University of Toronto Library bookplate (inside cover) · `p0003`–`p0004` blank front flyleaf · `p0005` title page (`CURRENT REPENTANCE / A Novel / By ALBERT BULMAN`, Shakespeare epigraph, John & Robert Maxwell `JRM` / `I AM READY.` medallion cropped as `images/p0005-1.jpg`, London: John & Robert Maxwell; prints `ST. BRIDE STEET` [sic]) · `p0006` blank title-page verso · `p0007`–`p0008` `CONTENTS.` (Ch. I–XXIII, pp. 1–358) · `p0009`–`p0388` body text pp. `1`–`380` (Ch. I `p0009`, II `p0022`, III `p0037`, IV `p0050`, V `p0065`, VI `p0076`, VII `p0088`, VIII `p0101`, IX `p0119`, X `p0140`, XI `p0164`, XII `p0182`, XIII `p0201`, XIV `p0219`, XV `p0240`, XVI `p0262`, XVII `p0278`, XVIII `p0298`, XIX `p0309`, XX `p0323`, XXI `p0338`, XXII `p0353`, XXIII `p0366`, ending `THE END.` on `p0388` [p. 380], with handwritten pencil date `Stirling, January 1894—` at bottom ignored) · `p0389`–`p0391` blank rear flyleaves (auto-numbered 381–383 in IA scandata, excluded) · `p0392` outer rear yellowback cover board (John & Robert Maxwell advertisement for “Cheap Uniform Edition of Novels by ‘Rita’”; outer board, excluded) · `p0393` colour card (`hidden_leaves: [0, 393]`).

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), 25 full-size leaves (`p0001`, `p0003`–`p0009`, `p0022`, `p0062`–`p0063`, `p0066`, `p0076`–`p0077`, `p0140`, `p0201`, `p0220`, `p0262`, `p0300`, `p0366`, `p0388`–`p0392`), `_scandata.xml`, pixel-extent/bounding-box height & corner check across all 380 body leaves (`p0009`–`p0388`), and `_djvu.txt` duplicate check run 2026-12-09; problems: none (0 missing, 0 duplicated, 0 `Delete` leaves, 0 torn corners, 0 short/clipped pages; all 23 chapters match `CONTENTS.` at exact offset `leaf = printed_page + 8`).

## Decisions
- Pictorial yellowback front cover `p0001` used for `images/cover.jpg` (644×1000 px, colour).
- Title-page John & Robert Maxwell `JRM` / `I AM READY.` medallion on `p0005` cropped as `images/p0005-1.jpg` (401×397 px, greyscale, listed in `book.json` `"ornaments"`). No other illustrations or pictorial ornaments in the volume.
- Transcribe `p0005`–`p0388` (384 leaves, including blank title verso `p0006`, Contents `p0007`–`p0008`, and body pp. `1`–`380`). Outer cover boards (`p0001`, `p0392`), bookplate (`p0002`), blank flyleaves (`p0003`–`p0004`, `p0389`–`p0391`), and colour cards (`p0000`, `p0393`) are excluded.
- Typographical features noted for transcription/verification:
  - Most chapters begin mid-page below a short horizontal rule (not on a new page), with uppercase subtitles (convert to title case per style rules) and occasional verse epigraphs.
  - Chapter openings use a full capital followed by small capitals for the opening word (e.g. `M<sc>ANY</sc>`, `O<sc>NE</sc>`, `E<sc>ARLY</sc>`, `W<sc>E</sc>`).
  - Double quotation marks (`“…”`) with nested single quotes (`‘…’`), spaced semicolons/colons/exclamation/question marks in print (normalized by `normalize.py`), printer’s signatures at the bottom of gatherings (e.g. `B` on `p0009`, `O` on `p0201`, to be omitted), and accented Anglo-Indian/French words (`Béshuckabad`, `Dilawár`, `Gúl`, `machâm`, `éclaircissement`, `tête-à-tête`).
  - Minor printed misprints already spotted during scan check (to confirm & mark `[[corr]]` in Stage 4): `ST. BRIDE STEET` (`p0005`), `ust` for `just` (`p0062`), `compaions` (`p0388`), plus light paper damage over `te` in `immediately` (`p0388`) and reader’s pencil inscription `Stirling, January 1894—` at bottom of `p0388` (omit).
- Google Drive cache: 14 zip parts (`pages-001.zip`–`pages-014.zip`, 395 files incl. `leaves.json`) uploaded to per-book subfolder `1sB3AOsg-u9lzqhSy5_eGF91mVNeq3lVk`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (scan check & prep) | 2026-12-09 | Gemini Pro | 394 leaves (10 sheets + 25 full + bbox scan) | 0 defects; cached in Drive (`1sB3AOsg-u9lzqhSy5_eGF91mVNeq3lVk`, 14 parts); `p0005`–`p0388` (384 leaves) prepared in 16 draft batches |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

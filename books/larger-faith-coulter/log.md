# The Larger Faith: A Novel — James W. Coulter (1898)

IA: `largerfaithnovel00coul` (The Library of Congress; 298 leaves, 300 ppi).
Eligibility: re-checked 2026-12-13: complete 300 ppi Library of Congress scan on IA (`_jp2.zip` present, 112.7 MB; 298 leaves; continuous printed pagination pp. `[11]`–`285` ending `THE END.`, zero scandata gaps, zero internal Delete leaves); original English novel published 1898 (Chicago: Charles H. Kerr & Company, 56 Fifth Avenue; Copyright 1898 by James W. Coulter; 1 vol., first edition); no free digital reading edition elsewhere; no post-1914 non-POD print edition; published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 4 complete (preflight --skip-epubcheck --skip-odt: 0 to fix, 0 waived; worddiff: 0 dropped words) | Next step: Ready for coordinator final preflight + HTML check + publish

## Page map
- `p0000` colour card (`hidden_leaves`, omitted)
- `p0001` gilt-stamped cloth front cover (`The Larger Faith / JAMES W. COULTER`, source for `images/cover.jpg`, omitted from transcription)
- `p0002`–`p0006` front pastedown with LC copyright bookplate (`p0002`) and blank front endpapers/flyleaves (`p0003`–`p0006`, omitted)
- `p0007`–`p0008` Half-title (`THE LARGER FAITH`, `reading: false`) and blank verso
- `p0009`–`p0010` Title page (`CHICAGO / CHARLES H. KERR & COMPANY / 56 FIFTH AVENUE`) and Copyright verso (`Copyright 1898 / By JAMES W. COULTER`; omit LC rubber stamps and handwritten call numbers/accession marks)
- `p0011`–`p0012` Dedication (`TO MY WIFE`, italic capitals) and blank verso
- `p0013`–`p0014` Printed Contents (Chapters I–XXV, pp. 11–280) and blank verso
- `p0015`–`p0289` Body text, Chapters I–XXV, printed pp. `[11]`–`285`, ending `THE END.` on `p0289`:
  - Ch. I (`p0015`, p. `[11]`): Dick (has drop-head `THE LARGER FAITH.` — omit)
  - Ch. II (`p0022`, p. `[18]`): Young
  - Ch. III (`p0028`, p. `[24]`): Bob Thompson
  - Ch. IV (`p0039`, p. `[35]`): Some Western Views
  - Ch. V (`p0050`, p. `[46]`): Darrell
  - Ch. VI (`p0063`, p. `[59]`): Whitefoot
  - Ch. VII (`p0074`, p. `[70]`): Ned Long
  - Ch. VIII (`p0094`, p. `[90]`): David Winter
  - Ch. IX (`p0109`, p. `[105]`): The Bishop
  - Ch. X (`p0119`, p. `[115]`): John Doe
  - Ch. XI (`p0131`, p. `[127]`): Two Letters
  - Ch. XII (`p0140`, p. `[136]`): Dick Briggs
  - Ch. XIII (`p0150`, p. `[146]`): Frank Horton
  - Ch. XIV (`p0161`, p. `[157]`): Making Progress
  - Ch. XV (`p0171`, p. `[167]`): Corinne Roberts
  - Ch. XVI (`p0179`, p. `[175]`): The Tramp
  - Ch. XVII (`p0188`, p. `[184]`): No. 3708
  - Ch. XVIII (`p0198`, p. `[194]`): The Larger Faith
  - Ch. XIX (`p0209`, p. `[205]`): Maude
  - Ch. XX (`p0219`, p. `[215]`): The Heretic
  - Ch. XXI (`p0239`, p. `[235]`): A Discovery
  - Ch. XXII (`p0248`, p. `[244]`): United
  - Ch. XXIII (`p0260`, p. `[256]`): The Ranchman
  - Ch. XXIV (`p0275`, p. `[271]`): Old Friends Meet
  - Ch. XXV (`p0284`, p. `[280]`): The Fall of the Curtain (ends `p0289`, p. `285`, `THE END.`)
- `p0290`–`p0295` blank rear flyleaves/endpapers (`p0294` has faint LC date stamp only, omitted)
- `p0296` rear cloth cover with LC barcode (omitted)
- `p0297` colour card (`hidden_leaves`, omitted)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), full pixel-extent bounding-box height scan across all 275 body leaves (all 225 non-start/non-end leaves `bot >= 0.824`, all 25 chapter openings `bot >= 0.844`, zero torn corners or clipped lines), and 21 full-size leaves (`p0001`, `p0007`, `p0009`, `p0010`, `p0011`, `p0013`, `p0015`, `p0049`, `p0072`, `p0131`, `p0156`, `p0190`, `p0198`, `p0212`, `p0213`, `p0230`, `p0231`, `p0254`, `p0265`, `p0284`, `p0289`) checked 2026-12-13; problems: none.

## Decisions
- `images/cover.jpg` (`644 × 1000` px) cropped from full-size colour front cloth cover `p0001` (clearly readable gilt title and author name). Visually verified.
- No illustrations or decorative ornaments in the volume (title page has only a plain short rule).
- Title page lists Chicago: Charles H. Kerr & Company, 56 Fifth Avenue (no H. S. Winans on title page or copyright verso).
- Notable typography/structure features for drafters:
  - Drop-head `THE LARGER FAITH.` above `CHAPTER I.` on `p0015` (omit).
  - Plain regular-capital opening paragraphs on chapter starts (no drop caps or small-cap opening words).
  - Quoted letters and telegrams use small-cap salutations/addresses (`“<sc>My Dear Sir:</sc>”`, `“<sc>To Edward Long, Tres Piedras, New Mexico:</sc>”`) and signatures (`<sc>Frank Horton.</sc>`), plus concealed place-name em-dashes (`C——`, `E——`).
  - Quoted verse stanzas inside dialogue (e.g. `p0049`, `p0230`, `p0265`) use nested `“ ‘…’ ”` and asterisk omission rows (`* * * * * * *`).
  - Copyright verso (`p0010`) has Library of Congress stamps and handwritten accession/call numbers to omit; keep only printed `Copyright 1898 / By JAMES W. COULTER`.
  - Western/cowboy dialect in dialogue (`’nd`, `tradin’`, `cow-boys`, etc.) — preserve verbatim.
- Cached working pages (8 zip parts, 60.6 MB) in Google Drive folder `larger-faith-coulter` (`169EZBCy1e1bwZ8yV1GyMj6EiVGUmNGUX`).
- Recitation filter fallback: direct Pro drafting drafted 12 leaves (`p0007`–`p0014`, `p0032`–`p0035`) before hitting recitation blocks on body text; all 271 remaining leaves (`p0015`–`p0031`, `p0036`–`p0289`) were drafted via `tools/ocr_fallback.py` (local `tesseract` OCR + 9 parallel Gemini Pro JSONL correction batches against the scans, `0` skipped patches) and recorded in `draft/fallback.json`.
- Stage 3–4 magnified 3× scan-crop checks & `[[corr]]` (4 confirmed printer’s errors, 0 waivers):
  - `p0030` (p. 26): `[[corr time.”|time,”]]` before lowercase `said` (confirmed crisp period sort on 3× full scan).
  - `p0079` (p. 75): judge spot `afraid to die; and` confirmed clear semicolon `;` on 3× full scan (kept unmarked).
  - `p0090` (p. 86): judge spot `[[corr lcnely|lonely]]` confirmed unmistakable wrong-sort `c` on 3× full scan.
  - `p0279` (p. 275): `[[corr self-defense.|self-defense,]]` before lowercase `and` (confirmed crisp period sort on 3× full scan).
  - `p0283` (p. 279): `[[corr Infinite.|Infinite.”]]` (confirmed missing closing quotation mark at end of Gazette reply on 3× full scan).
  - `p0289` (p. 285): wrapped Frank Horton’s closing telegram in `<blockquote>…</blockquote>` matching Corinne’s telegram on `p0257` (p. 253); `p0139` (p. 135) keeps Flash’s scan-faithful line break for `Yours very truly,` ahead of `[[right]] W<sc>m</sc>. Y<sc>oung</sc>.”`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-13 | Gemini Pro + `ocr_fallback.py` | 283 (`p0007`–`p0289`) | 12 Pro direct (`p0007`–`p0014`, `p0032`–`p0035`) + 271 `ocr_fallback.py` (`p0015`–`p0031`, `p0036`–`p0289`, 9 Pro batches `fb-01`–`fb-09`, `0` skipped patches); `check-draft` 283/283 complete; `normalize.py` changed 3 files |
| Second pass | 2026-12-13 | Gemini Flash | 283 | 3 corrections applied (`p0079`, `p0090`, `p0139`), 0 skipped, 0 length outliers, 0 `[[cont]]` changes, 0 inline-markup edits; `p0139` layout edit verified on scan |
| Blind judge | 2026-12-13 | Gemini Pro | 2 (2 spots) | `verified: 1` (`p0079` `die; and`), `draft: 1` (`p0090` `lcnely`) — both confirmed on 3× full-scan crops |
| Stage 4 checks | 2026-12-13 | Worker + tools | 283 | `worddiff.py`: 64,598 words ours vs 66,784 `_djvu.txt`, 8 flagged (all LC stamps/Contents leader dots/rear flyleaf noise), **0 dropped words**; 4 `[[corr]]` confirmed on 3× full crops (`p0030`, `p0090`, `p0279`, `p0283`); title page, copyright, Dedication, Contents, all 25 chapter openings, letters/telegrams, asterisk rows, and all 9 `<verse>` blocks spot-read; `preflight.py --skip-epubcheck --skip-odt`: `0 to fix, 0 waived` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-13 | `preflight PASS: larger-faith-coulter v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, quote-balance 3, rare-forms 5, serial-commas 1, missing-stop 2 — tools@510a0428e 2026-12-13` | periodic corpus audit | First publication (147th novel); 64,598 words, 271 fallback pages (0 skipped), 4 `[[corr]]`, carousel cover added, HTML preview verified |

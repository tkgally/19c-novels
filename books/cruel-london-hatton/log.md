# Cruel London: A Novel — Joseph Hatton (1883)

IA: `cruellondonnovel00hatt` (The Library of Congress; 414 leaves, 300 ppi).
Eligibility: re-checked 2026-12-27 (vetted 2026-12-26 in `data/queue.json`): original English novel first published in 1878 (London: Chapman & Hall, 3 vols.), here in the 1883 single-volume American edition (New York: John W. Lovell Company, Lovell’s Library Vol. 3, No. 137; Joseph Hatton, 1841–1907). Complete 300 ppi Library of Congress scan with `_jp2.zip` and zero missing/damaged text leaves; no free digital reading edition elsewhere; no post-1914 non-POD print edition; pre-1914 publication satisfies Rule 5.

## Status
Stage reached: Published v1 (book #329) | Next step: complete

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (plain Library of Congress buckram rebinding, call-number sticker `PZ 3 / H289Cr`, no title)
- `p0002`–`p0012`: LC patterned endpapers, marbled flyleaf, blank binder flyleaves (omitted)
- `p0013`–`p0016`: original bound-in Lovell’s Library front paper wrapper (`p0013` clipped on left edge `o. 137.` and stamped by LC; `p0014` inside-cover ad *The Right and Wrong Uses of the Bible*; `p0015`–`p0016` 3-column Lovell’s Library Catalogue) — omitted
- `p0017`: title page (`CRUEL LONDON. / A Novel. / BY JOSEPH HATTON, ... NEW YORK: JOHN W. LOVELL COMPANY, 14 AND 16 VESEY STREET.`) — full-colour extract cropped for `images/cover.jpg` (`641×1000`, recommended carousel `--kind title`)
- `p0018`: blank verso of title page
- `p0019`: `PRESS OPINIONS.` (`CRUEL LONDON.`) + `NOTICE.` (dramatization notice by the Author) — transcribed as `front`, `reading: false`
- `p0020`: dedication (`To / MY BEST AND OLDEST FRIEND, / L. H.`) — `kind: "dedication"`
- `p0021`–`p0398`: novel text, continuous printed pages `[1]`–`378` (378 leaves, Books I–IX, ending `THE END` on `p0398` / p. 378; no interior illustrations or ornaments):
  - Book I: `p0021` (p. `[1]`) – `p0064` (p. 44, upper half)
  - Book II: `p0064` (p. 44, mid-page `BOOK II` / `CHAPTER II.` [printer's misprint for `CHAPTER I.`, followed by `CHAPTER II.` on `p0070`]) – `p0116` (p. 96, upper part)
  - Book III: `p0116` (p. 96, mid-page `BOOK III.` / `CHAPTER I.`) – `p0140` (p. 120)
  - Book IV: `p0141` (p. 121, `BOOK IV.` / `CHAPTER I.`) – `p0174` (p. 154, short ending page)
  - Book V: `p0175` (p. 155, `BOOK V.` / `CHAPTER I.`) – `p0233` (p. 213)
  - Book VI: `p0234` (p. 214, `BOOK VI.` / `CHAPTER I.`) – `p0288` (p. 268, upper half)
  - Book VII: `p0288` (p. 268, mid-page `CHAPTER I. / TRAVELLERS FROM FAR AND NEAR.` — compositor omitted `BOOK VII.` heading; supplied structurally via `book.json` `parts`) – `p0309` (p. 289, upper half)
  - Book VIII: `p0309` (p. 289, mid-page `BOOK VIII.` / `CHAPTER I.`) – `p0359` (p. 339, upper part)
  - Book IX: `p0359` (p. 339, mid-page `BOOK IX.` / `CHAPER I.` [printer's misprint for `CHAPTER I.`]) – `p0398` (p. 378, `THE END`)
- `p0399`–`p0400`: original bound-in Lovell’s Library back paper wrapper (`p0399` inside ad *Woman’s Place To-day*; `p0400` outside ad *Brain and Nerve Food / Vitalized Phos-phites*) — omitted
- `p0401`–`p0411`: blank binder flyleaves, marbled leaf, LC patterned endpapers (omitted)
- `p0412`: plain LC back cover with barcode (omitted)
- `p0413`: colour card (`hidden_leaves`)

Transcription range: `p0017`–`p0398` (382 leaves: 381 printed + 1 blank verso `p0018`; 57 total divisions / 56 reading divisions; 137,190 compiled reading words / 137,471 total compiled words).
Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), PIL pixel-extent/bottom-corner scan across all 414 leaves, and 25+ full-size leaves visually inspected 2026-12-27; one minor physical defect noted: a small bottom corner tear on leaf `p0119`/`p0120` (pp. 99–100) removes 12 short fragments (~1 word each) across the lower lines, all 12 supplied via `[[supplied …]]` (cross-checked word-for-word against the 1878 London edition `cruellondonanov01hattgoog`). Continuous printed pages `[1]`–`378` on `p0021`–`p0398` (folio `316` on `p0336` unprinted/dropped in press); zero missing/duplicated/clipped leaves; no interior illustrations or ornaments.

## Decisions
- Outer buckram cover (`p0001`) has no title and bound-in Lovell’s Library paper wrapper (`p0013`) is trimmed on the left (`o. 137.`) with an LC stamp across the title; `images/cover.jpg` (`641×1000`) is cropped from full-colour title page `p0017` cleanly above the pencil `(1883)` note. Recommended carousel: `--kind title`.
- Bound-in outer paper wrappers and series catalogue/medicine ads (`p0013`–`p0016`, `p0399`–`p0400`) are omitted; transcription covers the full book block `p0017`–`p0398` (382 leaves).
- Working leaves packed into 15 zip parts and uploaded to per-book Google Drive subfolder `1hHxpTBTzTlYafpj5gp5xqneNQJadM0Up` (`wip/cruel-london-hatton/source.json`).
- Book typography notes: omit drop-head `CRUEL LONDON.` above `BOOK I.` on `p0021` and running heads `CRUEL LONDON.` throughout; chapter openings begin with true small capitals (`J<sc>ennie</sc>`, `W<sc>hat</sc>`, `I<sc>t</sc>`, `F<sc>rom</sc>`, `B<sc>low</sc>`, etc.); omit pencil shelfmarks/notes (`PZ 3 / H289 Cr` on `p0020`, `40` / `(1883)` on `p0017`, `A queer Tale` on `p0398`).
- Recitation fallback: direct Gemini Pro drafting succeeded on 19 pages (`p0017`–`p0021`, `p0027`, `p0029`, `p0031`, `p0068`, `p0117`–`p0126`) before hitting consecutive automated recitation blocks; the remaining 363 pages (`p0022`–`p0026`, `p0028`, `p0030`, `p0032`–`p0067`, `p0069`–`p0116`, `p0127`–`p0398`) were drafted via `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract OCR + 12 Gemini Pro JSONL correction batches, 0 skipped patches).
- Stage 3 Flash + judge crop audit: all 19 unjudged Flash edits (`p0203` `[[cont]]` removal + 18 inline `<i>` edits on `p0052`, `p0194`, `p0195`, `p0201`, `p0207`, `p0209`, `p0221`, `p0235`, `p0248`, `p0316`, `p0356`, `p0357`×2, `p0369`, `p0378`, `p0382`, `p0388`×2) were inspected on 2.5× crops and all 19 were confirmed false and reverted. All 46 verified-chosen judge spots plus all 9 `medium` draft-chosen spots were inspected on 3× crops: 40 false ink-speck accents / broken-type overrides were reverted to the true printed letters, `p0076` (`pinky. white`, judge "could not undo") was restored by hand, and 5 real verified readings (`p0053` `sou`, `p0168` `au’`, `p0183` `mau`, `p0228` `shc`, `p0368` `canny Scot,`) were confirmed and kept.
- Stage 4 observe-list crops, `[[supplied]]`, and `[[corr]]`: all `accents`, `misprints`, `rare-forms`, `missing-stop`, `lowercase-after-stop`, and `quote-balance` flags were inspected on magnified scan crops (`sheet_A`–`sheet_F`, `sheet_Q1`–`sheet_Q3`). Six Stage 4 transcription slips were fixed (`p0042` `[[cont]]` after `</verse>`, `p0070` `club`, `p0118` `the`, `p0160` `wake.’`, `p0202` `chest.`, `p0377` `restitntion`, `p0395` `winter,`); 12 corner-tear fragments on `p0119`–`p0120` were marked `[[supplied …]]`; and 149 crop-confirmed unmistakable printer’s errors (word/letter typos, Book II `Chapter [[corr II.|I.]]` & `Chapter [[corr V.|VI.]]`, Book IX `[[corr Chaper|Chapter]] I.`, wrong-sort stops, and missing/stray/wrong-sort quotation marks) were marked `[[corr]]` (matching the 149-row table in `index.html`). `keep_hyphens: ["p0092", "p0191"]` (`looking-glass`, `dressing-table`); `parts: [{"before": "p0288", "title": "Book VII"}]`; documented the 1883 Lovell edition’s own dropped clause between pp. 6 and 7 (`p0026`–`p0027`, verified on both scans).
- Spot-reads & HTML check: title page (`p0017`), press opinions (`p0019`), dedication (`p0020`), verse (`p0041`, `p0143`), police-court blockquote (`p0191`), and French toxicology passage (`p0354`) verified word-for-word against scans; all 57 rendered HTML files (`index.html`, `01.html`–`56.html`) scanned with 0 stray markup hits, and `index.html`, `01.html`, `04.html`, and `56.html` visually verified.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-27 | Gemini Pro (`gemini-4-neon-high`) | 19 (`p0017`–`p0021`, `p0027`, `p0029`, `p0031`, `p0068`, `p0117`–`p0126`) | Direct Pro Wave 1 fast-bailed on consecutive recitation blocks |
| Draft (fallback) | 2026-12-27 | Tesseract + Gemini Pro (`gemini-4-neon-high`) | 363 (`p0022`–`p0026`, `p0028`, `p0030`, `p0032`–`p0067`, `p0069`–`p0116`, `p0127`–`p0398`) | `ocr_fallback.py` JSONL corrections (12 batches), 0 skipped patches; `check-draft` 382/382; `normalize.py` changed 11 files |
| Second pass | 2026-12-27 | Gemini Flash (`gemini-3.8-flash-tiered`) | 382 (`p0017`–`p0398`) | 113 corrections applied (`63 words / 28 punct / 22 markup`), 0 skipped, 0 length outliers, 0 dash doublings; all 19 unjudged markup/`[[cont]]` edits reverted on 2.5× crops |
| Blind judge | 2026-12-27 | Gemini Pro (`gemini-4-neon-high`) | 81 (91 spots) | `45 draft / 45 verified / 1 draft manual`; all 46 verified + 9 medium spots audited on 3× crops (40 false specks/chipped-type overrides reverted, `p0076` restored, 5 genuine verified spots kept) |
| Preflight & worddiff | 2026-12-27 | `preflight.py` + `worddiff.py` | 382 | `PASS` (`0 to fix, 0 waived`, `epubcheck` 0/0/0, LibreOffice ODT OK); 0 dropped body lines/words in `_djvu.txt` worddiff (5 flags all skipped front/back wrappers); 149 `[[corr]]`, 12 `[[supplied]]`; 57 HTML pages verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-27 | `preflight PASS: cruel-london-hatton v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, quote-balance 3, accents 1, rare-forms 11, serial-commas 7, missing-stop 9, lowercase-after-stop 3, catchwords 1 — tools@7c5a1ae8d 2026-12-27` | — | Verified by `@verifier`; published as book #329; carousel `--kind title` |

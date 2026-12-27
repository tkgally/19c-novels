# Cruel London: A Novel — Joseph Hatton (1883)

IA: `cruellondonnovel00hatt` (The Library of Congress; 414 leaves, 300 ppi).
Eligibility: re-checked 2026-12-27 (vetted 2026-12-26 in `data/queue.json`): original English novel first published in 1878 (London: Chapman & Hall, 3 vols.), here in the 1883 single-volume American edition (New York: John W. Lovell Company, Lovell’s Library Vol. 3, No. 137; Joseph Hatton, 1841–1907). Complete 300 ppi Library of Congress scan with `_jp2.zip` and zero missing/damaged text leaves; no free digital reading edition elsewhere; no post-1914 non-POD print edition; pre-1914 publication satisfies Rule 5.

## Status
Stage reached: Stage 3 complete (`pages/` ready after Flash verify, blind Pro judge, and 3× crop audit) | Next step: Stage 4 structure, `worddiff.py`, observe-list crops, `[[corr]]`/`[[supplied]]`, summary, and `preflight.py`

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
  - Book VII: `p0288` (p. 268, mid-page `CHAPTER I. / TRAVELLERS FROM FAR AND NEAR.` — compositor omitted `BOOK VII.` heading) – `p0309` (p. 289, upper half)
  - Book VIII: `p0309` (p. 289, mid-page `BOOK VIII.` / `CHAPTER I.`) – `p0359` (p. 339, upper part)
  - Book IX: `p0359` (p. 339, mid-page `BOOK IX.` / `CHAPER I.` [printer's misprint for `CHAPTER I.`]) – `p0398` (p. 378, `THE END`)
- `p0399`–`p0400`: original bound-in Lovell’s Library back paper wrapper (`p0399` inside ad *Woman’s Place To-day*; `p0400` outside ad *Brain and Nerve Food / Vitalized Phos-phites*) — omitted
- `p0401`–`p0411`: blank binder flyleaves, marbled leaf, LC patterned endpapers (omitted)
- `p0412`: plain LC back cover with barcode (omitted)
- `p0413`: colour card (`hidden_leaves`)

Transcription range: `p0017`–`p0398` (382 leaves: 381 printed + 1 blank verso `p0018`).
Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), PIL pixel-extent/bottom-corner scan across all 414 leaves, and 21 full-size leaves (`p0013`, `p0017`, `p0019`, `p0020`, `p0021`, `p0041`, `p0064`, `p0100`, `p0116`, `p0119`, `p0120`, `p0141`, `p0175`, `p0234`, `p0288`, `p0300`, `p0309`, `p0359`, `p0398`, `p0399`, `p0400`) visually inspected 2026-12-27; one minor physical defect noted: a small bottom corner tear on leaf `p0119`/`p0120` (pp. 99–100) removes ~1 word at the ends of 4 bottom lines on `p0119` and starts of 5 bottom lines on `p0120` (all unambiguously inferable and cross-checkable against the 1878 edition, to be marked with `[[supplied …]]` in Stage 4). Continuous printed pages `[1]`–`378` on `p0021`–`p0398` (folio `316` on `p0336` unprinted/dropped in press); zero missing/duplicated/clipped leaves; no interior illustrations or ornaments.

## Decisions
- Outer buckram cover (`p0001`) has no title and bound-in Lovell’s Library paper wrapper (`p0013`) is trimmed on the left (`o. 137.`) with an LC stamp across the title; `images/cover.jpg` (`641×1000`) is cropped from full-colour title page `p0017` cleanly above the pencil `(1883)` note. Recommended carousel: `--kind title`.
- Bound-in outer paper wrappers and series catalogue/medicine ads (`p0013`–`p0016`, `p0399`–`p0400`) are omitted; transcription covers the full book block `p0017`–`p0398` (382 leaves).
- Working leaves packed into 15 zip parts and uploaded to per-book Google Drive subfolder `1hHxpTBTzTlYafpj5gp5xqneNQJadM0Up` (`wip/cruel-london-hatton/source.json`).
- Book typography notes for drafters: omit drop-head `CRUEL LONDON.` above `BOOK I.` on `p0021` and running heads `CRUEL LONDON.` throughout; chapter openings begin with true small capitals (`J<sc>ennie</sc>`, `W<sc>hat</sc>`, `I<sc>t</sc>`, `F<sc>rom</sc>`, `B<sc>low</sc>`, etc.); omit pencil shelfmarks/notes (`PZ 3 / H289 Cr` on `p0020`, `40` / `(1883)` on `p0017`, `A queer Tale` on `p0398`); preserve printed typos verbatim during drafting (`CHAPTER II.` at Book II opening `p0064`, `CHAPER I.` at Book IX opening `p0359`, `oncc` on `p0041`, etc.) for Stage 4 crop-verified `[[corr]]`.
- Recitation fallback: direct Gemini Pro drafting succeeded on 19 pages (`p0017`–`p0021`, `p0027`, `p0029`, `p0031`, `p0068`, `p0117`–`p0126`) before hitting consecutive automated recitation blocks; the remaining 363 pages (`p0022`–`p0026`, `p0028`, `p0030`, `p0032`–`p0067`, `p0069`–`p0116`, `p0127`–`p0398`) were drafted via `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract OCR + 12 Gemini Pro JSONL correction batches, 0 skipped patches).
- Stage 3 Flash + judge crop audit: all 19 unjudged Flash edits (`p0203` `[[cont]]` removal + 18 inline `<i>` edits on `p0052`, `p0194`, `p0195`, `p0201`, `p0207`, `p0209`, `p0221`, `p0235`, `p0248`, `p0316`, `p0356`, `p0357`×2, `p0369`, `p0378`, `p0382`, `p0388`×2) were inspected on 2.5× crops and all 19 were confirmed false and reverted. All 46 verified-chosen judge spots plus all 9 `medium` draft-chosen spots were inspected on 3× crops: 40 false ink-speck accents / broken-type overrides were reverted to the true printed letters, `p0076` (`pinky. white`, judge "could not undo") was restored by hand, and 5 real verified readings (`p0053` `sou`, `p0168` `au’`, `p0183` `mau`, `p0228` `shc`, `p0368` `canny Scot,`) were confirmed and kept.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-27 | Gemini Pro (`gemini-4-neon-high`) | 19 (`p0017`–`p0021`, `p0027`, `p0029`, `p0031`, `p0068`, `p0117`–`p0126`) | Direct Pro Wave 1 fast-bailed on consecutive recitation blocks |
| Draft (fallback) | 2026-12-27 | Tesseract + Gemini Pro (`gemini-4-neon-high`) | 363 (`p0022`–`p0026`, `p0028`, `p0030`, `p0032`–`p0067`, `p0069`–`p0116`, `p0127`–`p0398`) | `ocr_fallback.py` JSONL corrections (12 batches), 0 skipped patches; `check-draft` 382/382; `normalize.py` changed 11 files |
| Second pass | 2026-12-27 | Gemini Flash (`gemini-3.8-flash-tiered`) | 382 (`p0017`–`p0398`) | 113 corrections applied (`63 words / 28 punct / 22 markup`), 0 skipped, 0 length outliers, 0 dash doublings; all 19 unjudged markup/`[[cont]]` edits reverted on 2.5× crops |
| Blind judge | 2026-12-27 | Gemini Pro (`gemini-4-neon-high`) | 81 (91 spots) | `45 draft / 45 verified / 1 draft manual`; all 46 verified + 9 medium spots audited on 3× crops (40 false specks/chipped-type overrides reverted, `p0076` restored, 5 genuine verified spots kept) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

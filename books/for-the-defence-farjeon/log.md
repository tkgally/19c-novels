# For the Defence: A Realistic and Sensational Story of Human Nature — B. L. Farjeon (1891)

IA: `fordefencerealis00farj` (Thomas Fisher Rare Book Library, University of Toronto; 222 leaves, 360 ppi).
Eligibility: re-checked 2026-12-23: original English courtroom mystery novel by B. L. Farjeon (Benjamin Leopold Farjeon, 1833–1903), published in London by Trischler & Company in 1891 (1 vol., “Fifteenth thousand”). Complete 360 ppi `_jp2.zip` scan on IA. Confirmed absent from Project Gutenberg (note Fergus Hume’s different novel of the same title is on PG, not Farjeon’s), Standard Ebooks, Wikisource, and Faded Page; Open Library and Google Search show only 1891 editions (plus microform/POD scan replicas), no post-1914 trade or scholarly print edition. Author died in 1903 (>70 years ago).

## Status
Stage reached: Stage 4 complete — READY TO PUBLISH (`preflight PASS`, 0 to fix, 0 waived) | Next step: `@coordinator` publication (`publish.py`, `carousel.py add --kind cover`, metrics/queue update, commit & push).

## Page map
- `p0000` IA colour card (hidden)
- `p0001` illustrated front wrapper (“PRICE ONE SHILLING. FOR THE DEFENCE BY B. L. FARJEON / TRISCHLER AND CO., LONDON”) — extracted full colour and cropped to `images/cover.jpg` (622×1000)
- `p0002` inside front cover advertisement (Beecham’s Pills; not transcribed)
- `p0003` half-title (“FOR THE DEFENCE.”)
- `p0004` commercial advertisement (Cherry Blossom Perfume / Toilet Powder & Soap)
- `p0005` Trischler publisher’s advertisement (*The Only Witness* by E. J. Goodman)
- `p0006` Trischler publisher’s advertisement (*Always in the Way* by T. J. Jeans)
- `p0007` printed Contents (`CONTENTS.`, Chapters I–XXIII, pp. 9–213) — bound before the title page
- `p0008` commercial advertisement (Scott’s Emulsion Pure Cod Liver Oil)
- `p0009` title page (“FIFTEENTH THOUSAND. / FOR THE DEFENCE. / A REALISTIC AND SENSATIONAL STORY OF HUMAN NATURE. / BY B. L. FARJEON… / LONDON: TRISCHLER & COMPANY, 18, NEW BRIDGE STREET, E.C. / 1891.”)
- `p0010` commercial advertisement on title-page verso (Keating’s Powder)
- `p0011`–`p0218` novel body, Chapters I–XXIII, printed pp. [9], 10–216 (offset `leaf = page + 2`, continuous with zero gaps):
  - `p0011` (p. [9]) Ch. I · `p0026` (p. 24) Ch. II · `p0032` (p. 30) Ch. III · `p0043` (p. 41) Ch. IV · `p0052` (p. 50) Ch. V · `p0059` (p. 57) Ch. VI · `p0074` (p. 72) Ch. VII · `p0082` (p. 80) Ch. VIII · `p0090` (p. 88) Ch. IX · `p0097` (p. 95) Ch. X · `p0106` (p. 104) Ch. XI · `p0115` (p. 113) Ch. XII · `p0122` (p. 120) Ch. XIII · `p0131` (p. 129) Ch. XIV · `p0139` (p. 137) Ch. XV · `p0150` (p. 148) Ch. XVI · `p0155` (p. 153) Ch. XVII · `p0171` (p. 169) Ch. XVIII · `p0187` (p. 185) Ch. XIX · `p0196` (p. 194) Ch. XX · `p0203` (p. 201) Ch. XXI · `p0208` (p. 206) Ch. XXII · `p0215` (p. 213) Ch. XXIII · `p0218` (p. 216) `THE END.`
- `p0219` rear advertisement (Oetzmann & Co.; not transcribed)
- `p0220` rear wrapper advertisement (Pears’ Soap, James Mackay Edinburgh stamp; not transcribed)
- `p0221` rear IA colour card (hidden)

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), `_scandata.xml` pagination check, pure-PIL pixel-extent/margin/darkness scan across all 222 leaves, and 19 full-size leaves (`p0001`, `p0003`, `p0004`, `p0007`, `p0008`, `p0009`, `p0010`, `p0011`, `p0012`, `p0031`, `p0075`, `p0082`, `p0109`, `p0113`, `p0136`, `p0150`, `p0173`, `p0216`, `p0218`) inspected 2026-12-23; problems: none. All 23 chapter starts match the printed Contents; all `short_h` leaves correspond cleanly to chapter endings; inner gutters have clean white margins with zero clipping or torn corners.

Drive cache: 7 parts (`pages-001.zip`..`pages-007.zip`, 47.4 MB) uploaded to Drive subfolder `19KxRremhJMSeVVZpky6ArykGtMga5Eh6` (`for-the-defence-farjeon`).

## Decisions
- Transcription range: `0003-0218` (216 contiguous leaves, covering half-title, front ads, printed Contents, title page, verso ad, and Chapters I–XXIII). Inside-front-cover Beecham’s Pills ad (`p0002`), rear Oetzmann ad (`p0219`), rear Pears’ Soap wrapper (`p0220`), and IA colour cards (`p0000`, `p0221`) are excluded.
- Cover image: cropped from full-colour front wrapper `p0001` (`wip/for-the-defence-farjeon/images/cover.jpg`, 622×1000, verified visually). No interior illustrations or pictorial ornaments in the novel body (only a plain diamond printer’s rule under the drop-head title on `p0011`, omitted).
- Judge crop verification (6 spots across 5 pages):
  - `p0005` (#1, #2): crop confirmed uniform-height capitals (`PRICE ONE SHILLING.`, `WHAT DID SHE SEE?`) — overrode judge’s `<sc>` back to plain capitals.
  - `p0109` (#1): crop confirmed printed colon `wait below: The parcel` (kept as printed).
  - `p0123` (#1): crop confirmed wrong-sort `nis` for `his` in `just in nis dealings` — marked `[[corr nis|his]]`.
  - `p0135` (#1): crop confirmed omitted closing `”` after `lordship’s room.` — marked `[[corr room.|room.”]]`.
  - `p0203` (#1): crop confirmed broken left-arch `m` in `various forms.` (not `forins`) — kept plain `forms.`.
- Magnified crop checks across preflight observe items & candidate typos:
  - Reverted bogus Pro-inserted `[[corr ”Twas|’Twas]]` on `p0102` back to plain `’Twas` (crop showed crisp single apostrophe).
  - Marked 16 confirmed unmistakable printer’s errors with `[[corr]]`: `p0034` (`wentto`→`went to`), `p0036` (`wore`→`were`), `p0041` (`to.`→`to`), `p0046` (`On`→`“On`), `p0065` (`‘You`→`“You`), `p0066` (`your`→`you`), `p0107` (`carefully. “He`→`carefully.” He`), `p0109` (`‘Harcou”`→`“Harcou”`), `p0111` (`by-and-by`→`by-and-by.`), `p0123` (`nis`→`his`), `p0130` (`punishment.’`→`punishment.”`), `p0135` (`room.`→`room.”`), `p0149` (`My`→`“My`), `p0189` (`see.”?`→`see?”`), `p0200` (`scene`→`scene.` and `though.`→`through.`).
  - Kept authentic British, period, and dialect spellings (`enquire`, `recognise`, `caligraphy`, `Sphynx`, `trapesed`, `drownded`, `hisself`, `the biter was being bit` on `p0156`), original Chapter V heading `Mrs Tregartin.` (verified without period on `p0052`), original Contents discrepancy (`p0007` `Mrs. Tregartin makes A Discovery` vs `p0106` `Mr. Tregartin Makes a Discovery`), and consistent Victorian house style of collapsing `’”` to `”` (`p0028`, `p0045`, `p0053`, `p0110`, `p0191`). Harmonized Ch. I subtitle on `p0011` to title case (`Mrs. Tregartin Gives Her Evidence.`).
  - Zero `keep_hyphens` needed (all 5 page-break hyphen joins — `p0027` `circumstances`, `p0036` `insensible`, `p0084` `innocence`, `p0164` `yourself`, `p0167` `Maxwell` — are single words printed whole elsewhere).
- Completeness & HTML visual QA: `worddiff.py` against `fordefencerealis00farj_djvu.txt` confirmed 0 dropped lines/words (all 13 flags were cover/rear ads, running heads, or `p0084`/`p0085` bleed-through/shift). Rendered HTML preview inspected via headless Chrome screenshots (`index.html`, `01.html`, `02.html`, `12.html`, `24.html`) plus HTML source check of `p0109` torn-letter fragments and `p0218` closing letter/`THE END.` — all clean.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch, prep, QA, Drive cache, prepare-draft | 2026-12-23 | main (`farjeon`) | `p0003`–`p0218` (216 leaves) | 7 Drive parts; 9 draft batches (`batch-01.md`..`batch-09.md`) |
| Draft (direct) + normalize + prepare-verify | 2026-12-23 | Gemini Pro (`pro`) | `p0003`–`p0218` (216/216 leaves) | 0 recitation blocks; 71 files normalized; 0 `〓`, 0 folio anomalies; 9 verify batches (`batch-01.md`..`batch-09.md`) |
| Second pass + apply-verify + review | 2026-12-23 | Gemini Flash (`flash`) | `p0003`–`p0218` (216/216 leaves) | 6 corrections applied, 0 skipped; 0 `[[cont]]`/inline-markup unjudged; 6 judge spots on 5 pages |
| Blind judge + crop QA + worddiff + preflight | 2026-12-23 | Gemini Pro (`pro`) + main (`farjeon`) | `p0003`–`p0218` (216 leaves; 51,953 reading words) | Judge 6 spots (4 draft, 2 verified); 23 zoomed crops verified; 16 `[[corr]]`; `worddiff` 0 dropped; HTML screenshots inspected; preflight PASS (0 fix, 0 waived) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | `preflight PASS: for-the-defence-farjeon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 1, contents 1, rare-forms 1 — tools@3d8eb406d 2026-12-23` | — | Ready to publish (51,953 reading words, 24 reading divisions, 16 `[[corr]]`, cover carousel kind `cover`) |

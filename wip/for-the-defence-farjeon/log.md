# For the Defence: A Realistic and Sensational Story of Human Nature — B. L. Farjeon (1891)

IA: `fordefencerealis00farj` (Thomas Fisher Rare Book Library, University of Toronto; 222 leaves, 360 ppi).
Eligibility: re-checked 2026-12-23: original English courtroom mystery novel by B. L. Farjeon (Benjamin Leopold Farjeon, 1833–1903), published in London by Trischler & Company in 1891 (1 vol., “Fifteenth thousand”). Complete 360 ppi `_jp2.zip` scan on IA. Confirmed absent from Project Gutenberg (note Fergus Hume’s different novel of the same title is on PG, not Farjeon’s), Standard Ebooks, Wikisource, and Faded Page; Open Library and Google Search show only 1891 editions (plus microform/POD scan replicas), no post-1914 trade or scholarly print edition. Author died in 1903 (>70 years ago).

## Status
Stage reached: Stage 2 complete (216/216 Pro direct drafts complete, 0 blocks, normalized; 9 Flash verify batches prepared) | Next step: Stage 3 Gemini Flash verification (`batch-01.md`..`batch-09.md`).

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
- Special typography to watch: chapter openings start with full-cap initial + small-cap first word(s) (`C<sc>all</sc>`, `T<sc>he</sc>`, `A <sc>cold</sc>`); drop-head running title `FOR THE DEFENCE.` on `p0011` omitted; courtroom dialogue prefixes (`Witness:`, `Cross-examined:`, `The Judge:`, `Counsel for the defence:`); torn-letter ellipsis fragments on `p0109`; both 1-em (`—`) and 2-em (`——`) dashes; printer’s signatures (`B`, `D`, `E 2`, `G 2`, etc.), faint rising metal-space ticks (e.g. `p0075`), and pencilled `Edinburgh, August 1891–` on `p0218` omitted.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch, prep, QA, Drive cache, prepare-draft | 2026-12-23 | main (`farjeon`) | `p0003`–`p0218` (216 leaves) | 7 Drive parts; 9 draft batches (`batch-01.md`..`batch-09.md`) |
| Draft (direct) + normalize + prepare-verify | 2026-12-23 | Gemini Pro (`pro`) | `p0003`–`p0218` (216/216 leaves) | 0 recitation blocks; 71 files normalized; 0 `〓`, 0 folio anomalies; 9 verify batches (`batch-01.md`..`batch-09.md`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

# Chit-Chat: or, Natural Characters; and the Manners of Real Life — Anonymous (1755)

IA: `bim_eighteenth-century_chit-chat-or-natural-c_1755_1` (British Library; 228 leaves) and `bim_eighteenth-century_chit-chat-or-natural-c_1755_2` (British Library; 235 leaves); 463 leaves total.
Eligibility: re-checked 2026-12-04 (per `data/queue.json`): complete 800 ppi BL microfilm scans with `_jp2.zip` in both volumes; original 1755 English novel (London: R. and J. Dodsley; later tentatively attributed to John Collet); no free digital reading edition elsewhere; no post-1914 non-POD print edition; pre-1914 public domain.

## Status
Stage reached: Published v1 (59th novel, first 1750s novel; `preflight PASS`, blind audit 30/30 recall, 0 real errors) | Next step: None

## Page map
- **Volume I (`p0000`–`p0227`, 228 leaves; 0 hidden leaves):**
  - `p0000`: Half-title (*Chit-Chat: or, Natural Characters; and the Manners of Real Life…*; pencil shelfmark `12614 a 22` omitted)
  - `p0001`: Blank verso (British Museum stamp and faint pencil notes omitted)
  - `p0002`: Title page (Vol. I; London: Printed for R. and J. Dodsley, at Tully’s Head, in Pall-mall. MDCCLV.) — used for `images/cover.jpg` (551×1000)
  - `p0003`: Blank verso (British Museum stamp)
  - `p0004`–`p0105`: Book the First, pp. [1]–102 (continuous; ends `End of the First Book.` on p. 102)
  - `p0106`–`p0227`: Book the Second, pp. [103]–224 (continuous; three printed folio errors preserved verbatim: `p0117` prints `214` for `114`, `p0159` prints `159` for `156`, and `p0209`/`p0210` transpose `207`/`206` while text runs in reading order; ends `End of the Second Book.` on p. 224)
- **Volume II (`p1000`–`p1234`, 235 leaves; 0 hidden leaves; 234 transcribed excluding blank rear leaf `p1234`):**
  - `p1000`: Title page (Vol. II; `reading: false`)
  - `p1001`: Blank verso (British Museum stamp)
  - `p1002`–`p1112`: Book the Third, pp. [1]–111 (continuous; ends `The End of the Third Book.` on p. 111)
  - `p1113`: Blank verso (unnumbered p. [112] between Books III and IV)
  - `p1114`–`p1233`: Book the Fourth, pp. [113]–232 (continuous; ends `The End of the Fourth and Last Book:` on p. 232)
  - `p1234`: Blank rear endpaper (excluded from drafting)

Scan check: all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`) and 24 full-size leaves (`p0000`–`p0005`, `p0060`, `p0106`, `p0115`, `p0188`, `p0192`, `p0227`, `p1000`–`p1002`, `p1071`, `p1082`, `p1113`–`p1114`, `p1116`, `p1216`, `p1231`, `p1233`–`p1234`) checked 2026-12-04; problems: none (continuous pagination throughout both volumes, no missing/duplicated/clipped leaves; minor bleed-through on `p0188` and faint letters on `p0192` remain legible; no illustrations or decorative woodcuts).

## Decisions
- Combined two-volume edition: Volume I’s half-title (`p0000`–`p0001`) and Volume II’s title page (`p1000`–`p1001`) preserved in JSON only (`reading: false`); reading editions open with Volume I’s title page (`p0002`) and group Books I–II under `Volume I` and Books III–IV under `Volume II`.
- No cover scan exists in the BL microfilm; `images/cover.jpg` cropped from full-resolution Volume I title page (`p0002`, 551×1000).
- Repeated drop-head titles (`CHIT CHAT, &c.`) above `BOOK the FIRST.`–`BOOK the FOURTH.` omitted; running left-margin opening quotation marks omitted; long `ſ` normalized to `s`; catchwords, printer’s signatures, and press figures omitted.
- Book opening drop-caps checked on scans: `p0004` `IN`, `p0106` `SIR`, `p1002` `CH<sc>arlotte</sc>`, `p1114` `NEVER`; regular paragraph-opening words in small caps transcribed with `<sc>…</sc>` (e.g. `S<sc>he</sc>`, `B<sc>ut</sc>`, `F<sc>rankly</sc>`, `C<sc>harlotte</sc>`).
- 442 pages (`p0014`–`p0015`, `p0022`–`p0227`, `p1000`–`p1233`) blocked by automated recitation filter during direct drafting were transcribed via `tools/ocr_fallback.py` (local Tesseract OCR + compact JSONL corrections against scans by Gemini Pro; 0 skipped patches).
- All 38 unjudged Flash markup changes inspected on scans: reverted hallucinated italics on `Frisseron` (12x), `Orphan` (`p0094`), and `eclaircissement` (`p0222`); restored italic `<i>LONDON:</i>` and `M<sc>anners</sc>` on `p0002` and `p1000`; restored small-caps openers (`p0035`, `p0213`, `p1076`), `p0079` unindented line join, and `p1105`/`p1121` roman openers; kept valid Flash fixes (`p0006` `Miss`, `p0053`/`p0061` `To`, `p0167` `<i>Improperly</i>!`, `p0176` `Do`, `p1078`/`p1081`/`p1094`/`p1123` `As`).
- 122 magnified scan crops across 8 contact strips + 17 full-page scan checks resolved every judge uncertain/`neither` spot, `worddiff.py` hit (0 dropped lines), 1755 long-`ſ` `f↔s` check, doubled-word sweep, and preflight observe item: fixed 14 subtle transcription issues (`perfectiy`→`perfectly`, `filly`→`silly`, `flrongly`→`strongly`, `treatnient`→`treatment`, `hasly`→`hasty`, `kim`→`him`, `cculd`→`could`, `himself. than`→`himself, than`, `town,,`→`town,`, `tcnder`→`tender`, `mueh`→`much`, `abovè`→`above`, `p0017` ink fleck `‘that`→`that`, `p1149` restored opening `“` on `“did you hear`) and marked **72 unmistakable 1755 printer’s errors** with `[[corr printed|corrected]]` (preserving all authentic 1755 spellings such as `carelesly`, `causelesly`, `lett`, `abov`→`above`, `sollicitous`, `tete a tete`, `Tyers’s`, `Byersly`, `wou’d`, `woud’nt`, `denoument`).
- Corrected `Miss Afton` → `Miss Aston` (long-`ſ` misread) in `book.json` summary.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-04 | Gemini Pro | 20 (`p0000`–`p0013`, `p0016`–`p0021`) | Direct visual drafting before recitation filter |
| Draft (OCR fallback) | 2026-12-04 | Tesseract + Gemini Pro | 442 (`p0014`–`p0015`, `p0022`–`p0227`, `p1000`–`p1233`) | `ocr_fallback.py` across 7 waves; 0 skipped patches; `check-draft` 462/462; `normalize.py` clean |
| Second pass verify | 2026-12-04 | Gemini Flash (`gemini-3.8-flash-tiered`) | 462 (`p0000`–`p0227`, `p1000`–`p1233`) | Strict 5-page groups across 19 batches (`cc3-v1`–`cc3-v7`); 144 corrections applied, 0 skipped, 0 `[[cont]]` changes, 0 length outliers |
| Blind spot judge | 2026-12-04 | Gemini Pro (`cc3-judge`) | 88 pages (106 spots) | 76 draft, 25 verified, 5 neither (93 high, 12 medium, 1 low); all uncertain, `neither`, and 38 unjudged markup edits checked on scans |
| Stage 4 QA | 2026-12-04 | Main session (Pro) | 462 | `worddiff.py` on Vol. I & Vol. II (0 dropped lines); full-book unusual-word, doubled-word, and `f↔s` sweeps; 122 magnified crops + 17 full-page checks; 14 transcription fixes + 72 `[[corr]]` markings |
| Blind sampled audit | 2026-12-04 | Gemini Pro (`cc3-audit`) | 6 (`p0084`, `p0123`, `p0143`, `p0151`, `p0157`, `p1197`) | All 6 fallback pages across both vols.; **30/30 recall (100%)**, **0 real errors**, **0 fixed** |
| HTML preview & preflight | 2026-12-04 | — | 462 | Built to `/tmp/novels/chit-chat-collet/preview`; verified `index.html`, `01.html`–`07.html`, nested Vol. I/II + Books I–IV TOC, letters, and 72-row corrections table (fixed `M<sc>anners</sc>` on `p0002`); `epubcheck` 0/0/0; LibreOffice ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-04 | `preflight PASS: chit-chat-collet v1 — 0 to fix, 0 waived; to look at: hyphen-joins 11, folios 5, quote-balance 48, openings 1, accents 2, rare-forms 23, lowercase-after-stop 1, catchwords 1 — tools@59538715 2026-12-04` | 6 pp., 30/30 (100%), 0 real errors, 0 fixed | 462 leaves (458 text + 4 blank versos), 81,691 reading words (81,774 JSON words), 7 reading divisions (Title Page + Vol. I [Books I–II] + Vol. II [Books III–IV]), 72 `[[corr]]` |
| 2 | 2026-12-06 | `preflight PASS: chit-chat-collet v2 — 0 to fix, 0 waived; to look at: hyphen-joins 11, folios 5, quote-balance 48, openings 1, accents 2, rare-forms 16, lowercase-after-stop 1, catchwords 1 — tools@91d8c5d5 2026-12-06` | Quality audit #1 (`data/audits.json`) | Quality audit #1 (`audit-001`): marked printed wrong-sort `[[corr wantéd|wanted]]` on `p0148`. |
| 3 | 2026-12-14 | `preflight PASS: chit-chat-collet v3 — 0 to fix, 0 waived; to look at: hyphen-joins 11, folios 5, quote-balance 48, openings 1, accents 2, lowercase-after-stop 1, catchwords 1 — tools@e4fbc3ace 2026-12-14` | Quality audit #10 (`data/audits.json`) | Quality audit #10 (`audit-010`): removed erroneous small-caps markup on `To` in `To Sir G<sc>eorge</sc> A<sc>yres</sc>, Bart.` on `p0109` (Vol. I p. 106). |

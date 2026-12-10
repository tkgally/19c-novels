# At Swords’ Points — Edward A. Thomas (1877)

IA: `atswordspointsno00thom` (The Library of Congress; 338 leaves, 300 ppi).
Eligibility: checked 2026-12-09 (in `data/queue.json`), confirmed against full scan 2026-12-10 — 1877 first edition (Philadelphia: Claxton, Remsen & Haffelfinger, 624, 626 & 628 Market Street), 1 vol., complete 325-page novel ending cleanly with “THE END.” on p. 325 (`p0327`), no unrelated work appended.

## Status
Stage reached: Stage 1 complete (fetched, prepped, visually inspected, pixel-scanned, cached in Drive, cover/ornament cropped, initial `book.json` and `log.md` written) | Next step: Stage 2 drafting (`--pages p0007-p0327`, 321 leaves).

## Page map
- `p0000` colour card (`hidden` in `_scandata.xml`)
- `p0001` front cover (plain dark cloth with blind-stamped central floral device, no title text)
- `p0002` front paste-down with Library of Congress bookplate
- `p0003`–`p0006` blank endpapers/flyleaves
- `p0007` half-title (“AT SWORDS’ POINTS.”) — **start of draft range**
- `p0008` blank verso (`[[blank]]`)
- `p0009` title page (“AT / SWORDS’ POINTS. / A Novel. / BY / EDWARD A. THOMAS. / [Claxton, Remsen & Haffelfinger Minerva/CRH publisher’s device → `p0009-1.jpg`] / PHILADELPHIA: / CLAXTON, REMSEN & HAFFELFINGER, / 624, 626 & 628 MARKET STREET. / 1877.”)
- `p0010` copyright verso (“Entered, according to Act of Congress, in the year 1877, by CLAXTON, REMSEN & HAFFELFINGER, in the Office of the Librarian of Congress, at Washington.”; electrotyper “J. FAGAN & SON, ELECTROTYPERS, PHILAD’A.” in decorative cartouche; “COLLINS, PRINTER.”)
- `p0011`–`p0014` Contents (pp. ix–xii, Chapters I–XLVI)
- `p0015`–`p0327` body text (pp. 13–325; exact constant offset `leaf = printed_page + 2` across all 313 body pages, Chapters I–XLVI, ending “THE END.” on `p0327` / p. 325):
  - Ch. I `p0015` (13) · Ch. II `p0024` (22) · Ch. III `p0032` (30) · Ch. IV `p0038` (36) · Ch. V `p0045` (43) · Ch. VI `p0052` (50) · Ch. VII `p0057` (55) · Ch. VIII `p0070` (68) · Ch. IX `p0078` (76) · Ch. X `p0085` (83) · Ch. XI `p0094` (92) · Ch. XII `p0102` (100) · Ch. XIII `p0108` (106) · Ch. XIV `p0115` (113) · Ch. XV `p0120` (118) · Ch. XVI `p0126` (124) · Ch. XVII `p0133` (131) · Ch. XVIII `p0144` (142) · Ch. XIX `p0151` (149) · Ch. XX `p0160` (158) · Ch. XXI `p0166` (164) · Ch. XXII `p0173` (171) · Ch. XXIII `p0180` (178) · Ch. XXIV `p0186` (184) · Ch. XXV `p0191` (189) · Ch. XXVI `p0198` (196) · Ch. XXVII `p0204` (202) · Ch. XXVIII `p0211` (209) · Ch. XXIX `p0218` (216) · Ch. XXX `p0225` (223) · Ch. XXXI `p0231` (229) · Ch. XXXII `p0237` (235) · Ch. XXXIII `p0243` (241) · Ch. XXXIV `p0249` (247) · Ch. XXXV `p0254` (252) · Ch. XXXVI `p0259` (257) · Ch. XXXVII `p0265` (263) · Ch. XXXVIII `p0271` (269) · Ch. XXXIX `p0278` (276) · Ch. XL `p0286` (284) · Ch. XLI `p0293` (291) · Ch. XLII `p0303` (301) · Ch. XLIII `p0310` (308) · Ch. XLIV `p0316` (314) · Ch. XLV `p0320` (318) · Ch. XLVI `p0326` (324) — **end of draft range `p0327` (325)**
- `p0328`–`p0334` blank flyleaves/endpapers (note: `_scandata.xml` auto-asserted page numbers 326–333 for `p0328`–`p0335`, but visual inspection confirms they are blank endpapers and the back paste-down)
- `p0335` back paste-down with upside-down Library of Congress bookplate
- `p0336` back cover with Library of Congress barcode
- `p0337` colour card (`hidden` in `_scandata.xml`)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), 19 full-size leaves (`p0001`, `p0007`, `p0009`, `p0010`, `p0011`, `p0012`, `p0013`, `p0014`, `p0015`, `p0032`, `p0085`, `p0087`, `p0144`, `p0146`, `p0203`, `p0266`, `p0297`, `p0316`, `p0326`, `p0327`), `_scandata.xml`, and an adaptive pixel-extent scan across all 313 body leaves (`p0015`–`p0327`) checked 2026-12-10. Problems: none — 100% complete, crisp 300 ppi Library of Congress scan, zero missing/duplicated/torn/clipped pages.

## Drive cache & crops
- Google Drive subfolder: `at-swords-points-thomas` (`1nCa9ir3o8cwmkasqmQkDeys7ayVuQrC9`), 9 parts (`pages-001.zip`–`pages-009.zip`, 64.4 MB total), all uploaded and recorded in `source.json`.
- `images/cover.jpg`: 621×1000 colour crop of title page `p0009` (chosen over `p0001` because the front cover has no title text). Visually verified; passes `crop_image.within_limits`.
- `images/p0009-1.jpg`: 473×472 greyscale crop of the Claxton, Remsen & Haffelfinger circular Minerva/CRH publisher’s device on `p0009`. Visually verified; passes `crop_image.within_limits`.

## Decisions & typography notes (for Stage 2 / Stage 4)
- **Exact `--pages` draft range:** `p0007-p0327` (321 leaves: 8 front-matter leaves including blank verso `p0008`, plus 313 body leaves).
- **Hidden leaves:** `[0, 337]` (front and back colour cards, exact match to `_scandata.xml` `addToAccessFormats: false`).
- **Drop-caps + FULL CAPITALS:** Every chapter opens with a 2-line drop-cap initial followed by **full-height capitals** (confirmed on `p0015` `ON`, `p0032` `AH`, `p0085` `TWO`, `p0144` `THE`, `p0316` `IT`, `p0326` `MISS RIVERS`). Transcribe in full capitals (`ON`, `AH`, `TWO`, `THE`, `IT`, `MISS RIVERS`), NOT `X<sc>…</sc>`. Note that on `p0032` (Ch. III `AH, Gordon!”`), the printer omits the opening quotation mark before the drop-cap.
- **Continuous chapter layout:** Chapters often begin mid-page below a short horizontal printer’s rule (e.g., `p0032`, `p0038`, `p0085`, `p0326`). Omit the rule before `# Chapter N.` headings.
- **Drop-head title & signatures:** `p0015` has drop-head title `AT SWORDS’ POINTS.` above a rule and `CHAPTER I.`, plus bottom folio `13` and printer’s signature `2` at bottom left (further gathering signatures appear at bottom left, e.g., `8` on `p0087`). Omit the drop-head book title above `# Chapter I.` and omit all printer’s signatures.
- **Chapter headings and subtitles:** Printed in all capitals (`CHAPTER I.`, `GORDON’S OPPORTUNITY.`) → transcribe in title case (`# Chapter I.`, `[[subtitle]] Gordon’s Opportunity.`), keeping Roman numerals in capitals and keeping printed punctuation (`Estelroy’s Enemy?`).
- **Letters and embedded notes:** Letters (e.g., `p0203`, `p0324`–`p0325`) are set in smaller type with right-aligned datelines/signatures and small capitals (`<sc>Glen Lynn</sc>`, `<sc>Percival Hastings.</sc>`, `<sc>Mrs. Estelroy.</sc>`), and opening quotation marks repeated on each paragraph. Anonymous notes on `p0266` are set in smaller type as indented quotations.
- **Scene breaks:** Spaced row of dots on `p0326` (`[[break]]`).
- **Ornaments & advertisements:** Only one ornament (`p0009-1.jpg` on title page `p0009`, referenced as `[[image: Claxton, Remsen & Haffelfinger publisher’s device]]`). Copyright verso `p0010` has a filigree frame around “J. FAGAN & SON, ELECTROTYPERS, PHILAD’A.” (transcribe text only). No headpieces, tailpieces, illustrations, or publisher’s advertisements.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch/prep/check/cache/crops) | 2026-12-10 | swarm worker `swords` | `p0000`–`p0337` (338 leaves) | Clean 300 ppi LoC scan; 9 Drive parts (`1nCa9ir3o8cwmkasqmQkDeys7ayVuQrC9`); `cover.jpg` + `p0009-1.jpg` verified; draft range `p0007-p0327` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

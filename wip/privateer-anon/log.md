# The Privateer: A Tale of the Sea — Anonymous (1848 [1821 sheets])

IA: `privateertaleofs01lond` (Vol. I; University of Illinois Urbana-Champaign; 228 leaves) and `privateertaleofs02lond` (Vol. II; University of Illinois Urbana-Champaign; 244 leaves).
Eligibility: re-checked 2026-12-06: complete 500 ppi UIUC scans on IA (`_jp2.zip` in both volumes); English novel originally printed 1821 (William Clowes, Northumberland-court) and reissued 1848 by Andrews, New Bond Street, London with cancel title pages (1700–1913); no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, or web search; no post-1914 non-POD print edition found (OCLC/COPAC record only the Illinois copy of this reissue); published pre-1914 (public domain).

## Status
Stage reached: Stage 2 complete (Pro draft 438/438 complete, 0 recitation blocks, normalized; 18 Flash verify batches prepared) | Next step: Gemini Flash second-pass verify via coordinator

## Page map
- **Volume I (`privateertaleofs01lond`, `p0000`–`p0227`, 228 leaves):**
  - `p0000` Delete (hidden) · `p0001` plain dark library cloth cover (call no. `823 P9391 v.1`, no title) · `p0002` library bookplate/endpaper · `p0003`–`p0004` blank flyleaves
  - `p0005` Vol. I title page (`THE PRIVATEER; A TALE OF THE SEA, IN TWO VOLUMES. ... VOL. I. LONDON: ANDREWS, NEW BOND STREET. 1848.`) · `p0006` blank verso
  - `p0007`–`p0218` text pp. [1]–212 (9 chapters: Ch. I `p0007` [1], Ch. II `p0029` [23], Ch. III `p0049` [43], Ch. IV `p0072` [66], Ch. V `p0103` [97], Ch. VI `p0123` [117], Ch. VII `p0144` [138], Ch. VIII `p0166` [160], Ch. IX `p0193` [187]; ends `p0218` p. 212 `END OF VOL. I.` + `LONDON: PRINTED BY WILLIAM CLOWES, Northumberland-court.`)
  - `p0219`–`p0221` blank flyleaves/endpaper · `p0222` back cover (barcode) · `p0223`–`p0227` Delete / Color Cards / White Cards (hidden)
- **Volume II (`privateertaleofs02lond`, `p1000`–`p1243`, 244 leaves):**
  - `p1000` Delete (hidden) · `p1001` plain dark library cloth cover (`823 P9391 v.2`) · `p1002` library bookplate/endpaper · `p1003`–`p1004` blank flyleaves
  - `p1005` Vol. II title page (`... VOL. II. LONDON: ANDREWS, NEW BOND STREET. 1848.`) · `p1006` blank verso
  - `p1007`–`p1229` text pp. [1]–219 (8 chapters as printed — chapter numbering jumps directly from Chapter III at `p1051` p. 45 to Chapter V at `p1067` p. 61 with continuous page numbers 45–61: Ch. I `p1007` [1], Ch. II `p1027` [21], Ch. III `p1051` [45], Ch. V `p1067` [61], Ch. VI `p1081` [75], Ch. VII `p1111` [105], Ch. VIII `p1141` [135], Ch. IX `p1195` [187]; ends `p1229` p. 219)
  - Verified duplicate `Delete` retake pairs (hidden in scandata, excluded from transcription): `p1154`–`p1155` (hand-obscured retakes of pp. 150–151, sitting cleanly between continuous `p1153` p. 147 and `p1156` p. 148; clean pp. 150–151 at `p1158`–`p1159`) and `p1212`–`p1213` (hand-obscured retakes of pp. 190–191, sitting cleanly between continuous `p1211` p. 203 and `p1214` p. 204; clean pp. 190–191 at `p1198`–`p1199`).
  - `p1230` unnumbered verso of p. 219 (`FINIS.` + `LONDON: PRINTED BY W. CLOWES, Northumberland-court.`)
  - `p1231`–`p1234` 4 unnumbered pages of J. Andrews’s Circulating Library notice, publisher’s book list, Terms of Subscription, and Conditions and Regulations (from the 1821 sheets; JSON only)
  - `p1235`–`p1237` blank flyleaves/endpaper · `p1238` back cover (barcode) · `p1239`–`p1243` Delete / Color Cards / White Cards (hidden)
- **Scan check:** All 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`), a pixel-extent height/corner check across all 472 prepared leaves (all text leaves uniform 119/120 paper height, zero torn corners or clipped margins), and 18 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0111`, `p0218`, `p1005`, `p1006`, `p1007`, `p1067`, `p1153`–`p1156`, `p1158`, `p1212`–`p1214`, `p1229`–`p1234`) inspected 2026-12-06; problems: none (two `Delete` retake pairs verified as duplicates). No illustrations or decorative ornaments (typographic rules only).

## Decisions
- Cover image: Vol. I title page (`p0005`) cropped from full-size colour scan, because front board (`p0001`) is plain dark library cloth with no title.
- Chapter openings use a tall initial followed by true small capitals (`I<sc>t</sc>`, `T<sc>he</sc>`), verified on `p0007`, `p1007`, and `p1067`.
- Volume II chapter numbering omits Chapter IV in print (jumping from Chapter III on p. 45 to Chapter V on p. 61 with continuous pagination); keep printed chapter numbering verbatim and record in `notes_on_text`.
- Scottish patronymic `M‘Kay` / `M’Kay` printed with turned comma (`‘`) in places (e.g. `p0111`, `p1007`, `p1158`) and apostrophe (`’`) in others (e.g. `p1153`); check consistency during Stage 3–4 review.
- Andrews Circulating Library pages (`p1231`–`p1234`) transcribed for JSON only (`kind: "advertisements"`, `reading: false`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-06 | Gemini Pro | 438 | 18 batches (`p0005`, `p0007`–`p0218`, `p1005`, `p1007`–`p1153`, `p1156`–`p1211`, `p1214`–`p1234`), 0 recitation blocks; `normalize.py` changed 209 files |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

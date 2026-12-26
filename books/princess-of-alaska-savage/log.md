# *The Princess of Alaska: A Tale of Two Countries* (Richard Henry Savage, 1894)

- **Slug:** `princess-of-alaska-savage`
- **IA item:** `princessofalaska00sava` (360 ppi, Thomas Fisher Rare Book Library, University of Toronto; 442 leaves)
- **Status:** Stage 4 complete — `preflight PASS`; ready for HTML visual check and `tools/publish.py princess-of-alaska-savage`.

## Preflight stamp

`preflight PASS: princess-of-alaska-savage v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, quote-balance 53, accents 5, rare-forms 6, serial-commas 3, missing-stop 4, lowercase-after-stop 6, catchwords 1 — tools@f81facd0d 2026-12-26`

## Stage 2–4 summary

- **Draft:** 8 leaves drafted directly (`p0005`, `p0007`, `p0009`, `p0056`, `p0057`, `p0059`, `p0061`, `p0062`); 412 leaves drafted via local Tesseract OCR + Gemini Pro JSONL corrections (`tools/ocr_fallback.py`, 6 chunks, 0 skipped).
- **Second pass (Flash):** `apply-verify` wrote 420/420 pages, 150 corrections applied, 0 skipped, 0 length outliers.
- **Blind Pro judge:** 83 spots on 74 pages (`verified`: 71, `draft`: 12).
- **`worddiff.py`:** `djvu=133092 ours=125667 flagged=97` — 0 dropped body lines (all flags are excluded ads, running heads, or IA OCR noise).
- **Fixes applied (verified on zoomed scan crops):**
  - Added blank leaf files `p0006.txt` (`[[page ?]]`) and `p0176.txt` (`[[page 170]]`).
  - Removed drop-head title and subtitle above `# Book I.` on `p0019`.
  - Marked broken sort / ink dropout on `p0146` as `wi[[supplied ld]] wailing wind!`.
  - Fixed 3 transcription misreads where the scan is right: `p0025` (`torever`→`forever`), `p0212` (`Maxutotf`→`Maxutoff`), `p0248` (`telegram ot`→`telegram of`).
  - Marked 13 confirmed compositor typos with `[[corr printed|corrected]]`: `p0049` (`monosylables`→`monosyllables`), `p0079` (`tryant’s`→`tyrant’s`), `p0096` (`sha!l`→`shall`), `p0123` (`ne`→`he`), `p0187` (`trcasure`→`treasure`), `p0188` (`Stat`→`Star`), `p0220` (`puzzed`→`puzzled`), `p0230` (`wiil`→`will`), `p0292` (`ths`→`the`), `p0328` (`thougnt`→`thought`), `p0389` (`amily`→`family`), `p0401` (`himseif`→`himself`), `p0413` (`portrai`→`portrait`).
  - Left real/variant words unmarked (`crepes`, `headquarter`, `catted`, `unearthy`, `wilfull`, `realty`).
  - Verified `p0008` printer’s imprint (`LD., PRINTERS, WHITEFRIARS.`) has worn comma tails; verified `p0252` (`[[cont]]` removed) and `p0306` (`[[cont]]` added).
- **`epubcheck`:** 0 fatals / 0 errors / 0 warnings. **LibreOffice ODT:** OK.

## Eligibility re-check (2026-12-26)

- Original English novel, published 1894 (`London: George Routledge and Sons, Limited`, Bradbury, Agnew, & Co. Ld., printers; Routledge’s Railway Library yellowback). Title page (`p0007`) confirms author Richard Henry Savage (1846–1903), year `1894`, and `[All rights reserved]`.
- Complete 360 ppi scan archive (`princessofalaska00sava_jp2.zip`, 278.1 MB, 442 leaves, zero internal `Delete` leaves).
- All 12 contact sheets visually inspected; printed folios verified across the book (every 20th leaf plus start/end leaves) with exact `folio == leaf - 6` continuity from `p0009` (p. 3) to `p0426` (p. 420, `THE END.`).
- Pixel-extent height scan across all 442 prepared leaves confirmed zero torn corners, clipped pages, or missing lines; only blank leaves (`p0006`, `p0176`), colour cards (`p0000`, `p0441`), front matter, and natural chapter-end short pages appeared as outliers.

## Leaf / page map (442 leaves: `p0000`–`p0441`)

| Leaves | Printed pp. | Contents | Drafted? |
|---|---|---|---|
| `p0000` | — | IA colour card | no |
| `p0001` | — | Front cover (yellowback; cropped to `images/cover.jpg`) | no |
| `p0002` | — | Inside front cover (Toronto library bookplate, Keen’s / Borwick’s ads) | no |
| `p0003`–`p0004` | — | Routledge’s Railway Library Advertiser (From Dawn Till Sunset; Mellin’s Food) | no |
| `p0005` | [1] | Half-title (`THE PRINCESS OF ALASKA.`, with pencil notes) | yes |
| `p0006` | [2] | Blank verso of half-title | no |
| `p0007` | [1] | Title page | yes |
| `p0008` | [2] | Printer’s imprint (`BRADBURY, AGNEW, & CO. LD., PRINTERS, WHITEFRIARS.`) | yes (`reading: false`) |
| `p0009`–`p0014` | 3–8 | Biographical sketch (“Won Sudden Fame. Colonel Savage as an Author.”) | yes |
| `p0015`–`p0018` | 9–12 | Contents (Books I–III) | yes |
| `p0019`–`p0038` | 13–32 | Book I: Hidden Treasure — Chapter I | yes |
| `p0039`–`p0063` | 33–57 | Chapter II | yes |
| `p0064`–`p0091` | 58–85 | Chapter III | yes |
| `p0092`–`p0125` | 86–119 | Chapter IV | yes |
| `p0126`–`p0175` | 120–169 | Chapter V | yes |
| `p0176` | 170 | Blank page before Book II | no |
| `p0177`–`p0199` | 171–193 | Book II: Under a New Flag — Chapter VI | yes |
| `p0200`–`p0224` | 194–218 | Chapter VII | yes |
| `p0225`–`p0250` | 219–244 | Chapter VIII | yes |
| `p0251`–`p0273` | 245–267 | Chapter IX | yes |
| `p0274`–`p0300` | 268–294 | Chapter X | yes |
| `p0301`–`p0335` | 295–329 | Book III: The Claws of Midas — Chapter XI | yes |
| `p0336`–`p0358` | 330–352 | Chapter XII | yes |
| `p0359`–`p0383` | 353–377 | Chapter XIII | yes |
| `p0384`–`p0403` | 378–397 | Chapter XIV | yes |
| `p0404`–`p0426` | 398–420 | Chapter XV (ends `THE END.` + printer’s imprint) | yes |
| `p0427`–`p0439` | 421–433 | Publisher’s advertisements (Routledge’s novels, Harlene, Alkaram, Jackson’s) | no |
| `p0440` | — | Back cover (Brooke’s Soap — Monkey Brand) | no |
| `p0441` | — | IA colour card | no |

**Drafted leaves:** `p0005`, `p0007`–`p0175`, `p0177`–`p0426` (420 leaves).
**Excluded leaves:** `p0000`–`p0004`, `p0006`, `p0176`, `p0427`–`p0441` (22 leaves).

## Images

- `images/cover.jpg` (636×1000, quality 75): colour front yellowback cover (`p0001`), visually verified.
- No interior plates, illustrations, or ornaments present.

## Quirks noted during Stage 1

- Pencil bibliographical notes on half-title (`p0005`: “mu 85”, “1st English edition”, “‘yellow back’”, “W.H. Smith & Son blind stamp”, “THIS TITLE NOT IN WRIGHT.”, “not in Sadleir or Wolff”) — omit manuscript notes when transcribing `p0005`.
- Title-page verso (`p0008`) has Bradbury, Agnew printer’s imprint (keep in JSON only).
- Frequent exclamation marks followed by em-dashes (`!—`, `!——`) and italics throughout Savage’s prose; watch carefully during verification.
- Printed typo already spotted on `p0220` (`puzzed` for `puzzled`) during folio spot-check — verify on magnified crop in Stage 4.
- `p0009`–`p0014` is a contemporary biographical sketch (“Won Sudden Fame. Colonel Savage as an Author.”) inside the book’s own pagination (pp. 3–8).

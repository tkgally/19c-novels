# Baffled Schemes: A Novel — Anonymous (1867)

IA: `baffledschemesno00unse` (Library of Congress; 178 prepared leaves, 300 ppi).
Eligibility: re-checked 2026-12-23: original English sensation/mystery novel published anonymously in 1867 (Boston: Loring, 1 vol., first ed.; Wright II, 178). Not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page; no post-1914 reset print edition (only POD scan replicas) or free digital reading text. Published 1867 (< 1914) satisfies Rule 5.

## Status
Stage reached: preflight PASS, HTML preview verified | Next step: publish (`@publisher`)

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`–`p0003`: marbled library rebinding cover, LC bookplate, marbled endpaper
- `p0004`–`p0008`: blank flyleaves
- `p0009`: title page (`BAFFLED SCHEMES. / A Novel. / LORING, Publisher, / 319 WASHINGTON STREET, / BOSTON. / 1867.`)
- `p0010`: copyright verso (`A. K. LORING` / `ROCKWELL & ROLLINS, STEREOTYPERS AND PRINTERS, 122 WASHINGTON STREET, BOSTON.`)
- `p0011`–`p0093`: novel text, pp. [3]–85 (two-column stereotype print, Chapters I–XXIV)
- `p0094`–`p0095`: uncropped duplicate camera shots (`Delete` in `_scandata.xml`, listed in `source.hidden_leaves`; text continuous from `p0093` p. 85 to `p0096` p. 86)
- `p0096`–`p0169`: novel text, pp. 86–159 (`THE END.`, Chapters XXV–XLIV)
- `p0170`–`p0177`: blank flyleaves, marbled endpapers, back cover, colour card

Scan check: all 5 contact sheets and 15 full-size leaves (`p0009`–`p0014`, `p0035`, `p0060`, `p0080`, `p0093`, `p0096`, `p0115`, `p0140`, `p0160`, `p0169`) inspected 2026-12-23; problems: light grease/water stains on `p0012`–`p0014` (all text underneath completely legible); `p0094`–`p0095` are harmless `Delete` duplicate shots between continuous pp. 85–86. Zero missing, clipped, or obscured text pages.

## Decisions
- Cover image (`images/cover.jpg`, 593×1000 px) cropped from full-colour title page `p0009` because outer board `p0001` is an untitled library rebinding; visually verified with `view_file`.
- Pages `p0011`–`p0169` are double-column; left column transcribed top-to-bottom followed by right column top-to-bottom, joining mid-page paragraphs across the column break without `[[cont]]` and omitting running heads (`BAFFLED SCHEMES.`), drop-head title on `p0011`, and bottom printer's signatures.
- 154 text pages (`p0011`–`p0023`, `p0027`–`p0093`, `p0096`–`p0169`) hit an automated recitation filter during direct Pro drafting and were drafted via `tools/ocr_fallback.py` using column-split `OMP_THREAD_LIMIT=1` Tesseract + Gemini Pro JSONL corrections against the scan (0 skipped patches), followed by full independent Gemini Flash second-pass verification, blind Gemini Pro A/B judging, and scan-crop inspections.
- 13 unmistakable printer's errors marked with `[[corr printed|corrected]]` after scan inspection (`p0011` `fire.`→`fire`, `p0023` `hubub`→`hubbub`, `p0035` `really,”`→`really,`, `p0051` `uubroken`→`unbroken`, `p0068` `it?’”`→`it?’`, `p0106` `himself;`→`himself.`, `p0114` `“but`→`but`, `p0122` `agreeble`→`agreeable`, `p0147` `affairs`→`affairs.`, `p0153` `minged`→`mingled`, `p0162` `requird`→`required`, `p0167` `him`→`him.`, `p0169` `deserve.”`→`deserve,”`). Dialect (`frinds`, `sind`), cryptograph (`feem`), and unaccented ALL-CAPS subtitle (`The Fete Champetre.`) preserved as printed.
- All 15 page-break hyphen joins verified as standard unhyphenated words (`keep_hyphens` empty).
- Full-volume `worddiff.py` against `baffledschemesno00unse_djvu.txt`: `djvu=126261 ours=124523 flagged=6` — all 6 flags verified on scans (`p0009`/`p0169` endpaper noise, `p0013` stain/column garble, `p0075` column-order swap in `_djvu.txt`); **0 dropped lines or sentences**.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-23 | Gemini Pro | 5 | `p0009`–`p0010`, `p0024`–`p0026`; remaining 154 hit recitation filter |
| Draft (fallback) | 2026-12-23 | Tesseract (2-col split) + Gemini Pro JSONL | 154 | 8 batches (`fb-01`–`fb-08`), 0 skipped patches |
| Second pass (verify) | 2026-12-23 | Gemini Flash | 159 | 8 batches; 99 corrections applied (18 words, 33 punct, 48 markup), 0 skipped |
| Blind A/B judge | 2026-12-23 | Gemini Pro | 40 (51 spots) | 44 verified, 6 draft, 1 neither; all 16 report items + 15 unjudged markup edits + 1 `[[cont]]` edit checked on scans (6 false Flash italic edits reverted, 4 judge items corrected from scans) |
| Preflight & HTML check | 2026-12-23 | — | 159 | `preflight PASS` (0 to fix, 0 waived; epubcheck 0/0/0; ODT LibreOffice OK); HTML preview (`index.html`, `01.html`, `02.html`, `45.html`) verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | `preflight PASS: baffled-schemes-anonymous v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, quote-balance 5, accents 4, rare-forms 8, lowercase-after-stop 10 — tools@733bde860 2026-12-23` | pending periodic corpus audit | 159 pages, 45 divisions (title page + Ch. I–XLIV), 124,523 words, 154 fallback pages, 13 `[[corr]]` |

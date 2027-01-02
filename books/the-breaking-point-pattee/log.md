# The Breaking-Point — Fred Lewis Pattee (1912)

IA: `breakingpoint00pattiala` (University of California Libraries; 426 leaves; no `_scandata.xml`).
Eligibility: re-checked 2027-01-02: `check_duplicate.py` PASS — 0 matches ≥ 10.0% across 446 published novels (highest: `larger-faith-coulter`: 0.01%, 9/64500 shared 8-word sequences).

## Status
Stage reached: Ready to publish (`preflight PASS`) | Next step: `@publisher` publishes v1

## Page map
- `p0001`: front cover (green ribbed cloth, gold-stamped title & author; cropped as `images/cover.jpg`)
- `p0002`: inside front cover (UC San Diego Library bookplate)
- `p0003`–`p0004`: blank front flyleaves
- `p0005`: half-title (“THE BREAKING-POINT”)
- `p0006`: blank
- `p0007`: title page (pencil `19342` top right; Small, Maynard & Co. device “SCIRE QVOD SCIENDVM”)
- `p0008`: copyright page (“Copyright, 1912 / By Small, Maynard & Company / (Incorporated) / Entered at Stationers’ Hall”)
- `p0009`: epigraph (“If beauty have a soul.” — *Troilus and Cressida*.)
- `p0010`: blank
- `p0011`: printed Contents (Chapters I–XXI, pp. 1–388)
- `p0012`: blank
- `p0013`–`p0404`: main text, pp. 1–392 (continuous 1-to-1 correspondence; `p0404` ends “THE END”)
  - Ch. I: `p0013`–`p0042` (pp. 1–30)
  - Ch. II: `p0043`–`p0060` (pp. 31–48)
  - Ch. III: `p0061`–`p0089` (pp. 49–77)
  - Ch. IV: `p0090`–`p0110` (pp. 78–98)
  - Ch. V: `p0111`–`p0138` (pp. 99–126)
  - Ch. VI: `p0139`–`p0160` (pp. 127–148)
  - Ch. VII: `p0161`–`p0181` (pp. 149–169)
  - Ch. VIII: `p0182`–`p0203` (pp. 170–191)
  - Ch. IX: `p0204`–`p0217` (pp. 192–205)
  - Ch. X: `p0218`–`p0232` (pp. 206–220)
  - Ch. XI: `p0233`–`p0258` (pp. 221–246)
  - Ch. XII: `p0259`–`p0271` (pp. 247–259)
  - Ch. XIII: `p0272`–`p0296` (pp. 260–284)
  - Ch. XIV: `p0297`–`p0312` (pp. 285–300)
  - Ch. XV: `p0313`–`p0333` (pp. 301–321)
  - Ch. XVI: `p0334`–`p0345` (pp. 322–333)
  - Ch. XVII: `p0346`–`p0356` (pp. 334–344)
  - Ch. XVIII: `p0357`–`p0375` (pp. 345–363)
  - Ch. XIX: `p0376`–`p0384` (pp. 364–372)
  - Ch. XX: `p0385`–`p0399` (pp. 373–387)
  - Ch. XXI: `p0400`–`p0404` (pp. 388–392)
- `p0405`–`p0406`: blank
- `p0407`–`p0419`: publisher’s advertisements (Small, Maynard & Company)
- `p0420`–`p0427` (note: `p0423` absent in IA zip): back flyleaves, barcode, endpapers, rear cover, colour card

Scan check: all 11 contact sheets and full-size samples (`p0001`, `p0007`, `p0008`, `p0011`, `p0013`, `p0402`, `p0403`, `p0404`) checked 2027-01-02; pixel-extent height scan across all 426 leaves confirms 24 short ink-bottom pages (all front matter, chapter endings, or barcode). No torn corners, missing pages, or unreadable text. Minor ink specks/smudges on `p0402`–`p0403` are fully legible. No interior illustrations.

## Decisions
- Cover image: `images/cover.jpg` (652×1000) cropped from full-colour `p0001` (`0.04,0.005,0.995,0.995`, max 1000 px, visually verified).
- Title-page publisher’s device: `images/p0007-1.jpg` (281×400, greyscale, cropped from full-colour `p0007`, `0.37,0.48,0.61,0.69`, visually verified).
- No interior illustrations or drop-cap ornaments.
- Draft range: `p0005`–`p0419` (415 leaves: half-title through Small, Maynard & Company advertisements).
- `p0024` (p. 12): vertical paper fold near right edge obscures 1–3 chars at line ends; reconstructed cleanly from context.
- `p0049` (p. 37): verified slanted italic question mark in `<i>affaire du cœur?</i>”`.
- `p0013` (p. 1): removed drop-head title `THE BREAKING-POINT` above `# Chapter I`.
- `p0194` (p. 182): marked printed period typo as `she sank back[[corr .|,]] laughing hysterically.`
- `keep_hyphens`: `["p0047", "p0144", "p0179"]` (`sleepy-hollow`, `self-defense`, `half-heard`).
- `Epigraph` (`p0009`): marked `reading: true` in `book.json`.
- `missing-stop` (25 items): all reverential capitals (`He`, `His`) referring to Christ or God.
- `worddiff` vs `breakingpoint00pattiala_djvu.txt`: `djvu=89287 ours=87112 flagged=3` (`p0005` library stamp, `p0414` ad OCR noise, `p0419` back endpaper noise); 0 dropped lines/sentences.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2027-01-02 | Gemini Pro | 27 | `p0005`–`p0014`, `p0016`–`p0020`, `p0030`, `p0055`, `p0080`–`p0089` |
| Draft (fallback) | 2027-01-02 | Tesseract + Gemini Pro JSONL | 388 | 8 splits, 2,028 patches, 0 bad lines, 0 skipped; `p0405`–`p0406` blank |
| Verify | 2027-01-02 | Gemini Flash | 415 | 17 batches, 9 corrections applied, 0 skipped |
| Judge (blind) | 2027-01-02 | Gemini Pro | 5 | 6 spots (`verified`: 6, all `high` confidence, 0 flagged) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-02 | `preflight PASS: the-breaking-point-pattee v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 4, openings 3, verse-joins 1, rare-forms 1, missing-stop 25 — tools@f5c7b77e6 2027-01-02` | — | First publication; 1 `[[corr]]`, 0 `[[supplied]]`, 0 waivers; Drive `1UsSWaHSfWHOqDzPXWIheRhNDKiwHaLGb` |

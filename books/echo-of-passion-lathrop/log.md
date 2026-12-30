# An Echo of Passion — George Parsons Lathrop (1882)

IA: `echoofpassion00lath` (Boston Public Library; 258 leaves, 360 ppi, `_jp2.zip`, `_scandata.xml`).
Eligibility: re-checked 2026-12-30: complete BPL scan of 1882 Houghton, Mifflin and Company edition (Boston; The Riverside Press, Cambridge); original English novel by George Parsons Lathrop (1851–1898), published 1882; no free reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Online Books Page (HathiTrust scan only); no real post-1914 print edition (only POD scan reprints such as Forgotten Books Classic Reprint); public domain.

## Status
Stage reached: preflight PASS | Next step: verifier review and publish

## Decisions (added)
- Drive cache: 6 parts (41.8 MB) uploaded to per-book folder `1_swxoSt8gVeElUCsyQpwUY99YsFLOYEZ`.
- Draft scope: `p0007`–`p0234` (228 leaves: title page, copyright verso, pp. 5–230). Sixteen pages of publisher’s advertisements (`p0235`–`p0250`) not transcribed (noted in `omitted_from_reading`).
- Title-page publisher’s shield device cropped from full-colour `p0007` (`images/p0007-1.jpg`, 400×363 px, centered, added to `ornaments`).
- Drop-head title `AN ECHO OF PASSION.` removed above `# I.` on `p0009`.
- `[[cont]]` added on `p0022` verified flush-left on scan.
- Blind Pro judge spots (all 3 verified on full-size scans): `p0060` (`come here.”`), `p0111` (`at any rate.”`), `p0218` (`conscious: “All these` — colon confirmed).
- Observe lists verified on scans: `p0010` (`physi— physiological`, genuine false start), `p0069` (`tooted`, genuine word), `p0161` (`[[corr have|have.]] When`, omitted period marked with wide sentence gap on scan), all 10 `hyphen-joins` ordinary single words, `serial-commas` note is a 2-item verb phrase (false alarm).
- `worddiff.py`: `djvu=43829 ours=39697 flagged=14` — zero dropped body words/lines; all 14 flags are bookplate noise (`p0007`), running heads/page numbers (`p0055`, `p0104`, `p0114`, `p0121`, `p0123`, `p0125`, `p0145`, `p0175`, `p0187`, `p0194`, `p0195`, `p0232`), and omitted publisher’s advertisements (`p0234`).

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (cloth, passionflower design; saved as `images/cover.jpg`)
- `p0002`–`p0006`: endpaper, bookplate/pastedown, blank flyleaves
- `p0007`: title page (`kind: "titlepage"`; shield device `images/p0007-1.jpg`)
- `p0008`: copyright verso (`kind: "front"`, `reading: false`)
- `p0009` (p. 5): Chapter I (`I.`)
- `p0030` (p. 26): Chapter II
- `p0048` (p. 44): Chapter III
- `p0061` (p. 57): Chapter IV
- `p0084` (p. 80): Chapter V
- `p0120` (p. 116): Chapter VI
- `p0136` (p. 132): Chapter VII
- `p0151` (p. 147): Chapter VIII
- `p0176` (p. 172): Chapter IX
- `p0190` (p. 186): Chapter X
- `p0200` (p. 196): Chapter XI
- `p0207` (p. 203): Chapter XII
- `p0220` (p. 216): Chapter XIII
- `p0234` (p. 230): end of novel (`“Good-by!”`)
- `p0235`–`p0250`: publisher’s advertisements (16 pp., Houghton, Mifflin and Co.; not transcribed)
- `p0251`–`p0256`: blank flyleaves, barcode pastedown, endpaper, back cover
- `p0257`: colour card (`hidden_leaves`)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), `scandata.xml` page-number continuity (`p0010`–`p0234` = pp. 6–230, zero gaps), pixel-extent height check (225 leaves checked, zero short/torn pages), and full-size sample (`p0001`, `p0007`, `p0008`, `p0009`, `p0010`, `p0022`, `p0030`, `p0060`, `p0069`, `p0084`, `p0111`, `p0120`, `p0151`, `p0161`, `p0168`, `p0191`, `p0218`, `p0220`, `p0234`) checked 2026-12-30; problems: none.

## Decisions
- `cover.jpg`: resized from full-colour front cover `p0001` (625×1000 px, JPEG quality 75). Title and author are clearly readable.
- `source.hidden_leaves`: strictly `[0, 257]` (`addToAccessFormats="false"` in `_scandata.xml`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-30 | Gemini Pro | 120 | Direct drafting across 10 batches; 108 pages hit/bailed on recitation filter |
| OCR fallback | 2026-12-30 | Tesseract + Gemini Pro | 108 | `tools/ocr_fallback.py` JSONL patches across 5 tasks; 108/108 applied |
| Verify | 2026-12-30 | Gemini Flash | 228 | 10 batches; 7 corrections (4 markup, 1 word, 2 punctuation), 0 skipped |
| Blind judge | 2026-12-30 | Gemini Pro | 3 | 3 spots (`verified: 2`, `draft: 1`); all 3 confirmed on scans |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: echo-of-passion-lathrop v1 — 0 to fix, 0 waived; to look at: hyphen-joins 10, rare-forms 2, serial-commas 1 — tools@47cbf827d 2026-12-30` | — | Published v1 (374th novel); `epubcheck` 0/0/0, LibreOffice ODT OK |

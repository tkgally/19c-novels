# The History of Charlotte Villars — Isaac Mukins (1756)

IA: `bim_eighteenth-century_the-history-of-charlotte_mukins-isaac_1756` (Internet Archive / BIM microfilm, 800 ppi; 283 leaves, 0 hidden leaves in `_scandata.xml`).
Eligibility: Checked 2026-12-16 (recorded in `data/queue.json`): Rule 1: complete 800 ppi BIM microfilm scan on IA with `_jp2.zip` (283 images, 0 Deletes, continuous pp. 1–261 ending cleanly “FINIS.”); Rule 2: original English novel published 1756 (London: S. Crowder and H. Woodgate, 1 vol.); Rule 3: no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page; Rule 4: no post-1914 print edition (only 1756 edition, microform, and 2018 POD scan replica); Rule 5: published before 1914.

## Status
Stage reached: Stage 4 complete (all judge spots, 15 Flash markup edits, `p0129` `[[cont]]`, long-`ſ` `f↔s` and 1-letter sweeps, `worddiff.py`, chapter/front/verse/ads spot-reads, 46 `[[corr]]` verified on crops, `book.json` finalized; `preflight.py --skip-epubcheck --skip-odt` reports `0 to fix, 0 waived`) | Next step: Full `preflight.py` (with `epubcheck` and LibreOffice ODT), HTML visual check, and publish (`@coordinator`).

## Page map
- `p0000`: Title page (recto, [i]) — cropped as `images/cover.jpg` (577×1000) and fleuron vignette `images/p0000-1.jpg` (448×463)
- `p0001`: blank verso ([ii]) — `[[blank]]` page file
- `p0002`–`p0003`: Dedication to Lord Viscount Mayo, signed Isaac Mukins (pp. iii–iv)
- `p0004`–`p0010`: The Contents (pp. v–xi; `kind: "contents"`, JSON only)
- `p0011`: blank verso ([xii]) — `[[blank]]` page file
- `p0012`–`p0024`: Body pp. 1–13 (`p0012` drop-head title + Chap. I; `p0020` Chap. II)
- `p0025`–`p0028`: Duplicate microfilm camera retakes of pp. 12–13 (`p0025`–`p0026` and `p0027`–`p0028` duplicate `p0023`–`p0024`) — excluded (`source.hidden_leaves`)
- `p0029`–`p0246`: Body pp. 14–231 (`p0035` Chap. III; `p0042` Chap. IV; `p0052` Chap. V; `p0061` Chap. VI; `p0067` Chap. VII; `p0076` Chap. VIII; `p0092` Chap. IX; `p0102` Chap X; `p0115` Chap. XI; `p0126` Chap. XII; `p0134` Chap. XIII; `p0148` Chap XIV; `p0168` Chap. XV; `p0180` Chap. XVI; `p0195` Chap. XVII; `p0205` Chap XVIII; `p0218` Chap. XIX; `p0230` Chap. XX)
- `p0247`–`p0248`: Duplicate microfilm camera retake of pp. 230–231 (duplicates `p0245`–`p0246`) — excluded (`source.hidden_leaves`)
- `p0249`–`p0278`: Body pp. 232–261 (`p0249` Chap. XXI; `p0266` Chap. XXII; `p0278` ends cleanly `F I N I S.`)
- `p0279`–`p0281`: Publisher’s advertisements (Stanley Crowder and Henry Woodgate; `kind: "advertisements"`, JSON only)
- `p0282`: blank back flyleaf — omitted (after last transcribed leaf)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), pixel-extent height check across all 283 prepared leaves (median ink height 1656 px, width 953 px; 0 torn/short/anomalous pages), and 16 full-size leaves (`p0000`, `p0002`, `p0003`, `p0004`, `p0012`, `p0023`, `p0027`, `p0064`, `p0102`, `p0144`, `p0207`, `p0208`, `p0245`, `p0247`, `p0278`, `p0279`) checked 2026-12-16; problems: none (0 missing, clipped, or obscured pages; 6 duplicate camera retake leaves identified and excluded cleanly).

## Decisions
- Drive cache: 8 parts (56.2 MB) uploaded to Drive folder `charlotte-villars-mukins` (`1J8jLRD2rN48M0BAELf0jDg50fXpLcbFG`).
- Images: `images/cover.jpg` cropped from full-colour `p0000` (577×1000 px), and title-page printer’s fleuron cropped to `images/p0000-1.jpg` (448×463 px, registered in `ornaments`), both visually verified. No woodcut headpieces, tailpieces, or plates in the volume (double rules on `p0002`, `p0004`, `p0012`).
- Typography notes:
  - Heavy use of long `ſ` (`ſ` → `s`) and `ct`/`st` ligatures throughout; full `f↔s` and 1-letter sweeps run across all tokens (including capitalized/italicized words) with 0 remaining `f↔s` confusions.
  - Bottom-right catchwords on every page and printer’s signatures (`A 2`, `A 3`, `B`..`M` + numerals) at bottom center omitted.
  - Drop-head title `THE HISTORY OF CHARLOTTE VILLARS.` above `CHAP. I.` on `p0012` omitted so Chapter I opens cleanly.
  - Chapter openings use 2-line drop capitals followed by full capitals (`SOME`, `THE`, `PERMIT`), transcribed as full capitals; all 22 chapter headings, subtitles, and `p0004`–`p0010` Contents verified against the page images.
  - `keep_hyphens`: `["p0083", "p0123", "p0261"]` (`Game-keeper`, `to-morrow`, `Sessions-Paper`); `toc.subtitles = "all"`.
  - Blank versos (`p0001`, `p0011`) added as `[[blank]]` page files; 6 duplicate camera retakes (`p0025`–`p0028`, `p0247`–`p0248`) recorded in `source.hidden_leaves`.
  - 46 unmistakable 1756 printer’s errors marked `[[corr printed|corrected]]` (42 in reading text, 4 in advertisements) after magnified scan-crop verification; 18th-century spellings (`intirely`, `Knowlege`, `acknowleged`, `Expences`, `chuse`, `shew`, `grosly`, `Falacy`, `Monastry`, `falt’ring`, `Ecclaircisement`, `Villar’s`) retained untouched.
  - Stage 4 preflight (`--skip-epubcheck --skip-odt`): `preflight INCOMPLETE: charlotte-villars-mukins v1 — 0 to fix, 0 waived; skipped: epubcheck, odt; to look at: hyphen-joins 8, rare-forms 3 — tools@8a4101d79 2026-12-16`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-16 | charlotte (book-lead) | 283 leaves (274 to transcribe) | IA fetch, prep, 8 contact sheets + 16 full leaves + height check PASS; 8 Drive parts uploaded; cover.jpg cropped; 11 draft batches prepared |
| Stage 2 draft | 2026-12-16 | gemini-pro | 274 (11 batches) | 0 recitation blocks; normalized |
| Stage 3 verify & judge | 2026-12-16 | gemini-flash / gemini-pro | 274 verify / 12 spots | Review: 16 markup, 6 punctuation, 6 words; blind Pro judge: 11 verified, 1 draft |
| Stage 4 cleanup & preflight | 2026-12-16 | Stage 4 worker | 276 page files (incl. 2 `[[blank]]`) | Checked `p0129` `[[cont]]`, all 15 Flash markup edits (reverted bogus ones), all 12 judge spots on crops, `f↔s` + 1-char sweeps, `worddiff.py` (`djvu=68017 ours=57915`), front matter/verse/ads/all 22 chapter headings; 46 `[[corr]]`; cropped `p0000-1.jpg`; finalized `book.json` (`56,125` reading words, 114-word summary); `preflight --skip-epubcheck --skip-odt`: `0 to fix, 0 waived` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: charlotte-villars-mukins v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, rare-forms 3 — tools@8185b97c4 2026-12-16` | periodic | First publication (193rd novel; 56,125 reading words; 24 reading divisions; title-page cover, fleuron ornament `p0000-1`, & carousel). |

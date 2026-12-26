# A Fair Saxon: A Novel — Justin McCarthy (1890)

IA: `fairsaxonnovel00mcca` (University of Illinois Urbana-Champaign; 436 leaves in scan, 500 ppi).
Eligibility: re-checked 2026-12-25: original English novel by Justin McCarthy (1830–1912), first published 1873; single-volume Chatto & Windus Piccadilly Novels “New Edition” (London, 1890). Complete scan with `_jp2.zip`, `_scandata.xml`, and `_djvu.txt`. Not in Project Gutenberg, Standard Ebooks, English Wikisource (links to IA only), Faded Page, or The Online Books Page. No post-1914 print edition found. Rule 5 met (published 1890, author died 1912).

## Status
Stage reached: preflight PASS (ready to publish) | Next step: `tools/publish.py fair-saxon-mccarthy`

## Page map
- `p0000`: colour card
- `p0001`: front cover (dark blind-stamped cloth)
- `p0002`: library bookplate (UIUC, 823 M122f 1890)
- `p0003`–`p0004`: blank / front endpapers
- `p0005`–`p0006`: front publisher’s advertisements (“The Piccadilly Novels”, pp. [1]–2)
- `p0007`: title page (*A Fair Saxon. A Novel.*, Chatto & Windus, 1890, with publisher’s device `images/p0007-1.jpg`; also used as `images/cover.jpg`)
- `p0008`: blank verso (IA digitization stamp; in `source.hidden_leaves`)
- `p0009`–`p0293`: novel body, Chapter I (unnumbered p. [1]) to printed p. 285 (continuous, no gaps)
- `p0294`–`p0295`: duplicate uncropped scans of printed pp. 286–287 (marked `Delete` in `scandata.xml`; in `source.hidden_leaves`)
- `p0296`–`p0396`: novel body, printed pp. 286–386 (ending “THE END.” on `p0396`, continuous, no gaps)
- `p0397`: Chatto & Windus publisher’s device (verso of p. 386)
- `p0398`: blank
- `p0399`–`p0430`: rear publisher’s catalogue (32 pp., numbered [1]–32)
- `p0431`–`p0433`: blank / rear endpapers
- `p0434`: rear cover
- `p0435`: colour card

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), 12 full-size sample leaves (`p0001`, `p0005`–`p0009`, `p0294`–`p0297`, `p0396`, `p0397`), and full-book pixel-extent check (436 leaves, median 1122×1800, 0 outliers >8%) checked 2026-12-25. Problems: `p0294`–`p0295` are uncropped duplicates of pp. 286–287 (cleanly replaced by `p0296`–`p0297`); otherwise none.

## Decisions
- Omit `p0294`–`p0295` (duplicate `Delete` leaves of pp. 286–287) and `p0008` (blank verso with IA stamp) via `source.hidden_leaves`.
- Draft leaves: `p0007` (title page, direct transcription) and `p0009`–`p0293,p0296`–`p0396` (386 body leaves via `ocr_fallback.py` after direct Pro fast-bailed on recitation blocks; 387 leaves total).
- Cover image `images/cover.jpg` cropped from crisp title page `p0007` (front cover `p0001` is dark blind-stamped cloth); carousel kind `title`.
- Title-page publisher’s device cropped to `images/p0007-1.jpg` (listed in `ornaments`).
- `keep_hyphens: ["p0163", "p0309"]` (`self-conceit`, `chimney-piece`).
- Scan-verified judge & unjudged inline markup fixes: `p0009` `A <sc>pine tree</sc>` (worn `P`), `p0089` `[[corr replied|replied.]]`, `p0134` roman `it`, `p0140` roman `there`, `p0184` `<i>young</i>`, `p0244` `with <i>you</i> life`, `p0305` `[[corr a|at]]`, `p0315` `“<i>pseudo</i>-representative,”`.
- Preflight observe-list scan checks: `p0063` `[[corr their.|their]]`, `p0096` `[[corr J|I]]`, `p0107` `[[corr shrould|should]]`, `p0217` `[[corr half-contemptnous|half-contemptuous]]`, `p0304` `[[corr once|once.]]`, `p0364` `[[corr mistaken|mistaken.]]`; kept `p0066` `spirt`, `p0165` `hest`, `p0235` `croquêt`, `p0239` `thicke`, `p0249` `quìvering`, `p0369` `if He`. Verified printed typos `p0040` `[[corr nd|and]]`, `p0043` `[[corr əH|He]]`, `p0051` `[[corr go|so]]` & `[[corr loves|gloves]]`, `p0269` `[[corr criminalty|criminality]]`, `p0278` `[[corr ..|.]]`, `p0330` `[[corr sofa.|sofa,]]`, `p0352` `[[corr forhead|forehead]]` & `[[corr Madame’s Pinel’s|Madame Pinel’s]]`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (probe) | 2026-12-25 | Pro | 0 | Batches 01, 06, 12 fast-bailed on recitation blocks; `p0007` transcribed directly |
| Fallback draft | 2026-12-25 | Tesseract + Pro JSONL | 386 | 13 tasks, 0 recitation blocks, 9 skipped patches resolved |
| Second pass | 2026-12-25 | Flash | 387 | 16 batches, 72 edits (24 words, 35 markup, 13 punctuation), 0 skipped |
| Blind judge | 2026-12-25 | Pro | 33 | 37 spots (`verified`: 36, `draft`: 1); 10 in `report.txt` checked on scans |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-25 | `preflight PASS: fair-saxon-mccarthy v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, quote-balance 6, accents 3, rare-forms 3, missing-stop 1, catchwords 1 — tools@669dbcb4e 2026-12-26` | — | 158,525 words; 40 `[[corr]]`; W3C epubcheck 0/0/0; ODT OK; worddiff 0 dropped lines |

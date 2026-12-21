# Life’s Promise to Pay — Clara L. Conway (1876)

IA: `lifespromisetopa00conw` (The Library of Congress; 308 leaves, 300 ppi).
Eligibility: re-checked 2026-12-21: original English novel published 1876 (Philadelphia: J. B. Lippincott & Co.); no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, A Celebration of Women Writers, or Penn Online Books Page; no post-1914 print edition found via Open Library or Google Search; complete Library of Congress scan with `_jp2.zip`.

## Status
Stage reached: Published v1 | Next step: —

## Page map
- `p0000` colour card
- `p0001` front cover (plain cloth, no title lettering)
- `p0002`–`p0006` blank endpapers / flyleaves
- `p0007` title page (`LIFE'S PROMISE TO PAY. / A NOVEL. / BY CLARA L. CONWAY. / PHILADELPHIA: J. B. LIPPINCOTT & CO. 1876.`)
- `p0008` copyright page (`Entered, according to Act of Congress, in the year 1876...`)
- `p0009` dedication (`JOINTLY INSCRIBED TO CHARLES KORTRECHT, ESQ., AND MRS. MARY DOYLE CANNAVAN.`)
- `p0010` blank verso
- `p0011`–`p0013` Contents (printed pp. 5–7)
- `p0014` blank verso (p. [8])
- `p0015`–`p0054` Book I (“Ruth Gleaning.”), Chapters I–XV (pp. 9–48)
- `p0055`–`p0111` Book II (Among the Reapers), Chapters XVI–XXX (pp. 49–105)
- `p0112`–`p0166` Book III (Golden Grain), Chapters XXXI–XLII (pp. 106–160)
- `p0167`–`p0228` Book IV (Gathered), Chapters XLIII–LIII (pp. 161–222)
- `p0229`–`p0299` Book V (Garnered), Chapters LIV–LXX (pp. 223–293)
- `p0300` Finale (p. 294)
- `p0301`–`p0305` blank flyleaves / endpapers
- `p0306` back cover (Library of Congress barcode)
- `p0307` colour card

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), pixel-extent height scan across all 308 prepared leaves, `scandata.xml` continuity check (printed pp. 5–294, 0 gaps, 0 duplicates), and 12 full-size leaves (`p0007`, `p0008`, `p0009`, `p0011`, `p0015`, `p0055`, `p0112`, `p0167`, `p0191`, `p0229`, `p0270`, `p0300`) checked 2026-12-21; problems: none.

## Decisions
- Front cover (`p0001`) has no readable title lettering; using full-colour crop of title page (`p0007`) as `images/cover.jpg` (523×1000; carousel kind: `title`).
- No illustrations or pictorial ornaments in the volume (only standard printer’s rules).
- Transcribe range: `p0007`–`p0300` (294 leaves; includes blank versos `p0010`, `p0014`).
- `keep_hyphens`: `["p0042", "p0292"]` (`newly-awakened`, `long-past`).
- Omitted drop-head book title `LIFE’S PROMISE TO PAY.` above `# Book I.` on `p0015`.
- Removed mid-page `[[cont]]` after `</verse>` on `p0032` and `p0231`, and stanza-opening `[[cont]]` on `p0141` and `p0261`.
- Confirmed 4 printed misprints on magnified scan crops and marked with `[[corr]]`: `p0051` (`[[corr ”|’]]`), `p0141` (`[[corr that|than]]`), `p0181` (`[[corr mere.|mere]]`), `p0200` (`[[corr read.|read]]`).
- Verified 2 unjudged Flash markup edits on scan (`p0068` `musing` roman; `p0208` `<i>never!</i>` italic restored) and 5 judge report spots on scan (`p0086` and `p0191` dust specks removed; `p0051`, `p0183`, `p0207` confirmed).
- Full-volume `worddiff.py` against `lifespromisetopa00conw_djvu.txt`: 0 dropped lines/words (all 42 flagged spans are running headers or endpaper OCR noise; ~65,887 reading words / 69,466 total words).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-21 | — | p0000–p0307 | IA fetch, prep_pages, contact sheets, completeness check, Drive cache (7 parts), cover crop, 12 draft batches |
| Draft | 2026-12-21 | Gemini Pro | p0007–p0300 | 294/294 complete, 0 recitation blocks; `normalize.py`: 158 files |
| Second pass | 2026-12-21 | Gemini Flash | p0007–p0300 | 294/294 verified, 11 corrections applied (0 skipped/unapplied), 9 spots to judge |
| Blind judge | 2026-12-21 | Gemini Pro | 9 pages (9 spots) | 6 verified, 2 draft, 1 neither; all 5 `judge/report.txt` items + 2 markup edits verified on scan crops |
| Preflight | 2026-12-21 | — | p0007–p0300 | `preflight PASS: lifes-promise-to-pay-conway v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 4, verse-joins 10, accents 2, missing-stop 11, catchwords 1 — tools@528e7f251 2026-12-21` (epubcheck 0/0/0, ODT OK) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: lifes-promise-to-pay-conway v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 4, verse-joins 10, accents 2, missing-stop 11, catchwords 1 — tools@528e7f251 2026-12-21` | — | Ready for publication |

# Brave Hearts: An American Novel — Rossiter W. Raymond (1873)

IA: `braveheartsnovel00raym` (University of Illinois Urbana-Champaign; 326 leaves, 650 ppi).
Eligibility: re-checked 2026-12-03: complete UIUC scan (`_jp2.zip`, 0 deletes, hidden `[0, 325]`); 1873 English novel published under the pseudonym “Robertson Gray” by Rossiter Worthington Raymond (1840–1918), illustrated by F. O. C. Darley, Frank Beard, H. L. Stephens, and C. Kendrick (engraved by Harley); no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, OBP, or web search; no post-1914 non-POD print edition.

## Status
Stage reached: Published v1 | Next step: none.

## Page map
`p0000` scan target · `p0001` front stamped cloth cover · `p0002`–`p0007` UIUC bookplate, date slip, blank flyleaves, IA notice · `p0008` frontispiece plate (“The Closest Shave.”) · `p0009` title page (`[i]`, J. B. Ford & Co. monogram) · `p0010` copyright & University Press verso (`[ii]`) · `p0011`–`p0012` Contents (`[iii]`–`iv`, Chapters I–XIX) · `p0013`–`p0306` body (printed pp. `[1]`–`284`, Chapters I–XIX, ending `THE END.` + Welch, Bigelow, & Co. colophon) interspersed with 5 engraved plates + blank versos: `p0089`–`p0090` (“Sol Redwood’s Ice.”), `p0107`–`p0108` (“Philip and Kate.”, landscape), `p0127`–`p0128` (“The Adventure with the Malays.”, landscape), `p0211`–`p0212` (“The Seedy Geologist.”), `p0233`–`p0234` (“Aunt Margaret and Alice.”) · `p0307`–`p0318` 12-p. J. B. Ford & Co. catalogue (excluded) · `p0319`–`p0325` blank rear leaves, back cover, scan target.
Scan check: all 9 contact sheets and 62 full-size leaves checked 2026-12-03; problems: none (0 missing, 0 duplicated, 0 clipped, 0 illegible).

## Decisions
- Frontispiece `p0008` + 5 body engraved plates (`p0089`, `p0107`, `p0127`, `p0211`, `p0233`, with landscape plates `p0107` and `p0127` rotated upright) and title-page monogram `p0009-1` cropped from `--full` colour scans and visually verified.
- 5 blank plate versos (`p0090`, `p0108`, `p0128`, `p0212`, `p0234`) transcribed as `[[blank]]` to preserve contiguous leaf numbering.
- Printed Contents (`p0011`–`p0012`) kept in JSON only (`kind: "contents"`); 12-page J. B. Ford & Co. publisher catalogue (`p0307`–`p0318`) excluded.
- 3×–5× magnified scan crops verified all judge, preflight, and audit spots: removed spurious verse `[[cont]]` on `p0228`, aligned `<blockquote>` on `p0068` for Alice’s letter, marked 6 unmistakable printer’s errors with `[[corr]]` (`p0020` `house.`, `p0105` `Campbell,’`, `p0121` `pursuaded`, `p0174` `there’s`, `p0217` `boys?`, `p0294` `without,`), added `keep_hyphens: ["p0117"]`, and confirmed `p0203` audit candidate (`coaches`) is a hairline paper scratch/fiber rather than an accent.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-03 | Gemini Pro (`pro`) + `ocr_fallback.py` | 299/299 | 33 Pro direct + 5 blank plate versos + 261 `ocr_fallback.py` (`0` skipped patches) after platform recitation filter |
| Second pass | 2026-12-03 | Gemini Flash (`flash`) | 299/299 | 10 parallel batches; 8 corrections applied, 0 skipped, 2 `[[cont]]` changes checked on scans (`p0072` kept, `p0228` removed) |
| Blind judge | 2026-12-03 | Gemini Pro (`pro`) | 3 spots / 3 pp. | `p0020`, `p0033`, `p0217` settled and verified on crops |
| Word diff & crops | 2026-12-03 | Gemini Pro (`pro`) | 299 | `worddiff.py` confirmed 0 dropped lines across 78,072 words; 6 `[[corr]]` marks; 1 `keep_hyphens` |
| Blind audit | 2026-12-03 | Gemini Pro (`pro`) | 6 (all 6 fallback) | `p0062`, `p0164`, `p0203`, `p0206`, `p0283`, `p0293`; `29/30` (97%) recall, 1 candidate (`p0203` `coaches` verified paper fiber at 5× zoom), 0 real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-03 | `preflight PASS: brave-hearts-raymond v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 1, accents 1, rare-forms 16, serial-commas 1 — tools@7d88a81f 2026-12-03` | `29/30` (97%, 6 fallback pp., 0 real errors) | First publication (47th novel; 6 engraved plates + monogram; 20 reading divisions). |

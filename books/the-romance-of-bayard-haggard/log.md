# The Romance of Bayard — Andrew C. P. Haggard (1908)

IA: romanceofbayard00hagg (University of Toronto, Fisher Library; 320 leaves).
Eligibility: re-checked 2026-12-29: original English historical novel (Toronto: McClelland & Goodchild, Limited, 1908, 1 vol., printed in Great Britain by A M Cowan & Co Ltd Perth). Complete 300 ppi scan with `_jp2.zip` and `_scandata.xml` (320 leaves, 2 hidden Color Cards at leaves 0 and 319, continuous numbered pages pp. 9–312 with 0 gaps, ends cleanly at `THE END` on `p0314`). No free digital reading edition or post-1914 print edition found. Author Andrew C. P. Haggard (1854–1923).

## Status
Stage reached: preflight PASS | Next step: verifier review and publication

## Page map
- `p0000`: Color Card (IA hidden: `addToAccessFormats="false"`)
- `p0001`: plain cloth front cover (no title text)
- `p0002`: blank endpaper
- `p0003`: half-title (`THE ROMANCE OF BAYARD`)
- `p0004`: blank verso (`[[blank]]`)
- `p0005`: title page (used for `images/cover.jpg`, 629×1000, carousel kind `title`)
- `p0006`: title verso (`Printed in Great Britain`)
- `p0007`: To the Reader
- `p0008`: blank verso with IA digitization stamp (`[[blank]]`)
- `p0009`: Contents (Chapters I–XXVIII)
- `p0010`: blank verso (`[[blank]]`)
- `p0011`–`p0314`: printed pp. 9–312 (Chapters I–XXVIII; ends `THE END` and colophon `Printed by A M Cowan & Co Ltd Perth` on `p0314`)
- `p0315`–`p0317`: blank rear leaves
- `p0318`: plain cloth back cover
- `p0319`: Color Card (IA hidden: `addToAccessFormats="false"`)

Scan check: all 8 contact sheets and 14 full-size leaves (`p0001`, `p0003`, `p0005`, `p0006`, `p0007`, `p0009`, `p0011`, `p0060`, `p0120`, `p0180`, `p0240`, `p0300`, `p0313`, `p0314`) plus pure-PIL page-height/ink-extent check completed 2026-12-29; problems: none.

Drive cache: 12 parts (88.0 MB) uploaded to per-book subfolder `1TWHLi9fBWW6uL9ZpP7AGBI2pHzLoB_aV` inside `19C Novels`.

## Decisions
- `images/cover.jpg` extracted from colour `p0005` (title page) because the cloth cover `p0001` has no printed title. Suggested carousel kind: `title`.
- `source.hidden_leaves`: `[0, 319]` (strictly the two IA `_scandata.xml` `addToAccessFormats="false"` Color Cards).
- Chapter XV title in printed Contents and heading is spelled `Anne’s Ancle` (kept as printed).
- No illustrations or decorative ornaments in this volume.
- `p0004`, `p0008`, `p0010` written as `[[blank]]`.
- Drop-head title `[[center]] THE ROMANCE OF BAYARD` above `# Chapter I` on `p0011` omitted.
- Unjudged review items checked on scan: `p0166` (`[[cont]]` removed — confirmed indented), `p0158` (`A<sc>s</sc>` restored — confirmed small-cap `s`), `p0168` (`<i>improprieties</i>` — confirmed italic), `p0200` (`<i>indeed</i>` — confirmed italic).
- Judge report (`5` spots) checked on magnified crops: `p0062` (`de Fleurange.` period confirmed), `p0090` (removed spurious `too` that the judge picked from draft), `p0112` (`Françoise,”` closing quote confirmed), `p0167` (`A<sc>nne</sc> B<sc>oleyn</sc>` tall `B` confirmed), `p0248` (`[[corr l|I]]` wrong-sort lowercase `l` confirmed).
- Observe-list items checked on magnified crops: `p0037` `[[corr boldy|boldly]]`, `p0129` `[[corr to to|to]]` and `[[corr : Truly|: “Truly]]`, `p0165` `[[corr aud|and]]`, `p0168` `[[corr ”|“]]`, `p0203` `[[corr me.|me,]]`, `p0242` `[[corr swifty|swiftly]]`, `p0248` `[[corr l|I]]`; kept as printed: `p0183` (`huger`), `p0258` (`Mezières`), `p0070` (`wager His`), `p0129` (`’tis He`), `p0116`→`p0117` (`And—` / `and, dear Madame,`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-29 | Gemini Pro | 306 direct + 3 `[[blank]]` | 13 batches; `p0312`–`p0314` hit recitation filter |
| Fallback | 2026-12-29 | Tesseract + Gemini Pro | 3 (`p0312`–`p0314`) | 0 blocked, 0 skipped; normalized (180 files changed) |
| Verify | 2026-12-29 | Gemini Flash | 312 | 13 batches; 20 edits (6 words, 7 markup, 7 punct), 0 skipped, 0 length outliers |
| Judge | 2026-12-29 | Gemini Pro | 13 spots / 13 pages | `{'verified': 11, 'draft': 2}`; 5 report items + 4 unjudged items checked on crops |
| Worddiff | 2026-12-29 | `worddiff.py` | `p0003`–`p0314` | `djvu=94372 ours=93323 flagged=16` (all running headers/IA stamp/cover noise; 0 dropped body lines) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: the-romance-of-bayard-haggard v1 — 0 to fix, 0 waived; to look at: hyphen-joins 1, accents 3, rare-forms 1, serial-commas 2, missing-stop 2, catchwords 1 — tools@5cf392bcb 2026-12-29` | — | EPUBCheck 0/0/0, LibreOffice ODT OK; 8 `[[corr]]` |

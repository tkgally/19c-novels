# The Hawkshawes — Mary Ann Bird (1865)

IA: `hawkshawesnovelb01bird` (Volume I, 330 leaves: `p0000`–`p0329`), `hawkshawesnovelb02bird` (Volume II, 306 leaves: `p1000`–`p1305`) (University of Illinois Urbana-Champaign; 636 total leaves).
Eligibility: re-checked 2026-12-29: original English novel published 1865 (London: John Maxwell and Company, 2 vols.) by Mary Ann Bird (M. A. Bird, née Atherstone, 1815–c. 1891–1900 per ATCL). No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, or Faded Page; quoted-sentence search returned no matches. Only the 1865 Maxwell edition and POD scan replicas (Nabu Press, Hansebooks, etc.) exist; no post-1914 trade/scholarly print edition. Publication before 1914 satisfies Rule 5.

## Status
Stage reached: Stage 4 complete, `preflight PASS` | Next step: `@verifier` review, then publish.

## Page map
- Volume I (`hawkshawesnovelb01bird`, offset `0`, `hidden_leaves` per `_scandata.xml` `addToAccessFormats="false"`: `[0, 325, 326, 327, 328, 329]`):
  - `p0000` Delete (hidden) · `p0001` plain library binding cover · `p0002`–`p0004` endpapers/bookplate · `p0005` title page (VOL. I) · `p0006` UIUC digitization notice verso (`[[blank]]`) · `p0007`–`p0008` contents (pp. [iii]–iv, Ch. I–XIV) · `p0009`–`p0319` novel text (pp. [5]–315, ending “END OF VOL. I.”) · `p0320` Savill & Edwards colophon · `p0321`–`p0324` blank endpapers/back cover · `p0325`–`p0329` Delete / color & white cards (hidden).
- Volume II (`hawkshawesnovelb02bird`, offset `1000`, `hidden_leaves` per `_scandata.xml` `addToAccessFormats="false"`: `[0, 301, 302, 303, 304, 305]`):
  - `p1000` Delete (hidden) · `p1001` plain library binding cover · `p1002`–`p1004` endpapers/bookplate · `p1005` title page (VOL. II) · `p1006` blank verso (`[[blank]]`) · `p1007`–`p1008` contents (pp. [iii]–iv, Ch. I–XVI) · `p1009`–`p1295` novel text (pp. [5]–291, ending “THE END.”) · `p1296` Savill & Edwards colophon · `p1297`–`p1300` blank endpapers/back cover · `p1301`–`p1305` Delete / color & white cards (hidden).

Transcribed leaf ranges: `p0005,p0007-p0320,p1005,p1007-p1296` (606 transcribed leaves + 2 `[[blank]]` internal versos `p0006`, `p1006` = 608 page files).
Scan check: all 16 contact sheets (`sheet-01.jpg`–`sheet-16.jpg`) and 15 full-size sample leaves (`p0005`, `p0007`, `p0008`, `p0009`, `p0095`, `p0200`, `p0319`, `p0320`, `p1005`, `p1007`, `p1008`, `p1009`, `p1150`, `p1295`, `p1296`) checked 2026-12-29; problems: none. Zero `pageNumber` gaps in either volume; exact volume order confirmed on title pages.

## Decisions
- Combined 2-volume edition: Volume I’s title page opens the reading editions; Volume II’s title page and both printed tables of contents and colophons remain in JSON only.
- Cover image (`images/cover.jpg`) taken from Volume I’s title page (`p0005`) because the outer library binding (`p0001`) has no title.
- John Maxwell & Co. publisher monogram medallion cropped tightly from full-colour `p0005.jpg` to `images/p0005-1.jpg` (360×333) and copied to `images/p1005-1.jpg` for Vol. II’s JSON-only title page.
- Drop-head running titles (`THE HAWKSHAWES`) above Chapter I on `p0009` and `p1009` omitted.
- Scan-confirmed corrections marked `[[corr]]`: `p1037` (`[[corr mustI|must I]]`), `p1189` (`[[corr fut—visitsure,|future—visits,]]` and `[[corr iu|in]]`); `p1033` italics restored (`<i>hear</i>`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-29 | Gemini Pro | 606 (`p0005,p0007-p0320,p1005,p1007-p1296`) | 25 batches; 0 missing, 0 refused; normalized (378 files changed). |
| Verify | 2026-12-29 | Gemini Flash | 606 | 25 batches; 4 edits applied, 0 skipped, 0 missing (4 tail pages of batch-04 re-run). |
| Judge | 2026-12-29 | Gemini Pro | 2 spots on 2 pages (`p1007`, `p1037`) | Blind A/B: `p1007` = verified, `p1037` = draft (`death:”`); `p1033` checked on scan (`<i>hear</i>` restored). |
| Worddiff | 2026-12-29 | script | Vol. I (46,995 words) & Vol. II (41,994 words) | 8 & 6 flags — all stamps/IA notices/running heads; 0 dropped lines. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: hawkshawes-bird v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, folios 1, quote-balance 7, contents 1, accents 2, serial-commas 1, catchwords 1 — tools@e05a2b695 2026-12-29` | — | Pending `@verifier` check and publish. |

# “Love’s Old Sweet Song”: A Novel — Clifton Bingham (1912)

IA: `lovesoldsweetson00bing` (University of Toronto, 300 ppi; 312 leaves).
Eligibility: re-checked 2026-11-28 via web search: only the 1912 editions (Toronto: Copp, Clark; London: Stanley Paul) and modern POD scan reprints (Forgotten Books, leather-bound facsimile); no free digital reading edition elsewhere; no post-1914 trade or scholarly print edition; published before 1914 (Rule 5 met; Graham Clifton Bingham, 1859–1913). Queue-row checks of 2026-11-27 (PG, Standard Ebooks, Wikisource, Faded Page, Online Books Page, Open Library) stand.

## Status
Stage reached: Published v1 (`books/loves-old-sweet-song-bingham/`, 2026-11-28).

## Page map
`p0000` colour card · `p0001` front cover (title readable; used for `images/cover.jpg`) · `p0002` front pastedown with Murray-Kay’s Booklovers Library label · `p0003` free endpaper · `p0004` IA notice · `p0005` half-title [p. 1] · `p0006` blank [2] · `p0007` title page [3] · `p0008` blank [4] · `p0009` dedication `TO JOAN` [5] · `p0010` song lyric “Love’s Old Sweet Song.” signed Clifton Bingham [6] · `p0011`–`p0306` body pp. [7]–302 (Chapters I–XLIV and Epilogue; each opens with a verse epigraph; printer’s imprint at foot of p. 302) · `p0307`–`p0309` rear endpapers/pastedown · `p0310` back cover · `p0311` colour card.
Leaf = printed page + 4 throughout the body.
Scan check: all 8 contact sheets and 12+ full-size leaves checked 2026-11-28 (Pro subagent, plus sheet-01 in main session); problems: none (no missing, duplicated, clipped, or blurred leaves; no plates or illustrations).

## Decisions
- Front cover (`p0001`) has a clearly readable gilt title and is used as `images/cover.jpg` (colour, cropped just inside the board edges).
- Drop-title `“LOVE’S OLD SWEET SONG”` above `Chapter I` on `p0011` omitted so the title page opens cleanly; stanza breaks added before each refrain of the song on `p0010` as spaced on the scan.
- Song lyric page (`p0010`) is a reading `front` division titled “Love’s Old Sweet Song”; half-title `p0005` is JSON only.
- Leaves outside `p0005`–`p0306` (cards, boards, endpapers, library label, IA notice) are not transcribed.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Scan inspection | 2026-11-28 | Gemini Pro subagent | 312 leaves | no problems |
| Draft | 2026-11-28 | Gemini Pro (13 subagents) | `p0005`–`p0306` (302) | 302/302, 0 recitation blocks |
| Word-stream check | 2026-11-28 | script vs IA `_djvu.txt` | all | 0 dropped lines (only the library label on `p0002`, not transcribed) |
| Second pass | 2026-11-28 | Gemini Flash (13 subagents) | 302 | 3 corrections (2 markup, 1 punctuation), 0 skipped |
| Word-level check | 2026-11-28 | script vs IA `_djvu.txt` | all | 354 small disagreements, 96 after removing OCR word splits; all IA OCR misreads on inspection (scan crop checked `p0043` `flick’ring`) |
| Judge | 2026-11-28 | Gemini Pro (blind A/B) | 1 spot | `p0279` `arms;` (Flash), confirmed on crop |
| Audit | 2026-11-28 | Gemini Pro (blind) | 6 pp | `29/30`, 0 candidates |
| Scan checks | 2026-11-28 | main session | — | `p0071` `[[cont]]` (flush-left, kept); `p0279`; `p0291` `là là` (genuine, vs `la, la` elsewhere); `p0054` `headdest` and `p0191` <i>it’s</i> `sake` (printed so, kept); `p0010` full lyric checked line by line |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-11-28 | `preflight PASS: loves-old-sweet-song-bingham v1 — 0 to fix, 0 waived — tools@97478bd` | 6 pp (`p0045`, `p0107`, `p0168`, `p0210`, `p0217`, `p0224`), `29/30` planted errors found (one dropped word missed), `0` candidates, `0` real errors | First publication; rendered title page, book page, and Chapter I checked in headless Chrome; carousel thumbnail added (cover) |

# Was He Justified? A Novel — C. J. Wills (1891)

IA: `washejustifiedno00will` (University of Illinois Urbana-Champaign, 650 ppi; 250 leaves).
Eligibility: re-checked 2026-12-11 via web search: only the 1891 London edition (Spencer Blackett; printed by Cowan & Co., Limited, Perth) and modern POD scan reprints (British Library Historical Print Editions); no free digital reading edition elsewhere; no post-1914 trade or scholarly print edition; published before 1914 (Rule 5 met; Charles James Wills, 1842–1912). Queue-row checks of 2026-12-09 (PG `pg_catalog.csv`, Standard Ebooks, Wikisource, Faded Page, Celebration of Women Writers, Online Books Page, quoted-phrase Google search, Open Library) stand.

## Status
Stage reached: Stage 4 complete (2026-12-11) — all judge spots, unjudged inline-markup edits, preflight observe items, rare-word anomalies, full-volume `worddiff.py`, and front-matter/footnote/verse/letter/closing spot-reads verified on scan crops; `book.json` finalized; `preflight.py --skip-epubcheck --skip-odt` passes with 0 to fix. | Next step: Stage 5 full `preflight.py` (with epubcheck + LibreOffice ODT), rendered HTML visual inspection, and publication.

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: illustrated yellowback front cover (clearly readable title; used for `images/cover.jpg`)
- `p0002`–`p0004`: front pastedown (UIUC bookplate, ownership inscription “Amy Bender 1901”) and blank front free endpaper
- `p0005`: half-title `WAS HE JUSTIFIED?` [i] (JSON only)
- `p0006`: verso publisher’s advertisement `NOVELS BY “RITA.”` [ii] (JSON only)
- `p0007`: title page [iii] (undated on TP; dedication dated `Oriental Club, 1891.`)
- `p0008`: IA digitization notice on blank title-page verso [iv] (`[[blank]]`)
- `p0009`: Dedication to Henrik Ibsen, signed `C. J. WILLS.` / `Oriental Club, 1891.` [v]
- `p0010`: blank verso [vi]
- `p0011`: Contents [vii] (Prologue + Ch. I–XI)
- `p0012`: blank verso [viii]
- `p0013`–`p0029`: Prologue, pp. [1]–17 (`p0013` has drop-title `WAS HE JUSTIFIED?` above `PROLOGUE.`)
- `p0030`: blank verso [p. 18]
- `p0031`–`p0051`: Chapter I “A PISTOL GOES OFF.”, pp. [19]–39 (footnote on `p0046` p. 34)
- `p0052`: blank verso [p. 40]
- `p0053`–`p0082`: Chapter II “A LEFT-HANDED LIFE.”, pp. [41]–70 (footnote on `p0073` p. 61)
- `p0083`–`p0099`: Chapter III “ENTER LORD TINTOCK.”, pp. [71]–87
- `p0100`: blank verso [p. 88]
- `p0101`–`p0111`: Chapter IV “BORN IN NETHER-BOHEMIA.”, pp. [89]–99
- `p0112`: blank verso [p. 100]
- `p0113`–`p0133`: Chapter V “THE GARDEN-PARTY.”, pp. [101]–121
- `p0134`: blank verso [p. 122]
- `p0135`–`p0151`: Chapter VI “A HASTY ENGAGEMENT.”, pp. [123]–139
- `p0152`: blank verso [p. 140]
- `p0153`–`p0170`: Chapter VII “BRIDE AND BRIDEGROOM.”, pp. [141]–158
- `p0171`–`p0193`: Chapter VIII “THE BLUE ENVELOPE.”, pp. [159]–181 (letters I–III on `p0176`–`p0182`)
- `p0194`: blank verso [p. 182]
- `p0195`–`p0211`: Chapter IX “WAS DESDEMONA UNFAITHFUL?”, pp. [183]–199
- `p0212`: blank verso [p. 200]
- `p0213`–`p0226`: Chapter X “ON THE CLIFF.”, pp. [201]–214 (`p0226` has 2 closing lines at top)
- `p0227`–`p0240`: Chapter XI “THE MERCY OF SIR GALAHAD.”, pp. [215]–228 (ends `Was he justified?` / `THE END.` + imprint `Cowan & Co., Limited, Printers, Perth.`)
- `p0241`–`p0244`: publisher’s advertisements (“BY THE SAME AUTHOR” / Opinions of the Press; omitted from transcription)
- `p0245`–`p0247`: rear blank endpapers/pastedown
- `p0248`: back cover (Cleaver’s Juvenia Toilet Soap advertisement)
- `p0249`: rear colour card (`hidden_leaves`)

Leaf = printed page + 12 throughout the body (`p0013` = p. [1] through `p0240` = p. 228).
Exact transcription range: `--pages p0005-p0240` (236 leaves; 10 draft batches of 25).
Hidden leaves: `[0, 249]`.
Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), full-volume pixel-extent width/height/bottom-ink scan across all 250 prepared leaves, and 14 full-size leaves (`p0005`, `p0007`, `p0009`, `p0011`, `p0013`, `p0031`, `p0073`, `p0101`, `p0135`, `p0176`, `p0203`, `p0227`, `p0240`, `p0241`, plus full-colour `p0001`) checked 2026-12-11; problems: none (crisp 650 ppi print, continuous pp. [1]–228, zero missing, duplicated, torn, clipped, or obscured leaves; no internal illustrations or ornaments).

## Decisions
- Illustrated yellowback front cover (`p0001`) has a clearly readable title and is cropped to `images/cover.jpg`.
- Half-title (`p0005`), front publisher’s advertisement (`p0006`), and printed contents (`p0011`) are kept in the JSON only; rear 4 pages of publisher’s press-opinion advertisements (`p0241`–`p0244`) are omitted.
- Drop-head title `WAS HE JUSTIFIED?` above `PROLOGUE.` on `p0013` is omitted (consistent with `loves-old-sweet-song-bingham`); dedication’s `Oriental Club, 1891.` date is recorded in `notes_on_text` since the title page is undated.
- All 13 page-break hyphens resolve to solid words (`broadcloth`, `lighting`, `dissatisfaction`, `silversmith`, etc.), so `keep_hyphens` is not needed.
- Magnified scan-crop checks resolved 6 transcription/markup fixes (`p0007` grave accent `Dorèmi` — judge read `Dorèmi` but selected `draft`; `p0011` small-cap initials `<sc>in</sc>`, `<sc>and</sc>`, `<sc>the</sc>`, `<sc>of</sc>`; `p0031` full-cap `E` in `R<sc>obert</sc> L’E<sc>strange</sc>`; `p0161` roman opening parenthesis outside `<i>` reverting Flash’s unjudged inline edit; `p0181` `S<sc>ophie</sc> D<sc>ale</sc>`; `p0195` `A<sc>ngus</sc> F<sc>razer</sc>`) and confirmed 7 unmistakable printer’s errors marked with `[[corr]]`: `p0058` (`religions` → `religious`), `p0085` (`it` → `its` before `effects`), `p0094` (`Tintock s` → `Tintock’s`), `p0127` (`spendour` → `splendour`), `p0175` (`’` → `”` after `TINTOCK.`), `p0216` (`devil s` → `devil’s`), and `p0230` (`Magadalene` → `Magdalene`).
- Checked on magnified crops and kept unmarked as printed: `p0015` `Lenan`, `p0044` `skited` (Scots), `p0067` `Henessey` and `Muria`, `p0078` `than He` and `p0190` `since He` (divine pronoun), `p0083` `Where too?`, `p0087` `fries` and `Barnecide’s`, `p0099` `get maudlin.”`, `p0128` `out of his golden cloud`, `p0132` `Au révoir`, `p0217` prose closing quote `Robert?”` paired with `<verse>` opening quote, `p0235` `martyrise`, `p0239` `latest additions`, and `p0240` `THE END.`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep & scan check | 2026-12-11 | main (`stage1-ab`) | 250 leaves | All 7 contact sheets, pixel-extent scan, 14 full-size leaves clean; cover cropped; Drive cached; 10 draft batches prepared (`p0005-p0240`) |
| Stage 2 Draft | 2026-12-11 | Gemini Pro | `p0005`–`p0240` (236) | 236/236 drafted, 0 recitation blocks |
| Stage 3 Second pass & blind judge | 2026-12-11 | Gemini Flash + Gemini Pro | 236 / 5 spots | 6 Flash edits (4 words, 1 punctuation, 1 markup), 0 unapplied; 5 spots judged blindly (`draft: 3, verified: 2`) |
| Stage 4 Structure, crops & preflight | 2026-12-11 | `stage4-wills` | 236 (28 zoomed crops + 17 full scans) | `worddiff.py` 0 dropped lines/words (default & `--min-net 3`); 6 markup/accent fixes, 7 `[[corr]]`; `book.json` finalized; `preflight.py --skip-epubcheck --skip-odt` 0 to fix |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-11 | `preflight PASS: was-he-justified-wills v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 1, rare-forms 2, serial-commas 2, missing-stop 2 — tools@bd0a80105 2026-12-11` | Corpus sampled audits (`data/audits.json`) | First publication (122nd novel); 36,950 reading words, 14 reading divisions, 7 crop-verified `[[corr]]` marks, pictorial yellowback `cover.jpg` + carousel (`cover`) |

# The Berber; or, The Mountaineer of the Atlas: A Tale of Morocco — William Starbuck Mayo (1850)

IA: `theberber00mayorich` (University of California Libraries / CDL; 472 leaves).
Eligibility: re-checked 2026-12-23: original English novel (1850, New York: Geo. P. Putnam / London: Richard Bentley, 1 vol., first ed.) by William Starbuck Mayo (1812–1895, died >70 years ago). No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page (only raw-OCR Google Books PDFs on Wikimedia Commons). No post-1914 reset print edition (only 1970 microform and modern POD scan replicas such as Kessinger).

## Status
Stage reached: preflight PASS, HTML visually verified, ready for publication | Next step: `@publisher` publish & carousel.

## Page map
- `p0001`: front cover (unlettered dark cloth)
- `p0002`–`p0003`: front pastedown / UC ex-libris bookplate / Putnam ads
- `p0004`–`p0006`: blank flyleaves
- `p0007`: half-title (`THE BERBER; OR THE MOUNTAINEER OF THE ATLAS A TALE OF MOROCCO.`) — [1]
- `p0008`: blank — [2]
- `p0009`: title page (`THE BERBER; OR THE MOUNTAINEER OF THE ATLAS. A TALE OF MOROCCO. BY WILLIAM STARBUCK MAYO, M. D. ... NEW-YORK: GEO. P. PUTNAM, 155 BROADWAY. LONDON: RICHARD BENTLEY, NEW BURLINGTON-STREET. 1850.`) — [3]
- `p0010`: copyright and printer imprint (`Entered according to Act of Congress... 1850... Stereotyped and Printed BY D. FANSHAW, 35 Ann, corner of Nassau-st.`) — [4]
- `p0011`–`p0012`: Dedication (`TO WILLIAM B. HODGSON, Esq.`) — [5]–6
- `p0013`–`p0014`: Preface — [7]–8
- `p0015`–`p0460`: Body text, Chapters I–XXXIX (`THE END.` on `p0460`), printed pp. [9]–454 (exact continuous offset `printed = leaf - 6`)
- `p0461`–`p0465`: blank endpapers (`p0464` has pencil shelfmark)
- `p0466`–`p0467`: UC library due-date slip and Putnam ads / pocket
- `p0468`: back cover
- `p0470`–`p0473`: colour cards / blank

Scan check: all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`), 12 full-size leaves (`p0007`, `p0009`, `p0010`, `p0011`, `p0013`, `p0015`, `p0049`, `p0086`, `p0217`, `p0365`, `p0457`, `p0460`), and pixel-dimension scan across all 472 images checked 2026-12-23; problems: none.

Drive cache: `1FRjTR-cnVpISnSZ4FHWTJm20zFDT3yEe` (11 zip parts, 472 images).

## Decisions
- Transcribed leaf range: `p0007`–`p0460` (454 leaves, 120,258 words; 43 divisions, 42 reading divisions).
- Cover image: `images/cover.jpg` (618×1000) cropped from full-colour title page `p0009` (front cloth cover `p0001` has no readable title).
- No illustrations or decorative ornaments in the text.
- `keep_hyphens`: `["p0043"]` (`square-raking`).
- `[[corr]]` markers: 28 unmistakable printer’s errors confirmed on magnified scan crops (7 dropped/turned letters: `addresing`, `occuring`, `chieftan`, `suddeu`, `har d`→`hand`, `speading`, `suf-|ficent`→`sufficient`; 2 missing full stops on `p0198`, `p0269`; 19 stray/turned/missing quotation marks on `p0025`, `p0042`, `p0043`, `p0054`, `p0068`, `p0119`, `p0125`, `p0137`, `p0166`, `p0177`, `p0200`, `p0225`, `p0239`, `p0284`, `p0326`, `p0405`×2, `p0414`, `p0420`).
- Judge crop override (1): `p0327` `Witk` → `With` (magnified crop confirmed broken `h` with ink smudge, not a `k`).
- Verse-join fix (1): removed `[[cont]]` on `p0097` (stanza 3 ended cleanly at foot of `p0096`).
- Worddiff check against `theberber00mayorich_djvu.txt`: `djvu=124250 ours=120258 flagged=7` — all 7 flags verified benign (front Putnam ads, title-page OCR garble, Ch. I drop-head, running heads, back UC circulation slip); 0 dropped lines or sentences.
- Rendered HTML visually inspected (`index.html`, `01.html` title page, `02.html` dedication, `03.html` preface, `04.html` Ch. I, `42.html` Ch. XXXIX + `THE END.`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-23 | Gemini Pro | 444 | 19 batches (`batch-01`–`19`), 0 blocks in waves 1–2; `p0447`–`p0451` recitation-blocked in `batch-18`, `p0452`–`p0456` fast-bailed |
| Draft (fallback) | 2026-12-23 | Tesseract + Gemini Pro | 10 | `p0447`–`p0456` via `ocr_fallback.py` (53/53 JSONL patches, 0 skipped) |
| Verify | 2026-12-23 | Gemini Flash | 454 | 19 batches, 10 corrections applied (0 skipped; 7 words, 2 punctuation, 1 markup) |
| Judge | 2026-12-23 | Gemini Pro (blind) | 9 spots / 9 pp. | `{'draft': 3, 'verified': 6}`; all 4 report spots checked on magnified crops (`p0327` `Witk`→`With` overridden to `With`) |
| Spot-reads & crops | 2026-12-23 | Main session | 44 crops | All judge report, `rare-forms`, `missing-stop`, `accents`, `hyphen-joins`, `quote-balance`, and front matter checked on crops; 28 `[[corr]]` marked |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | `preflight PASS: berber-mayo v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 2, accents 8, rare-forms 5, serial-commas 5, catchwords 3 — tools@26dbba80c 2026-12-23` | — | First publication; 10 fallback pages (`p0447`–`p0456`); 0 dropped lines in `worddiff.py`. |

# The Emigrant: A Tale of Australia — W. H. Leigh (1847)

IA: `emigranttaleofau00leig` (University of California Libraries; 250 leaves in `_jp2.zip`, 246 access images, 400 ppi).
Eligibility: checked 2026-12-16 (`data/queue.json`): complete 400 ppi UCLA scan with `_jp2.zip`, original English novel published London: Simmonds and Ward, 1847 (1 vol.), no free digital reading edition elsewhere, no post-1914 trade or scholarly reprint, pre-1914 rule met.

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, HTML checked, metadata polished) | Next step: Stage 5 publication (`publish.py`) by `@coordinator`.

## Page map
- `p0000`: Delete (black scanner mat; hidden)
- `p0001`: front cover (plain dark cloth, no readable title)
- `p0002`: UCLA library bookplate
- `p0003`: IA digitization sheet
- `p0004`: blank flyleaf
- `p0005`: title page (`THE EMIGRANT: / A Tale of Australia. / BY W. H. LEIGH, ESQ. / … / LONDON: / PUBLISHED BY SIMMONDS AND WARD, / 6, BARGE YARD, BUCKLERSBURY. / 1847.`)
- `p0006`: title verso (printer’s imprint: `LONDON: / PRINTED BY H. I. STEVENS, PHILPOT LANE, FENCHURCH STREET.`)
- `p0007`–`p0231`: body, Chapters I–XXXVI, printed pp. [1]–225 (`leaf - 6 = page`):
  - Ch. I `p0007` (p. [1]) · Ch. II `p0009` (p. 3) · Ch. III `p0011` (p. 5) · Ch. IV `p0015` (p. 9) · Ch. V `p0023` (p. 17) · Ch. VI `p0031` (p. 25) · Ch. VII `p0037` (p. 31) · Ch. VIII `p0045` (p. 39) · Ch. IX `p0057` (p. 51) · Ch. X `p0060` (p. 54) · Ch. XI `p0067` (p. 61) · Ch. XII `p0072` (p. 66) · Ch. XIII `p0078` (p. 72) · Ch. XIV `p0086` (p. 80) · Ch. XV `p0093` (p. 87) · Ch. XVI `p0100` (p. 94) · Ch. XVII `p0112` (p. 106) · Ch. XVIII `p0119` (p. 113) · Ch. XIX `p0125` (p. 119) · Ch. XX `p0135` (p. 129) · Ch. XXI `p0140` (p. 134) · Ch. XXII `p0149` (p. 143) · Ch. XXIII `p0155` (p. 149) · Ch. XXIV `p0164` (p. 158) · Ch. XXV `p0168` (p. 162) · Ch. XXVI `p0174` (p. 168) · Ch. XXVII `p0180` (p. 174) · Ch. XXVIII `p0184` (p. 178) · Ch. XXIX `p0190` (p. 184) · Ch. XXX `p0195` (p. 189) · Ch. XXXI `p0200` (p. 194) · Ch. XXXII `p0206` (p. 200) · Ch. XXXIII `p0216` (p. 210) · Ch. XXXIV `p0220` (p. 214) · Ch. XXXV `p0226` (p. 220) · Ch. XXXVI `p0229` (p. 223)
- `p0232`–`p0233`: Delete (black scanner mat misfires; hidden in `_scandata.xml`; text flows continuously from `p0231` p. 225 “said Pauline” to `p0234` p. 226 “gently, almost inclined to burst into tears”)
- `p0234`–`p0236`: body conclusion, printed pp. 226–228 (`leaf - 8 = page`), ending cleanly `THE END.` + printer’s colophon on `p0236` (p. 228)
- `p0237`–`p0239`: publisher’s advertisements (`NEW COLONIAL WORKS / PUBLISHED BY SIMMONDS & WARD, LONDON`; omitted)
- `p0240`–`p0241`: blank endpapers
- `p0242`–`p0243`: UCLA library date-due slip and book pocket
- `p0244`: back cover
- `p0245`: Delete (black scanner mat; hidden)
- `p0246`–`p0249`: Color Cards and White Cards (hidden)

Exact transcription range: `p0005-p0231,p0234-p0236` (230 leaves; skips hidden scanner-delete leaves `p0232`–`p0233`).
`hidden_leaves`: `[0, 232, 233, 245, 246, 247, 248, 249]`.

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), 14 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0045`, `p0065`, `p0086`, `p0125`, `p0168`, `p0206`, `p0231`, `p0234`, `p0235`, `p0236`), and a PIL vertical pixel-extent scan across all 230 body leaves checked 2026-12-16; problems: none (printed pp. [1]–228 continuous with zero missing, duplicated, torn, or obscured text pages; `p0232`–`p0233` confirmed to be blank scanner-mat Delete leaves between continuous pp. 225 and 226).

## Decisions
- `images/cover.jpg`: cropped from title page `p0005` (`0.03,0.01,0.99,0.99`, `--max 1000`, 590×1000 px) because front cover `p0001` is plain dark cloth without a readable title. No illustrations or ornaments in the volume.
- Chapter openings use a capital initial followed by small capitals for the first word (e.g. `T<sc>here</sc>`, `I<sc>n</sc>`, `“O<sc>h</sc>`).
- Drop-head book title (`THE EMIGRANT:` / `A TALE OF AUSTRALIA.`) above `# Chapter I.` on `p0007` omitted per `notes/style.md`.
- `p0006` (title verso / printer’s imprint) kept inside the `titlepage` division (`p0005`) so it appears on the title page of the reading editions.
- `keep_hyphens`: `["p0035", "p0044", "p0192"]` (`chimbly-sweepers`, `all-importunate`, `half-buried`).
- All 6 unjudged Flash inline-markup edits verified on magnified scan crops: kept `p0012` (`<i>the</i>`), `p0135` (`<i>them</i>`), `p0189` (`<sc>xxx</sc>`); fixed `p0054` (`“11 <i>o’Clock, Monday.</i>”`); reverted `p0089` (restored `<i>ashes</i>`) and `p0227` (removed spurious italics on `impossible`).
- 14 printer’s errors confirmed on magnified scan crops and marked `[[corr]]`: `p0010` (`hear s|hearts`), `p0019` (`cauldon|cauldron`), `p0034` (`he|he.`), `p0041` (`gandeamus|gaudeamus`), `p0048` (`“|‘`), `p0119` (`,|.`), `p0157` (`answer,’returned|answer, returned`), `p0163` (`wi th|with`), `p0171` (`gum!|gum!’`), `p0190` (`Hotel,.|Hotel,` and `poseession|possession`), `p0203` (`Qneen|Queen` and `shores?|shores?”`), `p0218` (`michances|mischances`).
- 1 `[[supplied]]` confirmed on `p0016` (`remo[[supplied val of]]`, rubbed ink patch).
- Intentional Cockney, Australian, sailor, and epistolary dialect spellings preserved unmarked; all `rare-forms`, `accents`, `quote-balance`, and `lowercase-after-stop` items inspected.
- Full `_djvu.txt` word-stream completeness check (`tools/worddiff.py`) passed with 0 missing body lines (3 flags: IA front matter at `p0005`, signature/header noise at `p0159` verified clean on scan, omitted publisher’s ads after `p0236`).
- Google Drive cache uploaded to subfolder `emigrant-leigh` (`1Jdj_CnB2xeSXPBrHL9wYTDEUr8yOW6JH`, 7 parts, 54.4 MB).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-16 | prep-emigrant | 250 leaves | Fetched IA, prepped greyscale + contact sheets, verified completeness, cached to Drive, cropped cover.jpg |
| Stage 2 draft | 2026-12-16 | Gemini Pro | 230 leaves | Primary page drafts (`p0005-p0231,p0234-p0236`) |
| Stage 3 verify + judge | 2026-12-16 | Gemini Flash + Pro judge | 230 leaves / 5 spots | Second-pass letter-by-letter verification + blind A/B judge (3 draft, 2 verified) |
| Stage 4 cleanup + preflight | 2026-12-16 | finish-emigrant | 230 leaves | Fixed 9 italic-brackets, drop-head title, 3 verse-joins; checked 6 Flash markup edits, 14 `[[corr]]` + 1 `[[supplied]]` on zoomed crops; `worddiff.py` clean; spot-read front matter/footnote/letters/songs; polished `book.json`; HTML checked; `preflight.py` PASS (0 to fix, 0 waived) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-16 | `preflight PASS: emigrant-leigh v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 15, accents 3, rare-forms 21, serial-commas 1, lowercase-after-stop 2 — tools@769dfc5c3 2026-12-16` | — | 77,567 reading words, 37 reading divisions (Title Page + Chapters I–XXXVI), 14 `[[corr]]`, 1 `[[supplied]]` |

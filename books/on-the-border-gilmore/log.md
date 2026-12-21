# On the Border — James R. Gilmore (1867)

IA: `onborder00gilmrich` (University of California Libraries / UC Davis; 352 leaves, 500 ppi; no `scandata.xml`).
Eligibility: checked 2026-12-19 (per `data/queue.json`): original English historical novel published in 1867 under the pseudonym Edmund Kirke (Boston: Lee and Shepard, 1 vol.; by James Roberts Gilmore, 1822–1903); complete 500 ppi UC Davis scan on IA with `_jp2.zip`; not in Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, Wright American Fiction HTML, or Penn Online Books Page; no post-1914 trade or scholarly print edition (only microform and POD scan replicas). Publication before 1914 satisfies Rule 5.

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, `worddiff.py` 0 dropped lines/sentences, HTML preview inspected) | Next step: READY TO PUBLISH (awaiting `@coordinator`)

## Page map
- `p0001`: plain dark cloth front cover (no title)
- `p0002`: front pastedown with UC Davis library bookplate
- `p0003`–`p0006`: blank front endpapers
- `p0007`: title page (`ON THE BORDER. BY EDMUND KIRKE, AUTHOR OF “AMONG THE PINES,” “LIFE OF JESUS,” “PATRIOT BOYS AND PRISON PICTURES,” ETC. BOSTON: LEE AND SHEPARD. 1867.`)
- `p0008`: title-page verso (copyright 1867 by Lee & Shepard; `CAMBRIDGE: STEREOTYPED BY JOHN STONE.` / `BOSTON: PRINTED BY GEORGE C. RAND & AVERY.`)
- `p0009`: dedication (`To WILLIAM LEE, This Volume IS AFFECTIONATELY DEDICATED, BY THE AUTHOR.`, printed `(III)`)
- `p0010`: blank verso of dedication
- `p0011`–`p0012`: Preface (printed `(v)`–`vi`)
- `p0013`–`p0015`: Contents (printed `(vii)`–`ix`)
- `p0016`: blank verso of contents
- `p0017`–`p0029`: Chapter I. Ancestry (pp. `(11)`–23)
- `p0030`–`p0057`: Chapter II. The Shadows of Coming Events (pp. `(24)`–51)
- `p0058`–`p0080`: Chapter III. After Twenty Years (pp. `(52)`–74)
- `p0081`–`p0100`: Chapter IV. The Funeral (pp. `(75)`–94)
- `p0101`–`p0113`: Chapter V. Rachel’s Marriage (pp. `(95)`–107)
- `p0114`–`p0129`: Chapter VI. A Winter Night (pp. `(108)`–123)
- `p0130`–`p0146`: Chapter VII. A Christmas in February (pp. `(124)`–140)
- `p0147`–`p0160`: Chapter VIII. A Tragedy (pp. `(141)`–154)
- `p0161`–`p0172`: Chapter IX. “The Beginning of the End” (pp. `(155)`–166)
- `p0173`–`p0192`: Chapter X. The Husband and Wife Together (pp. `(167)`–186)
- `p0193`–`p0202`: Chapter XI. A Midnight Ride (pp. `(187)`–196)
- `p0203`–`p0210`: Chapter XII. A March and a Battle (pp. `(197)`–204)
- `p0211`–`p0215`: Chapter XIII. Results (pp. `(205)`–209)
- `p0216`–`p0221`: Chapter XIV. The Removal (pp. `(210)`–215)
- `p0222`–`p0227`: Chapter XV. A Trial and a Temptation (pp. `(216)`–221)
- `p0228`–`p0236`: Chapter XVI. A New Actor on the Scene (pp. `(222)`–230)
- `p0237`–`p0248`: Chapter XVII. Communications Opened (pp. `(231)`–242)
- `p0249`–`p0261`: Chapter XVIII. A March in Mid-Winter (pp. `(243)`–255; includes full-page battle diagram of Paintville / Col. Garfield’s Camp on `p0257` = p. `(251)`)
- `p0262`–`p0271`: Chapter XIX. A Battle (pp. `(256)`–265; Contents misprints start page as 257; includes full-page sideways diagram `BATTLE OF MIDDLE CREEK.` on `p0263` = p. `(257)`)
- `p0272`–`p0275`: Chapter XX. Bradley Brown Again (pp. `(266)`–269)
- `p0276`–`p0280`: Chapter XXI. Retribution (pp. `(270)`–274)
- `p0281`–`p0283`: Chapter XXII. Condemnation (pp. `(275)`–277)
- `p0284`–`p0292`: Chapter XXIII. Another Escape (pp. `(278)`–286)
- `p0293`–`p0299`: Chapter XXIV. A Midnight Meeting (pp. `(287)`–293)
- `p0300`–`p0309`: Chapter XXV. The Children of One Father (pp. `(294)`–303)
- `p0310`–`p0320`: Chapter XXVI. Midnight Duty (pp. `(304)`–314)
- `p0321`–`p0328`: Chapter XXVII. The Pound Gap Expedition (pp. `(315)`–322)
- `p0329`–`p0334`: Chapter XXVIII. The Death of “Beauty” (pp. `(323)`–328)
- `p0335`–`p0339`: Chapter XXIX. The “Last of Earth” (pp. `(329)`–333; ends cleanly with `THE END.`)
- `p0340`–`p0345`: blank rear endpapers
- `p0346`–`p0347`: UC Davis library due-date slip and rear pastedown book pocket
- `p0348`: plain dark cloth rear cover (`p0349` absent from `_jp2.zip`)
- `p0350`–`p0353`: IA color cards / white cards

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), 18 full-size leaves (`p0007`, `p0008`, `p0009`, `p0011`, `p0013`–`p0015`, `p0017`, `p0058`, `p0147`, `p0203`, `p0256`, `p0257`, `p0262`, `p0263`, `p0264`, `p0300`, `p0339`), and a Python dimension + pixel-extent scan across all 352 leaves (widths 968–1160, median 1040; height 1800 across all 352 leaves; 0 dimension outliers; all 12 short text-span pages in `p0017`–`p0339` are chapter endings; printed pagination runs continuously `leaf = printed + 6` from p. 11 on `p0017` to p. 333 on `p0339` with 0 gaps or duplicates) checked 2026-12-21; problems: none.

## Decisions
- `images/cover.jpg` (631×1000): cropped from full-colour title page (`p0007`), trimming top-right pencil call number and bottom UC Davis library stamp; front cover (`p0001`) is plain dark cloth with no readable title.
- `images/p0257-1.jpg` (656×1000, `--gray`): cropped from full-size `p0257` (Paintville / Col. Garfield’s Camp, Jan. 6, 1862 diagram).
- `images/p0263-1.jpg` (1000×601, `--gray --rotate 90`): cropped from full-size `p0263` (Battle of Middle Creek diagram + legend, rotated 90° CCW upright; printed caption `BATTLE OF MIDDLE CREEK.` left for page markup).
- Draft range set to `7-339` (333 leaves: title page through `THE END.`, including blank versos `p0010` and `p0016` for contiguous pagination -> 14 batches of 25).
- Notable typography: framed woodcut drop-cap initials at chapter openings (all 29 chapters standardized to full-height capitals after drop cap, matching print; Preface `p0011` kept `<sc>`); uniform italic display `[[subtitle]]` stripped of redundant `<i>…</i>` across 20 chapters; drop-head `On the Border.` removed from `p0017`; footnotes (`*`) on `p0018` and `p0078`; verse on `p0076`–`p0077`; heavy period dialect dialogue (Ezekiel, Mamma Joan, Brown) with apostrophes and colloquial spellings; blackletter display lines on dedication `p0009`; printed Contents (`p0015`) misprints Chapter XIX start page as 257 instead of 256 (`p0262`).
- Stage 4 crop checks: verified `p0007` (`O<sc>n the</sc> B<sc>order.</sc>`, fixed `A<sc>uthor of`), `p0086` (removed stray `<sc>` on `sky` caused by wrong-font `k` sort), `p0118` (`holp` confirmed intentional dialect), `p0180` (`when I’d` confirmed; caught printed typo `It’r` -> `It’s`), `p0214` (new-paragraph indent confirmed, no `[[cont]]`), `p0276` (proclamation dateline opening quote intentional). Added `keep_hyphens: ["p0143", "p0286"]` (`barn-yard`, `fellow-being`). Marked 7 confirmed compositor’s errors with `[[corr]]`: `p0028` (`ihto`->`into`), `p0048` (`phosphoresence.`->`phosphorescence.`), `p0100` (`But,`->`“But,`), `p0161` (`cabin,.`->`cabin,`), `p0180` (`It’r`->`It’s`), `p0295` (`the the`->`the`), and `p0335` (`river..`->`river.`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, scan check, Drive cache, crops, draft prep) | 2026-12-21 | gilmore | p0001–p0353 (text p0007–p0339) | Clean 500 ppi UC Davis scan; 0 issues; 14 Drive parts (`18piI8Ozk-KVGu9TWOPhp5LFKll69VMy2`); 3 verified crops (`cover.jpg`, `p0257-1.jpg`, `p0263-1.jpg`); 14 draft batches |
| Stage 2 (Pro direct drafting) | 2026-12-21 | pro | p0007–p0339 (333 leaves) | 333/333 direct Pro drafts, 0 recitation blocks |
| Stage 3 (Flash verify + blind Pro judge) | 2026-12-21 | flash + pro | p0007–p0339 (333 leaves) | 10 Flash edits; 8 blind Pro judge spots on 8 pages (4 draft, 4 verified) |
| Stage 4 (`worddiff.py`, crop checks, `preflight.py`, HTML preview) | 2026-12-21 | gilmore | p0007–p0339 (333 leaves) | `worddiff`: 0 dropped lines/sentences (`djvu=91819 ours=90146 flagged=20`, all headers/library stamps); 7 `[[corr]]` marked on crops; `keep_hyphens: ["p0143", "p0286"]`; `preflight.py` PASS (0 to fix, 0 waived; epubcheck 0/0/0; LibreOffice ODT PASS); HTML preview inspected (`index.html`, `01.html`–`04.html`, `21.html`, `22.html`); ~90,743 reading words |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: on-the-border-gilmore v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, quote-balance 1, caption-tail 1, openings 1, rare-forms 25, serial-commas 3, missing-stop 9 — tools@4d20ba237 2026-12-21` | — | First publication; 333 leaves, ~90,743 reading words, 7 `[[corr]]`, 2 battle diagrams + title-page cover |

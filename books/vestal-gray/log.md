# The Vestal; or, A Tale of Pompeii — Thomas Gray Jr. (1830)

IA: `vestalortaleofpo00bostuoft` (Robarts - University of Toronto; 248 images, leaves `p0001`–`p0244`, `p0246`–`p0249`).
Drive cache: folder `1Qj2b-ERHy-awUPdlMvJLVXbklGJZesCE` (`vestal-gray`, 8 zip parts, 59.6 MB).
Eligibility: checked 2026-12-18 in `data/queue.json` and confirmed against title/copyright pages (`p0007`–`p0008`): original 1830 English historical novel published anonymously by Gray and Bowen (Boston), attributed to Thomas Gray Jr., M.D. (1803–1849); no free digital reading edition elsewhere; no post-1914 trade/scholarly print edition.

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, `worddiff.py` clean, HTML visually inspected) | Next step: Stage 5 publication (`publish.py`, carousel, metrics/sessions, git commit & push by coordinator).

## Page map
- `p0001`: library buckram front cover (barcode + call number `PS 991 A1 V4`, untitled)
- `p0002`–`p0004`: blank endpapers
- `p0005`: IA/Microsoft digitization notice
- `p0006`: blank
- `p0007`: Title page (`THE VESTAL, OR A TALE OF POMPEII.`, Byron *Childe Harold* epigraph, Boston: Published by Gray and Bowen, M DCCC XXX)
- `p0008`: Copyright page (District of Massachusetts, 13 Sept. 1830, Gray & Bowen; printer: Cambridge: E. W. Metcalf and Company; JSON only)
- `p0009`–`p0010`: Preface (pp. [iii]–iv)
- `p0011`–`p0018`: Introduction (pp. [v]–xii)
- `p0019`–`p0202`: *Tale of Pompeii*, Chapters I–XVIII (pp. [1]–184; formula `printed_page = leaf_num - 18`)
  - Ch. I `p0019` (p. [1]) · Ch. II `p0028` (p. 10, mid-page) · Ch. III `p0039` (p. 21, mid-page) · Ch. IV `p0050` (p. 32, mid-page) · Ch. V `p0064` (p. 46, mid-page) · Ch. VI `p0074` (p. 56, mid-page) · Ch. VII `p0083` (p. 65) · Ch. VIII `p0092` (p. 74, mid-page) · Ch. IX `p0104` (p. 86, mid-page) · Ch. X `p0113` (p. 95, mid-page) · Ch. XI `p0125` (p. 107, mid-page) · Ch. XII `p0136` (p. 118, mid-page) · Ch. XIII `p0145` (p. 127) · Ch. XIV `p0152` (p. 134, mid-page) · Ch. XV `p0159` (p. 141, mid-page) · Ch. XVI `p0167` (p. 149, mid-page) · Ch. XVII `p0180` (p. 162, mid-page) · Ch. XVIII `p0190` (p. 172, mid-page); story ends `p0202` (p. 184)
- `p0203`–`p0238`: Notes (pp. [185]–220, ending with `END.`; reading edition `reading: true`)
- `p0239`–`p0242`: blank endpapers
- `p0243`: University of Toronto Library card pocket
- `p0244`: back cover
- (`p0245` absent in IA archive)
- `p0246`–`p0247`: blank
- `p0248`–`p0249`: colour cards

Leaves transcribed: `7-238` (232 leaves; ~71,374 reading words).

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), pixel-extent height scan across all 232 body leaves, and 14 full-size leaves (`p0007`, `p0008`, `p0009`, `p0011`, `p0019`, `p0028`, `p0036`, `p0064`, `p0092`, `p0124`, `p0159`, `p0202`, `p0203`, `p0238`) checked 2026-12-18; problems: none (continuous pagination [iii]–xii, [1]–220; only short-span pages are natural section endings `p0018` and `p0202`; no missing, duplicated, clipped, or torn leaves).

## Typography & decisions
- No long `ſ`, no catchwords. Omit printer’s signatures at page bottoms (e.g. `a*`, `1`, `16*`) and drop-head title `# Tale of Pompeii.` on `p0019`.
- Section and chapter openings use small caps for the first word (or first two words after a single-letter word, e.g. `A <sc>PLACID</sc> smile` on `p0092`).
- Chapters II–VI, VIII–XII, XIV–XVIII start mid-page after a decorative rule (omitted); genuine scene-break rule on `p0200` encoded as `[[break]]`.
- Text contains both numbered endnote superscripts (pointing to `NOTES.`, pp. [185]–220) and symbol bottom-of-page footnotes (`*`, `†`, `‡`).
- Frequent centered Latin inscriptions in small caps, plus occasional verse (`p0007`, `p0123`–`p0124`), Oscan inscription (`SIIΠIIЯ. Π. VN.` on `p0227`), Chi-Rho monogram (`☧` on `p0165`, `p0231`), and French/Italian/Latin phrases.
- Kept hyphen at page break `p0207` (`country-house`, matching in-book usage) via `keep_hyphens`.
- Sixteen unmistakable printer’s errors corrected with `[[corr]]`, each confirmed on a magnified scan crop: `p0009` (`show non` → `shown on`), `p0056` (`refusd` → `refused`), `p0109` (`happineas` → `happiness`), `p0134` (`whisperd` → `whispered`), `p0144` (`the the` → `the`), `p0155` (`frame.` → `frame,`), `p0166` (`frien’d` → `friend`), `p0179` (`psssing` → `passing`), `p0182` (`striken` → `stricken`), `p0195` (`anxions` → `anxious`), `p0196` (`prision` → `prison`), `p0203` (`by` → `be`), `p0204` (`candelabrnm` → `candelabrum`), `p0206` (`thegarden` → `the garden`), `p0211` (`takenr om` → `taken from`), `p0228` (`sprikled` → `sprinkled`).
- One page (`p0220`, p. 202) routed to `ocr_fallback.py` (Tesseract + Gemini Pro corrections) after recitation filter; verified word-for-word against the scan in Stage 4 (0 errors).
- Stage 3/4 scan-crop fixes: `p0027` restored `<sc>puer</sc>`; `p0051` restored roman `Trigemini`; `p0064` fixed `departure,` → `departure.`; `p0112` restored `[[cont]]` on flush-left continuation; `p0219` removed mid-page `[[cont]]` after centered inscription; `p0230` removed spurious period (paper speck) in `kneeling to the emperors`.
- No illustrations or plates. Front cover (`p0001`) is untitled library buckram; `images/cover.jpg` cropped from full-size colour title page `p0007` (visually verified).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (scan, Drive cache, cover, draft prep) | 2026-12-18 | — | 7–238 (232) | Complete, crisp scan; 8 parts uploaded to Drive (`1Qj2b-ERHy-awUPdlMvJLVXbklGJZesCE`); 10 draft batches prepared |
| Stage 2–3 (draft, Flash verify, blind Pro judge) | 2026-12-18 | Pro + Flash + Pro | 7–238 (232) | 1 fallback page (`p0220`, verified word-for-word); normalized and copied to `wip/vestal-gray/pages/` |
| Stage 4 (structure, crop checks, worddiff, preflight, HTML check) | 2026-12-19 | — | 7–238 (232) | `worddiff.py`: 0 dropped words/lines (6 flagged = 5 small-cap Latin inscriptions + UofT card pocket); 16 `[[corr]]` confirmed on crops; 6 Stage 3/4 crop fixes; HTML (`index.html`, `01.html`, `04.html`, `22.html`, specials) visually inspected; `preflight.py` PASS (0 to fix, 0 waived, epubcheck 0/0/0, ODT OK) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-18 | `preflight PASS: vestal-gray v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, quote-balance 15, verse-joins 1, accents 2, rare-forms 7, lowercase-after-stop 2 — tools@8f3c27a1c 2026-12-19` | — | Ready to publish |

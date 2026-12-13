# The First of the Knickerbockers: A Tale of 1673 — P. Hamilton Myers (1849)

IA: `firstofknickerbo00myerrich` (University of California Libraries / CDL; 252 prepared leaves, 500 ppi).
Eligibility: checked 2026-12-02: original English historical novel published in 1848–1849 (New-York: George P. Putnam; London: Putnam’s American Agency, J. Chapman, 1849, Second Edition; copyright 1848; by Peter Hamilton Myers, 1812–1878); complete 500 ppi UC Berkeley scan with `_jp2.zip`; no free digital reading edition elsewhere; no post-1914 non-POD print edition.

## Status
Stage reached: Published v1 (2026-12-02) | 32nd novel on shelf; carousel thumbnail added; rendered HTML inspected

## Page map
- `p0000` scanner platen (`Delete`/`false`) · `p0001` plain blind-stamped cloth cover with UC barcode (untitled) · `p0002` UC bookplate · `p0003`–`p0012` blank front flyleaves.
- `p0013` title page (`cover.jpg`; includes 6-line Dutch epigraph from E. Nieuwenhof’s Ode) · `p0014` copyright (1848) & Edward O. Jenkins printer verso · `p0015` dedication (“To Washington Irving, Esq.”) · `p0016` blank verso (`[[blank]]`) · `p0017`–`p0018` Preface (`[v]`–`vi`, dated New York, October, 1848) · `p0019`–`p0232` novel text, printed pp. `[9]`–`222` (Ch. I–XXI, ending “THE END.”; note pp. `[7]`–`[8]` omitted in 2nd-edition prelims when 1848 body plates starting at `[9]` were reissued without a half-title).
- `p0233`–`p0241` blank verso & back flyleaves · `p0242`–`p0243` operator hands (`Delete`/`false`) · `p0244`–`p0246` circulation slip, pocket, back cover · `p0247`–`p0251` platen & calibration cards.
- Transcribed range: `p0013-p0232` (`220` leaves incl. `1` blank verso `p0016`).
- Scan check: all 7 contact sheets (`sheet-01`–`sheet-07`) and 35+ full-size leaves visually verified 2026-12-02; problems: none (zero missing, duplicated, clipped, or obscured leaves).

## Decisions
- Front cover `p0001` is plain blind-stamped cloth with no printed title; title page `p0013` used as `images/cover.jpg` and carousel thumbnail (`--kind title`).
- No illustrations or pictorial ornaments (plain/wavy typographic rules only).
- Chapter openings use an initial capital followed by small caps (`T<sc>he</sc>`), confirmed on `p0019.jpg`.
- Eight unmistakable 1849 compositor errors verified on scans and marked with `[[corr]]` (`p0013` `Enkonnen`→`En konnen`, `p0041` missing closing quote, `p0045` `patent,`→`patent.`, `p0051` `bnsiness`→`business`, `p0127` `ahoy.!”`→`ahoy!”`, `p0179` `contemplations,`→`contemplations.`, `p0197` missing opening quote `we`→`“we`, `p0219` `puddings.`→`puddings,`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-02 | Gemini Pro | 220 direct (0 fallback) | 9 parallel Pro drafters (`batch-01`–`batch-09`), `0` recitation blocks, `check-draft` `220/220` complete, normalized |
| Verify | 2026-12-02 | Gemini Flash | 220 | 9 parallel Flash verifiers (`batch-01`–`batch-09`), `8` applied, `1` skipped (`p0127` `ahoy.!”`, verified printed as-is and marked `[[corr]]`); `p0063` `[[cont]]` addition confirmed flush-left on scan |
| Judge & spot checks | 2026-12-02 | Gemini Pro | 6 judge pp. + 13 scan spots | Blind Pro judge adjudicated `7` spots on `6` pp. (`5` verified / `2` draft); Pro spot-checker verified all 13 flagged spots on scans (`p0013` small-caps + `En konnen`, 7 additional `[[corr]]` marks, `p0165`/`p0227` dashes, `p0069`/`p0074`/`p0180` genuine words); `worddiff.py` across 48,002 words confirmed `0` dropped lines |
| Audit | 2026-12-02 | Gemini Pro | 6 (`p0057`, `p0058`, `p0142`, `p0158`, `p0159`, `p0162`) | Blind planted-error audit: `30/30` (`100%`) recall, `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-02 | `preflight PASS: first-of-the-knickerbockers-myers v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, accents 1, rare-forms 6, serial-commas 3 — tools@67b51e45 2026-12-02` | 6 pp, `30/30` (`100%`), `0` real errors | First publication (24 reading divisions: Title Page, Dedication, Preface, Chapters I–XXI; 8 `[[corr]]` marks; rendered HTML & carousel thumbnail verified) |
| 2 | 2026-12-13 | `preflight PASS: first-of-the-knickerbockers-myers v2 — 0 to fix, 0 waived; to look at: hyphen-joins 7, accents 1, rare-forms 6, serial-commas 3 — tools@742d7ab6a 2026-12-13` | Audit #9 | Restored 2-em dash `boats——”` on `p0123` |

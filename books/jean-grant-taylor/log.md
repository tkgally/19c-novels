# Jean Grant: A Novel — Archibald McAlpine Taylor (1890)

IA: `jeangrantnovel00tayl` (The Library of Congress; 264 leaves, 300 ppi).
Eligibility: re-checked 2026-12-28 in `data/queue.json` (original English novel published in 1890, New York: A. Lovell & Co., 1 vol., first ed.; complete 300 ppi Library of Congress scan with `_jp2.zip`; no free digital reading edition or post-1914 print edition; pre-1914 satisfies Rule 5).

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: independent verification by `@verifier`, then publication.

## Page map
- `p0000`: Color Card (`hidden_leaves`, `addToAccessFormats="false"`)
- `p0001`: Blank library front cover (black buckram)
- `p0002`–`p0006`: Front pastedown and blank flyleaves
- `p0007`: Original printed paper front wrapper ("PRICE 50 CENTS / JEAN GRANT / A NOVEL / BY / ARCHIBALD McALPINE TAYLOR / NEW YORK / A. LOVELL & CO.") — cropped to `images/cover.jpg`
- `p0008`: Verso of front wrapper (publisher's ad: "Walter Scott's Popular Publications")
- `p0009`: Title page (p. [1], unnumbered) — transcribed
- `p0010`: Copyright page (p. [2], unnumbered) — transcribed (`kind: "front", reading: false`)
- `p0011`–`p0250`: Novel text, pp. [3]–242 (26 chapters, ending "THE END." on `p0250` / p. 242) — transcribed
  - Ch. I `p0011` (p. [3]) · Ch. II `p0018` (p. 10) · Ch. III `p0026` (p. 18) · Ch. IV `p0034` (p. 26) · Ch. V `p0041` (p. 33) · Ch. VI `p0052` (p. 44) · Ch. VII `p0059` (p. 51) · Ch. VIII `p0070` (p. 62) · Ch. IX `p0081` (p. 73) · Ch. X `p0093` (p. 85) · Ch. XI `p0096` (p. 88) · Ch. XII `p0104` (p. 96) · Ch. XIII `p0122` (p. 114) · Ch. XIV `p0135` (p. 127) · Ch. XV `p0150` (p. 142) · Ch. XVI `p0157` (p. 149) · Ch. XVII `p0166` (p. 158) · Ch. XVIII `p0172` (p. 164) · Ch. XIX `p0184` (p. 176) · Ch. XX `p0194` (p. 186) · Ch. XXI `p0203` (p. 195) · Ch. XXII `p0210` (p. 202) · Ch. XXIII `p0216` (p. 208) · Ch. XXIV `p0222` (p. 214) · Ch. XXV `p0234` (p. 226) · Ch. XXVI `p0239` (p. 231)
- `p0251`–`p0255`: Publisher's advertisements (A. Lovell & Co., pp. 243–247) — omitted
- `p0256`: Back wrapper advertisement ("Emerson Pianos") — omitted
- `p0257`–`p0261`: Blank flyleaves / endpapers
- `p0262`: Blank library back cover with Library of Congress barcode sticker
- `p0263`: Color Card (`hidden_leaves`, `addToAccessFormats="false"`)

`hidden_leaves`: `[0, 263]` (strictly the two `addToAccessFormats="false"` Color Card leaves in `_scandata.xml`).
Transcribed range: `p0009`–`p0250` (242 leaves).
Illustrations/ornaments inside novel text: none.

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), pure-PIL pixel-height/density scan across all 264 leaves, and full-size key leaves (`p0001`, `p0007`, `p0009`, `p0010`, `p0011`, `p0250`, `p0255`) checked 2026-12-29; zero numeric gaps in `_scandata.xml`; problems: none.

## Decisions
- Used original printed paper front wrapper (`p0007`, full colour) cropped tightly around its double-rule border as `images/cover.jpg` (641×1000 px, 58 KB), since the outer library cloth board (`p0001`) is blank and the wrapper is cleaner than the title page (which carries the Library of Congress copyright stamp).
- Kept `hidden_leaves` strictly to `[0, 263]` per `_scandata.xml`.
- Restored `<i>I have</i>` on `p0223` (Flash wrongly removed italics; scan confirms italic `I have`); kept Flash's italic extension on `p0235` (`<i>Will you, or will you not, sign this paper?</i>”`, confirmed on scan).
- Removed repeated drop-head title `JEAN GRANT.` above `# Chapter I.` on `p0011`.
- Marked 9 scan-confirmed compositor's errors with `[[corr printed|corrected]]`: `p0146` (`awating` → `awaiting`), `p0153` (`strongy` → `strongly`), `p0182` (`renderd` → `rendered`, `the the` → `the`), `p0186` (`of of` → `of`), `p0195` (`sufering` → `suffering`, printed `suf-ering`), `p0201` (`the the` → `the`), `p0213` (`to to` → `to`), and `p0219` (`woings` → `wings`).
- Kept printed `rôle` (`p0080`) vs. `role` (`p0126`, `p0158`, `p0168`), unpunctuated `heiress They` (`p0223`), and round periods in `reclining. alone` (`p0113`) and `out. in` (`p0219`) as printed.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-29 | Gemini Pro | 242 (`p0009`–`p0250`) | 10 batches, 0 recitation blocks; `check-draft: 242/242 complete; missing=[]; refused=[]`; `normalize`: 144 files changed |
| Second pass | 2026-12-29 | Gemini Flash | 242 (`p0009`–`p0250`) | 10 batches; `apply-verify: 242/242 pages written, 3 corrections applied, 0 skipped` |
| Review & judge | 2026-12-29 | Gemini Pro | 1 (`p0195`) | 1 word spot (`sufering` confirmed `high`, marked `[[corr sufering|suffering]]`); 2 unjudged markup edits checked on scan (`p0223` reverted, `p0235` kept) |
| Completeness (`worddiff.py`) | 2026-12-29 | local | 242 (`p0009`–`p0250`) | `djvu=57300 ours=53869 flagged=2` (only front/rear ads outside transcribed range; 0 dropped lines) |
| Preflight | 2026-12-29 | local | 242 (`p0009`–`p0250`) | `preflight PASS: jean-grant-taylor v1 — 0 to fix, 0 waived; to look at: hyphen-joins 11, quote-balance 6, verse-joins 2, accents 1, serial-commas 3, missing-stop 1, lowercase-after-stop 2 — tools@f7c3088b8 2026-12-29` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `tools@f7c3088b8 2026-12-29` | pending | Stage 4 ready for `@verifier` |

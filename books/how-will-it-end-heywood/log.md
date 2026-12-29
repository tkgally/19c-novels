# How Will It End? — J. C. Heywood (1872)

IA: `howwillitendroma00heyw` (The Library of Congress; 328 leaves, 300 ppi).
Eligibility: single-volume English novel, published Philadelphia: J. B. Lippincott & Co., 1872 (copyright 1871); complete scan with `_jp2.zip`, `_scandata.xml`, and `_djvu.txt`.

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: independent verification by `@verifier`

## Page map
- `p0000`: colour card (`addToAccessFormats="false"`, hidden leaf)
- `p0001`: front cover (blank dark cloth, no readable title)
- `p0002`–`p0010`: blank endpapers / flyleaves (9 leaves)
- `p0011`: half-title ("HOW WILL IT END?") [unnumbered p. i]
- `p0012`: blank verso (show-through only) [unnumbered p. ii]
- `p0013`: title page ("HOW WILL IT END? / A ROMANCE. / BY / J. C. HEYWOOD, ...") [unnumbered p. iii]
- `p0014`: copyright page ("Entered according to Act of Congress, in the year 1871, by / J. B. LIPPINCOTT & CO., ...") [unnumbered p. iv]
- `p0015`–`p0016`: Contents (pp. [v]–vi; Chapters I–XLV, pp. 7–299)
- `p0017`–`p0311`: Novel text, Chapters I–XLV (printed pp. 7–301; continuous with zero gaps or duplicates)
  - Note: `p0077`–`p0078` (printed pp. 67–68) include a printed musical score with lyrics ("By de rib-ber, ho - hi"); cropped as `images/p0077-1.jpg` and `images/p0078-1.jpg`
  - Final text line on `p0311` (p. 301): `“HOW WILL IT END?”`
- `p0312`: blank verso (show-through only; `_scandata.xml` labels it `302` erroneously, omitted from transcribed range or noted as blank)
- `p0313`–`p0318`: Publisher's advertisements for *Herodias, Antonius, and Salome* (printed pp. 1–6)
- `p0319`–`p0325`: blank rear flyleaves / endpapers
- `p0326`: back cover (Library of Congress barcode label)
- `p0327`: colour card (`addToAccessFormats="false"`, hidden leaf)

`hidden_leaves` (strictly `addToAccessFormats="false"` in `_scandata.xml`): `[0, 327]`.
Transcribed range: `p0011-p0311` (301 leaves: half-title through p. 301; blank verso `p0012` is inside the range and marked `[[blank]]`). Publisher's ads `p0313`–`p0318` are omitted from reading / transcription range.

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), pure-PIL ink-extent scan across `p0011`–`p0312`, and full-size checks of `p0001`, `p0011`, `p0012`, `p0013`, `p0014`, `p0015`, `p0016`, `p0017`, `p0077`, `p0078`, `p0311`, `p0312`, `p0313`, `p0318`, `p0319` completed 2026-12-29; problems: none.

## Images
- `images/cover.jpg` (571×1000): cropped from full-size colour title page `p0013` (front cover is blank cloth).
- `images/p0077-1.jpg` (997×1000): greyscale crop of musical score on p. 67 (`p0077`, box `0.05,0.388,0.95,0.91`).
- `images/p0078-1.jpg` (605×1000): greyscale crop of musical score on p. 68 (`p0078`, box `0.04,0.08,0.94,0.94`).

## Decisions
- Use `p0013` title page for `images/cover.jpg` since front cover (`p0001`) has no title lettering.
- Crop the two musical score blocks (`p0077`, `p0078`) as greyscale images `p0077-1.jpg` and `p0078-1.jpg`, referenced as `[[image: ...]]` without filename prefix.
- Transcribed range set to `p0011-p0311` (301 leaves; `p0012` blank verso).
- Reverted 3 bogus Flash inline-markup edits verified on scan: `p0104` (`As the Honorable`), `p0121` (`<i>a</i>`), `p0277` (`<i>Trangolar</i>`).
- Removed drop-head title repeating book title above Chapter I on `p0017`, and removed erroneous `[[cont]]` at start of new verse block on `p0293`.
- Verified judge spots on crops: `p0080` (`He know great deal`, no apostrophe), `p0089` (`[[corr bèside|beside]]`, crisp grave accent printed), `p0175` (`d——d`), `p0248` (`[[corr failing|falling]]`, printed `failing`), `p0311` (`“HOW WILL IT END?”` plain uniform-height caps).
- Preflight observe lists checked: `hyphen-joins` (all 7 valid closed words), `rare-forms` (`tunder` dialect, `contused` intentional medical word, `linin` dialect), `missing-stop` (all 3 capitalized pronouns `He`/`His` for God), `quote-balance` (3 multi-paragraph quotes as printed).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-29 | Gemini Pro | 43 | `p0011`–`p0025`, `p0036`–`p0060`, `p0086`–`p0088`; plus `p0078` music image stub |
| Draft (fallback) | 2026-12-29 | Tesseract + Gemini Pro | 257 | `p0026`–`p0035`, `p0061`–`p0077`, `p0079`–`p0085`, `p0089`–`p0311`; 3 skipped patches fixed manually (`p0171`, `p0210`, `p0298`) |
| Verify | 2026-12-29 | Gemini Flash | 301 | 12 corrections applied, 0 skipped; 3 inline-markup edits reverted against scans |
| Judge | 2026-12-29 | Gemini Pro (blind) | 6 spots / 5 pp. | `draft: 2, verified: 3, neither: 1`; all checked on crops |
| worddiff | 2026-12-29 | `tools/worddiff.py` | 301 | `djvu=94093 ours=89572 flagged=17` (all OCR noise / ads / running headers; 0 drops) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: how-will-it-end-heywood v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, quote-balance 3, rare-forms 3, serial-commas 3, missing-stop 3 — tools@11b31b5f8 2026-12-29` | — | Pending `@verifier` check |

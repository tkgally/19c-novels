# The Force of Nature; or, The History of Charles Lord Sommers — Anonymous [The Editor of the Wanderer] (1768)

IA:
- Vol. I: `bim_eighteenth-century_the-force-of-nature-or-_editor-of-the-wanderer_1768_1` (Internet Archive / British Library microfilm; 800 ppi; 265 leaves, `p0000`–`p0264`).
- Vol. II: `bim_eighteenth-century_the-force-of-nature-or-_editor-of-the-wanderer_1768_2` (Internet Archive / British Library microfilm; 800 ppi; 267 leaves, `p1000`–`p1266`).

Eligibility: re-checked 2026-12-25 via `ia.py meta` for both volumes. Original English epistolary novel published anonymously (“By the Editor of the Wanderer”) in 1768 (London: Francis Noble & John Noble, 2 vols.). Complete 800 ppi `_jp2.zip` archives (byte-exact match to `ia_metadata.json`, `diff: 0` for both volumes). No free digital reading edition and no post-1914 print edition (verified in `data/queue.json`).

## Status
Stage reached: preflight PASS (ready to publish) | Next step: `@publisher` publish

## Page map

### Volume I (`p0000`–`p0264`, 265 leaves; 261 transcribed)
- `p0000` — Volume I title page (used as `images/cover.jpg`, cropped to `596x1000` greyscale)
- `p0001` — blank verso (omitted)
- `p0002`–`p0003` — Preface, pp. (iii)–iv
- `p0004`–`p0260` — Text, pp. [1]–[257] (`LETTER I.`–`LETTER XL.`, ending “End of the FIRST VOLUME.”; note: `p0104` prints `LETTER XV.` and `p0109` repeats `LETTER XV.`; `p0260` prints page number `7` with `25` dropped from `257`)
- `p0261` — blank verso with British Museum stamp `15 NO 79` (omitted)
- `p0262` — publisher’s advertisement (“Lately Publish’d … The History of Mr. Byron, and Miss Greville”)
- `p0263`–`p0264` — blank verso/endleaf (omitted)

### Volume II (`p1000`–`p1266`, 267 leaves; 263 transcribed)
- `p1000`–`p1001` — 2-page publisher’s catalogue (“BOOKS Printed for F. and J. NOBLE.”)
- `p1002` — Volume II title page (`VOL. II.`, `MDCCLXVIII.`)
- `p1003` — blank verso (omitted)
- `p1004`–`p1016` — Text, pp. [1]–13 (`LETTER XLI.` starts on `p1004`, with inked erratum correction above line 1)
- `p1017`–`p1018` — duplicate microfilm exposures of pp. 12–13 (omitted)
- `p1019`–`p1265` — Text, pp. 14–260 (continuous with `p1016`; ends with `FINIS.` and `ERRATUM.` on `p1265`)
- `p1266` — blank endleaf (omitted)

Scan check: all 14 contact sheets (7 Vol. I + 7 Vol. II) and full-size sample leaves (`p0000`, `p0002`, `p0004`, `p0080`, `p0104`, `p0109`, `p0259`, `p0260`, `p0261`, `p0262`, `p1002`, `p1004`, `p1265`) checked 2026-12-25. Microfilm images are crisp and legible; some verso show-through is present but readable. Duplicate microfilm exposures at `p1017`–`p1018` (pp. 12–13) are omitted; no missing text pages.

## Decisions
- Combined 2-volume edition: Vol. I title page (`p0000`) opens reading editions; Vol. I and Vol. II grouped as `part` divisions; Vol. II catalogue (`p1000`–`p1001`) and title page (`p1002`) marked `"reading": false` (JSON only); Vol. I ad (`p0262`) marked `advertisements` (JSON only).
- 18th-century conventions: long `ſ` normalized to `s`; catchwords, drop-head running titles above `LETTER I.` / `LETTER XLI.`, running headers, and printer’s signatures (`A 2`, `Vol. I. B`, `B 2`, etc.) omitted; duplicate `LETTER XV.` numbering (plus duplicate `XI.`, `XXIV.`, jump `XXXIV.`→`XXXVI.`, `LXXVI.` for `LXVII.`, `XVCIII.` for `XCVIII.`) preserved as printed; Vol. II `ERRATUM.` applied on `p1004` via `[[corr IT is|IS it]]`.
- No colour binding cover (British Museum microfilm); `images/cover.jpg` cropped from Vol. I title page `p0000`.
- First run of Vol. II `ia.py fetch` produced a corrupt zip (+47 MB around `0030.jp2`) after timeout/resume; removed and re-fetched cleanly (exact byte match `1137379318`, `diff: 0`).
- `keep_hyphens: ["p0128", "p0182"]` (`heart-breaking`, `master-piece`).
- Crop-verified `[[corr]]` marks (6 total): `p0008` (`curicsity`→`curiosity`), `p0049` (`yonr`→`your`), `p1004` (`IT is`→`IS it`), `p1072` (`recoverd`→`recovered`), `p1189` (`schemes.`→`schemes,`), `p1243` (`nowithstanding`→`notwithstanding`).
- `f↔s` rare-word and proper-name sweep caught `p0094` `Mr. Halfford` → `Mr. Halsford` (confirmed on magnified crop: long `ſ` with no crossbar).
- Inline markup crop checks: restored `<i>…</i>` on Vol. I title-page couplet (`p0000`); reverted `, &c.` to roman outside `<i>…</i>` on `p1189`; confirmed roman `Adieu.` (`p0098`), superscript `J<sc>a</sc><sup>s</sup>` (`p0205`, `p1171`), `woman.` period (`p1115`), removed verso show-through colon on `p1029`, kept `succession` on `p0243`, and confirmed `court’sying` on `p0097`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-25 | Gemini Pro | 524/524 | 21 batches, 0 recitation blocks, 0 missing |
| Verify | 2026-12-25 | Gemini Flash | 524/524 | 21 batches; 34 applied (`markup`: 14, `words`: 12, `punctuation`: 8), 1 skipped (`p0008`) |
| Judge | 2026-12-25 | Gemini Pro (blind A/B) | 19 pp (20 spots) | `verified`: 14, `draft`: 6; all 4 medium spots + `p0243` checked on crops |
| Preflight | 2026-12-26 | `preflight.py` | 524 | `PASS` — 0 to fix, 0 waived; epubcheck 0/0/0, LibreOffice ODT ok; worddiff both vols 0 dropped lines |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-25 | `preflight PASS: force-of-nature-anonymous v1 — 0 to fix, 0 waived; to look at: hyphen-joins 14, folios 2, quote-balance 14, rare-forms 1, serial-commas 2, catchwords 1 — tools@669dbcb4e 2026-12-26` | — | First publication (ready for `@publisher`) |

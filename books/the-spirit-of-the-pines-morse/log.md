# The Spirit of the Pines — Margaret Morse (1906)

IA: `spiritofpines00mors` (Boston Public Library; 186 leaves).
Eligibility: re-checked 2027-01-01: English single-volume novel by Margaret Morse (Boston and New York: Houghton, Mifflin & Company, The Riverside Press, Cambridge, 1906; copyright 1906 by Margaret F. Morse, published February 1906). Complete 360 ppi Boston Public Library scan with `_jp2.zip` (186 leaves). Not in `data/queue.json`; `check_duplicate.py` PASS 0.05% (12/21991 shared 8-word sequences) max vs `pine-lake-magwood` across 441 published novels.

## Status
Stage reached: Ready to publish (`preflight.py` PASS) | Next step: `@publisher` runs `publish.py`, `carousel.py`, updates `data/queue.json` and `notes/metrics.md`, commits and pushes.

## Page map
- `p0000` colour calibration card (`hidden_leaves`: 0)
- `p0001` front cover (brown cloth, title & author stamped — used for `images/cover.jpg`, 633×1000 px)
- `p0002` blank
- `p0003` dust jacket / inner cover
- `p0004` blank
- `p0005` Boston Public Library bookplate
- `p0006`–`p0008` blanks
- `p0009` half-title ("THE SPIRIT OF THE PINES")
- `p0010` blank (`[[blank]]`)
- `p0011` title page (`images/p0011-1.jpg` Riverside Press oval device, 299×360 px)
- `p0012` copyright page ("Copyright 1906 by Margaret F. Morse / All Rights Reserved / Published February 1906")
- `p0013` dedication ("TO THE MEMORY OF E. H. D.")
- `p0014` blank (`[[blank]]`)
- `p0015` contents
- `p0016` blank (`[[blank]]`)
- `p0017` Part I half-title ("I / THE MEETING OF THE WAYS")
- `p0018` blank (`[[blank]]`)
- `p0019`–`p0028` printed pp. 3–12 (Part I)
- `p0029` Part II half-title ("II / LETTERS")
- `p0030` blank (`[[blank]]`)
- `p0031`–`p0114` printed pp. 15–98 (Part II, Letters I–XXIV)
- `p0115` Part III half-title ("III / “LIGHT BETWEEN THE TREES”")
- `p0116` blank (`[[blank]]`)
- `p0117`–`p0175` printed pp. 101–159 (Part III, sections I–VI)
- `p0176` Riverside Press colophon
- `p0177`–`p0183` blanks / library barcode (`p0181`)
- `p0184` publisher's advertisement ("BOOKS For Spring and Summer")
- `p0185` back cover / barcode (`hidden_leaves`: 185)

Scan check: all 5 contact sheets, pixel-extent height scan across all 186 leaves, and full-size sample leaves (`p0011`, `p0012`, `p0015`, `p0019`, `p0024`, `p0031`, `p0067`, `p0080`, `p0090`, `p0104`, `p0117`, `p0130`, `p0136`, `p0146`, `p0160`, `p0175`, `p0176`) checked; problems: none.

## Decisions
- `hidden_leaves`: `[0, 185]` (strictly from `_scandata.xml` `addToAccessFormats="false"`).
- Drive cache subfolder ID: `1SuHJP9RF3YLkE9ijkDQLVCQu8P-HVMHW` (4 parts, 29.6 MB).
- Recitation fallback: 30 pages drafted directly by Gemini Pro; 132 pages (`p0023`–`p0029`, `p0031`–`p0038`, `p0042`–`p0088`, `p0099`, `p0101`–`p0113`, `p0115`, `p0117`–`p0139`, `p0143`, `p0145`–`p0165`, `p0167`–`p0176`) drafted via `tools/ocr_fallback.py` (local Tesseract + Gemini Pro JSONL corrections, 0 skipped patches), then independently verified by Gemini Flash.
- `p0019`, `p0117`, `p0136`, `p0146`: 1906 printer omits opening `“` before ornate woodcut drop caps — kept as printed.
- `p0090`: drop cap opening word corrected from `Y<sc>ou</sc>` to `YOU`; `p0031, p0034, p0038, p0042, p0046` aligned to plain full caps after drop cap.
- `p0067`: falsely split opening paragraph joined per scan.
- `p0104`: `"fink"` kept (authentic child dialect: `“I fink somethin’s the matter wid my clo’es,”`).
- `p0023`: `keep_hyphens: ["p0023"]` to preserve `sitting-room` (matches printed `sitting-room` on `p0070`).
- Part II Letters (`p0031`–`p0109`) promoted to `# I`–`# XXIV` so `parts` starts cleanly at `p0031` and `contents` passes.
- `p0012`: small-caps markup on copyright lines matches the scan.
- `p0130` (`just`), `p0160` (`as`): roman per scan.
- `p0024`: `unfortunate”—He broke off abruptly.` (no paragraph break after dash per scan).
- `worddiff.py`: `djvu=22145 ours=20944 flagged=33` — 0 dropped lines or sentences; all 33 flags are running heads, OCR noise, or the back publisher advertisement after `p0176`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2027-01-01 | Gemini Pro | 30 | Fast-bailed on recitation blocks; 132 pages routed to fallback |
| Draft (fallback) | 2027-01-01 | Tesseract + Gemini Pro JSONL | 132 | 0 recitation blocks, 0 skipped patches |
| Verify | 2027-01-02 | Gemini Flash | 162 | 155 NONE, 7 flagged (8 applied, 1 skipped `p0067` fixed directly); 2 `p0012` `<sc>` spots confirmed on scan |
| Spot-checks | 2027-01-02 | Scan inspection | 10 | `p0012`, `p0019`, `p0024`, `p0067`, `p0104`, `p0117`, `p0130`, `p0136`, `p0146`, `p0160` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-02 | `preflight PASS: the-spirit-of-the-pines-morse v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 4, rare-forms 1, serial-commas 1 — tools@ec64399c0 2027-01-02` | — | Ready to publish |

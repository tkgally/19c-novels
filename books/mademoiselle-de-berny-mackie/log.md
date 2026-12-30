# Mademoiselle de Berny — Pauline Bradford Mackie (1897)

IA: `mademoiselledebe00hopk` (Boston Public Library; 322 scanned leaves, 500 ppi, `scribe10.boston.archive.org`).
Eligibility: re-checked 2026-12-29: not in `books/` or `wip/`; vetted by `scout` (#12); complete BPL scan (`_jp2.zip`, `_scandata.xml`, `_djvu.txt`).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, `worddiff` 0 real body drops) | Next step: `@verifier` pre-publication verification, then `@publisher`.

## Page map
- `p0000` hidden (Delete)
- `p0001` front cover (red cloth, gold lettering: *Mademoiselle de Berny / A Story of Valley Forge*) — cropped to `images/cover.jpg` (635×1000)
- `p0002` inside front cover (BPL bookplate)
- `p0003`–`p0004` blank
- `p0005` half-title (*Mademoiselle de Berny*)
- `p0006`–`p0007` blank (`[[blank]]`)
- `p0008` frontispiece plate (Frank T. Merrill; *“Heyward drew himself up against the wainscotting.”*, *page 3*) — cropped to `images/p0008-1.jpg` (717×1000)
- `p0009`–`p0010` hidden (tissue guard)
- `p0011` title page (*Mademoiselle de Berny / A Story of Valley Forge / By / Pauline Bradford Mackie / Illustrated by / Frank T. Merrill / Lamson, Wolffe and Company / Boston, New York and London / MDCCCXCVII*); publisher’s *VT CRESCIT* device cropped to `images/p0011-1.jpg` (211×360)
- `p0012` copyright leaf (*Copyright, 1897, By Lamson, Wolffe and Company. / All rights reserved. / The Norwood Press…*)
- `p0013` dedication (*TO / MY MOTHER*)
- `p0014` epigraph (George Washington quote)
- `p0015` List of Illustrations (p. vii)
- `p0016` acknowledgement (Dr. B. F. Trueblood, Secretary of the American Peace Society, for editing Quaker dialect)
- `p0017`–`p0078` pp. [1]–62 (Chapter I opens on `p0017`)
- `p0079`–`p0080` hidden (tissue guard)
- `p0081` plate opposite p. 62 (*The meeting of Mademoiselle de Berny and the Marquis de La Fayette.*) — cropped to `images/p0081-1.jpg` (669×1000)
- `p0082` blank (verso of plate, `[[blank]]`)
- `p0083`–`p0118` pp. 63–98
- `p0119`–`p0120` hidden (tissue guard)
- `p0121` plate opposite p. 98 (*Armand at Heyward’s quarters / Valley Forge.*) — cropped to `images/p0121-1.jpg` (660×1000)
- `p0122` blank (verso of plate, `[[blank]]`)
- `p0123`–`p0184` pp. 99–160
- `p0185`–`p0186` hidden (tissue guard)
- `p0187` plate opposite p. 161 (*Heyward and the Quaker Spy.*) — cropped to `images/p0187-1.jpg` (663×1000)
- `p0188` blank (verso of plate, `[[blank]]`)
- `p0189`–`p0234` pp. 161–206
- `p0235`–`p0236` hidden (tissue guard)
- `p0237` plate opposite p. 207 (*Mademoiselle de Berny pleads with General Washington.*) — cropped to `images/p0237-1.jpg` (648×1000)
- `p0238` blank (verso of plate, `[[blank]]`)
- `p0239`–`p0304` pp. 207–272 (`THE END` on `p0304`)
- `p0305`–`p0309` publisher’s advertisements (*Publications of Lamson, Wolffe & Company*, pp. [1]–5)
- `p0310`–`p0315` blank endpapers/flyleaves
- `p0316` back cover
- `p0317`–`p0321` hidden (Delete, Color Cards, White Cards)

`source.hidden_leaves` (strictly `_scandata.xml` `addToAccessFormats="false"`): `[0, 9, 10, 79, 80, 119, 120, 185, 186, 235, 236, 317, 318, 319, 320, 321]`.

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and full-size leaves (`p0001`, `p0008`, `p0011`, `p0012`, `p0015`, `p0016`, `p0017`, `p0081`, `p0103`, `p0112`, `p0121`, `p0167`, `p0171`, `p0177`, `p0187`, `p0189`, `p0237`, `p0272`, `p0286`, `p0301`, `p0304`) checked 2026-12-29/30; image size outlier scan across all 322 leaves confirmed the only 16 outliers are the 16 `hidden_leaves` (zero torn or short pages). Problems: none.

## Decisions
- Kept all 5 Frank T. Merrill photogravure plates in original warm RGB tone, trimmed just above the partial copyright line at bottom edge; wired `p0008-1` as `frontispiece` in `book.json`.
- Cropped the publisher’s *VT CRESCIT* device on `p0011` as `images/p0011-1.jpg` (211×360, greyscale).
- Used the red cloth front cover (`p0001`) as `images/cover.jpg` (clear gold lettering).
- Removed drop-head running title `Mademoiselle de Berny` on `p0017` above `# Chapter I`.
- Standardized all 17 chapter drop-initial openings to ALL CAPS as printed (checked `p0017`, `p0167`, `p0272`).
- Standardized plate captions on `p0121` and `p0187` to `<i>…</i>` with trailing periods matching the printed plates.
- Verified `p0112` (`[[cont]]` removed) on scan: indented new paragraph.
- Marked 4 confirmed printer’s errors with `[[corr]]`: `p0103` `[[corr pius|puis]]` (p. 83), `p0177` `[[corr countenence|countenance]]` (p. 153), `p0286` `[[corr reccived|received]]` (p. 254), `p0301` `[[corr droping|dropping]]` (p. 269).
- Set `keep_hyphens: ["p0101", "p0171"]` for `country-woman` and `red-coats`.
- `worddiff.py` (`--prefix p0`): `djvu=64479 ours=62748 flagged=8` — all 8 flags are OCR noise/running headers on half-title, plates, copyright leaf, and ads; zero dropped body text.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Drive cache | 2026-12-29 | — | 322 | 10 parts, 71.9 MB uploaded to folder `1_Jvo5Z879SYrWgBL9zjdETtxCTrJi6fp` |
| Draft | 2026-12-29 | `pro` | 289 | 12 batches (`batch-01`–`batch-12`), 0 recitation blocks; 6 internal `[[blank]]` versos added; `normalize.py` updated 186 files |
| Verify | 2026-12-29 | `flash` | 295 | 12 batches + 2-page follow-up (`p0299`, `p0300`); 14 corrections applied, 0 skipped, 0 length outliers |
| Judge | 2026-12-29 | `pro` | 10 | 10 spots on 10 pages: `{'verified': 9, 'draft': 1}`; 2 `report.txt` items checked on scan (`p0177` confirmed typo `countenence`, `p0237` italic caption) |
| Preflight | 2026-12-30 | — | 295 | `PASS`, `epubcheck` 0/0/0, LibreOffice ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: mademoiselle-de-berny-mackie v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, folios 1, verse-joins 1, serial-commas 3 — tools@c262551cc 2026-12-30` | — | First publication ready for `@verifier` |

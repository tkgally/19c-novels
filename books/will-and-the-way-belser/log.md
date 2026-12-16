# The Will and the Way — Susan M. Belser (1900)

IA: `willwayanovel00bels` (The Library of Congress; 346 leaves, 300 ppi).
Eligibility: checked 2026-12-16 (recorded in `data/queue.json`): complete 300 ppi Library of Congress scan with `_jp2.zip`; original English novel published 1900 (Philadelphia, Pa.: Lutheran Publication Society, 1 vol., The John Rung Prize Series); no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, Penn Online Books, or Celebration of Women Writers; no post-1914 trade or scholarly reprint (only a 2016 CreateSpace POD scan replica); pre-1914 public domain rule met.

## Status
Stage reached: Stage 4 (cleanup, crop verification, worddiff, metadata polish, preflight PASS) complete | Next step: Publication (`tools/publish.py`).

## Page map
- `p0000` colour card (hidden in IA scandata)
- `p0001` front cover (two-tone dark green / slate-blue cloth with gilt title *THE WILL AND THE WAY* and *BELSER*; cropped to `images/cover.jpg`, 654×1000)
- `p0002` front pastedown with Library of Congress bookplate
- `p0003`–`p0004` blank flyleaves
- `p0005` title page (with circular *THE JOHN RUNG / ·PRIZE· / ·SERIES·* emblem cropped to `images/p0005-1.jpg`, 508×502)
- `p0006` copyright page (`COPYRIGHT, 1900, BY THE LUTHERAN PUBLICATION SOCIETY.`; Library of Congress receipt stamps)
- `p0007` dedication (`TO ONE WHO ADVISED, ENCOURAGED, AND AIDED STRUGGLING, SELF-SUPPORTING STUDENTS, THIS VOLUME IS DEDICATED.`)
- `p0008` epigraph (`“The ‘way’ is hard work and the ‘will’ to do it leads to success.”—Jean Andrews.`)
- `p0009`–`p0010` Preface, pp. (v)–vi (dated Boulder, Colo., November, 1900)
- `p0011`–`p0014` Contents, pp. (vii)–x (Chapters I–XXXI)
- `p0015`–`p0338` novel body, Chapters I–XXXI, printed pp. (11)–334 (leaf `N` = printed page `N - 4`; ends cleanly with `THE END.` on `p0338` / p. 334)
- `p0339`–`p0343` blank flyleaves / rear endpapers (`p0342` has a faint library date stamp `DEC 19 1900`, no printed text)
- `p0344` back cover (with LC barcode sticker)
- `p0345` back colour card (hidden in IA scandata)

Exact transcription leaf range: `p0005-p0338` (334 leaves).
`hidden_leaves`: `[0, 345]`.

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), 15 full-size leaves (`p0001`, `p0005`–`p0011`, `p0014`, `p0015`, `p0106`, `p0175`, `p0226`, `p0337`, `p0338`), `_scandata.xml` page-number continuity (0 mismatches across `p0015`–`p0338`), and pixel-extent height scan across all 346 leaves checked 2026-12-16; problems: none (all 19 short leaves in `p0015`–`p0338` are chapter endings; zero missing, duplicated, torn, or obscured text pages; crisp 300 ppi typography throughout).

Drive cache: 10 zip parts (74.0 MB) uploaded to subfolder `will-and-the-way-belser` (`1tAhQwcxMfRahd5u-tj44g5pBnLQ1F-qx`).

## Decisions
- Front cover (`p0001`) has clearly readable gilt lettering on two-tone cloth; used as `images/cover.jpg` (cropped cleanly to the front board, 654×1000).
- Title page circular series emblem (`THE JOHN RUNG PRIZE ·SERIES·` on `p0005`) extracted as `images/p0005-1.jpg` (508×502, greyscale). No other illustrations or ornaments appear in the volume.
- Divisions: `p0005` `titlepage` (including copyright verso `p0006` per `notes/style.md`), `p0007` `dedication`, `p0008` `front` (`reading: true`, `"Epigraph"`), `p0009` `preface`, `p0011` `contents` (JSON only), `p0015`–`p0338` body (Chapters I–XXXI).
- `keep_hyphens`: `["p0038", "p0113"]` (`kind-hearted`, `fire-place`); all other page-break hyphen joins (`p0016`, `p0107`, `p0221`, `p0238`, `p0280`, plus 18 settled by the book) verified as single words.
- Printer’s errors marked `[[corr]]` after magnified scan-crop verification (7 total): `p0011` `ack s` → `ack’s` (Contents), `p0034` `cheery` → `cherry`, `p0070` `corrider` → `corridor`, `p0124` `sufficent` → `sufficient`, `p0222` `ageeably` → `agreeably`, `p0245` `less.` → `less.”`, `p0274` `fully` → `fully.`.
- Kept as printed (verified on scan crops): `pouring over` (`p0035`), `ought attend` (`p0244`), `and longer delay` (`p0254`), Latin `ŏ stem, bonī` (`p0255`), `to yourself,` (`p0277`), `Bob` (`p0088`), `fusilade`, `caldron`, `mignonnette`, `worshiped`, `skillfully`, `Weinachts liebe`, `Seymore`, `Meile`, reverent `He`/`His` (17 `missing-stop` items), and displayed motto quote structure on `p0285` (unprinted comma after `Will` removed).
- Paragraph/join fixes verified on scans: removed `[[cont]]` on `p0275` so the new indented paragraph in Jean’s letter is not fused with `p0274` (`[[corr fully|fully.]]`); added `[[cont]]` on `p0326` (flush-left continuation of `p0325`); kept `p0227` without `[[cont]]` (flush-left prose after `</blockquote>` on `p0226`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-16 | prep-will | p0000–p0345 | IA fetch, prep_pages (346 leaves), 9 contact sheets + 15 full-size leaves + extent scan verified; Drive cache uploaded (10 parts); cover.jpg & p0005-1.jpg cropped; initial book.json & log.md written |
| Stage 2 draft | 2026-12-16 | Gemini Pro | p0005–p0338 | 334 leaves drafted |
| Stage 3 verify & judge | 2026-12-16 | Gemini Flash + Gemini Pro | p0005–p0338 | Independent Flash second-pass proofreading; Pro blind judge resolved 2 spots on 2 pages (`verified: 2`) |
| Stage 4 cleanup & preflight | 2026-12-16 | finish-will | p0005–p0338 | 14 magnified scan crops + front matter (`p0005`–`p0014`) & letters (`p0087`–`p0092`, `p0273`–`p0277`) verified; `worddiff.py` 0 dropped lines/words (55 flagged all running heads/stamps); 7 `[[corr]]` marked; `book.json` polished; rendered HTML inspected; `preflight.py` PASS (`0 to fix, 0 waived`, `epubcheck` 0/0/0, ODT OK) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: will-and-the-way-belser v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, joins 1, quote-balance 2, accents 1, missing-stop 17 — tools@27d6617d7 2026-12-16` | — | Ready for publication |

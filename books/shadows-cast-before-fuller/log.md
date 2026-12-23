# Shadows Cast Before — Phœbe W. Fuller (1902)

IA: `shadowscastbefor00full` (The Library of Congress; 254 leaves, 300 ppi).
Eligibility: checked 2026-12-22 (per `data/queue.json`): original English novel published in 1902 (New York, London, and Montreal: The Abbey Press); complete 300 ppi Library of Congress scan with `_jp2.zip`; not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, A Celebration of Women Writers, or Penn Online Books Page; no post-1914 real print edition or free digital reading text. Published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, HTML preview inspected) | Next step: READY TO PUBLISH (awaiting `@coordinator`)

## Page map
- `p0000`: Color card (`hidden_leaves: [0, 253]`)
- `p0001`: plain buckram front cover (library rebinding, no title)
- `p0002`–`p0003`: Library of Congress front endpapers
- `p0004`–`p0006`: blank flyleaves
- `p0007`: title page (`SHADOWS CAST BEFORE`, floral ornament, `BY / PHŒBE W. FULLER`, `THE / Abbey Press / PUBLISHERS / 114 / FIFTH AVENUE / London NEW YORK Montreal`)
- `p0008`: copyright page (`Copyright 1902, by THE Abbey Press`, LC stamp `JUN. 14 1902`)
- `p0009`: dedication (`TO THE MEMORY / OF MY / Beloved Father / IS THIS BOOK DEDICATED.` + paragraph + `The Author.`)
- `p0010`: blank verso of dedication
- `p0011`–`p0016`: Chapter I (pp. 5–10; drop-head title `SHADOWS CAST BEFORE.`)
- `p0017`–`p0022`: Chapter II (pp. 11–16)
- `p0023`–`p0026`: Chapter III (pp. 17–20)
- `p0027`–`p0037`: Chapter IV (pp. 21–31)
- `p0038`–`p0043`: Chapter V (pp. 32–37)
- `p0044`–`p0058`: Chapter VI (pp. 38–52)
- `p0059`–`p0067`: Chapter VII (pp. 53–61)
- `p0068`–`p0081`: Chapter VIII (pp. 62–75)
- `p0082`–`p0098`: Chapter IX (pp. 76–92)
- `p0099`–`p0113`: Chapter X (pp. 93–107)
- `p0114`–`p0126`: Chapter XI (pp. 108–120)
- `p0127`–`p0138`: Chapter XII (pp. 121–132)
- `p0139`–`p0151`: Chapter XIII (pp. 133–145)
- `p0152`–`p0166`: Chapter XIV (pp. 146–160)
- `p0167`–`p0182`: Chapter XV (pp. 161–176)
- `p0183`–`p0190`: Chapter XVI (pp. 177–184)
- `p0191`–`p0204`: Chapter XVII (pp. 185–198)
- `p0205`–`p0224`: Chapter XVIII (pp. 199–218)
- `p0225`–`p0240`: Chapter XIX (pp. 219–234)
- `p0241`–`p0246`: Chapter XX (pp. 235–240; ends with “THE END” three-torch tailpiece ornament)
- `p0247`–`p0249`: blank rear flyleaves (note: `scandata.xml` mislabeled `p0247`–`p0251` as pp. 241–245; actual printed text ends cleanly on p. 240 at `p0246`)
- `p0250`–`p0251`: Library of Congress rear endpapers (Heckman Bindery stamp `JUL 92` on `p0251`)
- `p0252`: rear cover (Library of Congress barcode)
- `p0253`: Color card (`hidden_leaves: [0, 253]`)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), 14 full-size leaves (`p0007`, `p0008`, `p0009`, `p0011`, `p0027`, `p0059`, `p0082`, `p0114`, `p0152`, `p0183`, `p0205`, `p0225`, `p0241`, `p0246`), `scandata.xml` (0 internal `Delete` leaves; only `p0000` and `p0253` marked `addToAccessFormats="false"`), and a pixel-extent height scan across all 254 leaves (widths 1054–1213, height 1800, 0 dimension outliers, median body height 1478 px; every short leaf in `p0011`–`p0246` is a chapter opening or chapter ending) checked 2026-12-23; problems: none.

## Decisions
- `images/cover.jpg`: cropped from full-colour title page (`p0007`) because front cover (`p0001`) is a plain library buckram rebinding with no title.
- `images/p0246-1.jpg`: cropped from full-colour final page (`p0246`) for the “THE END” three-torch tailpiece ornament.
- Draft range set to `7-246` (240 leaves: title page, copyright page, dedication, blank verso `p0010`, and Chapters I–XX pp. 5–240).
- Chapter openings use initial capital + small caps (`B<sc>EFORE</sc>`, `O<sc>NLY</sc>`, `W<sc>HEN</sc>`, etc.) and verse epigraphs.
- Stage 3/4 crop checks: confirmed `p0210` `upon` (Pro draft/judge right; Flash `on` wrong); added missing `[[cont]]` on `p0218` (`One hour of the happiness...`, resolving two quote-balance warnings); removed stray unclosed `<blockquote>` on `p0106`, drop-head title on `p0011`, and uncropped title-page fleuron tag on `p0007`; added `keep_hyphens: ["p0227"]` (`to-day`) and `ornaments: ["p0246-1"]`. Confirmed 19 printed compositor’s errors on zoomed crops and marked with `[[corr]]` across 18 pages (`p0025`, `p0027`, `p0040`, `p0042`, `p0082`, `p0105`, `p0121`, `p0136`, `p0185`, `p0189`, `p0192`, `p0195`, `p0218`, `p0220`, `p0222`, `p0234`, `p0242` ×2, `p0244`). Verified dialect forms (`t’rowin’`, `habe`, `causin’`, `’steem`, `afaird`, `downed`), reverent `He`/`His` capitals, and printed quote anomalies (`p0023`, `p0044`, `p0098`, `p0151`, `p0202`, `p0228`, `p0233`) as printed.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, scan check, Drive cache, crops, draft prep) | 2026-12-23 | fuller | p0000–p0253 (text p0007–p0246) | Clean 300 ppi LC scan; 0 defects |
| Stage 2 (Pro direct draft + normalize + verify prep) | 2026-12-23 | pro | p0007–p0246 (240 leaves) | 240/240 direct draft, 0 recitation blocks; 102 files normalized; 10 verify batches prepared |
| Stage 3 (Flash verify + blind Pro judge) | 2026-12-23 | flash + pro | p0007–p0246 (240 leaves) | 2 Flash corrections applied (`p0136` `acknowlment`, `p0210` `on`), 0 skipped; blind Pro judge picked verified on `p0136` and draft (`upon`) on `p0210`, both confirmed on zoomed crops |
| Stage 4 (`worddiff.py`, crop checks, `preflight.py`, HTML check) | 2026-12-23 | fuller | p0007–p0246 (240 leaves) | `worddiff`: 0 dropped lines/words (djvu=79,719, ours=77,904, 6 noise-only flags); 19 `[[corr]]` marked on crops; `preflight.py` PASS (0 to fix, 0 waived; epubcheck 0/0/0; LibreOffice ODT PASS); HTML preview inspected (`index.html`, `01.html`, `02.html`, `03.html`, `22.html`); 77,633 reading words |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | `preflight PASS: shadows-cast-before-fuller v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 8, rare-forms 5, serial-commas 2, missing-stop 16 — tools@7bd389434 2026-12-23` | — | First publication; 240 leaves (239 with text/pictures), 77,633 reading words, 19 `[[corr]]`, two-colour title-page cover + “The End” tailpiece ornament |

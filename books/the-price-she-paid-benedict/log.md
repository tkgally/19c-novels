# The Price She Paid — Frank Lee Benedict (1883)

Slug: `the-price-she-paid-benedict`
IA items (verified directly on title pages `p0005`, `p1005`, `p2005`):
- Vol. I: `priceshepaidnove00bene` (`--offset 0`, 254 leaves `p0000`–`p0253`, `hidden_leaves`: `[0, 253]`)
- Vol. II: `priceshepaidnove00bene_0` (`--offset 1000`, 274 leaves `p1000`–`p1273`, `hidden_leaves`: `[0, 273]`)
- Vol. III: `priceshepaidnove00bene_1` (`--offset 2000`, 256 leaves `p2000`–`p2255`, `hidden_leaves`: `[0, 255]`)

## 2027-01-01 — Stage 1 prep (`@book-price`)
- Duplicate check: `python3 tools/check_duplicate.py /tmp/novels/the-price-she-paid-benedict/all_djvu.txt` -> PASS (`0 matches >= 10.0% across 431 published novels`; highest: `his-other-self-goodman: 0.01% (3/58702 shared 8-word sequences)`).
- Page images prepared at height 1800 px, greyscale, q72: 784 images total (157.2 MB).
- Dimension check across all 784 leaves: `width min=1079 med=1130 max=1200`, `height min=1800 med=1800 max=1800`, 0 dimension outliers.
- Visual inspection: all 20 contact sheets (`sheet-01.jpg`–`sheet-20.jpg`, plus Vol. I `sheets-v1`) and 14 full-size leaves inspected (`p0001`, `p0005`, `p0007`, `p0009`, `p0245`, `p1005`, `p1007`, `p1139`, `p1268`, `p1269`, `p2005`, `p2007`, `p2122`, `p2239`, `p2242`). All pages clean, sharp, straight, no missing/duplicated/torn/clipped pages.
- Note on British/US punctuation & style: Colston and Son, Printers, Edinburgh. Uses spaced `;`, `?`, `!` in print (spacing modernized per style rules), unpunctuated `Mr` / `Mrs` without period (preserve as printed!). Decorative headpieces and drop-cap initials open every chapter; no full-page illustrations.
- Images: `wip/the-price-she-paid-benedict/images/cover.jpg` (652×1000 px, 108 KB, full-colour cloth front cover from `full/p0001.jpg`, visually verified).

### Leaf / page map

#### Volume I (`priceshepaidnove00bene`, offset 0, `hidden_leaves`: `[0, 253]`)
- `p0000`: colour card (`hidden`)
- `p0001`: front cover (→ `images/cover.jpg`)
- `p0002`–`p0003`: blank endpapers/flyleaves
- `p0004`: IA digitization stamp verso (blank)
- `p0005`: Vol. I title page (`VOL. I.`)
- `p0006`: publisher's ad (F. V. White & Co.'s Select Novels) + printer colophon (omitted)
- `p0007`: Dedication (`To Henry Testard, Esq., ... June 1882.`)
- `p0008`: blank
- `p0009`–`p0245`: pp. [1]–237, Chapters I–XIV, ending `END OF VOL. I.` + Colston and Son printer colophon on `p0245`
- `p0246`–`p0251`: blank endpapers
- `p0252`: back cover
- `p0253`: colour card (`hidden`)

#### Volume II (`priceshepaidnove00bene_0`, offset 1000, `hidden_leaves`: `[0, 273]`)
- `p1000`: colour card (`hidden`)
- `p1001`: front cover
- `p1002`–`p1003`: blank endpapers/flyleaves
- `p1004`: IA digitization stamp verso (blank)
- `p1005`: Vol. II title page (`VOL. II.`, JSON only)
- `p1006`: publisher's ad (F. V. White & Co.'s Select Novels) + printer colophon (omitted)
- `p1007`–`p1268`: pp. [1]–262, Chapters I–XIII, ending `END OF VOL. II.` + Colston and Son printer colophon on `p1268`
- `p1269`: blank (note: IA `_scandata.xml` labels `p1269` as p. 263, but it is completely blank)
- `p1270`–`p1271`: blank endpapers
- `p1272`: back cover
- `p1273`: colour card (`hidden`)

#### Volume III (`priceshepaidnove00bene_1`, offset 2000, `hidden_leaves`: `[0, 255]`)
- `p2000`: colour card (`hidden`)
- `p2001`: front cover
- `p2002`–`p2003`: blank endpapers/flyleaves
- `p2004`: IA digitization stamp verso (blank)
- `p2005`: Vol. III title page (`VOL. III.`, JSON only)
- `p2006`: publisher's ad (F. V. White & Co.'s Select Novels) + printer colophon (omitted)
- `p2007`–`p2242`: pp. [1]–236, Chapters I–XV, ending `THE END.` + Colston and Son printer colophon on `p2242`
- `p2243`–`p2250`: F. V. White & Co.'s New Publications (Nov. 1882, 8-page catalogue, omitted)
- `p2251`–`p2253`: blank endpapers
- `p2254`: back cover
- `p2255`: colour card (`hidden`)

### Draft batch range
- `p0005,p0007,p0009-p0245,p1005,p1007-p1268,p2005,p2007-p2242` (739 leaves: 239 + 263 + 237).

- Drive cache: 20 parts (157.7 MB) packed and uploaded to folder `1uVbdGwOMt84chqwz1Lnh3yjOzH3_bRLt` (`wip/the-price-she-paid-benedict/source.json` updated, 0 missing).
- Draft batches: 30 batches in `wip/the-price-she-paid-benedict/draft/batches` (`--batch-size 25`, 739 leaves).
- Status: ready for Pro drafting waves.

## 2027-01-01 — Stage 4 structure, checks, & preflight (`@book-price`)
- **Preflight:** `preflight PASS: the-price-she-paid-benedict v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, folios 4, quote-balance 27, openings 19, accents 1, rare-forms 10, serial-commas 3, missing-stop 1, catchwords 1 — tools@5de4f8e74 2027-01-01` (saved to `wip/the-price-she-paid-benedict/preflight.txt`).
- **Automated checks:** `epubcheck` 0/0/0, LibreOffice ODT OK, conservation OK, links OK, wellformed OK, `misprints` OK, `lowercase-after-stop` OK, `drop-head-title` OK, `italic-brackets` OK, `images` OK, `source` OK, `leaves` OK.
- **`worddiff.py` (all 3 volumes):**
  - Vol. I (`p0`): `djvu=56284 ours=54563 flagged=25` — 0 dropped body text (all running-head/signature/ad OCR noise).
  - Vol. II (`p1`): `djvu=54144 ours=52427 flagged=35` — 0 dropped body text.
  - Vol. III (`p2`): `djvu=57176 ours=53738 flagged=29` — 0 dropped body text (incl. 1,947 words of omitted Nov. 1882 catalogue).
- **Judge, press-dropout, and preflight fixes (verified on scan crops):**
  - Judge spots: `p0048` kept `BY`; `p0116` `[[corr pretty|petty]]`; `p0198` kept dialect `’welepe`; `p0227` `MISS GROSVENOR’S` (full caps); `p1166` `[[corr inclegant|inelegant]]`; `p1191` `[[corr amiability:|amiability.]]`; `p1231` `MR CARUTHERS` (full caps); `p2021` kept line-break join & `[[corr Wachusel|Wachuset]]`; `p2102` kept line-break join; `p2163` kept `persuaded`; `p2218` `[[corr “Mr|Mr]]`; `p2235` `[[corr “Phillis|Phillis]]`.
  - Press dropouts (`p1021`): `so long [[supplied to]] recall,` and `Wh[[supplied ile]] floating`; (`p0065`): `substantia[[supplied l]]`.
  - Preflight fixes: `p1020` balanced `<i>` across two verse lines; removed repeated drop-head titles `THE PRICE SHE PAID.` on `p0009`, `p1007`, `p2007`; fixed `p1007` opening `THE`; removed 76 unextracted stock ornament `[[image: ...]]` tags; added blank-verso files `p0006`, `p0008`, `p1006`, `p2006`.
  - Additional `[[corr]]` fixes: `p0134` `[[corr persual|perusal]]`, `p0145` `[[corr aeting|acting]]`, `p2154` `[[corr thurst|thrust]]`, `p1074` `[[corr degree.|degree]]`, `p1130` `[[corr Georgia.|Georgia,]]`, `p1186` `[[corr gamut.|gamut]]`, `p2077` `[[corr Caruthers.|Caruthers,]]`.
  - Confirmed benign: `p0170` printed folio `62` (noted in `notes_on_text`), `p2233` divine pronoun `His`, dialect words (`snaked`, `fince`, `haird`, `-in`), `keep_hyphens: ["p0245", "p1125", "p2225"]`.
- **Metadata:** Updated `wip/the-price-she-paid-benedict/book.json` (`parts` for Volumes I–III, `divisions` with Vol. I `p0005` `titlepage`, `p0007` `dedication`, Vols. II & III `p1005`/`p2005` `front` `reading: false`, `setting`, `period`, `subjects`, factual `summary`, `omitted_from_reading`, `notes_on_text` documenting 683 `ocr_fallback.py` pages, and `history`).
- Ready to publish (`tools/publish.py the-price-she-paid-benedict`).

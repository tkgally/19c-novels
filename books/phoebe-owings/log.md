# Phoebe: A Novel — Mrs. Osmond Young Owings (1912)

IA: `phoebenovel00owin` (The Library of Congress; 258 leaves, 300 ppi).
Eligibility: checked 2026-12-18 (see `data/queue.json`): original English novel published in 1912 (New York: The Cosmopolitan Press, 1 vol.; copyright deposit May 13, 1912). Complete 300 ppi Library of Congress scan (`_jp2.zip` present), no free digital reading edition elsewhere, no post-1914 print edition, published before 1914.

## Status
Stage reached: Stage 4 `PASS` (ready for publication by `@coordinator`) | Next step: `tools/publish.py phoebe-owings` + `tools/carousel.py add phoebe-owings --kind cover`.

## Page map
- `p0000`: colour card (`APRIL2013`) — hidden
- `p0001`: front cover (dark green cloth with gold lettering: “PHOEBE / MRS. OSMOND YOUNG OWINGS”) — used for `images/cover.jpg`
- `p0002`: Library of Congress bookplate (`Class PZ3 / Book O9786 P`) — hidden
- `p0003`–`p0004`: blank flyleaves (pencil `12-15897` on `p0003`) — hidden
- `p0005`: half-title (“PHOEBE”)
- `p0006`: blank verso
- `p0007`: title page (“PHOEBE / A NOVEL / BY / MRS. OSMOND YOUNG OWINGS / NEW YORK / THE COSMOPOLITAN PRESS / 1912”)
- `p0008`: copyright verso (“Copyright, 1912, by / Mrs. Osmond Young Owings”; LC call number and copyright deposit stamp)
- `p0009`: Book I half-title (“BOOK I / THE EMPTY NEST” + Omar Khayyám epigraph)
- `p0010`: blank verso
- `p0011`–`p0034`: Book I, Chapters I–IV, pp. [7]–30 (`p0011` Ch. I, `p0017` Ch. II, `p0023` Ch. III, `p0028` Ch. IV)
- `p0035`: Book II half-title (“BOOK II / THE MATING” + Omar Khayyám epigraph, p. [31])
- `p0036`: blank verso (p. [32])
- `p0037`–`p0084`: Book II, Chapters I–IX, pp. 33–80 (`p0037` Ch. I, `p0042` Ch. II, `p0048` Ch. III, `p0055` Ch. IV, `p0059` Ch. V, `p0063` Ch. VI, `p0069` Ch. VII, `p0073` Ch. VIII, `p0078` Ch. IX)
- `p0085`: Book III half-title (“BOOK III / THE NEW NEST” + Omar Khayyám epigraph, p. [81])
- `p0086`: blank verso (p. [82])
- `p0087`–`p0104`: Book III, Chapters I–III, pp. 83–100 (`p0087` Ch. I, `p0092` Ch. II, `p0097` Ch. III)
- `p0105`: Book IV half-title (“BOOK IV / THE STRANGE BIRD” + Omar Khayyám epigraph, p. [101])
- `p0106`: blank verso (p. [102])
- `p0107`–`p0246`: Book IV, Chapters I–XXII, pp. 103–242 (`p0107` Ch. I, `p0111` Ch. II, `p0118` Ch. III, `p0123` Ch. IV, `p0128` Ch. V, `p0136` Ch. VI, `p0141` Ch. VII, `p0146` Ch. VIII, `p0152` Ch. IX, `p0164` Ch. X, `p0172` Ch. XI, `p0177` Ch. XII, `p0182` Ch. XIII, `p0188` Ch. XIV, `p0193` Ch. XV, `p0198` Ch. XVI, `p0206` Ch. XVII, `p0215` Ch. XVIII, `p0223` Ch. XIX, `p0231` Ch. XX, `p0235` Ch. XXI, `p0239` Ch. XXII)
- `p0247`: Book V half-title (“BOOK V / THE EVEN SONG.” + Browning epigraph, p. [243])
- `p0248`: blank verso (p. [244])
- `p0249`–`p0252`: Book V, Chapter I, pp. 245–248 (ends cleanly on p. 248)
- `p0253`–`p0255`: blank back flyleaves (`MAY 13 1912` copyright deposit stamp and Bookkeeper sticker on `p0254`) — hidden
- `p0256`: back cover (plain dark cloth with LC barcode) — hidden
- `p0257`: colour card (`APRIL2013`) — hidden

Scan check: all 7 contact sheets, file-size/dimension scan across all 258 leaves, and 14 full-size leaves (`p0001`, `p0005`, `p0007`, `p0008`, `p0009`, `p0011`, `p0035`, `p0059`, `p0085`, `p0105`, `p0146`, `p0206`, `p0247`, `p0252`) inspected 2026-12-19; continuous printed pagination pp. [7]–248 with zero gaps, duplicates, tears, or clipped text; no illustrations or ornaments; problems: none.

## Decisions
- `images/cover.jpg`: full-colour front cover (`p0001`), where the title (“PHOEBE”) and author (“MRS. OSMOND YOUNG OWINGS”) are clearly readable.
- No illustrations or ornaments in the book.
- Transcription leaf range: `p0005`–`p0252` (248 leaves, including half-title, title page, copyright verso, five Book half-title leaves, blank versos, and all narrative pages pp. [7]–248). `source.hidden_leaves`: `[0, 257]` (matching `addToAccessFormats="false"` in `_scandata.xml`).
- `keep_hyphens`: `["p0091"]` (`white-haired`).
- Omitted drop-head title `PHOEBE` above `# Chapter I` on `p0011`.
- Removed repeated opening quotation marks on successive lines of quoted verse (`p0015`, `p0026`, `p0079`) per modern convention; noted in `notes_on_text`.
- Confirmed 7 unmistakable printer’s errors on magnified scan crops and marked with `[[corr]]`: `p0067` `deferential.`→`deferential`, `p0079` `he’`→`he`, `p0138` `stopped`→`stepped`, `p0141` `“It is I,”`→`“It is I,`, `p0159` `“Just`→`Just`, `p0205` `sufficently`→`sufficiently`, `p0226` `happend`→`happened`. Also fixed stray speck misread as acute accent (`p0024` `facé`→`face`), reverted Flash’s false italic on `p0063` (`deep?` verified roman), and verified `p0009` `Treasures`, `p0108` `setters`, and `p0153` `disappint` (dialect) on crops.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (scan & cache) | 2026-12-19 | — | 258 | Scan verified clean; Drive folder `1bjs94fbBAsqXUn5c4JX_pPSJJg9au3ZL` (7 parts, 49.7 MB); `cover.jpg` (638×1000) cropped and verified; 10 draft batches prepared for `5-252` (`batch-01.md`..`batch-10.md`) |
| Stage 2 (draft) | 2026-12-19 | Pro | 248 | 10 batches, 0 recitation blocks; `check-draft`: 248/248 complete (`missing=[]`, `refused=[]`); `normalize.py` changed 150 files; 10 verify batches prepared (`wip/phoebe-owings/verify/batches/batch-01.md`..`batch-10.md`) |
| Stage 3 (verify + blind judge) | 2026-12-19 | Flash + Pro judge | 248 | 10 Flash corrections applied (0 skipped, 0 length outliers, 0 `[[cont]]` changes); 1 unjudged italic edit (`p0063` `<i>deep?</i>`) verified roman and reverted; 9 spots on 5 pages blind-judged (`draft: 7, verified: 2`); all 7 judge-report items checked on crops |
| Stage 4 (preflight + worddiff + HTML) | 2026-12-19 | — | 248 | `worddiff.py`: 53,053 words vs 53,694 `_djvu.txt`, 3 flagged (all library stamps), 0 dropped lines; all `observe` items checked on magnified crops (7 `[[corr]]` added, `p0024` `facé`→`face`, `p0011` drop-head removed, `p0015`/`p0026` running verse quotes stripped, `p0091` in `keep_hyphens`); rendered HTML (`index.html`, `01.html`–`03.html`) and IA page links verified (`hidden_leaves: [0, 257]`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-19 | `preflight PASS: phoebe-owings v1 — 0 to fix, 0 waived; to look at: hyphen-joins 1, rare-forms 2, serial-commas 1, missing-stop 1 — tools@fbc230946 2026-12-19` | — | Ready for first publication (`epubcheck` 0/0/0, ODT OK) |

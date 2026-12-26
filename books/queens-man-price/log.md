# The Queen’s Man: A Romance of the Wars of the Roses — Eleanor C. Price (1905)

IA: `queensmanromance00pric` (Boston Public Library; 332 images / 334 leaves in `_scandata.xml`, 400 ppi).
Eligibility: re-checked 2026-12-26: original English historical novel published in 1905 (London: Archibald Constable & Co Ltd, 1 vol.). Google Search confirms no Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page reading edition, and no post-1914 trade/scholarly print edition (only POD scan replicas such as Classic Reprint). Complete 400 ppi scan. Pre-1914 publication satisfies Rule 5.
Note on author dates: `data/queue.json` lists Eleanor Catherine Price as 1844–1932; Wikipedia lists 1847–31 May 1933. Left `born`/`died` unset in `book.json` pending authoritative check before publication.

## Status
Stage reached: Stage 1 complete (scan fetched, checked, Drive-cached, cover cropped, initial metadata written, draft batches prepared) | Next step: Stage 2 Pro drafting (`wip/queens-man-price/draft/batches/`)

## Page map
- `p0000` dark delete leaf
- `p0001` front cover (deep crimson cloth, gilt lettering & Tudor rose emblem) -> `images/cover.jpg`
- `p0002` front pastedown (library accession stamp)
- `p0003` front flyleaf (pencil date `12/16/20`)
- `p0004` blank
- `p0005` half-title (`THE QUEEN’S MAN`)
- `p0006` blank
- `p0007` title page (with perforated BPL stamp in lower whitespace between epigraph and imprint — omit stamp)
- `p0008` verso of title page (printer’s imprint: Butler & Tanner, The Selwood Printing Works, Frome, and London; pencil library notes and reversed BPL perforated stamp)
- `p0009` Contents (p. 5), Ch. I–XVII
- `p0010` Contents (p. 6), Ch. XVIII–XXVII
- `p0011` Chapter I opening (p. 7, unnumbered drop-head; drop cap `S` + full caps `IR WILLIAM RODEN,`)
- `p0012`–`p0323` printed pp. 8–319 continuously, ending with `The End` and Butler & Tanner colophon on `p0323` (p. 319)
- `p0324`–`p0325` blank
- `p0326` back endpaper (BPL barcode)
- `p0327` back pastedown (blank)
- `p0328` back cover
- `p0329` dark delete leaf
- `p0330`–`p0331` colour cards
- `p0332`–`p0333` white cards

Exact `--pages` range to draft: `p0005,p0007-p0323` (318 leaves: 5 front matter + 313 body leaves; omits blank `p0004`, `p0006`, `p0324`–`p0325`, endpapers, covers, delete leaves, and cards).

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) visually inspected 2026-12-26; 13 full-size leaves inspected (`p0005`, `p0007`, `p0008`, `p0009`, `p0010`, `p0011`, `p0050`, `p0100`, `p0150`, `p0200`, `p0250`, `p0300`, `p0323`) plus full-colour `p0001`; PIL pixel-extent height scan across all 334 leaves confirmed zero torn corners, zero size outliers (median 1092×1800), and zero unexpected short pages (only chapter-end pages `p0020`, `p0043`, `p0093`, `p0202`, `p0323` below 45% median ink). `_scandata.xml` shows continuous printed pages 8–319 with zero gaps and zero internal Delete leaves. Problems: none. (Only a faint perforated Boston Public Library stamp on `p0007`/`p0008` whitespace.)

## Decisions
- Cover image: `images/cover.jpg` cropped from full-colour front cover `p0001` (609×1000 px, 62 KB, gilt title and author clearly readable). No interior illustrations or ornaments.
- Drop caps at chapter openings (e.g. `p0011` `SIR WILLIAM RODEN,`) are followed by full capitals, so transcribe in full capitals rather than `<sc>`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

## Published

- 2026-12-26: v1 published (`preflight PASS: queens-man-price v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, quote-balance 7, rare-forms 1, serial-commas 2, missing-stop 1, catchwords 1 — tools@b5d407bbc 2026-12-26`). Added to carousel (`site/carousel/queens-man-price.jpg`, cover).

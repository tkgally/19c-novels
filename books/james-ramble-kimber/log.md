# The Life and Adventures of James Ramble, Esq. — Edward Kimber (1755)

IA: `bim_eighteenth-century_the-life-and-adventures-_kimber-edward_1755_1` (Vol. I, 307 leaves), `bim_eighteenth-century_the-life-and-adventures-_kimber-edward_1755_2` (Vol. II, 308 leaves). Contributor: Internet Archive (800 ppi microfilm of Harvard College Library copies, `microfilm03.cebu.archive.org`).

Eligibility: re-checked 2026-12-24:
- IA `_jp2.zip` present for both volumes (562.4 MB and 553.5 MB, 307 + 308 = 615 leaves, complete).
- Original English novel by Edward Kimber (1719–1769), published anonymously in 1755 (London: Printed for R. Baldwin, in Pater-noster-Row, M.DCC.LV.).
- No free digital reading edition elsewhere (checked Gutenberg, Standard Ebooks, Wikisource, Faded Page, Penn Online Books Page via queue check + fresh web search).
- No post-1914 reset print edition (only 1755/1770 London editions, subscription ECCO, and Gale ECCO/POD scan replicas).
- Rule 5 met (author died 1769).

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: Publish (`tools/publish.py james-ramble-kimber`).

## Page map
Volume order confirmed on title pages themselves (`1755_1` = `VOLUME I.`, `1755_2` = `VOLUME II.`).

### Volume I (`p0000`–`p0306`, 307 leaves)
- `p0000` Title page (`VOLUME I.`, `LONDON: Printed for R. BALDWIN, in Pater-noster-Row. M.DCC.LV.`)
- `p0001` Blank verso with Harvard College Library bookplate (Dec 12, 1929) — **exclude**
- `p0002`–`p0005` Preface, printed `(1)`–`(4)`, signed `The EDITOR.`
- `p0006`–`p0012` Contents (Chapters I–XXVIII)
- `p0013` Blank verso of Contents (bleed-through only) — **exclude**
- `p0014`–`p0068` Body pp. `[1]`–`55` (`p0014` = Ch. I opening with drop-head title)
- `p0069`–`p0070` Duplicate exposures of pp. `54`–`55` (repeat `p0067`–`p0068`) — **exclude**
- `p0071`–`p0100` Body pp. `56`–`85`
- `p0101`–`p0102` Duplicate exposures of pp. `84`–`85` (repeat `p0099`–`p0100`) — **exclude**
- `p0103`–`p0306` Body pp. `86`–`289` (`p0306` ends cleanly with `The END of VOL. I.`)

### Volume II (`p1000`–`p1307`, 308 leaves)
- `p1000` Title page (`VOLUME II.`) — JSON only (`reading: false`)
- `p1001` Blank verso with Harvard College Library bookplate & handwritten `"By Edward Kimber"` — **exclude**
- `p1002`–`p1007` Contents to Vol. II (Chapters XXIX–LII) — JSON only (`reading: false`)
- `p1008`–`p1307` Body pp. `[1]`–`300` (`p1008` = Ch. XXIX opening with drop-head title; `p1307` ends cleanly with Pope couplet and `The END.`)

### Draft `--pages` ranges (608 leaves total)
- Vol. I (301 leaves): `p0000,p0002-p0012,p0014-p0068,p0071-p0100,p0103-p0306`
- Vol. II (307 leaves): `p1000,p1002-p1307`

Scan check: all 16 contact sheets (`sheet-01.jpg`–`sheet-16.jpg`) and 22 full-size leaves (`p0000`, `p0001`, `p0002`, `p0006`, `p0013`, `p0014`, `p0015`, `p0067`, `p0068`, `p0069`, `p0070`, `p0099`, `p0100`, `p0101`, `p0102`, `p0306`, `p1000`, `p1001`, `p1002`, `p1008`, `p1025`, `p1307`) inspected 2026-12-24. Problems: none missing, torn, or obscured; two duplicate pairs in Vol. I noted above (`p0069`–`p0070` and `p0101`–`p0102`).
Special print features:
- Long `ſ` throughout (transcribe as `s`).
- Printed catchwords at bottom right and printer’s signatures (`B`, `B2`, `Vol. I.`, `Vol. II.`, etc.) at foot — omit.
- No illustrations, frontispiece, or woodcut ornaments; only typographic rules and drop caps.
- No errata slip or leaf.
- Clean 800 ppi microfilm scans; minor pencil signature at top right of title pages and light show-through on thinner leaves.

## Decisions
- `images/cover.jpg` cropped from full-resolution Vol. I title page (`p0000`), as there is no outer binding cover scan.
- Duplicate microfilm exposures (`p0069`–`p0070`, `p0101`–`p0102`) excluded from drafting and listed in `hidden_leaves`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Prep & Drive cache | 2026-12-24 | — | 615 leaves (608 to draft) | 2 vols. complete, 2 dup pairs in Vol. I |
| Draft | 2026-12-24 | Pro (+ 1 fallback) | 608 | 607 direct Pro; `p0112` via `ocr_fallback.py` |
| Verify | 2026-12-24 | Flash | 608 | 160 applied, 1 skipped (`p1057` dash spacing) |
| Judge | 2026-12-24 | Pro (blind) | 79 spots / 60 pp. | 68 verified, 9 draft, 2 neither |
| Preflight | 2026-12-24 | — | 608 | PASS (9 `[[corr]]`, 0 waived) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | `preflight PASS: james-ramble-kimber v1 — 0 to fix, 0 waived; to look at: hyphen-joins 13, folios 5, quote-balance 4, contents 1, openings 18, verse-joins 1, accents 2, rare-forms 37, missing-stop 2, lowercase-after-stop 2 — tools@d688203c0 2026-12-24` | — | Ready to publish |

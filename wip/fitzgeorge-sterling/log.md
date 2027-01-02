# Fitzgeorge: A Novel — John Sterling (1832)

IA: `fitzgeorgenovel01ster` (318 leaves), `fitzgeorgenovel02ster` (314 leaves), `fitzgeorgenovel03ster` (268 leaves); 900 leaves total in `_jp2.zip` (University of Illinois Urbana-Champaign, 500 ppi).
Eligibility: re-checked 2027-01-02: English three-volume novel published anonymously (London: Effingham Wilson, Royal Exchange, 1832); attributed to John Sterling (1806–1844). Printed volume numbers verified on title pages (`p0009` = VOL. I., `p1009` = VOL. II., `p2009` = VOL. III.). `check_duplicate.py` PASS: 0 matches ≥ 10.0% across 446 published novels (highest: `cent-per-cent-jerrold` 0.01%, 4/44649 shared 8-word sequences).

## Status
Stage reached: Phase 1 complete (IA fetched, prepared, all 23 contact sheets + full-size samples checked, cover extracted, 19 parts uploaded to Drive `1y2xjz_SOSK-9HFJEfHjA738-EeXpEctF`, 34 draft batches prepared) | Next step: Pro draft wave

## Page map
- **Volume I** (`fitzgeorgenovel01ster`, offset 0, `hidden_leaves`: `[0, 313, 314, 315, 316, 317]`):
  - `p0000` delete · `p0001` plain dark cloth front cover · `p0002` UIUC stamp · `p0003` IA card · `p0004`–`p0006` blanks
  - `p0007` half-title (`FITZGEORGE.`) · `p0008` publisher’s advertisement (Effingham Wilson)
  - `p0009` title page (`VOL. I.`, Effingham Wilson grasshopper emblem) · `p0010` copyright/printer imprint (`C. WHITING, BEAUFORT HOUSE, STRAND.`)
  - `p0011`–`p0306` text, pp. [1]–296 (continuous, 0 gaps, 13 chapters; ends `END OF VOL. I.` + printer imprint)
  - `p0307`–`p0312` blanks, back cover · `p0313`–`p0317` delete/color cards/white cards
- **Volume II** (`fitzgeorgenovel02ster`, offset 1000, `hidden_leaves`: `[0, 309, 310, 311, 312, 313]`):
  - `p1000` delete · `p1001` front cover · `p1002` UIUC stamp · `p1003` IA card · `p1004`–`p1006` blanks
  - `p1007` half-title · `p1008` publisher’s advertisement
  - `p1009` title page (`VOL. II.`) · `p1010` printer imprint verso
  - `p1011`–`p1302` text, pp. [1]–292 (continuous, 0 gaps, 11 chapters; ends `END OF VOL. II.` + printer imprint)
  - `p1303`–`p1308` blanks, back cover · `p1309`–`p1313` delete/color cards/white cards
- **Volume III** (`fitzgeorgenovel03ster`, offset 2000, `hidden_leaves`: `[0, 263, 264, 265, 266, 267]`):
  - `p2000` delete · `p2001` front cover · `p2002` UIUC stamp · `p2003` IA card · `p2004`–`p2006` blanks
  - `p2007` half-title · `p2008` publisher’s advertisement
  - `p2009` title page (`VOL. III.`) · `p2010` printer imprint verso
  - `p2011`–`p2255` text, pp. [1]–245 (continuous, 0 gaps, 12 chapters; ends `“Vanity of vanities—all is vanity.”` / `THE END.` + printer imprint)
  - `p2256`–`p2262` blanks, back cover · `p2263`–`p2267` delete/color cards/white cards

Scan check: all 23 contact sheets and full-size samples (`p0001`, `p0009`, `p0011`, `p0306`, `p1009`, `p1011`, `p1302`, `p2009`, `p2011`, `p2255`) checked 2027-01-02; pixel-extent check across all 900 leaves confirmed height 1800px on every leaf (widths 973–1200px; outliers are covers/cards only). Problems: none. Minor rubbed ink on `e` in `taken` (`p1011`). No interior illustrations; front cover is plain dark cloth, so `images/cover.jpg` (577×1000) is taken from full-colour Vol. I title page (`p0009`).

## Decisions
- `source.hidden_leaves` and `source.items[*].hidden_leaves` strictly match each volume’s `_scandata.xml` `addToAccessFormats="false"` leaves.
- Draft range: `p0007-p0306,p1007-p1302,p2007-p2255` (845 leaves).
- Drafters must omit bottom printer signatures (`VOL. I. B`, `VOL. II. B`, `VOL. III. B`, etc.) and running headers (`FITZGEORGE.` / page numbers).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

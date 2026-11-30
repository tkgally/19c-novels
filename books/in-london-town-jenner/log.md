# In London Town: A Novel — Kitty Lee Jenner (1884)

IA: `inlondontownnove01jenn` (Vol. I, 306 leaves), `inlondontownnove02jenn` (Vol. II, 274 leaves), `inlondontownnove03jenn` (Vol. III, 302 leaves), University of Illinois Urbana-Champaign, 500 ppi.
Eligibility: re-checked 2026-11-30 (`data/queue.json`, `blog_2021` #28): original English novel published in 1884 under pseudonym “Katharine Lee” (London: Richard Bentley and Son, 3 vols., first ed.; Kitty Lee [Katharine] Jenner, née Rawlings, 1853–1936). Complete, crisp 500 ppi UIUC `_jp2.zip` scans for all three volumes; not on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or VWWP (Celebration of Women Writers and Penn Online Books Page link only to HathiTrust/Google page images); Google Search confirms only the 1884 Bentley edition and modern POD scan replicas (Forgotten Books, British Library Historical Print Editions).

## Status
Stage reached: Published (`v1`) | Next step: none.

## Page map
- **Volume I (`p0000`–`p0305`, 306 leaves):**
  - `p0000` hidden dark frame (`Delete`); `p0001` dark crimson cloth front cover with gold-leaf ornamental lettering `In London Town`; `p0002`–`p0004` floral pastedown (UIUC bookplate `823 J432i v.1`), due-date slip, blank flyleaf (omitted).
  - `p0005` half-title (`IN LONDON TOWN.`); `p0006` blank verso; `p0007` title page (`VOL. I.`, Bentley circular crest `FIDE · ET · FIDUCIA / RB`); `p0008` printer’s imprint verso (`William Clowes and Sons, Limited`).
  - `p0009`–`p0293` = printed pp. [1]–285 (`leaf - 8`), Chapters I–XV (`p0009`, `p0035`, `p0054`, `p0076`, `p0091`, `p0106`, `p0135`, `p0152`, `p0168`, `p0184`, `p0203`, `p0218`, `p0241`, `p0260`, `p0276`), ending `END OF VOL. I.` + colophon on `p0293`. Decorative woodcut headpieces open every chapter and botanical/emblematic tailpieces close most chapters.
  - `p0294`–`p0305` trailing blank flyleaves, floral endpapers, back board, and hidden target cards (omitted; no ads).
- **Volume II (`p1000`–`p1273`, 274 leaves):**
  - `p1000` hidden dark frame; `p1001` cloth front cover; `p1002`–`p1004` floral pastedown, due-date slip, blank flyleaf (omitted).
  - `p1005` half-title; `p1006` blank verso; `p1007` title page (`VOL. II.`); `p1008` printer’s imprint verso.
  - `p1009`–`p1263` = printed pp. [1]–255 (`leaf - 1008`), Chapters I–XIII (`p1009`, `p1027`, `p1046`, `p1061`, `p1078`, `p1095`, `p1115`, `p1144`, `p1160`, `p1178`, `p1204`, `p1224`, `p1247`), signatures `19`–`34`, ending with Clowes colophon on `p1263`.
  - `p1264`–`p1273` trailing blanks, floral endpapers, back board, and hidden target cards (omitted; no ads).
- **Volume III (`p2000`–`p2301`, 302 leaves):**
  - `p2000` hidden dark frame; `p2001` cloth front cover; `p2002`–`p2004` floral pastedown, due-date slip, blank flyleaf (omitted).
  - `p2005` half-title; `p2006` blank verso; `p2007` title page (`VOL. III.`); `p2008` printer’s imprint verso.
  - `p2009`–`p2290` = printed pp. [1]–282 (`leaf - 2008`), Chapters I–XIV (`p2009`, `p2028`, `p2043`, `p2070`, `p2087`, `p2107`, `p2129`, `p2148`, `p2164`, `p2184`, `p2206`, `p2237`, `p2255`, `p2271`), signatures `35`–`52`, ending `THE END.` + colophon on `p2290`.
  - `p2291`–`p2301` trailing blanks, floral endpapers, back board, and hidden target cards (omitted; no ads).
- **Total transcribed leaves**: 834 (`p0005`–`p0293` = 289, `p1005`–`p1263` = 259, `p2005`–`p2290` = 286; includes 3 blank half-title versos `p0006`, `p1006`, `p2006`).
- **Scan check (2026-11-30)**: all 23 contact sheets (`sheet-01.jpg`–`sheet-23.jpg`) and 50+ full-size leaves inspected across all three volumes; 0 missing, duplicated, clipped, blurred, or obscured leaves; continuous gathering signatures (`1`–`52`) and page numbers across every volume. Harmless library pencil notes on `p0009`/`p1009`/`p2009` and bottom-margin stamps on `p0059`/`p1059`/`p2059` omitted.

## Decisions
- Combined three-volume novel into a single digital edition opening with Volume I’s title page (`p0007`), keeping half-titles (`p0005`, `p1005`, `p2005`) and Volume II/III title pages (`p1007`–`p1008`, `p2007`–`p2008`) in the JSON only, and grouping each volume’s chapters under `Volume I`, `Volume II`, and `Volume III` Part headings.
- Credited Kitty Lee Jenner (`1853–1936`), noting her pseudonym “Katharine Lee” from the 1884 title page in `notes_on_text`.
- Cover image cropped from Volume I’s crimson cloth front cover (`p0001`, `617×1000`, visually verified); 79 decorative wood-engraved ornaments (Bentley title-page crests, 42 chapter headpieces, 34 chapter tailpieces) cropped and visually verified on ornament contact sheets, listed in `ornaments`.
- Added `"keep_hyphens": ["p0117", "p0198", "p1159", "p2242"]` (`pocket-handkerchief`, `worn-out`, `easy-going`, `dressing-gown`).
- Marked 5 scan-verified printer’s errors with `[[corr]]`: `p0118` `life.`→`life.”`, `p0264` `happpened`→`happened`, `p0280` `one?’`→`one?”`, `p1101` `er’,`→`’er,`, and `p2287` `learn,’”`→`learn,”`.
- Restored missing `[[cont]]` on `p2263` (caught by `quote-balance`) and `p0082` (rejected Flash’s erroneous removal), and kept `<b>as</b>` on `p0066` (confirmed boldface on scan).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-11-30 | `gemini-pro` + `ocr_fallback.py` (`tesseract` + `gemini-pro` JSONL) | 834 (`p0005`–`p0293`, `p1005`–`p1263`, `p2005`–`p2290`) | 88 Pro direct + 746 `ocr_fallback.py` after widespread recitation filter blocks across all 3 volumes; 0 skipped patches after fixing 12 exact-match/adjacent-page items; normalized |
| Verify | 2026-11-30 | `gemini-flash` | 834 | 28 batches; 49 changes applied (`0` real skipped, 1 already-applied on `p0083`: 29 markup, 8 words, 13 punctuation) -> 21 spots on 21 pages; scan checks rejected 4 Flash markup slips (`p0007` italic parens, `p0082` `[[cont]]`, `p0293`/`p1008` colophon caps) |
| Judge | 2026-11-30 | `gemini-pro` (blind A/B) | 21 (21 spots) | `draft`: 2 (`p0097`, `p2053`), `verified`: 18, `draft kept (dropped image)`: 1 (`p2106` confirmed no tailpiece on scan and removed); all 6 report items + key verified spots checked on scans |
| Audit | 2026-11-30 | `gemini-pro` (blind) | 6 (`p0056`, `p0128`, `p0169`, `p1038`, `p1152`, `p2267`, all 6 fallback pages) | Planted-error recall `30/30` (`100%`: 6/6 each category); `0` candidate real errors (`candidates.tsv` empty) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-11-30 | `preflight PASS: in-london-town-jenner v1 — 0 to fix, 0 waived … tools@1ac0882 2026-11-30` | 6 pages (`p0056`, `p0128`, `p0169`, `p1038`, `p1152`, `p2267`), recall `30/30` (`100%`), `0` real errors | First publication |

# Melchior Gorles — Henry Hyde Nugent Bankes (1867)

IA: `melchiorgorlesta01bank` (338 prepared leaves), `melchiorgorlesta02bank` (320 prepared leaves), `melchiorgorlesta03bank` (346 prepared leaves) — University of Illinois Urbana-Champaign, 300 ppi, 1,004 prepared leaves total.
Drive cache: subfolder `melchior-gorles-bankes` (`1wGmqIU698h_SQA7ZYw2VoahQgXXh-NVQ`), 24 parts (186.2 MB).
Eligibility: re-checked 2026-12-26: all three IA items verified with `_jp2.zip`, `_scandata.xml`, and `_djvu.txt`; title pages confirm *Melchior Gorles: A Tale of Modern Mesmerism* by “Henry Aitchenbie” (pseudonym of Henry Hyde Nugent Bankes, 1828–1883), London: John Camden Hotten, Piccadilly, 1867, Vols. I, II, and III in correct order. No alternate IA scans exist.

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: HTML visual inspection and `tools/publish.py melchior-gorles-bankes`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep & Drive cache | 2026-12-26 | main (book1-melchior) | 953 kept / 1,004 prepped | 39 draft batches ready; 24 Drive parts uploaded |
| Stage 2 drafting (direct + fallback) | 2026-12-26 | Pro + Tesseract/Pro JSONL | 953 (52 direct, 901 fallback) | `check-draft`: 953/953 complete; `normalize`: 44 changed |
| Stage 3 second pass & judge | 2026-12-26 | Flash + blind Pro judge | 953 verified, 19 judged | 77 edits applied (0 skipped); 19 judged (16 verified, 3 draft) |
| Stage 4 preflight & scan checks | 2026-12-26 | main (book1-melchior) | 953 + 3× `worddiff.py` | 0 dropped body lines; 14 `[[corr]]` marked; `p0134` `[[supplied]]`; `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-26 | `preflight PASS: melchior-gorles-bankes v1 — 0 to fix, 0 waived; to look at: hyphen-joins 14, folios 2, quote-balance 20, contents 2, accents 15, rare-forms 2, serial-commas 2, missing-stop 1, catchwords 2 — tools@6aeae264a 2026-12-26` | — | Combined 3-volume edition; `epubcheck` 0/0/0, LibreOffice ODT OK |

## Page map
- **Volume I** (`melchiorgorlesta01bank`, `p0000`–`p0337`, 338 leaves; kept: 319):
  - Excluded: `p0000` Delete/board · `p0001` blind-stamped cloth cover (UIUC label `C41-16`, no title) · `p0002` UIUC bookplate · `p0003` handwritten presentation inscription · `p0004` blank · `p0006` blank verso · `p0008` blank verso · `p0274`–`p0275` Delete uncropped duplicate retakes of pp. 262–263 (`p0272`–`p0273`) · `p0328`–`p0331` blank endpapers · `p0332` rear cover · `p0333` Delete · `p0334`–`p0335` colour cards · `p0336`–`p0337` white cards.
  - Kept: `p0005` half-title · `p0007` title page (`cover.jpg`, 606×1000) · `p0009`–`p0010` Contents (v–vi) · `p0011`–`p0273` body pp. 1–263 (Ch. I–XXV) · `p0276`–`p0326` body pp. 264–314 (ending `END OF VOL. I.`) · `p0327` printer’s colophon (Savill and Edwards).
- **Volume II** (`melchiorgorlesta02bank`, `p1000`–`p1319`, 320 leaves; kept: 304):
  - Excluded: `p1000` Delete/board · `p1001` cover · `p1002` UIUC stamp · `p1003`–`p1004` blank · `p1006` blank verso · `p1008` blank verso · `p1311`–`p1312` blank endpapers · `p1313`–`p1314` library stickers/rear cover · `p1315` Delete · `p1316`–`p1317` colour cards · `p1318`–`p1319` white cards.
  - Kept: `p1005` half-title · `p1007` title page · `p1009`–`p1010` Contents · `p1011`–`p1309` body pp. 1–299 (Ch. I–XXVII, ending `END OF VOL. II.`) · `p1310` printer’s colophon (Savill and Edwards).
- **Volume III** (`melchiorgorlesta03bank`, `p2000`–`p2345`, 346 leaves; kept: 330):
  - Excluded: `p2000` Delete/board · `p2001` cover · `p2002` UIUC stamp · `p2003`–`p2004` blank · `p2006` blank verso · `p2008` blank verso · `p2337`–`p2338` blank endpapers · `p2339`–`p2340` library stickers/rear cover · `p2341` Delete · `p2342`–`p2343` colour cards · `p2344`–`p2345` white cards.
  - Kept: `p2005` half-title · `p2007` title page · `p2009`–`p2010` Contents · `p2011`–`p2333` body pp. 1–323 (Ch. I–XXXIII, ending `THE END.`) · `p2334` printer’s colophon (Savill and Edwards) · `p2335`–`p2336` publisher’s advertisements (John Camden Hotten; kept in JSON only).

Scan check: all 26 contact sheets (`sheet-01.jpg`–`sheet-26.jpg`), pure-PIL pixel-extent height scan across all 1,004 leaves, and 20+ full-size leaves inspected 2026-12-26. Zero missing, clipped, torn, or swapped pages; `scandata.xml` page numbers are continuous with zero gaps (Vol. I pp. 2–314, Vol. II pp. 2–299, Vol. III pp. 2–323).

## Decisions & quirks
- **Soft/motion-blurred pages:** `p0240` (Vol. I, p. 230) and `p0241` (Vol. I, p. 231) are motion-blurred in the UIUC scan (and `p0241` has minor paper wear/rubbing on lines 4–6: `let me in`, `stop`, `should`). No alternate IA scan exists. All lines remain readable; drafting and verification should read these two leaves carefully.
- **Duplicate retakes:** Vol. I `p0274`–`p0275` are uncropped `Delete` retakes of pp. 262–263 (`p0272`–`p0273`); excluded from drafting and `hidden_leaves`.
- **Cover image:** `p0001` is blind-stamped dark cloth with no readable title (only a UIUC label `C41-16`), so `images/cover.jpg` (606×1000) was cropped from the full-size colour Vol. I title page (`p0007`). No illustrations or ornamental plates appear anywhere in the three volumes.
- **Pseudonym:** Title pages read “BY HENRY AITCHENBIE.” (pseudonym of Henry Hyde Nugent Bankes, 1828–1883).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep & Drive cache | 2026-12-26 | main (book1-melchior) | 953 kept / 1,004 prepped | 39 draft batches ready; 24 Drive parts uploaded |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

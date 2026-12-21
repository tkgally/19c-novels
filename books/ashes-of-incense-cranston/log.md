# Ashes of Incense: A Novel — Ruth Cranston (1912)

IA: `ashesofincenseno00cran` (Scott - York University Libraries, sponsored by Ontario Council of University Libraries; 334 leaves in `_jp2.zip`, 332 access images, 400 ppi).
Eligibility: checked 2026-12-21 in `data/queue.json` (1912 original English novel by Ruth Cranston, published anonymously as “By the Author of Mastering Flame”; no free digital reading edition and no post-1914 trade/scholarly print edition).

## Status
Stage reached: Stage 4 complete (preflight PASS, worddiff 0 drops, HTML visually verified) | Next step: Stage 5 publish (`tools/publish.py ashes-of-incense-cranston`).

## Page map
- `p0000` blank dark scanner leaf (hidden/Delete)
- `p0001` front cover (burnt-orange cloth, `"Ashes of Incense"` in black script) — used for `images/cover.jpg`
- `p0002` inside front cover (York University bookplate)
- `p0003` front flyleaf (library barcode)
- `p0004` blank verso
- `p0005` title page (*Ashes of Incense / A NOVEL / BY THE AUTHOR OF MASTERING FLAME / [MK emblem] / New York & London / MITCHELL KENNERLEY / 1912*)
- `p0006` copyright verso (*Copyright 1912 by Mitchell Kennerley*; *Press of J. J. Little & Ives Company, East Twenty-fourth Street, New York*)
- `p0007` dedication (*This book is dedicated to those few who will read it twice.*)
- `p0008` blank verso (IA digitization stamp only; kept as blank leaf `[[page ?]]` so `leaves` check passes cleanly)
- `p0009`–`p0010` Prologue (pp. 1–2)
- `p0011`–`p0046` Chapter I (pp. 3–38)
- `p0047`–`p0072` Chapter II (pp. 39–64)
- `p0073`–`p0098` Chapter III (pp. 65–90)
- `p0099`–`p0130` Chapter IV (pp. 91–122)
- `p0131`–`p0156` Chapter V (pp. 123–148)
- `p0157`–`p0192` Chapter VI (pp. 149–184)
- `p0193`–`p0209` Chapter VII (pp. 185–201)
- `p0210`–`p0217` Chapter VIII (pp. 202–209)
- `p0218`–`p0243` Chapter IX (pp. 210–235)
- `p0244`–`p0260` Chapter X (pp. 236–252)
- `p0261`–`p0292` Chapter XI (pp. 253–284)
- `p0293`–`p0317` Chapter XII (pp. 285–309)
- `p0318`–`p0322` Chapter XIII (pp. 310–314)
- `p0323` Epilogue (p. 315)
- `p0324`–`p0325` blank endpapers
- `p0326`–`p0327` library date-due slip and pocket
- `p0328` back cover
- `p0329` blank dark scanner leaf (hidden/Delete)
- `p0330`–`p0331` color cards (hidden)
- `p0332`–`p0333` white cards (hidden)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), 13 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0009`, `p0011`, `p0073`, `p0131`, `p0193`, `p0218`, `p0261`, `p0318`, `p0323`), and a text-block height scan across all 315 body leaves (`p0009`–`p0323`) checked 2026-12-21; printed folios run continuously 1–315 (`leaf = page + 8`) with 0 missing, duplicated, clipped, or torn pages. Problems: none.

## Decisions
- Front cover (`p0001`) has a crisp, clearly readable title on burnt-orange cloth, so it is used for `images/cover.jpg` (`carousel` kind: `cover`).
- Title-page publisher’s emblem (`MK` circular monogram on `p0005`) cropped as `images/p0005-1.jpg` (`--max 600 --gray`) and linked via `[[image: Publisher’s monogram]]`.
- Chapter and Prologue/Epilogue openings use a full capital initial followed by small capitals (e.g. `A <sc>very</sc>`, `T<sc>hrough</sc>`).
- `p0008` is blank except for the Internet Archive digitization stamp; kept as an empty page file (`[[page ?]]`) in `pages/p0008.txt`.
- `keep_hyphens: ["p0046"]` (`to-morrow`, hyphenated 30× elsewhere in the book).
- All 12 `[[corr]]` annotations are scan-verified original printer’s errors: `p0041` (`sne`→`she`), `p0098` (stray closing `”` after `“No,`), `p0102`, `p0103`, `p0106`, `p0112`, `p0113` ×3 (`Dorofèe`→`Dorofée`, wrong-sort grave accents in pp. 94–105), `p0107` (`beiong`→`belong`), `p0113` (`‘`→`“` opening quote), `p0321` (`semed`→`seemed`).
- Stage 4 crop/scan checks also fixed `p0150` (`to-me;`→`to me;`, paper fiber), `p0171` (`<i>Dolly</i>`), and `p0295` (`<i>lovely</i>`, italics mistakenly dropped by Flash).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, inspect, Drive cache, crops, batch prep) | 2026-12-21 | — | 334 total; 318 to transcribe (`5-7,9-323`) | Clean 400 ppi scan; 9 Drive parts (`1ODCOADKEIMkhgZJ0-fPm-2HyJkG-eUq-`) |
| Stage 2 (draft) | 2026-12-21 | Gemini Pro | 318 (2 direct + 316 `ocr_fallback.py`) | 0 skipped patches after fixing 13 `.corr` files; 27 mid-paragraph wraps unwrapped; normalized |
| Stage 3 (verify + blind judge) | 2026-12-21 | Gemini Flash + Gemini Pro | 318 verified; 14 judged (9 verified, 5 draft) | 39 Flash corrections, 0 skipped; all 5 `judge/report.txt` items + 10 unjudged Flash `<i>` edits + `p0195` `[[cont]]` checked on scans |
| Stage 4 (spot-reads, worddiff, preflight, HTML check) | 2026-12-21 | — | 319 (`p0005`–`p0323` incl. blank `p0008`) | `worddiff.py`: 67,439 words, 0 dropped lines; `epubcheck`: 0/0/0; LibreOffice ODT ok; HTML verified in `/tmp/novels/ashes-of-incense-cranston/html_check` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: ashes-of-incense-cranston v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, quote-balance 5, accents 3, rare-forms 1, lowercase-after-stop 1, catchwords 1 — tools@c94dd9cdf 2026-12-21` | — | Ready to publish |

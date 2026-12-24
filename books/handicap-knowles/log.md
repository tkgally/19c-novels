# The Handicap: A Novel of Pioneer Days — Robert E. Knowles (1910)

IA: `handicapnovelofp00knowuoft` (Robarts - University of Toronto; 398 leaves in `_scandata.xml` / `pages/`, 396 IA `imagecount`; 400 ppi, `scribe20`, MSN sponsor).
Eligibility: re-checked 2026-12-24 — PASS. Complete 400 ppi `_jp2.zip` (110.6 MB) on IA; original English novel by Robert Edward Knowles (1868–1946), published 1910 (New York, Chicago, Toronto: Fleming H. Revell Company; London and Edinburgh); no free digital reading edition on Project Gutenberg (PG hosts *St. Cuthbert’s*, not *The Handicap*), Standard Ebooks, Wikisource, Faded Page, or Online Books Page; only POD scan replicas post-1914 (e.g., Palala Press); author died 1946 (>70 years ago).

## Status
Stage reached: Stage 4 complete — READY TO PUBLISH (`preflight PASS`) | Next step: `tools/publish.py handicap-knowles` (coordinator).

## Page map
Offset: `printed_page = leaf_num - 2` (for pp. 5–386).

- `p0000` — blank/black (scandata Delete, skip)
- `p0001` — front cover (terracotta/brown cloth with gilt maple-leaf shield and trees; cropped to `images/cover.jpg`, skip transcription)
- `p0002` — UofT Robarts bookplate (skip)
- `p0003` — front flyleaf with handwritten inscription (skip)
- `p0004` — Digitized by IA 2007 stamp (skip)
- `p0005` — half-title (`THE HANDICAP`)
- `p0006` — list of works (`By Robert E. Knowles`, boxed)
- `p0007` — title page (printed p. 5; FHR torch device)
- `p0008` — copyright page (`Copyright, 1910, by Fleming H. Revell Company`; faded UofT library stamp)
- `p0009` — contents (printed p. 7; Chapters I–XXVII, pp. 9–378)
- `p0010` — blank verso (printed p. 8, skip)
- `p0011`–`p0388` — body text (printed pp. 9–386; ends with `THE END` on `p0388`)
  - I. The Home-Seekers: p. 9 (`p0011`)
  - II. Dinny’s Treat: p. 25 (`p0027`)
  - III. An Irish Heart Makes Bold: p. 44 (`p0046`)
  - IV. The Fight Among the Pines: p. 60 (`p0062`)
  - V. The Victory of Surrender: p. 81 (`p0083`)
  - VI. “Kings May be Blest, But —”: p. 95 (`p0097`)
  - VII. The Compassion of the Pure: p. 116 (`p0118`)
  - VIII. The “Churching” of Margaret Menzies: p. 125 (`p0127`)
  - IX. The Debate Across the Bar: p. 136 (`p0138`)
  - X. A Face in Memory’s Hall: p. 164 (`p0166`)
  - XI. The Chase—By the Cedar Creek: p. 180 (`p0182`)
  - XII. Mr. Hilliard Convalescent—and Communicative: p. 198 (`p0200`)
  - XIII. How Dinny Coached the Orator: p. 214 (`p0216`)
  - XIV. Music Hath Charms—Sometimes: p. 226 (`p0228`)
  - XV. An Elder Unordained: p. 235 (`p0237`)
  - XVI. A Gallant Knight, Sir Arthur!: p. 247 (`p0249`)
  - XVII. “Not Accepting Deliverance”: p. 261 (`p0263`)
  - XVIII. Dinny the Diplomat: p. 268 (`p0270`)
  - XIX. “The Injudeecious Use”: p. 275 (`p0277`)
  - XX. Dinny the Debater: p. 290 (`p0292`)
  - XXI. When a Woman Pleads: p. 299 (`p0301`)
  - XXII. When the Devil Drives: p. 307 (`p0309`)
  - XXIII. The Bitter Fruit of Victory: p. 323 (`p0325`)
  - XXIV. An Heir by Honour Bound: p. 331 (`p0333`)
  - XXV. The Right Hon., the Premier: p. 344 (`p0346`)
  - XXVI. Sir John A.’s Handiwork: p. 362 (`p0364`)
  - XXVII. “And the Shadows Flee Away”: p. 378 (`p0380`)
- `p0389`–`p0390` — blank (skip)
- `p0391` — University of Toronto Library card pocket (skip)
- `p0392`–`p0397` — back cover, delete leaf, colour cards, white cards (skip)

Scan check: ALL 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`) and 14 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0008`, `p0009`, `p0011`, `p0027`, `p0100`, `p0200`, `p0300`, `p0326`–`p0332`, `p0380`, `p0388`) checked 2026-12-24; pixel ink-height scan confirmed all short pages are chapter endings. `_scandata.xml` has zero internal Delete leaves and continuous numbering pp. 1–390. `_djvu.txt` ends cleanly with `THE END` on p. 386. Problems: none.

## Special print features
- **Inline graphics:** `p0331` (p. 329) contains a boxed italics notice (`CLOSED in regards / to its pressent manigement ...`) plus the framed display sign cropped as `images/sign-before.jpg`; `p0332` (p. 330) contains the repainted/struck-through tavern sign cropped as `images/sign-after.jpg`.
- **Chapter openings:** Drop initial followed by full capitals (e.g., `A MINUTE`, `WHILE`, `ROBERT GRAYSON`) — transcribe in full capitals per `notes/lessons.md`.
- **Dialect / intentional misspellings:** Frequent Irish and Scots dialect, plus Dinny Riley’s handwritten placard on `p0300` (p. 298, e.g., `illection`, `influens s`, `rispectfully`, `propryetor`) — preserve verbatim without `[[corr]]`.
- **Errata / damage / ads:** No errata slip, no torn/obscured pages, no publisher ads (only the author’s book list on `p0006`).

## Crops
- `images/cover.jpg` (662×1000, 133 KB, colour front cover from `p0001`)
- `images/p0331-1.jpg` (900×580, 72 KB, greyscale tavern sign from `p0331`, renamed from `sign-before.jpg`)
- `images/p0332-1.jpg` (900×585, 91 KB, greyscale repainted tavern sign from `p0332`, renamed from `sign-after.jpg`)

## Decisions
- Exact `--pages` draft range: `p0005-p0009,p0011-p0388` (383 leaves).
- `images/cover.jpg` uses the original 1910 cloth front cover (`p0001`), which is clearly readable.
- Removed uncropped publisher monogram tag from `p0007` and drop-head title `THE HANDICAP` above `# I` on `p0011`.
- Restored italics on `p0082` (`<i>grateful</i>`) and `p0189` (`<i>so</i>`) after scan check; kept `p0301` subtitle italics.
- Fixed transcription typo `countenence` → `countenance` on `p0111` (scan prints `countenance`).
- Marked 4 verified printer’s errors: `p0124` `wtih`→`with`, `p0202` `vistor’s`→`visitor’s`, `p0335` `usuaily`→`usually`, `p0348` `Paraphase`→`Paraphrase`.
- Added `keep_hyphens: ["p0053"]` (`tavern-keeper`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Prep & Drive cache | 2026-12-24 | — | 398 prepared (383 draft) | Complete Robarts scan; 3 crops verified |
| Draft (direct + fallback) | 2026-12-24 | Pro + Tesseract/Pro JSONL | 383 (15 direct, 368 fallback) | `p0005`–`p0009`, `p0011`–`p0020` direct; `p0021`–`p0388` via `ocr_fallback.py` (2,347/2,350 applied, 3 resolved directly) |
| Second pass | 2026-12-24 | Flash | 383 | 37 edits applied, 0 skipped; 18 judge spots + 3 inline markup edits |
| Blind judge | 2026-12-24 | Pro | 18 | 18/18 `verified`; `p0088` `candle-light` checked on scan |
| Spot-reads & preflight | 2026-12-24 | — | 383 (81,658 words) | `worddiff`: 0 dropped lines/words (`djvu=88761 ours=86791 flagged=34`); 4 `[[corr]]` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | `preflight PASS: handicap-knowles v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, accents 1, rare-forms 30, missing-stop 10, catchwords 1 — tools@2bded100e 2026-12-24` | — | Ready to publish |

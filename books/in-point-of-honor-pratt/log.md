# In Point of Honor: A Novel — John Tinsley Pratt (1904)

IA: `inpointofhonorno00prat` (The Library of Congress; 198 leaves, 300 ppi).
Eligibility: re-checked 2026-12-22: original English historical novel published in December 1904 (Tiptonville, Tenn.: Pratt, Painstaking Printer, the Printer; copyright Dec. 1904 by John Tinsley Pratt). Complete 300 ppi Library of Congress scan (`inpointofhonorno00prat_jp2.zip`, 198 leaves, pp. [1]–176 complete). No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books; no post-1914 print edition; published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 4 complete (preflight PASS, worddiff clean, HTML visually inspected) | Next step: Publish (`@publisher`)

## Page map
- `p0000` colour card
- `p0001` front cover (plain dark cloth, no readable title)
- `p0002` inside front cover (Library of Congress bookplate)
- `p0003`–`p0006` blank endpapers
- `p0007` title page (`In Point of Honor. / A Novel. / By / John Tinsley Pratt. / [lion ornament] / Pratt, Painstaking Printer, the Printer. / TIPTONVILLE, TENNESSEE.`)
- `p0008` copyright page (`COPYRIGHTED DECEMBER, 1904 BY JOHN TINSLEY PRATT.`, plus LC receipt stamp Jan 16 1905)
- `p0009` dedication (`RESPECTFULLY DEDICATED TO THE MEMORY OF HUGH O’DONALD DAVIS`)
- `p0010` blank verso
- `p0011` preface (`My Excuse`, signed `THE AUTHOR.`)
- `p0012` contents (`Contents`, Chapters I–XIX)
- `p0013`–`p0188` body text, pp. [1]–176 (folio = leaf − 12; 19 chapters: Ch. I `p0013`/1, Ch. II `p0024`/12, Ch. III `p0033`/21, Ch. IV `p0042`/30, Ch. V `p0051`/39, Ch. VI `p0060`/48, Ch. VII `p0066`/54, Ch. VIII `p0076`/64, Ch. IX `p0084`/72, Ch. X `p0094`/82, Ch. XI `p0102`/90, Ch. XII `p0111`/99, Ch. XIII `p0121`/109, Ch. XIV `p0130`/118, Ch. XV `p0141`/129, Ch. XVI `p0150`/138, Ch. XVII `p0160`/148, Ch. XVIII `p0173`/161, Ch. XIX `p0185`/173–`p0188`/176)
- `p0189`–`p0195` blank rear endpapers (LC barcode/stamp on `p0195`)
- `p0196` back cover
- `p0197` colour card

Scan check: all 5 contact sheets (`sheet-01.jpg`–`sheet-05.jpg`) and 12 full-size leaves (`p0007`, `p0008`, `p0009`, `p0011`, `p0012`, `p0013`, `p0042`, `p0076`, `p0102`, `p0130`, `p0160`, `p0188`) plus pixel-extent height scan across all 198 leaves checked 2026-12-22; problems: none. Continuous printed pagination pp. [1]–176 with zero missing, duplicated, clipped, or torn leaves.

## Decisions
- `cover.jpg` cropped from full-colour title page (`p0007`) because the cloth front cover (`p0001`) has no readable title; recommended carousel `--kind title`.
- Heraldic lion printer’s ornament on `p0007` cropped as `images/p0007-1.jpg` and listed in `ornaments`.
- Chapter openings use an ornamental drop initial followed by full capitals (e.g., `SIX`, `TEN`, `LET`, `THIS`, `ALWAYS`, `A TALL`); transcribed in full capitals per `notes/lessons.md`.
- Drop-head title (`In Point of Honor.`) above `# Chapter I.` on `p0013` omitted.
- 29 unmistakable printer’s errors (turned/dropped letters, transposed vowels, repeated `him` across `p0091`→`p0092`, missing periods/commas/opening quotes) verified on magnified scan crops and marked `[[corr printed|corrected]]`. Remaining period and small-press spellings preserved as printed.
- Note: queue entry listed pp. [1]–183 from IA metadata/scandata, but actual printed body runs pp. [1]–176 (`p0013`–`p0188`), followed by blank rear endpapers (`p0189`–`p0195`), ending cleanly on p. 176.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Drive cache | 2026-12-22 | — | 198 leaves | 6 zip parts (42.9 MB) uploaded to Drive subfolder `in-point-of-honor-pratt` (`1QI3VMXagwchxw7jwPefqelDf-ZAxZGJ5`) |
| Draft | 2026-12-22 | Gemini Pro (`gemini-4-neon-medium`) | 182 (`p0007`–`p0188`) | 182 direct, 0 fallback/recitation blocks |
| Verify | 2026-12-22 | Gemini Flash (`gemini-3.8-flash-tiered`) | 182 (`p0007`–`p0188`) | 13 corrections applied, 1 skipped (false slash speck on `p0016`); 1 `[[cont]]` (`p0028`, reverted after scan check) |
| Blind Judge | 2026-12-22 | Gemini Pro (`gemini-4-neon-medium`) | 11 pages (12 spots) | 10 draft / 2 verified; all uncertain spots and preflight observe items verified on magnified scan crops |
| Spot-reads & `[[corr]]` | 2026-12-22 | Gemini Pro (magnified crops) | 32 crops | 29 `[[corr]]` applied, 1 drop-head removed (`p0013`), 1 ink-fleck cleaned (`p0033` `dead..` → `dead.`) |
| Worddiff | 2026-12-22 | — | 182 vs `_djvu.txt` | 0 dropped lines/sentences (9 flags all front/back noise or garbled running headers) |
| HTML preview | 2026-12-22 | — | 23 divisions (22 reading) | `index.html`, `01.html` (titlepage + lion ornament), `02.html` (dedication), `03.html` (preface), `04.html` (Ch. I), `17.html` (Ch. XIV + footnote) verified clean; 44,562 reading words |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-22 | `preflight PASS: in-point-of-honor-pratt v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, contents 1, rare-forms 1, serial-commas 1, missing-stop 12 — tools@ee904e7a7 2026-12-22` | — | Ready to publish (`epubcheck`: 0 fatals/0 errors/0 warnings; LibreOffice ODT conversion OK) |

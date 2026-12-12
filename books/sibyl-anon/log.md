# The Sibyl: A Novel — Anonymous (1769)

IA: `bim_eighteenth-century_the-sibyl-a-novel-by-a_lady_1769_1` (Vol. I, 186 leaves, 800 ppi) + `bim_eighteenth-century_the-sibyl-a-novel-by-a_lady_1769_2` (Vol. II, 180 leaves, 800 ppi) = 366 leaves total (Internet Archive / Eighteenth-Century BIM microfilm, shelfmark `*68-799 F`).
Eligibility: re-checked 2026-12-12 (original check 2026-12-11 in `data/queue.json`): original English novel published anonymously (“By a Lady”) in 1769 (London: Printed for J. Johnson, and J. Payne, in Paternoster-Row, M DCC LXIX., 2 vols., first edition); complete, sharp 800 ppi `_jp2.zip` scans for both volumes; no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, A Celebration of Women Writers, or The Online Books Page; no post-1914 non-POD print edition (verified via web and quoted-phrase searches); published before 1914 (Rule 5 met).

## Status
Stage reached: Published (`books/sibyl-anon/` v1, 2026-12-12) | Next step: none.

## Page map
- **Volume I (`p0000`–`p0185`, 186 leaves, `hidden_leaves: []`):**
  - `p0000` Half-title (`THE / SIBYL. / A / NOVEL.` between type-ornament bars; `front`, JSON only)
  - `p0001` Blank verso (show-through only) — blank page file (`[[blank]]`)
  - `p0002` Title page (`THE / SIBYL. / A / NOVEL. / BY A LADY. / IN TWO VOLUMES. / VOL. I. / [crowned floral fleuron `p0002-1`] / LONDON: / Printed for J. JOHNSON, and J. PAYNE, in / Paternoster-Row. M DCC LXIX.`, `titlepage`)
  - `p0003` Blank verso (penciled library shelfmark `*68-799 F` only) — blank page file (`[[blank]]`)
  - `p0004`–`p0020` Printed pp. `[1]`–`17` (`p0004` has rectangular lattice printers’-flower headpiece `p0004-1`, drop-head `THE / SIBYL.`, factotum `H` + `ENRIETTA and Eliza Fairfax...`, sig. `Vol. I. B`; continuous narrative with no chapter headings; `printed_page = leaf_num - 3`)
  - `p0021`–`p0022` **Duplicate microfilm exposure** of printed pp. `16`–`17` (repeats `p0019`–`p0020`; confirmed visually and by interior correlation 0.992/0.978; `p0019`–`p0020` is slightly cleaner) — **excluded** from transcription (waived in `book.json` `leaves` check)
  - `p0023`–`p0185` Printed pp. `18`–`180` (`printed_page = leaf_num - 5`), continuous with zero gaps, ending `p0185` p. `180` `The End of the First Volume.`
- **Volume II (`p1000`–`p1179`, 180 leaves, `hidden_leaves: []`):**
  - `p1000` Half-title (`THE / SIBYL. / A / NOVEL.` between type-ornament bars; `front`, `reading: false`)
  - `p1001` Blank verso (show-through only) — blank page file (`[[blank]]`)
  - `p1002` Title page (`THE / SIBYL. / A / NOVEL. / BY A LADY. / VOL. II. / [floral wreath fleuron `p1002-1`] / LONDON: / Printed for J. JOHNSON, and J. PAYNE, in / Paternoster-Row. M DCC LXIX.`, `front`, `reading: false`)
  - `p1003` Blank verso (penciled shelfmark `*68-799 F` only) — blank page file (`[[blank]]`)
  - `p1004`–`p1179` Printed pp. `[1]`–`176` (`p1004` has rectangular lattice printers’-flower headpiece `p1004-1`, drop-head `THE / SIBYL.`, factotum `B` + `EAUFORT Park...`, sig. `Vol. II. B`; continuous narrative with embedded letters and cards; `printed_page = leaf_num - 1003`; note `p1094` prints folio `45` for `91`, and `p1175` p. `[172]` omits printed folio), ending `p1179` p. `176` `FINIS.`
- **Transcribe range**: `0-20,23-185,1000-1179` (364 page files: 360 direct Pro drafts + 4 blank verso files `p0001`, `p0003`, `p1001`, `p1003`; excludes only the 2 duplicate exposure leaves `p0021`–`p0022`).

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), pure-PIL paper-extent / fill / darkness / interior-text duplicate scan across all 366 leaves, both `_scandata.xml` files (`hidden_leaves: []`, 0 deleted leaves), and 45 full-size leaves (`p0000`–`p0007`, `p0015`–`p0030`, `p0035`, `p0040`, `p0045`, `p0050`, `p0072`, `p0078`, `p0098`, `p0100`, `p0183`–`p0185`, `p1000`, `p1002`, `p1004`, `p1036`, `p1052`, `p1079`, `p1172`, `p1177`–`p1179`) checked 2026-12-12; problems: none (zero missing, clipped, torn, or illegible text leaves; minor ink blot on `p0004`, minor stains/smudges on `p0078`, `p0098`, `p1172`, `p1177`–`p1179`, and crease on `p1036` are all 100% legible at full size; duplicate exposure `p0021`–`p0022` of Vol. I pp. 16–17 caught and excluded from `--pages`).

## Decisions
- Combined both volumes into a single digital edition (Vol. I title page `p0002` opens reading editions; half-titles `p0000`, `p1000` and Vol. II title page `p1002` preserved in JSON only). Continuous-narrative novel with no chapter headings (3 reading divisions / 5 total: `Title Page`, `Volume I`, `Volume II`; 38,694 reading words).
- Drive cache: 12 zip parts (94.1 MB) uploaded to Google Drive folder `sibyl-anon` (`15yYSaUyrDUu3oGffzCFrR-ShmL_samzR`), recorded in `wip/sibyl-anon/source.json`.
- Cropped and visually verified (`view_file`) from full-res leaves (`--gray`, all 4 ornaments registered in `book.json` `ornaments` and verified `ornament=True` in compiled JSON):
  - `images/cover.jpg` (`550×1000`, 92 KB) from `p0002` (`0.095,0.062,0.880,0.932`)
  - `images/p0002-1.jpg` (`600×579`, 47 KB) Vol. I title-page crowned floral fleuron (`0.440,0.620,0.610,0.720`)
  - `images/p0004-1.jpg` (`600×175`, 32 KB) Vol. I opening lattice headpiece (`0.100,0.105,0.750,0.220`)
  - `images/p1002-1.jpg` (`562×600`, 53 KB) Vol. II title-page floral wreath fleuron (`0.295,0.545,0.510,0.680`)
  - `images/p1004-1.jpg` (`600×174`, 31 KB) Vol. II opening lattice headpiece (`0.070,0.110,0.745,0.225`)
- `keep_hyphens: []`: all 48 page-break hyphen joins (8 unlisted + 40 settled) verified as single non-compound words.
- Stage 3–4 magnified scan-crop verification (9 crop panels across 45+ magnified spots via `view_file`):
  - **Unjudged Flash edits:** all 5 `[[cont]]` removals (`p0014`–`p0017`, `p0116`) and 1 skipped edit (`p0158` `<i>you</i>`) confirmed right; 8 inline-markup edits confirmed right and 7 wrong Flash italic edits reverted (`p0150`, `p0171`, `p0176`, `p1062`, `p1064`, `p1098`, `p1121`).
  - **Judge overrides & policy/furniture cleanups:** omitted spurious drop-head `# The Sibyl.` (`p0004`), uncropped fleuron rules (`p1000`), and rising metal-space `[` furniture (`p0183`, `p1012`); overrode false Flash+Judge `<i>vistors</i>` → `<i>visitors</i>` (`p1140`, crop shows `viſitors`); removed spurious opening `‘` before 2-line drop-cap `BY` (`p1102`); moved parentheses outside `<i>…</i>` on `p1156` (`(<i>not being so soon expected</i>)`).
  - **14 crop-verified `[[corr printed|corrected]]` 1769 printer’s errors:** `p0039` `proceeded[[corr ..|.]]`, `p0096` `[[corr a ppellation|appellation]]`, `p0161` `[[corr Ycu|You]]`, `p1013` `[[corr yon|you]]`, `p1056` `[[corr perceïved|perceived]]`, `p1076` `[[corr ony|any]]` & `<i>[[corr kin|him]]?</i>`, `p1090` `[[corr Henririetta|Henrietta]]`, `p1093` `[[corr f|for]] the abruptness`, `p1095` `[[corr and and|and]]`, `p1139` `[[corr immedidiately|immediately]]`, `p1172` `<i>[[corr inclinanations|inclinations]]</i>`, `p1175` `[[corr manwho|man who]]`, `p1176` `[[corr cf|of]]` (plus ink-speck period removed on `p0099` `<i>patron</i>;` verified on 3× crop).
  - **Genuine 1769 spellings & irregularities kept as printed:** `shew`, `surprize`, `neice`, `intreat`, `expence`, `crouded`, `falshood`, `goaler`, `cloaths`, `’till`, `you was`, `had ran`, `sat out`, `Phæbus` (`p0063`), `Beaumont Park` (`p0141`), `Bellmour` (`p1055`), misprinted folio `45` (`p1094`), unnumbered `p1175`, and 6 genuine multi-block/embedded-letter `quote-balance` openings/closings (`p1095`, `p1102`, `p1118`, `p1119`, `p1125`).
- Waivers in `book.json`: 2 `leaves` waivers for excluded microfilm duplicate exposures `p0021` and `p0022`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, inspect, Drive cache, crops, initial metadata, draft prep) | 2026-12-12 | — | 366 leaves (`0-185,1000-1179`; 360 to transcribe) | 100% scan PASS (duplicate Vol. I pp. 16–17 at `p0021`–`p0022` caught & excluded); 12 Drive parts (`15yYSaUyrDUu3oGffzCFrR-ShmL_samzR`); 5 crops visually verified; 15 draft batches ready (`batch-01.md`–`batch-15.md`) |
| Stage 2 (Pro direct draft + blank versos + normalize + verify prep) | 2026-12-12 | Gemini Pro | 364 (`0-20,23-185,1000-1179`; 360 direct + 4 `[[blank]]` versos) | 364/364 complete, 0 recitation blocks, 0 fallback pages, 0 non-standard headers, exact 4 `[[image:]]` tags matching cropped ornaments; `normalize.py` updated 129 files; 15 verify batches ready (`wip/sibyl-anon/verify/batches/batch-01.md`–`batch-15.md`) |
| Stage 3 (Flash verify + unjudged scan-checks + blind Pro judge) | 2026-12-12 | Gemini Flash + Gemini Pro | 364 / 15 judge spots on 14 pages | `apply-verify`: 36 applied, 1 skipped (`p0158` already right); 24 unjudged Flash edits checked on crops (5/5 `[[cont]]` right, 7 wrong italic edits reverted, `p0004`/`p1000` reverted); blind Pro judge: `{'verified': 13, 'draft': 2}` |
| Stage 4 (crops, `worddiff.py`, long-`ſ` + OOV + doubled-word sweep, `[[corr]]`, `preflight.py`) | 2026-12-12 | — | 364 | `worddiff.py` (both vols.): 0 dropped lines/words; 48+ magnified crops inspected; 1 judge override (`p1140` `visitors`), 2 rising `[` removed (`p0183`, `p1012`), `p0099` speck removed, `p1102` spurious `‘` removed, `p1156` roman parens outside `<i>`, 14 crop-verified `[[corr]]`; 38,694 reading words, 3 reading divisions (5 total), 4 ornaments; full `preflight.py` (`epubcheck` + LibreOffice ODT): **0 to fix, 2 waived** (`p0021`–`p0022`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-12 | `preflight PASS: sibyl-anon v1 — 0 to fix, 2 waived; to look at: hyphen-joins 9, folios 3, quote-balance 6, serial-commas 2 — tools@5f0c0c4f3 2026-12-12` | Corpus sampled audits (`data/audits.json`) | First publication (132nd published novel); full HTML visual check passed (Title Page, Volume I & II with lattice headpieces, exact IA leaf links verified across excluded `p0021`–`p0022`). |

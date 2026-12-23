# The Libertine: A Novel, in a Series of Letters — James Bacon (1791)

IA: `bim_eighteenth-century_the-libertine-a-novel-_bacon-james-of-lincoln_1791` (Internet Archive Eighteenth-Century microfilm, 800 ppi; 298 leaves `p0000`–`p0297`).
Eligibility: re-checked 2026-12-23 (`ia.py meta` confirms 298 images, `_jp2.zip` 743.3 MB, `_djvu.txt`, `_scandata.xml`; original English epistolary novel published London: Printed for W. Miller, 1791; no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books; no post-1914 trade/scholarly print edition; published before 1914 -> Rule 5 met).

## Status
Stage reached: Stage 4 complete (preflight PASS, visual HTML check complete) | Next step: Publication (`publish.py`, `carousel.py`, git commit/push by `@coordinator`).

## Page map
- `p0000` half-title (“THE LIBERTINE. A NOVEL.”, with manuscript shelfmark `1077.c.11.` top right) · `p0001` blank verso
- `p0002` title page (“THE LIBERTINE. A NOVEL. IN A SERIES OF LETTERS. BY JAMES BACON. … LONDON: PRINTED FOR W. MILLER, BOOKSELLER TO HIS ROYAL HIGHNESS THE DUKE OF CLARENCE, NO. 5, OLD BOND-STREET. 1791.”) · `p0003` blank verso
- `p0004` dedication (“TO THE HONOURABLE MRS. BERESFORD … JAMES BACON. York Place, Lambeth, May 12, 1791.”) · `p0005` blank verso
- `p0006`–`p0009` Preface (`[vii]`, `viii`, `ix`, `x`)
- `p0010` Errata (unnumbered; 4 entries, including renumbering Letters XXV–XXVIII to XXIV–XXVII) · `p0011` blank verso
- `p0012`–`p0296` text, pp. `[1]`, `2`–`285` (exact formula: printed page = leaf number − 11; 283 consecutive numbered pages `p0014`–`p0296` = pp. 3–285, zero gaps or duplicates):
  - `p0012` (p. [1]) drop-head “THE LIBERTINE.” + Letter I (Mr. Courtall to Mr. Bygrove.)
  - `p0027` (p. 16) Letter II (Matilda Friendly to Miss Holford.)
  - `p0031` (p. 20) Letter III (Mr. Courtall to Mr. Bygrove.)
  - `p0038` (p. 27) Letter IV (From the Same to the Same.)
  - `p0043` (p. 32) Letter V (Mr. Lovemore to Sir Charles Seymour.)
  - `p0050` (p. 39) Letter VI (Mr. Bygrove to Mr. Courtall.)
  - `p0057` (p. 46) Letter VII (Miss Friendly to Miss Holford.)
  - `p0062` (p. 51) Letter VIII (Miss Alton to Miss Holford.)
  - `p0065` (p. 54) Letter IX (Mr. Courtall to Mr. Bygrove.)
  - `p0073` (p. 62) Letter X (Miss Alton to Miss Holford.)
  - `p0088` (p. 77) Letter XI (Mr. Courtall to Mr. Bygrove.)
  - `p0092` (p. 81) Letter XII (Matilda Friendly to Miss Friendly.)
  - `p0098` (p. 87) Letter XIII (From the Same to the Same.)
  - `p0108` (p. 97) Letter XIV (Mr. Bygrove to Mr. Courtall.) — includes embedded fragments `p0114` (p. 103) “Lavinia, or the Seduced Fair. A Fragment.” and `p0121` (p. 110) “Lothario’s Fall. A Fragment.”
  - `p0129` (p. 118) Letter XV (Matilda Friendly to Miss Alton.)
  - `p0136` (p. 125) Letter XVI (From the Same to the Same.)
  - `p0146` (p. 135) Letter XVII (Miss Alton to Matilda Friendly.)
  - `p0171` (p. 160) Letter XVIII (From the Same to the Same.) — includes `p0191`–`p0193` (pp. 180–182) “Ode to Friendship. Humbly Inscribed to the Fair Matilda.”
  - `p0194` (p. 183) Letter XIX (Mr. Bygrove to Mr. Belfield.)
  - `p0212` (p. 201) Letter XX (Sir Charles Seymour to Mr. Lovemore.)
  - `p0217` (p. 206) Letter XXI (Matilda Friendly to Mrs. Belfield.)
  - `p0222` (p. 211) Letter XXII (From the Same to the Same.)
  - `p0240` (p. 229) Letter XXIII (From the Same to the Same.)
  - `p0253` (p. 242) Letter XXV [errata -> XXIV] (Mr. Courtall to Mr. Bygrove.)
  - `p0265` (p. 254) Letter XXVI [errata -> XXV] (Mr. Bygrove to Matilda Friendly.)
  - `p0272` (p. 261) Letter XXVII [errata -> XXVI] (Matilda Friendly to Mrs. Belfield.)
  - `p0281` (p. 270) Letter XXVIII [errata -> XXVII] (From the Same to the Same.)
  - `p0296` (p. 285) ends cleanly with `FINIS.`
- `p0297` trailing blank verso (omitted from draft range)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), full PIL pixel-extent height/width/darkness scan across all 298 leaves, `_scandata.xml` pagination continuity check, and 17 full-size leaves checked 2026-12-23; problems: none (crisp, legible 800 ppi microfilm throughout, no missing/duplicated/clipped leaves or torn corners).

Drive cache: 8 zip parts (`pages-001.zip`–`pages-008.zip`, 55.6 MB total) uploaded to Drive subfolder `libertine-bacon` (`1ZKy35opMq6xgp6aNW-zL7tqfA-efFwuK`) and recorded in `wip/libertine-bacon/source.json`.

Cover & images: `wip/libertine-bacon/images/cover.jpg` (578×1000 px, 83 KB) cropped from `--full` `p0002.jpg` (title page; no outer binding cover in microfilm scan) and visually verified with `view_file`. No illustrations or pictorial ornaments in the volume (only plain typographic rules).

## Decisions
- Draft range: `p0000-p0296` (297 leaves, omitting only trailing blank verso `p0297`). 0 recitation blocks; 0 fallback pages.
- Typography: modern round `s` in the body font (with `ct` ligatures); occasional stray long `ſ` in smaller-type verse and body sorts (`p0228` `tempeſt`, `p0296` `preſent`) normalized to `s`; `f↔s` corpus sweep confirmed 0 misreads. Running opening quotation marks down the left margin of wrapped prose/verse quotations, catchwords, running titles, drop-head title on `p0012`, and printer’s signatures omitted.
- Unjudged Flash markup edits (7) all checked on magnified crops: restored small caps on `p0006` (`T<sc>o</sc>`), `p0024` (`T<sc>oo</sc>`), `p0107` (`<i>Y</i><sc>ou</sc>`), and italic on `p0252` (`<i>Adieu.</i>`); kept Flash on `p0040` (`How` mid-paragraph roman) and `p0273` (`S<sc>ir</sc>`); marked `p0228` turned quote (`Bygrove,[[corr “|”]] said I,`).
- Blind Pro judge (6 spots on 6 pages: 4 draft, 2 verified): all 6 verified on zoomed crops; scan overrode judge on `p0132` (`with scorn. His love` — period, not colon) and `p0150` (`‘TO SIR CHARLES SEYMOUR, BART.` & `‘SIR,` — uniform-height capitals, no `<sc>`); confirmed `p0080` (`reunion.`), `p0231` (`refreshened.`), `p0266` (`S—,`), and `p0288` (`I fear`).
- Structural & preflight cleanups: harmonized ALL CAPS `[[subtitle]]` lines on `p0129`, `p0136`, `p0146` and removed extra blank lines before `[[subtitle]]` on `p0129`, `p0136`, `p0146`, `p0253`, `p0265`, `p0272`; harmonized `p0002` `NO. 5, OLD BOND-STREET.` uniform caps; fixed `p0099` `[[cont]]` after `<verse>` on `p0098`; removed stanza-boundary `[[cont]]` on `p0192` and `p0193` (*Ode to Friendship*); fixed `p0153` smudge (`discovered-a` -> `discovered a`); restored real opening quotes stripped at top of `p0085` (`“rushed in`) and `p0274` (`“now to recede`).
- Corrections (`[[corr]]`, 22 total):
  - 7 from the printed 1791 `ERRATA.` leaf (`p0010`, `reading: false`): `p0068` (`in one of its` -> `in its`), `p0218` (`in affections` -> `in her affections`), `p0224` (`did not` -> `did`), and `p0253`/`p0265`/`p0272`/`p0281` (Letters `XXV`–`XXVIII` -> `XXIV`–`XXVII`).
  - 15 unmistakable 1791 compositor errors verified on magnified crops: 9 letter errors (`p0045` `’t’s`->`’tis`, `p0110` `suscess`->`success`, `p0130` `additition`->`addition`, `p0144` `impsession`->`impression`, `p0156` `coveyed`->`conveyed`, `p0181` `involuntry`->`involuntary`, `p0184` `Clarrissa`->`Clarissa`, `p0200` `bewildred`->`bewildered`, `p0284` `forciby`->`forcibly`), 1 dropped period (`p0126` `thee`->`thee.`), and 5 quotation-mark errors (`p0084` `you——`->`you——”`, `p0228` `“`->`”`, `p0274` `satisfied.`->`satisfied.”`, `p0288` `happiness.`->`happiness.”`, `p0294` `wings.”`->`wings.`).
- Retained 18th-century spellings unmarked (`cropt`, `falshood`, `secresy`, `transcendant`, `controul`, `doated`, `burthen`, `recompence`, `apprized`, `inclosed`, `shewn`, `refreshened`, `pourtrayed`, `misterious`, `assimulated`, `encrease`, `cloaths`, `accessary`, `’till`, etc.).
- Full-volume `worddiff.py` against IA `_djvu.txt` confirmed 0 dropped lines/words across 30,177 reading words (44/44 page-break hyphen joins confirmed unhyphenated single words, 0 `keep_hyphens`).
- Visual HTML inspection: built complete site preview via `build_site.py` (30 reading divisions) and visually inspected 8 headless Chrome screenshots (`index.html`, `01.html` title page, `02.html` dedication, `04.html` Letter I, `17.html` Letter XIV & fragments, `21.html` Letter XVIII & *Ode to Friendship*, `27.html` Letter XXIV, `30.html` Letter XXVII / `FINIS.`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, QA, Drive cache, cover, draft prep) | 2026-12-23 | — | `p0000`–`p0296` (297 leaves) | 8 Drive parts uploaded; 12 draft batches prepared (`batch-01.md`–`batch-12.md`) |
| Stage 2 (Pro draft + check-draft + normalize + verify prep) | 2026-12-23 | Gemini Pro (`pro`) | `p0000`–`p0296` (297/297, 0 blocks) | `check-draft`: 297/297 complete; `normalize.py`: 173 files changed; 12 Flash verify batches prepared |
| Stage 3 (Flash verify + review + blind Pro judge) | 2026-12-23 | Gemini Flash (`flash`) + Gemini Pro (`pro`) | `p0000`–`p0296` (297/297) | 13 Flash edits (0 skipped, 0 outliers, 0 `[[cont]]`); 7 unjudged markup checked on crops; 6 blind judge spots on 6 pp (4 draft / 2 verified), all 6 checked on crops (overrode `p0132` & `p0150`) |
| Stage 4 (spot-reads, worddiff, preflight, HTML visual check) | 2026-12-23 | — | `p0000`–`p0296` (297/297) | 22 `[[corr]]` (7 errata + 15 compositor); `worddiff` 0 dropped; `f↔s` sweep 0 errors; 8 rendered HTML screenshots checked; preflight `PASS` (0 fix, 0 waived) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | `preflight PASS: libertine-bacon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 14, joins 1 — tools@ae12ed7d5 2026-12-23` | Corpus periodic (`data/audits.json`) | First publication (30,177 words; 30 reading divisions; 22 `[[corr]]`). |

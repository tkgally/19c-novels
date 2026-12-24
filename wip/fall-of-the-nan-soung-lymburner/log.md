# The Fall of the Nan Soung: A Tale of the Mogul Conquest of China — A. L. Lymburner (1846)

IA: `fallofnansoungta01lymb` (Vol. I, 356 leaves), `fallofnansoungta02lymb` (Vol. II, 302 leaves), `fallofnansoungta03lymb` (Vol. III, 320 leaves); University of Illinois Urbana-Champaign; 978 leaves total.
Eligibility: checked 2026-12-23 in `data/queue.json` (1846 London: Saunders and Otley, 3 vols.; complete 500 ppi UIUC scans; no free digital reading edition and no post-1914 reset print edition).

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, HTML preview visually verified) | Next step: Stage 5 (`publish.py` by `@coordinator`).

## Page map
- **Volume I (`p0000`–`p0355`; `hidden_leaves`: `[0, 16, 17, 351, 352, 353, 354, 355]`):**
  - `p0000` Delete · `p0001` plain library cover · `p0002`–`p0003` UIUC bookplate & date-due slip · `p0004`–`p0006` blank endpapers
  - `p0007` Title page (Vol. I) · `p0008` blank verso
  - `p0009`–`p0015` Preface pp. [v]–xi · `p0016`–`p0017` Delete (uncropped duplicate scans of p. xii and Ch. I with overlapping errata slip) · `p0018` Preface p. xii (dated London, November, 1845)
  - `p0019` Errata slip (tipped-in, covering Vols. I–III; JSON only) · `p0020` blank verso
  - `p0021`–`p0304` Body text, Chapters I–XV, pp. [1]–284
  - `p0305`–`p0343` Notes to Vol. I (Notes 1–137), pp. [285]–323, ending `END OF VOL. I.` + T. C. Savill colophon
  - `p0344`–`p0349` blank endpapers · `p0350` back cover · `p0351`–`p0355` Delete / colour cards / white cards
- **Volume II (`p1000`–`p1301`; `hidden_leaves`: `[0, 297, 298, 299, 300, 301]`):**
  - `p1000` Delete · `p1001` plain library cover · `p1002`–`p1003` UIUC bookplate & date-due slip · `p1004`–`p1006` blank endpapers
  - `p1007` Half-title (Vol. II; JSON only) · `p1008` blank verso · `p1009` Title page (Vol. II; JSON only) · `p1010` blank verso
  - `p1011`–`p1278` Body text, Chapters I–XVI, pp. [1]–268
  - `p1279`–`p1289` Notes to Vol. II (Notes 138–201), pp. [269]–279, ending `END OF VOL. II.` + T. C. Savill colophon
  - `p1290`–`p1295` blank endpapers · `p1296` back cover · `p1297`–`p1301` Delete / colour cards / white cards
- **Volume III (`p2000`–`p2319`; `hidden_leaves`: `[0, 315, 316, 317, 318, 319]`):**
  - `p2000` Delete · `p2001` plain library cover · `p2002`–`p2003` UIUC bookplate & date-due slip · `p2004`–`p2006` blank endpapers
  - `p2007` Title page (Vol. III; JSON only) · `p2008` blank verso
  - `p2009`–`p2299` Body text, Chapters I–XVIII, pp. [1]–291 · `p2300` blank verso (p. [292])
  - `p2301`–`p2308` Notes to Vol. III (Notes 202–245), pp. [293]–300, ending `THE END.` + T. C. Savill colophon
  - `p2309`–`p2313` blank endpapers · `p2314` back cover · `p2315`–`p2319` Delete / colour cards / white cards

Scan check: all 25 contact sheets (`sheet-01.jpg`–`sheet-25.jpg`), automated pixel-extent/height/dark-fraction scan across all 978 leaves, and 20 full-size leaves (`p0007`, `p0008`, `p0009`, `p0018`, `p0019`, `p0021`, `p0180`, `p0305`, `p0343`, `p1009`, `p1010`, `p1011`, `p1150`, `p1289`, `p2007`, `p2008`, `p2009`, `p2150`, `p2300`, `p2308`) checked 2026-12-24; problems: none (Vol. I `p0016`–`p0017` are IA-flagged Delete duplicates of `p0018` and `p0021`+errata, cleanly excluded from drafting; `p2300` is an intentional blank verso before Notes to Vol. III; zero pagination gaps, zero torn/clipped/illegible leaves).

## Decisions
- Cover image: Vol. I title page (`p0007`, 551×1000 px RGB), since the UIUC rebound cloth covers have no readable title. No illustrations or printer's ornaments in any volume.
- Multi-volume layout: published as a single digital volume with `part` divisions `Volume I`, `Volume II`, and `Volume III` keeping each volume's own chapter numbering and `Notes to Volume I/II/III`; tipped-in `Errata` slip (`p0019`), Vol. II half-title/title (`p1007`–`p1009`), and Vol. III title (`p2007`) kept in JSON only.
- Drop-head book titles above `Chapter I.` on `p0021`, `p1011`, and `p2009` omitted; `"keep_hyphens": ["p1115"]` set for `Khatun-i-gurun’s`; `[[cont]]` removed before the new third stanza at top of `p2225`.
- Judge & review scan checks: inspected all 8 items in `judge/report.txt` plus the 2 unjudged inline-markup edits (`p0331` `Note 75` confirmed lowercase as printed; `p0339` `<i>creator</i>` restored as printed; `p1280` `Hujumsin` restored against body text `Hujum-sin` on `p1064`).
- `[[corr]]` printer's errors (25 total, all verified on scans): all 7 printed Errata entries (`p0052` `264.|464.`, `p0138` `107.|109.`, `p0209` `Oruang-nganka|Ouang-nganka`, `p1030` `all other its proud insignia|all its other proud insignia`, `p2011` `Nai-yuen|Nui-yuen`, `p2113` `Maillanoc|Mailla`, `p2215` `Long Kong|Louy Kong`) plus 18 compositor typos (`p0033` `procced|proceed`, `p0047` `fortuue|fortune`, `p0112` `pieces.|pieces,`, `p0249` `ili.|iii.`, `p0312` `water.|water,`, `p0320` `souree|source`, `p0340` `cauess|causes`, `p1204` `desparingly|despairingly`, `p2019` `denunications|denunciations`, `p2099` `conccaled|concealed`, `p2131` `opeu|open`, `p2203` `th|the`, `p2204` `ino ne|in one` & `decendant|descendant`, `p2219` `endeavonr|endeavour`, `p2233` `soe|foe`, `p2243` `seèms|seems`, `p2286` `toue|tone`).
- `worddiff.py` across all 3 physical volumes (`src-v1` `--prefix p0`, `src-v2` `--prefix p1`, `src-v3` `--prefix p2`): 0 dropped lines, sentences, or words (only library bookplates, signatures, and running heads flagged).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | — | 978 leaves fetched/prepped; 920 drafted (`p0007`–`p0015`, `p0018`–`p0343`, `p1007`–`p1289`, `p2007`–`p2308`) | Clean 500 ppi UIUC scans; 20 parts uploaded to Drive (`1URsdh7Fz37Ob9Mkfg1_Z3oIBaT8sPZSY`); cover cropped from colour `p0007`. |
| 2 | 2026-12-24 | Gemini Pro | 920/920 direct (`0` recitation blocks) | 37 batches complete. |
| 3 | 2026-12-24 | Gemini Flash + Pro judge | 920 verified; 15 edits; 10 judge spots (6 draft / 4 verified) | Clean second pass. |
| 4 | 2026-12-24 | — | 920 pages, 60 divisions (57 reading), 182,471 reading words | 25 crop-verified `[[corr]]` (7 printed Errata + 18 compositor typos); `worddiff` 0 dropped words across all 3 vols.; full `preflight.py` PASS (epubcheck 0/0/0, ODT OK); HTML preview visually verified. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | `preflight PASS: fall-of-the-nan-soung-lymburner v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, folios 2, quote-balance 15, accents 43, rare-forms 37, serial-commas 3, lowercase-after-stop 60 — tools@09e3267f1 2026-12-24` | — | First publication. |

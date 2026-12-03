# The Fashionable Friend: A Novel — Elizabeth Bonhote (1773)

IA: `bim_eighteenth-century_the-fashionable-friend-_bonhote-mrs-elizabeth_1773_1` (Vol. I, 191 leaves) and `bim_eighteenth-century_the-fashionable-friend-_bonhote-mrs-elizabeth_1773_2` (Vol. II, 192 leaves) (British Library / Gale ECCO Eighteenth-Century scans, 800 ppi; 383 leaves total).
Eligibility: re-checked 2026-12-03: complete 800 ppi BL Eighteenth-Century scans of both volumes (`_jp2.zip`, 0 deletes, 0 hidden); 1773 English epistolary novel by Elizabeth Bonhote (1744–1818; published anonymously); no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, OBP, CWW, or web search; no post-1914 non-POD print edition.

## Status
Stage reached: Published v1 | Next step: none.

## Page map
- **Vol. I (`p0000`–`p0190`, 191 leaves):** `p0000` title page · `p0001` blank verso (1932 Harvard stamp) · `p0002`–`p0007` Contents of the First Volume (Letters I–XXXI) · `p0008`–`p0189` body (printed pp. `[1]`–`182`, Letters I–XXXI, ending `END OF THE FIRST VOLUME.`) · `p0190` publisher ad (*The Rambles of Mr. Frankly*).
- **Vol. II (`p1000`–`p1191`, 192 leaves):** `p1000` title page · `p1001` blank verso (1932 Harvard stamp) · `p1002`–`p1006` Contents of the Second Volume (Letters XXXII–LVIII) · `p1007` blank verso · `p1008`–`p1185` body (printed pp. `[1]`–`178`, Letters XXXII–LVIII, ending `FINIS.`) · `p1186`–`p1191` publisher ads (Becket & De Hondt, 25 items).
Scan check: all 10 contact sheets and 42 full-size leaves checked 2026-12-03; problems: none (0 missing, 0 duplicated, 0 clipped, 0 illegible).

## Decisions
- 1773 typography: long `ſ` normalized to `s`; bottom-right catchwords, printer’s signatures (`VOL. I. B`, `B 2`, etc.), press figures, running heads, and drop-head titles above Letter I / Letter XXXII omitted.
- Blank versos `p0001`, `p1001`, `p1007` transcribed as `[[blank]]` to preserve contiguous leaf numbering.
- Vol. I Contents (`p0002`–`p0007`), Vol. II front matter & Contents (`p1000`–`p1007`), and publisher ads (`p0190`, `p1186`–`p1191`) kept in JSON only; Volumes I and II presented as Parts in the reading editions.
- Letters XXXIX (`p1072`) and XL (`p1073`) print `(Inclosed in the foregoing.)` between the letter heading and the correspondent line; explicit TOC titles set in `book.json` so all 58 letters display correspondent subtitles uniformly.
- 4×–12× magnified scan crops checked 14 spots: fixed duplicated catchword join `disadvantage.` → `disadvan-` on `p0102`, overturned judge medium-confidence `title:—` back to `title.—` on `p0144` (stray speck), standardized `p0000` `<sc>mdcclxxiii</sc>.` to match `p0190`/`p1000`, verified genuine `f` in `feat` (`p0082`) and `fame` (`p0118`), kept valid 1773 syncopated spellings `entring` (`p0164`) and `threatning` (`p1115`), and marked 7 unmistakable 1773 printer’s errors with `[[corr]]` (`p0034` `chearfuliy`, `p0144` `Mr,`, `p0154` `ar`, `p0159` `must must`, `p0181` `’cried`, `p1052` `me”`, `p1156` `will will`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-03 | Gemini Pro (`pro`) | 383/383 | 12 parallel batches; 0 recitation blocks, 0 fallback pages |
| Second pass | 2026-12-03 | Gemini Flash (`flash`) | 383/383 | 12 parallel batches; 10 corrections applied, 0 skipped, 0 `[[cont]]` changes |
| Blind judge | 2026-12-03 | Gemini Pro (`pro`) | 7 spots / 7 pp. | 5 verified, 2 draft; 12× crop overturned medium-confidence `p0144` `title:—` → `title.—` |
| Word diff & crops | 2026-12-03 | Gemini Pro (`pro`) | 383 | `worddiff.py` confirmed 0 dropped body lines; long-`ſ` sweep clean; 7 `[[corr]]` marks |
| Blind audit | 2026-12-03 | Gemini Pro (`pro`) | 6 (`--min-chars 450`) | `p0159`, `p0164`, `p1025`, `p1081`, `p1111`, `p1149`; `28/30` (93%) recall, 0 candidates, 0 real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-03 | `preflight PASS: fashionable-friend-bonhote v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, folios 1, contents 1 — tools@a4ed01d0 2026-12-03` | `28/30` (93%, 6 pp., 0 real errors) | First publication (45th novel; first 1770s novel; 61 reading divisions; HTML check fixed `p1045` Letter XXXVI subtitle period). |

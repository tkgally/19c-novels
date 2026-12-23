# The Staff Officer; or, The Soldier of Fortune: A Tale of Real Life — Oliver Moore (1831)

IA: `staffofficerorso01moor`, `staffofficerorso02moor`, `staffofficerorso03moor` (University of Illinois Urbana-Champaign; 1,020 prepared leaves across 3 volumes, 969 transcribed leaves).
Eligibility: re-checked 2026-12-23: original English novel published in 1831 (London: Printed for Cochrane and Pickersgill, 11, Waterloo Place, Pall Mall; printed by A. J. Valpy, Red Lion Court, Fleet Street; 3 vols., first edition). Complete 500 ppi UIUC scans on Internet Archive with `_jp2.zip` for all three volumes. Not in Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, Chawton House Novels Online, or Penn Online Books Page. Open Library and Google Search show only 1831–1833 editions and POD scan replicas (Kessinger, Forgotten Books, Palala Press), no post-1914 reset print edition or free digital reading text. Published before 1914 (Rule 5 met).

## Status
Stage reached: preflight PASS | Next step: publication by `@publisher`

## Page map
- **Vol. I** (`staffofficerorso01moor`, 330 leaves, `p0000`–`p0329`): `p0000`–`p0004` Delete/cover/bookplate/slip/IA sheet (skip) · `p0005` half-title (`front`, reading=false) · `p0006` publisher’s ads (`advertisements`, reading=false) · `p0007` title page (`titlepage`) · `p0008` title verso (printer imprint) · `p0009`–`p0319` body pp. [1]–311 (Chapters I–XXIX, `END OF VOL. I.` + colophon; p. 306 misnumbered 184 on `p0314`) · `p0320`–`p0329` endpapers/back cover/cards (skip).
- **Vol. II** (`staffofficerorso02moor`, 350 leaves, `p1000`–`p1349`): `p1000`–`p1004` Delete/cover/bookplate/slip/IA sheet (skip) · `p1005`–`p1008` half-title/ads/title page/verso (`front`, reading=false) · `p1009`–`p1249`, `p1252`–`p1271`, `p1274`–`p1340` body pp. [1]–328 (Chapters I–XXXVII, `END OF VOL. II.` + colophon; skipping blurry hand-turning Delete pairs `p1250`–`p1251` and `p1272`–`p1273`) · `p1341`–`p1349` endpapers/back cover/cards (skip).
- **Vol. III** (`staffofficerorso03moor`, 340 leaves, `p2000`–`p2339`): `p2000`–`p2004` Delete/cover/bookplate/slip/IA sheet (skip) · `p2005`–`p2008` half-title/ads/title page/verso (`front`, reading=false) · `p2009`–`p2057`, `p2060`–`p2091`, `p2094`–`p2330` body pp. [1]–318 (Chapters I–XXVII, `THE END.` + colophon; skipping blurry hand-turning Delete pairs `p2058`–`p2059` and `p2092`–`p2093`) · `p2331`–`p2339` endpapers/back cover/cards (skip).
- Scan check: all 26 contact sheets, 23 full-size leaves (including all 4 internal Delete transitions), and pixel-extent/file-size scan checked 2026-12-23; problems: none.

## Decisions
- Blind-stamped black leather cover (`p0001`) has no readable title; using Volume I’s title page (`p0007`) for `images/cover.jpg` (carousel `--kind title`).
- Cropped the inline musical staff woodcut on `p1173` (`images/p1173-1.jpg`, listed in `ornaments`).
- Combined all three volumes into a single digital volume with Volumes I, II, and III as `part` divisions (`parts` in `book.json` before `p0009`, `p1009`, `p2009`), keeping each volume’s own chapter numbering underneath, and keeping Vol. I half-title/ads and Vols. II–III front matter in JSON only (`reading: false`).
- `keep_hyphens`: `p0084` (`ill-will`), `p0160` (`Barrack-street`), `p1156` (`quarter-mistress`), `p2142` (`head-bound`), `p2221` (`fore-castle`).
- `[[corr]]` (6 scan-verified printer’s errors): `p1017` (`[[corr !|!”]]`), `p1058` (`[[corr ccrtainty|certainty]]`), `p1088` (`[[corr brútal|brutal]]`), `p1182` (`[[corr murmùrs|murmurs]]`), `p1207` (`[[corr tó|to]]`), `p2148` (`[[corr !!!|!!!”]]`).
- `worddiff.py`: Vol. I `djvu=61753 ours=59628 flagged=25`, Vol. II `djvu=63021 ours=60757 flagged=22`, Vol. III `djvu=61730 ours=59611 flagged=18` (~179,996 words; all 65 flags are running heads, signatures, and library bookplates; 0 dropped lines).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-23 | Gemini Pro | 969 | 969/969 direct Pro pages across 4 waves (39 batches), 0 recitation blocks, 0 fallback pages; normalized (477 files) |
| Verify | 2026-12-23 | Gemini Flash | 969 | 969/969 pages across 3 waves (28 batches), 44 corrections applied (32 markup, 9 words, 3 punct), 0 skipped; 4 `[[cont]]` + unjudged markup edits scan-checked (9 false Flash edits reverted/fixed) |
| Blind judge | 2026-12-23 | Gemini Pro | 12 | 12 spots on 12 pages (`verified`: 8, `draft`: 4); all 6 `judge/report.txt` items scan-checked |
| Spot-checks & preflight | 2026-12-23 | Main session | 969 | Scan-crop verified all `rare-forms`, `accents`, `quote-balance`, `folios`, `compile` warnings; 6 `[[corr]]` applied, 5 `keep_hyphens`, 3 mid/post-verse `[[cont]]` removed; `worddiff.py` 0 dropped lines; HTML preview checked (`01.html`, `03.html`, `51.html`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | `preflight PASS: staff-officer-moore v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, folios 4, quote-balance 5, verse-joins 1, accents 5, misprints 5, rare-forms 5, serial-commas 3, lowercase-after-stop 3 — tools@5b5e7356a 2026-12-23` | — | First publication; epubcheck 0/0/0, ODT OK |

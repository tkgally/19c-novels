# Bath: A Satirical Novel, with Portraits — Thomas Brown, the Elder [pseud.] (1818)

IA: `bathsatiricalnov01brow` (Vol. I, 242 leaves), `bathsatiricalnov02brow` (Vol. II, 246 leaves), `bathsatiricalnov03brow` (Vol. III, 228 leaves); University of Illinois Urbana-Champaign; 716 leaves total (666 transcribed).
Eligibility: re-checked 2026-12-23: Rule 1: complete 500 ppi UIUC scans of all 3 volumes with `_jp2.zip` and zero pagination gaps (Vol. I pp. [1]–220 with 2 duplicate retake Delete leaves `p0078`–`p0079`; Vol. II pp. [1]–228; Vol. III pp. [1]–209 + 1 ad leaf). Rule 2: original English satirical novel published in London in May 1818 (pseudonymous; “Thomas Brown, the Elder”). Rule 3: no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Penn Online Books Page, Chawton House, or web search. Rule 4: no post-1914 trade or scholarly print edition (only 1818 editions and modern POD scan replicas). Rule 5: published before 1914.

## Status
Stage reached: Preflight PASS, HTML preview visually verified | Next step: Publish (`@publisher`)

## Page map
- **Volume I (`bathsatiricalnov01brow`, `p0000`–`p0241`):** `p0000` delete · `p0001` plain front cover · `p0002`–`p0006` bookplate/endpapers · `p0007` Vol. I title page · `p0008` verso/imprint · `p0009` Advertisement (authorial note on Lord/Lady P—— vs. Lord/Lady Mona) · `p0010` blank · `p0011`–`p0077` pp. [1]–67 · `p0078`–`p0079` Delete duplicate retakes of pp. 66–67 (skipped, in `hidden_leaves`) · `p0080`–`p0232` pp. 68–220 (`END OF VOL. I.`) · `p0233`–`p0241` endpapers/cover/cards.
- **Volume II (`bathsatiricalnov02brow`, `p1000`–`p1245`):** `p1000`–`p1006` delete/cover/bookplate/endpapers · `p1007` Vol. II title page · `p1008` verso/imprint · `p1009`–`p1236` pp. [1]–228 (`END OF VOL. II.`) · `p1237`–`p1245` endpapers/cover/cards.
- **Volume III (`bathsatiricalnov03brow`, `p2000`–`p2227`):** `p2000`–`p2006` delete/cover/bookplate/endpapers · `p2007` Vol. III title page · `p2008` verso/imprint · `p2009`–`p2217` pp. [1]–209 (`THE END.`) · `p2218` publisher’s advertisement (*Brighton, or the Steyne*) · `p2219`–`p2227` endpapers/cover/cards.
Scan check: all 18 contact sheets and 10 full-size leaves (including slightly motion-blurred `p0165`, `p2050`, `p2051` and tight-margin `p1099`) inspected 2026-12-23; all text completely legible; 0 missing or clipped pages. Drive cache uploaded to subfolder `bath-satirical-novel-brown` (`1A7aQ-LUWJvY2oiDg6L3fq8YySS1Y4itl`, 16 zip parts).

## Decisions
- Combined all 3 volumes into one digital volume with `Volume I`, `Volume II`, and `Volume III` as `part` divisions; Vols. II–III title pages/versos and Vol. III back ad kept in JSON only (`reading: false`); Vol. I `Advertisement` (`p0009`) included in reading editions as `preface`.
- Preserved Volume I’s printed chapter numbering (`Chapter I`, `Chapter II`, `Chapter IV` at p. 53, `Chapter IV` at p. 191) and noted it in `notes_on_text`.
- No illustrations in the novel; `images/cover.jpg` cropped from full-colour Vol. I title page (`p0007`) and visually verified.
- `keep_hyphens`: `["p0118", "p1064", "p1130"]` (`fire-side`, `rustic-like`, `low-spirited`).
- 12 scan-verified printer’s errors marked with `[[corr printed|corrected]]`: `p0039` (`either.`→`either`), `p0107` (`ehanged`→`changed`), `p0118` (`life`→`life.`), `p0155` (`achievments`→`achievements`), `p0158` (`confering`→`conferring`), `p0186` (`on.`→`on`), `p0195` (`Hymen.`→`Hymen`), `p0216` (`and.`→`and`), `p1020` (`pub-|ic`→`public`), `p1038` (doubled `of` across page break), `p1082` (`cam-|aign.`→`campaign.`), `p1151` (`that?`→`that?”`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-23 | Gemini Pro (20 batches) | 666/666 | 0 recitation blocks, 0 fallback pages; normalized (`289` files) |
| Verify | 2026-12-23 | Gemini Flash (20 batches + 4-page fixup) | 666/666 | 35 corrections applied (18 markup, 10 punct, 7 words), 0 skipped; 17 unjudged markup + 1 `[[cont]]` checked on crops (2 fixed: `p0132`, `p1201`) |
| Blind Judge | 2026-12-23 | Gemini Pro | 16 (17 spots) | 13 verified, 4 draft; `judge/report.txt` scan-checked (2 fixed: `p1131`, `p2125`) |
| Spot crops & worddiff | 2026-12-23 | Main session | 3 vols. | `worddiff.py`: Vol. I `djvu=27766 ours=26966 flagged=1`, Vol. II `djvu=28787 ours=27864 flagged=4`, Vol. III `djvu=25989 ours=25277 flagged=6` (~80,107 words total; all 11 flags bookplate/stamp/signature/OCR noise; 0 dropped lines). 30+ observe-list crops checked: 12 `[[corr]]`, 6 mid-page `[[cont]]` removed, `p1050` broken comma + `p1131` accent fixed, 3 blurred leaves (`p0165`, `p2050`, `p2051`) verified word-for-word. |
| HTML visual check | 2026-12-23 | Headless Chrome | 4 pages | Built with `build_site.build_book`; inspected `index.html`, `01.html` (Title Page), `02.html` (Advertisement), and `04.html` (Vol. I Ch. I) screenshots — clean typography, 3-volume TOC, cover image, and controls. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | `preflight PASS: bath-satirical-novel-brown v1 — 0 to fix, 0 waived; to look at: hyphen-joins 18, folios 2, quote-balance 6, verse-joins 6, accents 9, misprints 1, rare-forms 12, lowercase-after-stop 16 — tools@246f311cc 2026-12-23` | — | First publication (epubcheck 0/0/0, ODT OK). |

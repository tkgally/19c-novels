# Narka: A Novel — Kathleen O’Meara (1888)

IA: `narkanovel01omea` (Vol. I; University of Illinois Urbana-Champaign; 326 leaves) and `narkanovel02omea` (Vol. II; University of Illinois Urbana-Champaign; 330 leaves); 656 leaves total.
Eligibility: re-checked 2026-12-22: complete 500 ppi UIUC scans of both volumes on IA with `_jp2.zip`; original English novel published in 1888 (London: Richard Bentley and Son, 2 vols.; US 1-vol. edition 1887 as *Narka, the Nihilist*; author Kathleen O’Meara, 1839–1888); no free digital reading edition elsewhere; no post-1914 print edition; pre-1914 rule met.

## Status
Stage reached: Stage 4 complete (`preflight.py PASS`, `worddiff.py` clean for both volumes, rendered HTML visually verified) | Next step: publication by coordinator (`publish.py`, `carousel.py`, `metrics.md`, `sessions.md`).

## Page map
Volume I (`narkanovel01omea`, offset 0, `p0000`–`p0325`):
- `p0000` blank/target (Delete) · `p0001` front cover (plain dark library binding, untitled) · `p0002`–`p0003` library bookplate and due slip · `p0004` blank flyleaf
- `p0005` title page (`NARKA. / A Novel. / BY KATHLEEN O’MEARA ... IN TWO VOLUMES. / VOL. I. / LONDON: RICHARD BENTLEY AND SON ... 1888.`) · `p0006` title verso (IA digitization stamp)
- `p0007`–`p0008` Contents of Vol. I (Chapters I–XXI, pp. 1–290; `p0008` numbered `iv`)
- `p0009`–`p0316` text of Volume I, pp. 1–308 (continuous, 0 gaps; Chapters I–XXI; ends `END OF VOL. I.` and printer’s imprint `BILLING AND SONS, PRINTERS, GUILDFORD. G., C. & Co.` on `p0316`)
- `p0317`–`p0319` blank endpapers · `p0320` back cover · `p0321`–`p0325` target/colour/white cards

Volume II (`narkanovel02omea`, offset 1000, `p1000`–`p1329`):
- `p1000` blank/target (Delete) · `p1001` front cover (plain dark library binding, untitled) · `p1002`–`p1003` library bookplate and due slip · `p1004` blank flyleaf
- `p1005` title page (`NARKA. / A Novel. ... IN TWO VOLUMES. / VOL. II. ... 1888.`) · `p1006` title verso (IA digitization stamp)
- `p1007`–`p1008` Contents of Vol. II (Chapters I–XXIII, pp. 1–306; `p1008` numbered `iv`)
- `p1009`–`p1317` text of Volume II, pp. 1–309 (continuous, 0 gaps; Chapters I–XXIII; ends `THE END.` and printer’s imprint `BILLING AND SONS, PRINTERS, GUILDFORD G., C. & Co.` on `p1317`)
- `p1318` blank verso · `p1319`–`p1320` publisher’s advertisements (`THE TEMPLE BAR MAGAZINE.`) · `p1321`–`p1323` blank endpapers · `p1324` back cover · `p1325`–`p1329` target/colour/white cards

Scan check: all 17 contact sheets, 14 full-size leaves (`p0005`, `p0007`, `p0008`, `p0009`, `p0100`, `p0200`, `p0316`, `p1005`, `p1007`, `p1008`, `p1009`, `p1100`, `p1200`, `p1317`), and a pixel-height/extent scan across all 656 prepared leaves checked 2026-12-22; problems: none (uniform 1800 px height, 0 missing/duplicated/torn/clipped pages, continuous printed folios in both volumes).

Transcription ranges: `p0005`–`p0316` (312 leaves in Vol. I) and `p1005`–`p1320` (316 leaves in Vol. II) = 628 leaves total.

## Decisions
- `images/cover.jpg` cropped from Volume I’s title page (`p0005`), as the library-rebound front cover (`p0001`) has no title.
- Publisher’s device on `p0005` cropped as `images/p0005-1.jpg` (ornament); repeating printer’s stock chapter head-pieces and tail-pieces omitted from the reading editions (noted in `omitted_from_reading`).
- Chapter openings use a decorative drop initial followed by full capitals (e.g. `IT`, `THE`, `NARKA`), transcribed in full capitals rather than small caps.
- Single quotation marks (`‘…’`) preserved as printed.
- Two volumes combined into one digital volume with `Volume I` and `Volume II` parts via `book.json` `parts`, preserving each volume’s own chapter numbering underneath; Volume II title page and printed contents marked `"reading": false`.
- `keep_hyphens`: `["p0272", "p1049", "p1111"]` (`all-sufficing`, `horny-handed`, `hurry-scurry`).
- Drop-head titles `NARKA.` above `# Chapter I.` on `p0009` and `p1009` omitted.
- Volume I Chapter VII prints `THE LEGACY.` on `p0109` (whereas printed Contents on `p0007` lists `VII. IVAN’S MESSAGE 101`); preserved as printed and noted in `notes_on_text`.
- 5 printer’s errors marked with `[[corr]]` after scan verification: `p0104` (`that,|that,’`), `p0127` (`books,|books.`), `p0135` (`anything.|anything,`), `p0155` (`bride.|bride.’`), `p1023` (`mania,|mania,’`).
- Reverted 18 unjudged Flash markup/`[[cont]]` edits + `p1005` image tag after verifying all 19 against the scans (all 5 `[[cont]]` removals were flush-left continuations; all 13 inline italic/small-cap edits contradicted the scans).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-22 | Gemini Pro (`gemini-4-neon-medium`) | 86 | 3 batches before fast-bail on recitation blocks |
| Draft (fallback) | 2026-12-22 | Tesseract (`OMP_THREAD_LIMIT=1`) + Gemini Pro (`gemini-4-neon-medium`) JSONL | 542 | 12 batches (`fb-01`–`fb-12`), 0 skipped patches, 628/628 complete |
| Second pass | 2026-12-22 | Gemini Flash (`gemini-3.8-flash-tiered`) | 628 | 16 batches (5-page groups), 40 corrections applied, 0 skipped |
| Blind judge | 2026-12-22 | Gemini Pro (`gemini-4-neon-medium`) | 17 (17 spots) | 11 draft / 6 verified; all 14 report items + 18 unjudged Flash edits verified on scans |
| Completeness (`worddiff.py`) | 2026-12-22 | local | 628 | Vol. I: djvu 52,088 vs ours 50,820 (0 dropped lines); Vol. II: djvu 52,144 vs ours 50,917 (0 dropped lines); ~101,645 total words |
| Visual HTML check | 2026-12-22 | headless Chrome | 4 views | `index.html`, `01.html` (Title Page), `03.html` (Vol. I Ch. I), `25.html` (Vol. II Ch. I) verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-22 | `preflight PASS: narka-omeara v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, folios 1, contents 1, accents 7, rare-forms 1, serial-commas 4, missing-stop 6, lowercase-after-stop 1 — tools@bc4b40794 2026-12-22` | — | Ready for publication |

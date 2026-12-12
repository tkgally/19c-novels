# Mariamne; or, Irish Anecdotes: A Novel — Anonymous (1794)

IA: `bim_eighteenth-century_mariamne-or-irish-anec_author-of-ashton-priory_1794_1` (Vol. I, 140 leaves, 800 ppi) + `bim_eighteenth-century_mariamne-or-irish-anec_author-of-ashton-priory_1794_2` (Vol. II, 126 leaves, 800 ppi) = 266 leaves total (Internet Archive / Eighteenth Century Collections microfilm of Harvard College Library copy `19463.32.12`).
Eligibility: checked 2026-12-11 (`data/queue.json`): original English novel published anonymously (“By the Author of Ashton Priory, Benedicta, Powis Castle, &c.”) in 1794 (Dublin: Vol. I printed by B. Smith, No. 38. Mary-Street; Vol. II printed by P. Wogan, P. Byrne, and B. Smith; 2 vols., ESTC N34819); complete readable 800 ppi `_jp2.zip` scans for both volumes; not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, A Celebration of Women Writers, or The Online Books Page; no post-1914 non-POD print edition; published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 2 (Pro draft 263/263 complete, 0 blocks, normalized) | Next step: Stage 3 Flash verify + blind Pro judge # complete, Stage 2 in progress | Next step: complete Pro drafting batches, normalize, and run Flash verification.

## Page map
- **Volume I (`p0000`–`p0139`, 140 leaves, `hidden_leaves: []`):**
  - `p0000` Title page (`MARIAMNE; / OR, / IRISH ANECDOTES. / A NOVEL. / IN TWO VOLUMES. / BY THE AUTHOR OF / ASHTON PRIORY, BENEDICTA, POWIS CASTLE, &c. / VOL. I. / DUBLIN: / PRINTED BY B. SMITH, No. 38. / MARY-STREET. / M DCC XCIV.`, printed `[1]`)
  - `p0001` Blank verso with Harvard College Library gift stamp (`Sep 20, 1929`, `19463.32.12`) — skipped
  - `p0002` Drop-head title (`MARIAMNE; / OR, / IRISH ANECDOTES.`) + `CHAP. I.` (unnumbered p. `[3]`, sig. `A 2`)
  - `p0003`–`p0138` Printed pp. `4`–`139` (`printed_page = leaf_num + 1`), 16 chapters total (printed headings: `I` `p0002`, `II` `p0008`, `III` `p0015`, `IV` `p0020`, `V` `p0031`, misnumbered `IV` `p0041` [6th], `VII` `p0050`, `VIII` `p0055`, repeated `VIII` `p0063` [9th], `IX` `p0074` [10th], `XI` `p0084`, `XII` `p0092`, `XIII` `p0105`, `XIV` `p0120`, `XV` `p0125`, `XVI` `p0131`), ending `p0138` p. `139` `END OF VOL. I.`
  - `p0139` Blank verso (show-through only) — skipped
- **Volume II (`p1000`–`p1125`, 126 leaves, `hidden_leaves: []`):**
  - `p1000` Title page (`MARIAMNE; / OR, / IRISH ANECDOTES. / A NOVEL. / IN TWO VOLUMES. / BY THE AUTHOR OF / ASHTON PRIORY, BENEDICTA, POWIS CASTLE, &c. / VOL. II. / DUBLIN: / PRINTED BY P. WOGAN, P. BYRNE, / AND B. SMITH. / 1794.`, printed `[1]`, JSON only)
  - `p1001` Blank verso — skipped
  - `p1002` Drop-head title (`MARIAMNE; / OR, / IRISH ANECDOTES.`) + `CHAP. I.` (unnumbered p. `[3]`, sig. `A 2`)
  - `p1003`–`p1125` Printed pp. `4`–`126` (`printed_page = leaf_num - 999`; note `p1051` prints folio `2` with dropped `5` for `52`, and `_scandata.xml` omits `<pageNumber>` tags on leaves `123`–`125` though printed `124`–`126` are intact), 11 chapters numbered cleanly `I`–`XI` (`p1002`, `p1021`, `p1030`, `p1041`, `p1054`, `p1064`, `p1076`, `p1084`, `p1090`, `p1101`, `p1118`), ending `p1125` p. `126` `FINIS.`
- **Transcribe range**: `0,2-138,1000,1002-1125` (263 pages; skipping blank/stamped versos `p0001`, `p0139`, `p1001`).

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), PIL paper-interior pixel-extent / ink-height / margin scan across all 266 leaves, both `_scandata.xml` files (`hidden_leaves: []`, 0 deleted leaves), and 28 full-size leaves (`p0000`, `p0001`, `p0002`, `p0012`, `p0015`, `p0016`, `p0018`, `p0020`, `p0028`, `p0041`, `p0055`, `p0063`, `p0074`, `p0084`, `p0092`, `p0110`, `p0124`, `p0138`, `p0139`, `p1000`, `p1001`, `p1002`, `p1006`, `p1018`, `p1042`, `p1051`, `p1083`, `p1125`) checked 2026-12-12; problems: none (zero missing, duplicated, clipped, torn, or obscured leaves; even darkest verso show-through frames are fully legible at full size; generous margins throughout).

## Decisions
- Combined both volumes into a single digital edition (`Volume I` before `p0002`, `Volume II` before `p1002`); Vol. I title page (`p0000`) opens the reading editions, while Vol. II title page (`p1000`) is preserved in JSON only (`reading: false`).
- Cropped `images/cover.jpg` (`530×1000`, 92 KB, greyscale) cleanly from full-resolution Vol. I title page (`p0000`, box `0.076,0.048,0.882,0.932`), excluding the black microfilm frame border and gutter shadow. No woodcut ornaments, headpieces, tailpieces, or illustrations occur in either volume.
- Long `ſ` normalized to `s`; bottom-right catchwords and signatures omitted; left-margin running opening quotation marks on embedded letters (single `‘`, e.g., `p1005`–`p1007`, `p1056`–`p1057`) and verse (`“`, e.g., `p0084`) to be cleaned via `tools/running_quotes.py`.
- Printed Vol. I chapter misnumberings (`CHAP. IV.` on `p0041`, repeated `CHAP. VIII.` on `p0063`, `CHAP. IX.` on `p0074`) kept as printed and noted in `notes_on_text`.
- Note for Stage 4: refine `summary`, `subjects`, and `notes_on_text` (including `[[corr]]` count/examples and any `keep_hyphens`) after full transcription and crop verification.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, inspect, Drive cache, cover crop, initial metadata) | 2026-12-12 | — | 266 leaves (`0-139,1000-1125`; 263 to transcribe) | 100% scan PASS; `images/cover.jpg` (`530×1000`) cropped & visually verified; initial `book.json` and `log.md` written |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

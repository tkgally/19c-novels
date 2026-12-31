# Frederic & Caroline, or the Fitzmorris Family: A Novel — Mrs. E. M. Foster (1800)

IA: `bim_eighteenth-century_frederic-caroline-or-_foster-e-m_1800_1` (Vol. I, 263 leaves, `hidden_leaves: []`) and `bim_eighteenth-century_frederic-caroline-or-_foster-e-m_1800_2` (Vol. II, 301 leaves, `hidden_leaves: []`), Internet Archive (British Library copy, 4 DE 58 date stamps).
Eligibility: re-checked 2026-12-31: English novel in two volumes by Mrs. E. M. Foster (Minerva-Press, William Lane, 1800). No free digital reading edition on Project Gutenberg, Standard Ebooks, Faded Page, Penn Online Books Page, or English Wikisource; no post-1914 print edition (only 2018 Gale ECCO Print Editions POD facsimile). `check_duplicate.py --ia` PASS (0 matches ≥ 10.0% across 411 published novels; highest: `lifes-promise-to-pay-conway`: 0.01% (4/69186 shared 8-word sequences)).

## Status
Stage reached: Ready to publish (`preflight PASS`) | Next step: `@publisher` runs `tools/publish.py` and `tools/carousel.py`.

## Page map
- Volume I (263 leaves, offset 0):
  - `p0000` half-title · `p0001` blank verso
  - `p0002` title page (Vol. I; cropped as `images/cover.jpg`, 543×1000, 85 KB) · `p0003` blank verso
  - `p0004` dedication (`TO HER ROYAL HIGHNESS THE PRINCESS OF WALES.`, signed `E. M. F.`) · `p0005` blank verso
  - `p0006`–`p0261` pp. 1–256 (`p0006` Chap. I; `p0261` p. 256 ends `END OF VOL. I.` + colophon `LANE, MINERVA PRESS, LEADENHALL-STREET.`)
  - `p0262` trailing black blank frame
- Volume II (301 leaves, offset 1000):
  - `p1000` half-title · `p1001` blank verso
  - `p1002` title page (Vol. II) · `p1003` blank verso
  - `p1004`–`p1299` pp. 1–296 (`p1004` Chap. I; `p1296` p. 293 `THE CONCLUSION.`; `p1299` p. 296 ends `FINIS.` + colophon `LANE, MINERVA PRESS, LEADENHALL-STREET.`)
  - `p1300` trailing black blank frame

Scan check: all 15 contact sheets (7 Vol. I + 8 Vol. II) and 12 full-size leaves (`p0000`, `p0002`, `p0004`, `p0006`, `p0130`, `p0261`, `p0262`, `p1002`, `p1004`, `p1150`, `p1296`, `p1299`) plus pixel-dimension scan across all 564 leaves (`w=[1014,1101], h=[1800,1800]`, 0 width outliers) checked 2026-12-31. Problems: none; Vol. I and Vol. II are complete, crisp, and in correct order.

## Decisions
- Pre-1800 typography: long `ſ` → `s`; omit bottom-right catchwords, running titles (`FITZMORRIS.`), and printer’s signatures.
- 7 blank leaves (`p0001`, `p0003`, `p0005`, `p0262`, `p1001`, `p1003`, `p1300`) written as `[[page ?]]\n\n[[blank]]`.
- Vol. II downloaded via 4 byte-range chunks after initial single-stream timeout; MD5 verified (`cf4b9e35674f0a95a61b1586a69933cb`, 872,554,210 bytes).
- Note on printed numbering: Volume II prints `CHAP. VI.` twice (`p1200` and `p1244`), followed by `CHAP. VII.` (`p1275`); kept as printed.
- Stage 4 verified fixes (checked on scans / magnified crops):
  - Removed Vol. I drop-head title `FITZMORRIS.` (`p0006`) to match `p1004`.
  - Italicized `The` in `p0110` heading (`## <i>The Memoirs…</i>`).
  - Kept verified `[[cont]]` changes (`p0063` added, `p0213` removed) and `p0106` `## <i>The Letter.</i>`.
  - Fixed 3 long-`ſ` misreads confirmed on magnified crops: `p0196` `fake`→`sake`, `p1114` `fee`→`see`, `p1203` `neceffary`→`necessary`.
  - Removed 3 ink specks transcribed as periods: `p0181` `period,.`→`period,`, `p1007` `I. feel`→`I feel`, `p1099` `discharged. the`→`discharged the`.
  - Marked 8 `[[corr]]` edits: `p0128` `[[corr ever.|ever,]]`, `p0148` `[[corr apartmest|apartment]]`, `p0175` `[[corr how.|how]]`, `p1098` `[[corr interviw|interview]]`, `p1102` `[[corr c n u ed|confused]]` (faint/dropped type), `p1111` `[[corr pravity|depravity]]` (`p1110` catchword `depravity` dropped at top of `p1111`), `p1121` `[[corr evere|severe]]`, `p1177` `[[corr f--|fit]]` (ink blot).
- Confirmed printed rare/dialect forms left unmarked: `p0054` `farewels`, `p0148` `privileg’d`, `p1052` `fight`, `p1085` `foul`, `p1092` `fat`, `p1148` `weil`, `p1187` `fort`, `p0206` `sly`, `p0245` `fitting`, `p0109` `relies`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-31 | — | 564 leaves | Both vols fetched, prepped, contact-sheet inspected, Drive cached (`1nUAA3cBnkf0fpIJrP1Q9ytHqX-EijRVO`), cover cropped |
| Draft | 2026-12-31 | Gemini Pro | 557 + 7 blanks | 23 batches, 0 recitation blocks, `check-draft` 564/564, 247 normalized |
| Verify | 2026-12-31 | Gemini Flash | 564 | 23 batches, 34 corrections applied, 0 skipped, 0 length outliers |
| Judge | 2026-12-31 | Gemini Pro | 30 | 17 draft / 13 verified (23 high, 7 medium); `report.txt` inspected on scans |
| Stage 4 QA | 2026-12-31 | main | 564 | `worddiff.py` on both vols (0 dropped lines), `f↔s` rare-word sweep, magnified crops, `[[corr]]` (8), `preflight.py` `PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-31 | `preflight PASS: frederic-and-caroline-foster v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, folios 1, quote-balance 81, verse-joins 1, accents 2, rare-forms 3, catchwords 3 — tools@0fbf42478 2026-12-31` | — | Ready to publish |

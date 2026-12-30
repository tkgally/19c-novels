# The History of Sophia Shakespear — Anonymous (1753)

IA: `bim_eighteenth-century_the-history-of-sophia-sh_1753` (Internet Archive, British Museum copy `12612.ccc.20.`, 800 ppi microfilm; 205 leaves).
Eligibility: checked 2026-12-16 — original English novel published in 1753 (London: W. Reeve, H. Slater, and at the Printing-Office, in Hind-Court, Fleet-Street). Complete 800 ppi scan with `_jp2.zip` (205 leaves, zero `Delete` leaves).

## Status
Stage reached: Stage 4 complete (preflight PASS, 0 waivers, ready to publish) | Next step: Stage 5 (`publish.py`, `carousel.py`, deploy).

## Page map
- `p0000`–`p0001` Rowley’s Circulating Library, Edmonton bookplate (duplicate capture of front pastedown)
- `p0002` blank front flyleaf · `p0003` verso with British Museum shelfmark `12612.ccc.20.`
- `p0004` half-title (`THE HISTORY OF Sophia Shakespear. [Price 2s. 6d. sew’d, 3s. bound.]`) · `p0005` blank verso
- `p0006` title page (`THE HISTORY OF Sophia Shakespear. … ANONYMOUS. … LONDON: … M.DCC.LIII.`) · `p0007` blank verso
- `p0008`–`p0013` Preface, printed pp. `[vii]`–`xii`
- `p0014`–`p0019` The Contents (Book I Chap. I–IX on `p0014`–`p0016`; Book II Chap. I–XV on `p0017`–`p0019`)
- `p0020`–`p0103` Book I, printed pp. `[17]`–`100` (Chap. I–IX; ends `The End of the FIRST BOOK.`; formula `leaf - 3 = printed page`)
- `p0104`–`p0203` Book II, printed pp. `[101]`–`200` (Chap. I–XV; ends `F I N I S.` with British Museum stamp; formula `leaf - 3 = printed page`)
- `p0204` blank rear flyleaf

Transcribed leaf range: `p0004`–`p0203` (200 leaves: half-title, title page, 2 blank versos, 6 pp. Preface, 6 pp. Contents, 184 pp. body text).
Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), 16 full-size leaves, and full-volume ink bounding-box height/width check completed 2026-12-16; problems: none (zero missing leaves, zero duplicate text leaves, zero clipped/torn corners; mild ink bleed-through on Preface pp. ix–xi remains fully legible).

## Decisions
- No outer cover in scan (only circulating-library pastedown); title page (`p0006`) cropped for `images/cover.jpg` (544×1000 px).
- No woodcut ornaments or illustrations in the volume (only printer’s horizontal rules).
- Long `ſ` → `s`; bottom-right catchwords, running heads, drop-head running titles above Book I/II `CHAP. I.`, and printer’s signatures omitted.
- Running marginal quotation marks (`“`) on inset narratives (Cordelio’s and Nicander’s histories) kept at paragraph starts; running marginal `“` omitted inside `p0187` `<verse>` couplet.
- Single-volume novel divided into Book I (`p0020`) and Book II (`p0104`) via `parts` in `book.json` (`# Book II.` removed from `p0104.txt` to avoid duplicate part heading).
- `keep_hyphens: ["p0136"]` preserves `else-where` (printed hyphenated elsewhere in the volume).
- Drop-cap openings standardized to full capitals (`THO’`, `CHAP.`, `WE`, `MY`, `CErtainly`) per scan.
- Unjudged Flash inline-markup edits verified on scans: reverted bogus italic splits on `p0041`, `p0045`, `p0053`, `p0054`, `p0078`, `p0161`, `p0163` (also `seing`→`seeing`), `p0172`, `p0175`; kept verified edits on `p0054` (`Gomez`), `p0086` (`Lettice?`), `p0108` (`Gondola`), `p0120` (new paragraph); fixed skipped 2-em dash on `p0169`.
- Nine unmistakable 1753 compositor errors verified on scans and marked `[[corr printed|corrected]]`: `p0053` `Tine`→`Time`, `p0165` `Fyes`→`Eyes`, `p0177` `Stroy.`→`Story.`, `p0187` `fixt.`→`fixt`, `p0190` `all.`→`all`, `p0191` `when`→`went`, `was.`→`was`, `easiiy`→`easily`, `p0197` `stay’d.`→`stay’d`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Scan inspection | 2026-12-16 | Gemini | 205 (6 sheets + 16 full leaves + bbox scan) | Complete collation verified; `p0004`–`p0203` (200 leaves) to transcribe |
| Draft | 2026-12-16 | Gemini Pro | 200 (200 direct, 0 fallback) | 8 batches; 0 recitation blocks |
| Verify (2nd pass) | 2026-12-16 | Gemini Flash | 200 | 53 edits (1 skipped on `p0169`) |
| Blind judge | 2026-12-16 | Gemini Pro | 29 spots on 19 pp. | 4 draft / 25 verified; 8 items in `report.txt` |
| Stage 4 verification | 2026-12-16 | Gemini | 200 | All judge/Flash/preflight items checked on scans; 9 `[[corr]]`; long-`ſ` `f↔s` sweep (0 errors); `worddiff.py` (0 dropped lines); HTML preview verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: sophia-shakespear-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, quote-balance 3, contents 2, rare-forms 3, serial-commas 1, lowercase-after-stop 1 — tools@13133fab8 2026-12-16` | — | Ready to publish (30,242 words, 28 reading divisions, 9 `[[corr]]`) |
| 2 | 2026-12-30 | `preflight PASS: sophia-shakespear-anon v2 — 0 to fix, 0 waived; to look at: hyphen-joins 2, quote-balance 3, contents 2, rare-forms 6, serial-commas 1, lowercase-after-stop 1 — tools@03b611418 2026-12-30` | audit-028 | Italicized ‘Louisa,’ on p. 186 (p0189) to match scan. |

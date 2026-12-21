# Isabella Gray — Anonymous (“By a Lady”) (1858)

IA: `isabellagraynove00phil` (The Library of Congress; 284 leaves, 400 ppi).
Eligibility: re-checked 2026-12-21: original English novel published anonymously (“By a Lady”) in 1858 (Philadelphia: Charles Desilver; Chicago: W. B. Keen). Not on Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, A Celebration of Women Writers, or Penn Online Books Page; no post-1914 print edition found. Complete 400 ppi Library of Congress scan with `_jp2.zip`.

## Status
Stage reached: Stage 4 PASS (`preflight.txt` written; ready for Stage 5 publication) | Next step: Stage 5 (`publish.py`, `carousel.py add isabella-gray-anon --kind title`).

## Page map
- `p0000` colour card (`hidden_leaves`: 0)
- `p0001` front cover (plain black Library of Congress rebinding with barcode; no title)
- `p0002`–`p0003` Library of Congress patterned endpapers
- `p0004` blank flyleaf
- `p0005` title page (“ISABELLA GRAY. / A NOVEL. / BY A LADY. … 1858.”; used as `images/cover.jpg`)
- `p0006` copyright & printer’s imprint (Crissy & Markley, Philadelphia)
- `p0007` Preface (“THE AUTHORESS.”)
- `p0008` blank verso
- `p0009` Contents (Chapters 1–18, pp. 1–238; JSON only)
- `p0010` blank verso
- `p0011`–`p0262` novel text, pp. 1–252 (18 chapters, continuous pagination, `pN = leaf - 10`):
  - Ch. I (`p0011`, p. 1) · Ch. II (`p0017`, p. 7) · Ch. III (`p0027`, p. 17) · Ch. IV (`p0052`, p. 42) · Ch. V (`p0065`, p. 55) · Ch. VI (`p0074`, p. 64) · Ch. VII (`p0090`, p. 80) · Ch. VIII (`p0101`, p. 91) · Ch. IX (`p0118`, p. 108) · Ch. X (`p0130`, p. 120) · Ch. XI (`p0142`, p. 132) · Ch. XII (`p0158`, p. 148) · Ch. XIII (`p0174`, p. 164) · Ch. XIV (`p0189`, p. 179) · Ch. XV (`p0195`, p. 185) · Ch. XVI (`p0210`, p. 200) · Ch. XVII (`p0237`, p. 227) · Ch. XVIII (`p0248`, p. 238, ends `p0262`, p. 252)
- `p0263`–`p0279` publisher’s advertisements (Charles Desilver school books; omitted)
- `p0280`–`p0281` rear endpapers
- `p0282` rear cover
- `p0283` rear colour card (`hidden_leaves`: 283)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), full-volume pixel-extent height check, `_scandata.xml` pagination check, and 14 full-size leaves (`p0005`, `p0006`, `p0007`, `p0009`, `p0011`, `p0035`, `p0065`, `p0101`, `p0137`, `p0175`, `p0211`, `p0235`, `p0248`, `p0262`) checked 2026-12-21; problems: none.

## Decisions
- Front cover (`p0001`) is a plain black library rebinding with barcode and no printed title, so full-colour title page (`p0005`, 547×1000) is used for `images/cover.jpg` (carousel kind: `title`).
- No illustrations or decorative ornaments appear in the novel; publisher’s advertisements (`p0263`–`p0279`) are omitted.
- Draft range: `p0005`–`p0262` (258 leaves; includes blank versos `p0008` and `p0010`).
- Unjudged Flash edits verified on scan: `p0165` (`cannot` confirmed roman); `p0229` (`Ora pro nobis`, `Ora Mater`, `Ora` confirmed roman and restored); `p0258` (indented paragraph break before `The bridegroom’s name` confirmed and restored).
- Judge report spots verified on scan: `p0012` (printed `dreamy` marked `[[corr dreamy|dreary]]`); `p0056` (`18—.` confirmed); `p0138` (`Mr.——` spacing matched to scan); `p0149` (`self-respect—but` confirmed single em-dash with ink nick).
- `keep_hyphens`: `["p0244"]` (`by-the-by`).
- `verse-joins`: removed `[[cont]]` on `p0229` (stanza 1 of “Evening Hymn to the Virgin” ends at foot of `p0228`).
- 16 `[[corr]]` markers applied after scan verification: 5 word misprints (`p0012` `dreamy`→`dreary`, `p0039` `solicitaion`→`solicitation`, `p0078` `dependenec`→`dependence`, `p0169` `dicovery`→`discovery`, `p0222` `violen`→`violent`) and 11 printer’s quotation-mark typos (`p0018`, `p0019`, `p0067`, `p0164`, `p0179`, `p0198`, `p0204`, `p0205`, `p0224`, `p0225`, `p0239`).
- `worddiff.py` against `_djvu.txt`: 61,062 words, 0 dropped lines or words (3 flagged items are endpaper OCR noise before `p0005`, garbled running header on `p0110`, and omitted publisher’s ads after `p0262`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-21 | Gemini Pro | `p0005`–`p0262` (258) | 11 batches, 0 recitation blocks; 167 normalized |
| Verify | 2026-12-21 | Gemini Flash | `p0005`–`p0262` (258) | 11 batches, 10 corrections applied (0 skipped/unapplied) |
| Judge | 2026-12-21 | Gemini Pro | 5 spots (5 pages) | 4 draft / 1 verified; all 4 report items + 5 unjudged edits checked on scan |
| Preflight | 2026-12-21 | — | 258 pages | `preflight PASS: isabella-gray-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, contents 18, serial-commas 1, catchwords 1 — tools@7c8f12912 2026-12-21` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: isabella-gray-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, contents 18, serial-commas 1, catchwords 1 — tools@528e7f251 2026-12-21` | — | 258 leaves, 61,062 words, 16 `[[corr]]`, 0 waived |

# A Pair of Knaves and a Few Trumps — M. Douglas Flattery (1900)

IA: `pairofknavesandf00flat` (Boston Public Library; 354 `imagecount` / 356 `<page>` leaves `p0000`–`p0355`).
Duplicate check (2026-12-31):
`check_duplicate PASS (pairofknavesandf00flat): 0 matches >= 10.0% across 406 published novels (highest: through-trials-to-triumph-putnam: 0.01% (7/50698 shared 8-word sequences))`

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: `@coordinator` review & `publish.py`

## Page map
- `p0000` delete (hidden)
- `p0001` front cover (red cloth with gilt lettering; used for `images/cover.jpg`)
- `p0002` library bookplate (Boston Public Library)
- `p0003` dedication ("To my friends in dear old Danville, particularly the Scribbler Club", `reading: false` as bound before title page)
- `p0004`–`p0005` blank leaves (`[[blank]]`)
- `p0006` frontispiece portrait of the author (`images/p0006-1.jpg`, `reading: false`)
- `p0007` blank verso (library CAUTION stamp, `[[blank]]`) · `p0008` blank recto (`[[blank]]`)
- `p0009` title page (`[1900]` in pencil)
- `p0010` copyright page (`Copyright, 1900, by THE Abbey Press`, `reading: false`)
- `p0011` Biographical Note (`reading: false`) · `p0012` blank verso (`[[blank]]`)
- `p0013`–`p0015` Contents (Chapters I–XXXIII; `p0015` numbered `vii`, `reading: false`) · `p0016` blank verso (`[[blank]]`)
- `p0017` List of Illustrations (frontispiece + 8 plates, `reading: false`) · `p0018` blank verso (`[[blank]]`)
- `p0019`–`p0338` novel text, printed pp. 7–310 (304 text pages + 8 plates + 8 blank plate backs = 320 leaves, continuous pagination verified):
  - `p0025` plate (`p0025-1.jpg`, "In a moment he burst away from the heap of men…—Page 12.") · `p0026` blank
  - `p0097` blank · `p0098` plate (`p0098-1.jpg`, "Tom’s shot rang out…—Page 83.")
  - `p0119` plate (`p0119-1.jpg`, "I guess I’ll tell you everything…—Page 102.") · `p0120` blank
  - `p0145` blank · `p0146` plate (`p0146-1.jpg`, "Well, said the Parson…—Page 127.")
  - `p0245` blank · `p0246` plate (`p0246-1.jpg`, "A few vigorous strokes…—Page 225.")
  - `p0261` blank · `p0262` plate (`p0262-1.jpg`, "But really, Tommy…—Page 237.")
  - `p0289` plate (`p0289-1.jpg`, "A surgeon said that he was alive…—Page 264.") · `p0290` blank
  - `p0293` blank · `p0294` plate (`p0294-1.jpg`, "And as he made out the perfect outline…—Page 267.")
- `p0339`–`p0346` Abbey Press announcements / publisher’s ads (pp. 1–7)
- `p0347`–`p0349` blank / library date due card / barcode
- `p0350` rear cover
- `p0351`–`p0355` delete / colour cards / white cards (hidden)

Hidden leaves (`_scandata.xml` `addToAccessFormats="false"` strictly): `[0, 351, 352, 353, 354, 355]`.
Drive cache: folder `1s7NJhF8NAU3gjPpnnO0qOqKkiqevspSq`, 9 parts uploaded (68.5 MB).
Scan check: all 9 contact sheets and key full-size leaves (`p0001`, `p0003`, `p0006`, `p0009`, `p0010`, `p0011`, `p0017`, `p0019`, `p0338`, and all 8 internal plates) inspected 2026-12-31. Continuous printed pagination pp. 7–310; median size 1039×1800, 0 size outliers among book leaves, no torn or missing pages.

## Decisions
- Front cover `p0001` is clear and readable, used for `images/cover.jpg`.
- Frontispiece portrait (`p0006-1.jpg`) and all 8 Jessie A. Walker plates cropped into `images/` (`p0025-1.jpg`, `p0098-1.jpg`, `p0119-1.jpg`, `p0146-1.jpg`, `p0246-1.jpg`, `p0262-1.jpg`, `p0289-1.jpg`, `p0294-1.jpg`); all 10 crops verified visually.
- Drop-head title above Chapter I on `p0019` omitted.
- Full printed captions (`—Page 12.`, `—Page 83.`) restored on `p0025` and `p0098`.
- 15 blank leaves (`p0004`–`p0005`, `p0007`–`p0008`, `p0012`, `p0016`, `p0018`, `p0026`, `p0097`, `p0120`, `p0145`, `p0245`, `p0261`, `p0290`, `p0293`) given `[[page ?]]` + `[[blank]]`.
- `worddiff.py` vs. `_djvu.txt`: `djvu=64776 ours=60536 flagged=188`; 0 dropped lines/sentences (all flags are running heads, chapter headings, plate OCR noise, or Abbey Press ads after `p0338`).
- Blind Pro judge (`judge/report.txt`): 4 spots (`verified: 1, draft: 3`, all high confidence): `p0119`, `p0152`, `p0259` kept per draft.
- 15 magnified-crop-verified `[[corr]]` edits applied: `p0023` (`zero.`→`zero,`), `p0036` (`sepuchral`→`sepulchral`), `p0049` (`jugde`→`judge`), `p0068` (`cld`→`old`), `p0102` (`there be must be`→`there must be`), `p0107` (`laywer`→`lawyer`), `p0121` (`swaping`→`swapping`), `p0135` (`sheds`→`shreds`), `p0147` (`looked`→`look`), `p0270` (`scacrely`→`scarcely`), `p0277` (`frollicked`→`frolicked`), `p0282` (`twleve`→`twelve`), `p0328` (`‘`→`“`), `p0333` (`dresssed`→`dressed`), `p0335` (`TIT`→`IT`).
- Observe items verified on crops and left unmarked as printed: `p0054` `smotherin’` (dialect), `p0181` `beaut` (slang), `p0066` & `p0216` (no opening quote before drop cap), `p0095` `Cap. in`, `p0205` `carry His` / `following His`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft + Verify + Judge | 2026-12-31 | Pro + Flash + Pro judge | 321 | 5 Flash corrections; 4/4 high-conf judge spots |
| Stage 4 preflight | 2026-12-31 | book-knaves | 336 | worddiff clean; 15 `[[corr]]` applied; epubcheck 0/0/0; ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-31 | `preflight PASS: a-pair-of-knaves-flattery v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, quote-balance 3, openings 10, accents 1, rare-forms 2, serial-commas 2, missing-stop 2, lowercase-after-stop 1 — tools@41b244fc5 2026-12-31` | pending | Ready to publish |

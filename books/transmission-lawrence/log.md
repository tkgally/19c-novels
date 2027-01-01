# Transmission — Fred Wallace Lawrence (1900)

- **Slug:** `transmission-lawrence`
- **IA identifier:** `transmissionanov00lawr` (Library of Congress, 326 leaves, `_jp2.zip` 118.0 MB)
- **Date started:** 2027-01-01
- **Eligibility:** Checked 2027-01-01 in `data/queue.json`. Re-checked `tools/check_duplicate.py` on fetched `transmissionanov00lawr_djvu.txt`: **PASS** — 0 matches ≥ 10.0% across 431 published novels (highest: `is-marriage-a-failure-jean`: 0.04%, 13/30806 shared 8-word sequences).

## Leaf and page map

Source `_scandata.xml` has 326 `<page>` entries (`0000`–`0325`), with `hidden_leaves: [0, 325]` (both `Color Card`, `addToAccessFormats="false"`).

| Leaves | Printed pages | Content | Action |
|---|---|---|---|
| `p0000` | — | Color card (`addToAccessFormats="false"`) | hidden / skip |
| `p0001` | — | Front cloth cover (`TRANSMISSION. / F. W. LAWRENCE.`) | cover image (`images/cover.jpg`) |
| `p0002` | — | Inside front cover (LoC stamp) | skip |
| `p0003`–`p0006` | — | Blank front flyleaves | skip |
| `p0007` | [i] | Title page (`TRANSMISSION. / —BY— / F. W. LAWRENCE. / CINCINNATI, / THE EDITOR PUBLISHING CO. / —1900.—`) | draft |
| `p0008` | [ii] | Copyright page (`COPYRIGHT / EDITOR PUBLISHING COMPANY / CINCINNATI. / -1900-`, LoC stamps `JAN 29 1900`) | draft |
| `p0009` | [iii] | Printed `CONTENTS.` (Chapters I–XIX) | draft |
| `p0010` | [iv] | Blank | skip |
| `p0011` | [v] | `PREFACE.` (signed `THE AUTHOR.`) | draft |
| `p0012` | [vi] | Blank | skip |
| `p0013` | [vii] | Half-title (`TRANSMISSION.`) | draft |
| `p0014` | [viii] | Blank | skip |
| `p0015`–`p0318` | 1–304 | Novel text, Chapters I–XIX, ending `THE END.` on `p0318` (p. 304) | draft |
| `p0319`–`p0323` | — | Blank back flyleaves (`p0322` has faint date stamp; `_scandata.xml` numbers `305`–`309`) | skip |
| `p0324` | — | Back cloth cover (LoC barcode) | skip |
| `p0325` | — | Color card (`addToAccessFormats="false"`) | hidden / skip |

### Chapters (`p0015`–`p0318`)

1. Ch. I — *An Introduction.* — `p0015` (p. 1)
2. Ch. II — *The children find good homes.* — `p0032` (p. 18)
3. Ch. III — *Phil’s new home in the West.* — `p0049` (p. 35)
4. Ch. IV — *A meeting of old friends.* — `p0074` (p. 60)
5. Ch. V — *Phil goes fishing for a week.* — `p0082` (p. 68)
6. Ch. VI — *Ash goes to a backwood’s dance.* — `p0091` (p. 77)
7. Ch. VII — *John fries fish for dinner.* — `p0108` (p. 94)
8. Ch. VIII — *Sunday a musky day.* — `p0126` (p. 112)
9. Ch. IX — *Phil and John continue their debate.* — `p0144` (p. 130)
10. Ch. X — *Philanthropic scheme.* — `p0166` (p. 152)
11. Ch. XI — *They dance.* — `p0179` (p. 165)
12. Ch. XII — *Another few days in Wisconsin.* — `p0195` (p. 181)
13. Ch. XIII — *Some women are true.* — `p0207` (p. 193)
14. Ch. XIV — *Ash and Phil on their partnership.* — `p0222` (p. 208)
15. Ch. XV — *The colored protege.* — `p0236` (p. 222)
16. Ch. XVI — *Phil’s determination to enlist.* — `p0251` (p. 237)
17. Ch. XVII — *Wounded in the charge.* — `p0269` (p. 255)
18. Ch. XVIII — *Reunion.* — `p0282` (p. 268)
19. Ch. XIX — *Morro—United.* — `p0301` (p. 287)

## Visual inspection

- Inspected all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and full-size leaves `p0001`, `p0007`, `p0008`, `p0009`, `p0011`, `p0013`, `p0015`, `p0032`, `p0074`, `p0126`, `p0179`, `p0236`, `p0282`, `p0301`, `p0317`, `p0318`, `p0319`.
- Clean 300 ppi scan; all 326 prepared greyscale images are `height=1800` (median `1091×1800`). Ink-extent height check on `p0015`–`p0323`: median 1593 px, min 1404 px, max 1800 px, 0 short/torn pages (< 70% median).
- Printed page numbers run continuously from 1 (`p0015`) to 304 (`p0318`) with no missing, duplicated, or clipped pages.
- No interior illustrations or plates (only two small decorative printers’ flowers on the title page `p0007`).
- Title page leaf `p0007` has pencil/ink library markings (`d e d s` / date reversed, embossed LoC seal); text itself is completely legible.

## Stage 4 verification & preflight

- **Draft/Verify/Judge:** 309/309 leaves Pro-drafted, Flash-verified (5 corrections), blindly Pro-judged (`{'verified': 5}`, 0 uncertain), normalized, and copied to `wip/transmission-lawrence/pages/`.
- **Word-stream completeness (`tools/worddiff.py` vs. `transmissionanov00lawr_djvu.txt`, `--prefix p0`):** `djvu=72419 ours=70771 flagged=5` — 0 dropped body lines or sentences; all 5 flags are library-stamp or show-through OCR noise on `p0007`, `p0008`, `p0015`, and `p0318`.
- **Magnified scan spot checks & corrections (14 `[[corr]]` + 1 broken letter):**
  - Judge catches verified on magnified crops: `p0044` turned `m` (`ɯail` → `mail`), `p0093` `fel-lews` (`lews` → `lows`), `p0162` (`both,` → `both.` and stray `John.”` → `John.`), `p0186` dittography at line break (`generaation` → `generation`), `p0296` broken capital `I` (transcribed `]` → `I`).
  - `preflight.py` `rare-forms` / `lowercase-after-stop` / `quote-balance` verified on magnified crops: `p0075` (`socities` → `societies`), `p0084` (`brethern` → `brethren`), `p0198` (`nignt` → `night`), `p0207` (`boy.` → `boy,`), `p0223` (`numbr` → `number`), `p0246` (`diety` → `deity`), `p0289` turned `n` (`twius` → `twins`), `p0291` (`friend.` → `friend,`), `p0301` (`excitment` → `excitement`).
  - Retained as printed: `cah` (`p0028`, dialect), `basemen` (`p0059`, baseball), `coupes` (`p0075`), `anted` (`p0151`, poker), `haves` (`p0237`, dialect), `flim` (`p0262`), `protege`/`protegè`/`protegé`, `superïntendent`/`superintendent`, `Appomatox`.
- **Structure & cleanup:** Added blank-verso page files `p0010.txt`, `p0012.txt`, `p0014.txt` (`[[page ?]]` + `[[blank]]`), removed unextracted title-page ornament placeholders on `p0007.txt`, removed repeated drop-head title on `p0015.txt`, configured `book.json` (`divisions`, `setting`, `period`, `subjects`, `summary`, `notes_on_text`, `history`).
- **Remaining `observe` items (benign):** `hyphen-joins 7` (all real single words), `quote-balance 8` (author's multi-paragraph speech/letters), `accents 2` (retained as printed), `rare-forms 6` (all real words/dialect listed above), `serial-commas 2` (no list in those clauses), `missing-stop 4` (divine pronouns `His`/`He`).

```
preflight PASS: transmission-lawrence v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 8, accents 2, rare-forms 6, serial-commas 2, missing-stop 4 — tools@c2c972d94 2027-01-01
```

# Vic: A Novel — A. Benrimo (1879)

IA: `vicnovel00benr` (The Library of Congress; 174 leaves, 300 ppi).
Drive cache: folder `vic-benrimo` (`12LxGSucnnWOZbgV4mL9VhNAmpYrj6KJU`), 5 zip parts (`pages-001.zip`–`pages-005.zip`, 38.1 MB).
Eligibility: re-checked 2026-12-15: original English comic-mystery novel published in 1879 (New York: The Authors’ Publishing Company, Satchel Series, No. 21; by Abraham Benrimo); complete, crisp 300 ppi Library of Congress scan with `_jp2.zip`; not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or UPenn Online Books; no post-1914 non-POD print edition (only 1879 and 1893 editions plus Forgotten Books POD scan reprints); published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 4 QA, crop verification, and HTML preview complete (2026-12-15) | Next step: full `preflight.py` (with `epubcheck` + LibreOffice ODT) and `publish.py` by coordinator.

## Page map
- `p0000` colour card (`hidden_leaves`, `addToAccessFormats=false`)
- `p0001` blank dark library front board
- `p0002`–`p0003` patterned front endpapers
- `p0004`–`p0006` blank front flyleaves
- `p0007` original Satchel Series front paper wrapper (“SATCHEL SERIES. / Vic. / PRICE 30 CENTS.”) — cropped to `images/cover.jpg` (775×1000, colour)
- `p0008` blank verso of front wrapper
- `p0009` title page (`VIC. / A NOVEL. / BY / A. BENRIMO, / AUTHOR OF “THE WATERTON MYSTERY,” … / [publisher’s device] / NEW YORK: / THE AUTHORS’ PUBLISHING COMPANY, / BOND STREET.`) — unnumbered [1]; circular publisher’s emblem cropped to `images/p0009-1.jpg` (529×552, greyscale ornament)
- `p0010` copyright notice (`Entered according to Act of Congress in the year 1879, by A. BENRIMO, …`) — unnumbered [2]
- `p0011`–`p0012` `IN LIEU OF PREFACE.` (press notices and correspondence with Dr. Philander Potter Portley, Sept. 8–9, 1879) — pp. (3)–4
- `p0013` `CONTENTS.` — p. (5) (note: prints Book I Ch. III as p. 22; text begins on p. 23 / `p0031`)
- `p0014` blank verso — unnumbered [6]
- `p0015` `BOOK I. / PHILPOT’S DETECTIVE AGENCY.` half-title — p. (7)
- `p0016` blank verso — unnumbered [8]
- `p0017`–`p0045` Book I, continuous printed pagination pp. 9–37 (`leaf = page + 8`):
  - Ch. I `p0017` (p. 9, “BROTHER AND SISTER.”) · Ch. II `p0026` (p. 18, “THE DISGUISE.”) · Ch. III `p0031` (p. 23, “THE PROMISSORY NOTE.”) · Ch. IV `p0041` (p. 33, “THE BARGAIN FULFILLED.”)
- `p0046` blank verso — unnumbered [38]
- `p0047` `BOOK II. / PORTLEY AT HOME.` half-title — p. (39)
- `p0048` blank verso — unnumbered [40]
- `p0049`–`p0112` Book II, continuous printed pagination pp. 41–104 (`leaf = page + 8`):
  - Ch. I `p0049` (p. 41, “THE NEW NEIGHBORS.”) · Ch. II `p0054` (p. 46, “THE INTRUDER.”) · Ch. [III] printed `II.` `p0058` (p. 50, “THE WEDDING-DAY FIXED.”) · Ch. IV `p0063` (p. 55, “A DESPERATE THREAT.”) · Ch. V `p0067` (p. 59, “VIC MAKES A STARTLING DISCLOSURE.”) · Ch. VI `p0077` (p. 69, “THE PROMISSORY NOTE AGAIN.”) · Ch. VII `p0087` (p. 79, “JENNY COMPLAINS OF THE KEY-HOLE.”) · Ch. VIII `p0092` (p. 84, “ST. JOHN DRAWS A CONCLUSION.”) · Ch. IX `p0098` (p. 90, “BEHIND THE WINDOW-CURTAINS.”) · Ch. X `p0107` (p. 99, “VIC’S HEROIC DEED.”)
- `p0113` `BOOK III. / IN VIC’S HOUSE.` half-title — p. (105)
- `p0114` blank verso — unnumbered [106]
- `p0115`–`p0158` Book III, continuous printed pagination pp. 107–150 (`leaf = page + 8`):
  - Ch. I `p0115` (p. 107, “ST. JOHN MAKES A DISCOVERY.”) · Ch. II `p0122` (p. 114, “PORTLEY’S SUSPICIONS AROUSED.”) · Ch. III `p0127` (p. 119, “PORTLEY MAKES AN ARREST.”) · Ch. IV `p0135` (p. 127, “A REVELATION.”) · Ch. V `p0140` (p. 132, “THE MOCK-MARRIAGE PROPOSAL.”) · Ch. VI `p0145` (p. 137, “THE MAN THAT WILL ALWAYS DO HIS DUTY.”) · Ch. VII `p0152` (p. 144, “PORTLEY’S MISSION.”)
  - Ends cleanly on `p0158` (p. 150) with `THE END.`
- `p0159`–`p0164` separate trailing publisher’s catalogue (`THE AUTHORS’ PUBLISHING COMPANY’S DESCRIPTIVE LIST.`, pp. 41–46) — omitted
- `p0165` blank verso — omitted
- `p0166` back paper wrapper (`No. 21. / Each Volume Complete. / THE SATCHEL SERIES…`) — omitted
- `p0167`–`p0169` blank rear flyleaves — omitted
- `p0170`–`p0171` patterned rear endpapers — omitted
- `p0172` rear library board (with LC barcode) — omitted
- `p0173` colour card (`hidden_leaves`, `addToAccessFormats=false`)

Scan check: all 5 contact sheets (`sheet-01.jpg`–`sheet-05.jpg`), full-corpus PIL pixel-extent / text-block height & corner-darkness scan (137 body pages; median text-block height 0.848, median width 0.812; zero torn corners, zero dark corners, zero clipped edges; only expected chapter-start/chapter-end pages flagged: `p0017`, `p0057`, `p0062`, `p0091`, `p0097`, `p0106`, `p0112`), and 21 full-size leaves (`p0007`, `p0009`–`p0013`, `p0015`, `p0017`, `p0045`–`p0047`, `p0049`, `p0085`, `p0106`, `p0112`–`p0113`, `p0135`, `p0148`, `p0158`–`p0159`, `p0166`) checked 2026-12-15; problems: none.

## Decisions
- Transcription range: `--pages 9-158` (150 leaves: title page, copyright verso, “In Lieu of Preface”, Contents, Books I–III / 21 chapters, including internal blank versos `p0014`, `p0016`, `p0046`, `p0048`, `p0114`; 6 draft batches of 25 pages). Front wrapper (`p0007`–`p0008`), separate trailing publisher’s descriptive list (`p0159`–`p0165`), back wrapper (`p0166`), and library endpapers/boards/colour cards are omitted.
- Cover image: `images/cover.jpg` cropped from full-size colour `p0007` (`0.005,0.035,0.995,0.995`, 775×1000, JPEG q75) showing the original Satchel Series front paper wrapper with clearly readable title.
- Ornament: `images/p0009-1.jpg` cropped from full-size `p0009` (`0.355,0.586,0.564,0.750`, `--gray --max 600`, 529×552) showing the Authors’ Publishing Company circular title-page emblem; listed in `book.json` `ornaments`. No interior woodcut illustrations or tailpieces.
- Structure: `p0015`, `p0047`, `p0113` formatted consistently as `# Book I.` / `# Book II.` / `# Book III.` with `[[subtitle]]` part titles (`kind: "part"` in `book.json`), omitting the repeated Book drop-head lines above `# I.` on `p0017`, `p0049`, and `p0115` (and drop-head `VIC.` on `p0017`). Total: 27 divisions (26 reading + non-reading Contents).
- `keep_hyphens`: `[]` (all 9 page-break hyphen joins — `detective`, `Attired`, `generally`, `addressed`, `suspicions`, `infuriated`, `pantry`, `country`, `unnatural` — correctly remove the hyphen).
- Twelve unmistakable printer’s errors confirmed on magnified scan crops and marked `[[corr printed|corrected]]`:
  - `p0012` (p. 4): `[[corr onght|ought]]`
  - `p0022` (p. 14): `[[corr manifestions|manifestations]]` (caught by 1-to-1 `_djvu.txt` sweep)
  - `p0037` (p. 29): `[[corr I I|I]]` (doubled word across line break)
  - `p0045` (p. 37): `[[corr acconnt|account]]`
  - `p0060` (p. 52): `[[corr reason|season]]` (“the rainy reason. Very sickly.”)
  - `p0076` (p. 68): `[[corr him|him.]]` (missing full stop before `He suspects nothing.`)
  - `p0082` (p. 74): `[[corr the the|the]]` (doubled word across line break; caught by doubled-word sweep)
  - `p0111` (p. 103): `[[corr me!|me!”]]` (missing closing double quotation mark)
  - `p0131` (p. 123): `[[corr accouut|account]]`
  - `p0142` (p. 134): `[[corr will will|will]]` (doubled word within line; caught by doubled-word sweep)
  - `p0147` (p. 139): `[[corr acompanied|accompanied]]` and `[[corr a a|a]]` (doubled word across line break)
- Zoomed crop resolutions on judge, unjudged Flash, preflight observe, and `_djvu.txt` spots:
  - `p0009`: changed `<sc>A Novel.</sc>` → `A NOVEL.` and `<sc>Author of …</sc>` → all-caps (all letters uniform height on crop); updated `[[image: The Authors’ Publishing Company publisher’s device]]`.
  - `p0010`: `A. BENRIMO,` confirmed full capitals (`draft`/judge right).
  - `p0011` & `p0060`: moved parentheses outside `<i>…</i>` (`italic-brackets` fixed).
  - `p0029`: reverted unjudged Flash italic edit `<i>his</i>` → `his` (confirmed roman on crop).
  - `p0033`: reverted Flash + judge `countenauce` → `countenance` (confirmed upright `n` on crop).
  - `p0058`: confirmed printed duplicate chapter numeral `II.` (matching `p0054`; listed as `III.` in Contents `p0013`), kept as printed and noted in `notes_on_text`.
  - `p0082`: 3× zoom confirmed `sir ”` has a lightly inked second stroke of a closing double quote (not a single quote), fixing `p0081` `quote-balance`.
  - `p0122`: fixed chapter opening `No` → `N<sc>o</sc>` (verified small-cap `O` on crop; `p0026` `“Well` and `p0098` `As` confirmed ordinary lowercase).
  - `p0128`: confirmed single `have` (`draft`/judge right).
  - `p0137`: reverted Flash + medium-confidence judge `like.wise` → `likewise` (crop confirmed dropped line-end hyphen `like-` / `wise`, not a period).
  - `p0148`: removed `[[cont]]` at start of `<verse>` (new 9-line stanza 3 following 9-line stanza 2 ending at foot of `p0147`, clearing `verse-joins`).
  - `p0149`: restored printed Irish dialect `marning` (1-to-1 `_djvu.txt` sweep caught silent modernization to `morning` by both Pro and Flash).
  - Verified as printed (kept unmarked): `p0044` `spons` (slang), `p0052` `’eavenly` and `p0053` `haurnt` and `p0089` `howing` (Cockney dialect), `p0130` `quan. suff.` (Latin abbreviation), `p0140` `manœuvering`, `p0146` `sotte voce`, `p0060` `Shangai`, `p0017` `leizurely`, `p0158` `al-ways`, `imposter` (×6).
- Rendered HTML preview built into `/tmp/novels/vic-benrimo/preview/site` and visually inspected via headless Chrome screenshots (`index.png`, `titlepage.png`, `preface.png`, `book1_part.png`, `book1_ch1.png`, `book3_ch6_verse.png`, `book3_ch6_full.png`): cover, ornament, nested Books I–III TOC, chapter openings, `[[corr]]` underlines, and 3-stanza song verse all render cleanly.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-15 | — | p0000–p0173 | IA fetch, prep, 5 contact sheets, pixel-extent scan, 21 full-size leaves, Drive cache (`12LxGSucnnWOZbgV4mL9VhNAmpYrj6KJU`, 5 parts), `cover.jpg` + `p0009-1.jpg`, 6 draft batches (`9-158`) |
| Stage 2–3 draft/verify/judge | 2026-12-15 | Gemini Pro + Flash | 150/150 | Coordinated waves: 150/150 drafted & verified (7 Flash edits, 0 skipped; 6 blind Pro judge spots: 3 draft, 3 verified) |
| Stage 4 QA & compile | 2026-12-15 | — | 150/150 | All 6 judge spots, 1 unjudged Flash edit, all preflight observe items, doubled-word sweep, and 1-to-1 `_djvu.txt` sweep checked on magnified crops; `worddiff.py` 0 dropped body lines; 27 verified fixes (incl. 12 `[[corr]]`); 27 divisions (26 reading, 34,233 reading words); HTML preview visually verified; `preflight.py --skip-epubcheck --skip-odt` 0 to fix, 0 waived |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-15 | `preflight PASS: vic-benrimo v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, contents 1, rare-forms 3, lowercase-after-stop 1 — tools@8646fd475 2026-12-15` | corpus `quality_audit.py` | First publication (169th novel; 150 pp., 34,233 reading words, 12 `[[corr]]`, 26 reading divisions, `cover` carousel). |

# The Stoner Family — Samuel Fulton (1901)

IA: `stonerfamilyanov00fult` (The Library of Congress; 284 leaves, 300 ppi).
Eligibility: re-checked 2026-12-13 (`data/queue.json`, `ia.py meta`, Google Search): original English novel published in 1901 (New York, London, and Montreal: The Abbey Press, 1 vol., first ed.; copyright May 16, 1901). Complete 300 ppi Library of Congress scan (`_jp2.zip` present, 284 leaves, continuous printed pagination pp. 5–275 ending `THE END.`), no free digital reading edition elsewhere (Gutenberg, Standard Ebooks, Wikisource, Faded Page, Penn Online Books Page), no post-1914 print edition (1978 microfilm only), published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 2 complete & normalized (`273/273`, 0 blocks, 0 folio issues); Stage 3 verify batches prepared | Next step: Stage 3 Flash verify batches (`batch-01.md`–`batch-11.md`).

## Page map
- `p0000`: colour card (`hidden` in scandata)
- `p0001`: front cover (blue-grey ribbed cloth, gilt-stamped `THE / STONER·FAMILY / BY / SAMUEL FULTON`)
- `p0002`: Library of Congress bookplate (`Class PZ3 / Book F9613 / Copyright N°`)
- `p0003`–`p0004`: blank flyleaves
- `p0005`: title page (`THE / STONER FAMILY / BY / SAMUEL FULTON / THE / Abbey Press / PUBLISHERS / 114 / FIFTH AVENUE / London NEW YORK Montreal`; rubricated red and black, with Library of Congress perforation stamp)
- `p0006`: copyright verso (`Copyright, 1901, / by / THE / Abbey Press`, plus Library of Congress `TWO COPIES RECEIVED MAY. 16 1901` stamp and pencil call number — omit library marks)
- `p0007`–`p0277`: novel text, Chapters I–XXII, printed pp. 5–275 (271 leaves, continuous 1-to-1 `page = leaf - 2`, zero gaps, zero blanks, zero duplicates, ending `THE END.` on `p0277`):
  - `p0007` (p. 5): `I.` (drop-head title `THE STONER FAMILY.` + rule above `I.`; page number `5` at foot)
  - `p0022` (p. 20): `II.`
  - `p0028` (p. 26): `III.`
  - `p0041` (p. 39): `IV.`
  - `p0049` (p. 47): `V.`
  - `p0062` (p. 60): `VI.` (running head misprints `The dtoner Family.`)
  - `p0072` (p. 70): `VII.`
  - `p0080` (p. 78): `VII.` (printer’s misnumbering for `VIII.`)
  - `p0087` (p. 85): `IX.`
  - `p0098` (p. 96): `X.`
  - `p0111` (p. 109): `XI.`
  - `p0120` (p. 118): `XII.`
  - `p0129` (p. 127): `XIII.`
  - `p0141` (p. 139): `CHAPTER XIV.` (only chapter printed with the word `CHAPTER`)
  - `p0151` (p. 149): `XV.`
  - `p0167` (p. 165): `XVI.`
  - `p0183` (p. 181): `XVII.`
  - `p0202` (p. 200): `XVIII.`
  - `p0214` (p. 212): `XIX.`
  - `p0231` (p. 229): `XX.`
  - `p0247` (p. 245): `XXI.`
  - `p0260` (p. 258): `XXII.`
- `p0278`–`p0281`: blank endpapers/flyleaves (`p0280` has `MAY 16 1901` library stamp in top-left corner)
- `p0282`: back cover with Library of Congress barcode sticker (`00014778433`)
- `p0283`: back colour card (`hidden` in scandata)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), pure-PIL pixel-extent height scan across all 284 leaves (every height outlier is a blank/endpaper or genuine chapter-ending short page; zero torn corners, zero clipped lines), `scandata.xml` pagination continuity check (0 gaps across pp. 5–275), and 16 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0022`, `p0060`, `p0062`, `p0072`, `p0080`, `p0101`, `p0141`, `p0183`, `p0229`, `p0255`, `p0257`, `p0259`, `p0260`, `p0274`, `p0277` — 19 full-size leaves) inspected 2026-12-13; problems: none.

## Decisions
- `images/cover.jpg`: full-colour front cloth cover (`p0001`, gilt-stamped title and author clearly readable, no library stamps or perforations; left hinge edge trimmed). No illustrations or ornaments in the volume.
- Exact transcription range: `p0005-p0277` (273 leaves: title page, copyright verso, and 271 narrative pages pp. 5–275). Non-text leaves (`p0000`–`p0004`, `p0278`–`p0283`) excluded.
- Notable typography/structure features for drafting and verification:
  - Drop-head title `THE STONER FAMILY.` above `I.` on `p0007` (omit drop-head title; keep `# I.`).
  - Chapter `VIII.` on `p0080` (p. 78) is misprinted as `VII.` (duplicating `p0072` p. 70); `p0141` (p. 139) is printed `CHAPTER XIV.` while all other chapters use bare Roman numerals (`I.`–`XXII.`). Decide in Stage 4 whether to mark `p0080` `[[corr VII.|VIII.]]` and note both in `notes_on_text`.
  - Chapters open with small-caps first word(s) (`R<sc>egent</sc> S<sc>treet</sc>`, `I<sc>t</sc>`, `M<sc>rs</sc>. S<sc>toner</sc>`, `“F<sc>ather</sc>`, `B<sc>ut</sc>`).
  - Heavy rural American dialect (Charity, Farmer Stoner, etc.) — preserve exactly as printed.
  - Epistolary letters (e.g. Ch. II `p0022`–`p0026`, `p0105`, `p0235`, `p0240`–`p0241`, `p0267`), two-stanza Coleridge verse quotation on `p0255` (p. 253), and frequent 7-asterisk scene breaks (`* * * * * * *` → `[[break]]`).
  - Library marks to omit: `L. of C.` at bottom of `p0101` (p. 99); LoC perforation/ink stamps on `p0005`–`p0006`; printer’s signature marks (e.g. `13` at bottom of `p0259` p. 257).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (scan & cache) | 2026-12-13 | — | 284 | Drive folder `15r3UdFL6JJZv2D4K6dx4YM8EsOQPUkKP` (8 parts, 58.0 MB); `cover.jpg` verified; 11 draft batches prepared (`p0005-p0277`) |
| Stage 2 (draft) | 2026-12-13 | Pro (`Model: "pro"`) | 273 | 273/273 complete, 0 recitation blocks, 100 normalized, 0 folio issues, 0 `〓`, all 22 chapter headings intact; 11 verify batches prepared |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

# Woodland Cottage — Anonymous (1796)

IA: `bim_eighteenth-century_woodland-cottage-a-nove_1796_1` (Vol. I; Internet Archive, British Library microfilm `12612 cc 2`; 247 leaves), `bim_eighteenth-century_woodland-cottage-a-nove_1796_2` (Vol. II; Internet Archive, British Library microfilm `12612 cc 2`; 239 leaves). Total: 486 leaves.
Eligibility: re-checked 2026-12-31. Duplicate check:
`check_duplicate PASS (bim_eighteenth-century_woodland-cottage-a-nove_1796_1, bim_eighteenth-century_woodland-cottage-a-nove_1796_2): 0 matches >= 10.0% across 406 published novels (highest: daughter-cooper: 0.00% (2/51454 shared 8-word sequences))`

## Status
Stage reached: Stage 1 prep complete | Next step: Stage 2 Pro drafting waves

## Page map
- Volume I (`p0000`–`p0246`, 247 leaves; `hidden_leaves`: `[]` per `_scandata.xml`):
  - `p0000`–`p0001`: bookplate (C. Cupier) — skipped
  - `p0002`–`p0003`: blank / library shelfmark (`12612 cc 2`) — skipped
  - `p0004`: title page (Vol. I, *Woodland Cottage. A Novel. In Two Volumes. Vol. I. London: Printed for Hookham and Carpenter, Old Bond Street. 1796.*)
  - `p0005`: blank verso (show-through only) — skipped
  - `p0006`–`p0008`: dedication to Lady Eliza Drummond (`[iii]`, `( iv )`, `( v )`)
  - `p0009`: blank verso (show-through only) — skipped
  - `p0010`–`p0021`: Names of the Subscribers (`[ix]`–`[xx]`; `reading: false`)
  - `p0022`–`p0246`: Volume I text (225 leaves; printed unnumbered `1`, then `6`–`229` due to printer’s misnumbering of verso p. 2 as `6`; text runs continuously across `p0022` catchword “at” → `p0023` “at her watch”; ends `END OF VOLUME FIRST.`)
- Volume II (`p1000`–`p1238`, 239 leaves; `hidden_leaves`: `[]` per `_scandata.xml`):
  - `p1000`–`p1001`: bookplate (C. Cupier) — skipped
  - `p1002`–`p1003`: blank / library shelfmark (`12612 cc 2`) — skipped
  - `p1004`: title page (Vol. II; `reading: false`)
  - `p1005`: blank verso — skipped
  - `p1006`–`p1048`: Volume II text (43 leaves; printed `1`–`43`)
  - `p1049`–`p1050`: **duplicate microfilm opening** of Vol. II pp. 42–43 (`p1047`–`p1048`) — excluded from transcription
  - `p1051`–`p1148`: Volume II text (98 leaves; printed `44`–`141`; `p1051` has inset heading `A MANUSCRIPT.`)
  - `p1149`–`p1150`: **duplicate microfilm opening** of Vol. II pp. 140–141 (`p1147`–`p1148`) — excluded from transcription
  - `p1151`–`p1237`: Volume II text (87 leaves; printed `142`–`228`, ending `FINIS.`)
  - `p1238`: blank endpaper — skipped

Scan check: all 13 contact sheets and key full-size leaves (`p0004`, `p0006`–`p0010`, `p0021`–`p0023`, `p0246`, `p1004`, `p1006`, `p1047`–`p1051`, `p1147`–`p1150`, `p1237`) inspected 2026-12-31. All 486 prepared leaves are 1800 px high (999–1099 px wide). Findings:
- Long `ſ` printed throughout both volumes.
- Catchwords printed bottom-right on virtually every page; printer’s signatures printed bottom-center; drop-head running title `WOODLAND COTTAGE.` above text.
- No chapters inside either volume (continuous prose with inset `A MANUSCRIPT.` on `p1051`).
- No illustrations or ornaments inside text (only plain rules and British Museum stamp on `p1237`).
- Vol. I printer misnumbered verso of p. 1 (`p0023`) as `6`, continuing `6`–`229` (no missing text).
- Vol. II contains two duplicate microfilm openings: `p1049`–`p1050` (= pp. 42–43) and `p1149`–`p1150` (= pp. 140–141), both excluded from `--pages`.

## Decisions
- `source.hidden_leaves` and `source.items[*].hidden_leaves` kept strictly to `[]` matching IA `_scandata.xml`.
- `images/cover.jpg` cropped from full-size Vol. I title page `p0004` (514×1000, greyscale, microfilm borders trimmed).
- Transcribed page range: `p0004,p0006-p0008,p0010-p0246,p1004,p1006-p1048,p1051-p1148,p1151-p1237` (470 leaves).
- Drive cache: 17 parts (128.8 MB) uploaded to subfolder `1IJv-hUGefh_bNTU7fUz9pk3qp0PfRk56` (resumed once after transient failure on part 8; 17/17 complete).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 4 verification & preflight | 2026-12-31 | Pro (crops) | 473 | Checked all 10 judge spots + all `preflight` observe items on magnified crops. Added `[[blank]]` files for internal blank versos `p0005`, `p0009`, `p1005` (with `[[page ?]]` headers). Added `waivers` for 4 duplicate microfilm openings (`p1049`, `p1050`, `p1149`, `p1150`). Marked 6 printer’s errors `[[corr]]` (`p0029` `wili`, `p0057` `setlements`, `p0155` `chimny`, `p1041` `satifaction`, `p1172` `indueed`, `p1179` `aecordingly`, plus `p1226` `evenning` = 7 total). Fixed `p0153` catchword `castle.`, `p0201` verse-join `[[cont]]`, `p1011` `confession,`, `p1029` worn `I`, `p1176` `memory.`, `p1187` ink speck `which she`. Added `keep_hyphens: ["p1031", "p1182"]`, factual summary (112 words), and `notes_on_text`. `worddiff.py` confirmed no dropped lines/pages on either volume. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-31 | `preflight PASS: woodland-cottage-1796 v1 — 0 to fix, 4 waived; to look at: hyphen-joins 14, folios 1, quote-balance 49, accents 3, serial-commas 2, catchwords 1 — tools@c181729b5 2026-12-31` | — | Ready to publish (`epubcheck` 0/0/0, LibreOffice ODT OK). |

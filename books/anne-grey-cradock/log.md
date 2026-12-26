# Anne Grey: A Novel — Harriet Lister Cradock (1834)

IA: `annegreynovel01crad`, `annegreynovel02crad`, `annegreynovel03crad` (UCLA / CDL; 1,046 prepared leaves across 3 vols).
Eligibility: re-checked 2026-12-26: original English novel published in 1834 (London: Saunders and Otley, 3 vols; Harriet Grove Cradock, née Lister, 1809–1884; edited by Thomas Henry Lister). Complete 400 ppi scans with `_jp2.zip` for all 3 volumes. Not in PG, Wikisource, or post-1914 trade/scholarly print edition.

## Status
Stage reached: published v1 (2026-12-26) | Next step: none (complete).

## Page map
- **Vol. I** (`p0000`–`p0331`): `p0009` title page (`cover.jpg`), `p0011`–`p0014` Advertisement by the Editor, `p0015`–`p0320` pp. [1]–306 (Ch. I–XVIII, `offset = 14`).
- **Vol. II** (`p1000`–`p1371`): `p1007` title page (JSON only), `p1009`–`p1362` pp. [1]–320 (Ch. I–XVIII), skipping 34 duplicate/retake leaves (`p1014–p1015, p1028–p1029, p1040–p1041, p1068–p1069, p1128–p1129, p1136–p1137, p1150–p1151, p1172–p1173, p1178–p1179, p1182–p1183, p1206–p1207, p1244–p1245, p1278–p1281, p1298–p1299, p1314–p1315, p1318–p1319`).
- **Vol. III** (`p2000`–`p2341`): `p2007` title page (JSON only), `p2009`–`p2330` pp. [1]–322 (Ch. I–XXIII, `offset = 2008`), `p2331`–`p2332` Saunders & Otley ads (JSON only).
Scan check: all 27 contact sheets (`sheet-01.jpg`–`sheet-27.jpg`) and full-size samples checked 2026-12-26; problems: none (all 34 Vol. II uncropped duplicate/retake frames identified and skipped).

## Decisions
- `cover.jpg` cropped from Vol. I title page (`p0009`).
- Combined into a single digital edition with Volumes I–III as `parts`.
- `worddiff.py` caught a dropped bottom line on `p2100.jpg` (`frightful and alarming in that assurance I cannot`); restored directly from the scan.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-26 | Gemini Pro (39 batches) | 957/957 | 0 recitation blocks, 0 fallback |
| Verify | 2026-12-26 | Gemini Flash (20 batches) | 957/957 | 36 edits (0 skipped) |
| Judge | 2026-12-26 | Gemini Pro (blind A/B) | 22 spots / 21 pp | 18 verified, 4 draft |
| Worddiff | 2026-12-26 | `tools/worddiff.py` | 3 vols | ~144,331 words; 0 dropped body lines after restoring `p2100` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-26 | `preflight PASS: anne-grey-cradock v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, folios 4, quote-balance 29, drop-head-title 3, verse-joins 1, accents 7, misprints 1, rare-forms 14, serial-commas 2, missing-stop 1, lowercase-after-stop 1, catchwords 1 — tools@7995fe35b 2026-12-26` | — | First publication; title carousel |

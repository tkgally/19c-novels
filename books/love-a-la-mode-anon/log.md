# Love a la Mode: Or, The Amours of Florella and Phillis — Anonymous (1732)

IA: `lovelamodeoramou00unse` (Thomas Fisher Rare Book Library, University of Toronto; 78 leaves).
Eligibility: re-checked 2026-12-26 from `data/queue.json`: original English prose fiction published anonymously in 1732 (London: J. Roberts). Complete 360 ppi scan with `_jp2.zip`, zero gaps. Not in PG, Wikisource, or post-1914 print edition.

## Status
Stage reached: published v1 (2026-12-26) | Next step: none (complete).

## Page map
- `p0000`–`p0006` front boards/endpapers/bookplate/IA stamp (hidden)
- `p0007` title page (`cover.jpg`)
- `p0008` blank verso (hidden)
- `p0009` The Epistle to the Readers (`A2`; headpiece `p0009-1.jpg`)
- `p0010` The Preface
- `p0011`–`p0067` printed pp. (1)–(57) (headpiece `p0011-1.jpg`)
- `p0068` A Song (`FINIS.`)
- `p0069`–`p0070` New Pamphlets (advertisements, JSON only)
- `p0071`–`p0077` blank/endpapers/back board (hidden)
Scan check: both contact sheets (`sheet-01.jpg`, `sheet-02.jpg`) and full-size sample (`p0007`, `p0010`, `p0015`, `p0068`) checked 2026-12-26; problems: none (crisp Fisher Library scan).

## Decisions
- 1732 long `ſ` rendered as `s`; bottom-right catchwords and signatures omitted; advertisements preserved in JSON only (`reading: false`).
- `cover.jpg` cropped from `p0007` (title page); woodcut headpieces cropped from `p0009` and `p0011`.
- Spot-check fixes: `p0024` `[[corr a a|a]]`, `p0026` `[[corr glitt’riug|glitt’ring]]`, `p0040` speck removed (`over-heard`), `p0062` `[[corr wes|was]]`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-26 | Gemini Pro (3 batches) | 63/63 | 0 recitation blocks, 0 fallback |
| Verify | 2026-12-26 | Gemini Flash (3 batches) | 63/63 | 10 edits (0 skipped) |
| Judge | 2026-12-26 | Gemini Pro (blind A/B) | 7 spots / 7 pp | 7/7 draft (3 `f↔ſ` flips confirmed long `ſ`) |
| Worddiff | 2026-12-26 | `tools/worddiff.py` | full vol | `djvu=16596 ours=16017 flagged=13`, 0 dropped lines |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-26 | `preflight PASS: love-a-la-mode-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, openings 1, verse-joins 1, accents 1, misprints 12, rare-forms 4, serial-commas 2 — tools@f6a4ecbbf 2026-12-26` | — | First publication; title carousel |

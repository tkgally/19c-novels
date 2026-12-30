# His Jewels; or, A Story of New England in War Time — Anonymous (1868)

IA: `hisjewelsorstory00cong` (The Library of Congress; 302 leaves; 300 ppi).
Eligibility: re-checked 2026-12-30: complete LC scan on IA (`_jp2.zip` 66.3 MB, `_scandata.xml`, `_djvu.txt`); English novel published 1868; no free digital reading edition found on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or quoted-phrase web search; no post-1914 non-POD print edition found; pre-1914 PD rule satisfied.

## Status
Stage reached: Stage 4 complete — **ready to publish** | Next step: `publisher` runs `publish.py` + `carousel.py add his-jewels-anonymous --kind cover`

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (dark green cloth board with gilt medallion *HIS JEWELS* — used for `images/cover.jpg`)
- `p0002`: inside front cover (LC bookplate/call number)
- `p0003`–`p0007`: blank endpapers / flyleaves
- `p0008`: frontispiece illustration (unnumbered; caption refers to p. 142; `images/p0008-1.jpg`, `"frontispiece": "p0008-1"`)
- `p0009`: title page (`kind: "titlepage"`)
- `p0010`: copyright/verso (1868)
- `p0011`–`p0012`: Contents (`pp. [iii]–iv`, Chapters I–XXVIII)
- `p0013`–`p0248`: body text, pp. 5–240
- `p0249`: blank verso before plate (`[[blank]]`)
- `p0250`: illustration plate (“Jenny at the foot of the Cross.”; `images/p0250-1.jpg`; caption prints “p. 342.” for p. 242)
- `p0251`–`p0291`: body text, pp. 241–281 (`FINIS.` on p. 281)
- `p0292`–`p0299`: blank flyleaves / endpapers
- `p0300`: inside back cover (LC barcode)
- `p0301`: colour card (`hidden_leaves`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`) and 12 full-size leaves (`p0008`, `p0009`, `p0010`, `p0011`, `p0012`, `p0013`, `p0050`, `p0101`, `p0149`, `p0248`, `p0250`, `p0291`) checked 2026-12-30; problems: none. Pagination runs continuously pp. 5–281 with one unnumbered plate + blank verso inserted between pp. 240 and 241.

Drive cache: folder `1_VdQTODJpHSpB5J5PvumR3JzYMuZtrFj` (`his-jewels-anonymous` inside “19C Novels”); 6 parts, 41.1 MB.

## Decisions
- Cover image: `images/cover.jpg` cropped from full-colour `p0001` (gilt-stamped title `HIS JEWELS` clearly readable on dark green cloth board).
- Two full-page wood-engraved illustrations (`p0008-1.jpg`, `p0250-1.jpg`) signed `JOHN ANDREW-SON.`
- Decorative drop-initial letters at chapter openings followed by full capitals (e.g., `WELL`, `RUTH`, `JENNY`), transcribed in full capitals.
- `p0250` caption typo `p. 342.` (for p. 242) preserved as printed and noted in `notes_on_text`.
- `p0052` `disrespecful` confirmed in Irish dialect on scan; kept unmarked.
- `p0060` `resurection` confirmed as compositor typo on scan; marked `[[corr resurection|resurrection]]`.
- `p0013` drop-head title `HIS JEWELS.` above `# Chapter I.` omitted per `preflight.py` `drop-head-title`.
- `p0067` mid-page `[[cont]]` after `</verse>` removed per `notes/lessons.md`.
- `p0095` stray speck beside period (`one knew..`) cleaned to `one knew.` after checking scan.
- Unjudged Flash inline-markup edits verified against scans and reverted on `p0008`, `p0009`, `p0090`, `p0108`, `p0122`, `p0138`, `p0162`, `p0169`, and `p0250`.
- `worddiff.py` vs IA `_djvu.txt`: `djvu=43911 ours=42598 flagged=11` — all 11 flags are running heads or plate/endpaper OCR noise; zero dropped lines or sentences.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-30 | Gemini Helium (Medium) / Pro-tier swarm helpers (`hj-draft-1`..`6`) | 284 (`p0008`–`p0291`) | 284/284 complete, 0 recitation blocks |
| Verify | 2026-12-30 | Gemini 3.8 Flash Tiered (`hj-ver-1`..`12`, strict 5-page groups) | 284 (`p0008`–`p0291`) | 35 corrections applied, 0 skipped, 0 length outliers |
| Judge | 2026-12-30 | Fresh Gemini Helium (Medium) / Pro-tier helper (`hj-judge`) | 20 spots on 20 pages | 16 draft, 3 verified, 1 manual (`p0013`) |
| Spot-reads & preflight | 2026-12-30 | Main worker (`book-hisjewels`) | all observe items + `worddiff.py` | 10 unjudged Flash markup edits checked (9 reverted); `p0052` dialect kept; `p0060` `[[corr resurection\|resurrection]]`; `p0095` speck cleaned; `p0067` `[[cont]]` removed; `p0013` drop-head removed |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: his-jewels-anonymous v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 23, caption-tail 1, rare-forms 1, serial-commas 1, missing-stop 1 — tools@ec0a360d1 2026-12-30` | — | Ready to publish |

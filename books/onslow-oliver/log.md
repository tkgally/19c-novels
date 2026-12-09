# Onslow, or the Protégé of an Enthusiast — Samuel Clark Oliver (1844)

IA: `onsloworprotegeo00gent` (Library of Congress; 234 leaves, 300 ppi).
Eligibility: re-checked 2026-12-03: complete Library of Congress scan (`_jp2.zip`, 0 internal deletes, hidden `[0, 233]`); 1844 English novel (`By a Gentleman of Alabama`, attributed by LC to Samuel Clarke Oliver, 1799–1848); no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, OBP, or web search; no post-1914 non-POD print edition.

## Status
Stage reached: Published v1 | Next step: none.

## Page map
`p0000` colour card · `p0001` front library cloth binding (`FT MEADE / GenColl`) · `p0002` LC bookplate · `p0003`–`p0004` blank flyleaf · `p0005` title page (`[i]`) · `p0006` copyright & printer verso (`[ii]`) · `p0007`–`p0008` Preface (`[iii]`–`iv`) · `p0009`–`p0226` body (`[5]`–`222`, double-column, `INTRODUCTORY CHAPTER.` through `CHAPTER LX.`) · `p0227`–`p0230` original 1844 printed paper wrappers & G. B. Zieber & Co. ads (bound at back, excluded from transcription) · `p0231` blank endpaper · `p0232` back library cover with barcode · `p0233` back colour card.
Scan check: all 6 contact sheets and 46 full-size leaves (incl. all 14 signatures `2`–`15`) checked 2026-12-03; problems: none (0 missing, 0 duplicated, 0 clipped, 0 illegible).

## Decisions
- Double-column layout on body pages `p0009`–`p0226` (single-column front matter `p0005`–`p0008`); transcribe left column top-to-bottom, then right column top-to-bottom.
- Published anonymously as “By a Gentleman of Alabama”; attributed to Dr. Samuel Clarke Oliver (1799–1848) of Montgomery, Alabama (Library of Congress catalogue).
- `worddiff.py` caught and restored a genuine 10-word dropped line on `p0076` (`he’s taken such a spite against you,`) missed by both Pro and Flash.
- Magnified 3× scan crops verified all judge/preflight spots: restored `p0128` `[[cont]]`, removed spurious `p0015` `[[cont]]`, fixed `p0189` `spell`, restored printed closing quotes on `p0060`/`p0190`, verified all 18 `rare-forms`, reduced `quote-balance` from 51 to 5 (only structural verse-split false alarms), and marked 119 unmistakable 1844 compositor typos and quotation-mark errors with `[[corr]]` (44 word/punctuation + 75 quotation marks).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-03 | Gemini Pro (`pro`) | 222/222 | 9 parallel batches; 0 recitation blocks, 0 fallback pages |
| Second pass | 2026-12-03 | Gemini Flash (`flash`) | 222/222 | 9 parallel batches; 21 corrections applied, 0 skipped, 1 `[[cont]]` removal (`p0128`) overturned on scan check |
| Blind judge | 2026-12-03 | Gemini Pro (`pro`) | 16 spots / 14 pp. | All 16 spots settled and verified on 3× crops (`p0025` speck, `p0062` `—T<sc>he</sc> T<sc>wo</sc> F<sc>oscari</sc>[[corr .”|.]]`) |
| Word diff & crops | 2026-12-03 | Gemini Pro (`pro`) | 222 | `worddiff.py` caught & restored 10-word dropped line on `p0076` (0 other drops); 119 `[[corr]]` marks (`quote-balance` 51→5, `misprints` 1→0) |
| Blind audit | 2026-12-03 | Gemini Pro (`pro`) | 6 | `p0091`, `p0097`, `p0169`, `p0197`, `p0211`, `p0215`; `29/30` (97%) recall, 0 candidates, 0 real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-03 | `preflight PASS: onslow-oliver v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 5, accents 2, rare-forms 8, serial-commas 1 — tools@dcabdf08 2026-12-03` | `29/30` (97%, 6 pp., 0 real errors) | First publication (49th novel; double-column 1844 edition; 62 reading divisions; HTML check removed `p0009` drop-head title above Introductory Chapter). |
| 2 | 2026-12-06 | `preflight PASS: onslow-oliver v2 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 5, accents 2, rare-forms 10, serial-commas 1 — tools@91d8c5d5 2026-12-06` | Quality audit #1 (`data/audits.json`) | Quality audit #1 (`audit-001`): fixed `p0064` `wrestling`→`wresting` and marked `p0093` `[[corr had.|had]]` and `[[corr king|king.]]`. |
| 3 | 2026-12-08 | `preflight PASS: onslow-oliver v3 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 5, accents 2, rare-forms 6, serial-commas 1 — tools@2f4aba4f 2026-12-08` | Quality audit #4 (`data/audits.json`) | Quality audit #4 (`audit-004`): restored dialect `wisitation` and marked stray printed closing quote `[[corr Forest Hill.”|Forest Hill.]]` on `p0139`. |
| 4 | 2026-12-09 | preflight PASS: onslow-oliver v4 — 0 to fix, 0 waived — tools@4142f46a 2026-12-09 | audit-005 | Fixed p0020 upon, p0070 prognosticators, p0152 [[corr chastisement.”|chastisement.]] |

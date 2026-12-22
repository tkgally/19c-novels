# My Early Adventures During the Peninsular Campaigns of Napoleon — Selina Bunbury (1834)

IA: `myearlyadventure00bunb` (The Library of Congress; 214 leaves).
Eligibility: re-checked 2026-12-22: original English historical novel published anonymously by Selina Bunbury (1802–1882) in 1834 (Boston: James Loring; first issued London 1833). Complete 300 ppi LC scan (`_jp2.zip` present, 214 leaves, pp. [5]–202 ending with `THE END.`). No free digital reading edition elsewhere; no post-1914 print edition.

## Status
Stage reached: Stage 4 complete (`preflight.py PASS`) | Next step: Publication (`publish.py`, `carousel.py`, `metrics.md`, `queue.json` by coordinator)

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (library binding, untitled)
- `p0002`: front endpaper (LC stamp)
- `p0003`–`p0004`: blank flyleaves
- `p0005`: half-title (`ADVENTURES IN PORTUGAL.`)
- `p0006`: blank verso
- `p0007`: title page (`MY EARLY ADVENTURES DURING THE PENINSULAR CAMPAIGNS OF NAPOLEON. ... BOSTON. JAMES LORING. 1834.`) — used for `images/cover.jpg`
- `p0008`: title verso (pencilled LC cataloguing marks only; blank in print)
- `p0009`–`p0206`: body text, printed pp. [5]–202 (continuous 1-to-1 leaf−4 = page; 13 chapters + Conclusion):
  - `p0009` (p. [5]): Chapter I (`A Return Home.`)
  - `p0017` (p. 13): Chapter II
  - `p0029` (p. 25): Chapter III
  - `p0052` (p. 48): Chapter IV
  - `p0067` (p. 63): Chapter V
  - `p0089` (p. 85): Chapter VI
  - `p0099` (p. 95): Chapter VII
  - `p0113` (p. 109): Chapter VIII
  - `p0130` (p. 126): Chapter IX
  - `p0140` (p. 136): Chapter X
  - `p0160` (p. 156): Chapter XI
  - `p0182` (p. 178): Chapter XII
  - `p0198` (p. 194): Chapter XIII
  - `p0202` (p. 198): Conclusion (ends `p0206` p. 202 `THE END.`)
- `p0207`–`p0209`: blank flyleaves
- `p0210`: preservation stamp (`BOOKKEEPER`)
- `p0211`: blank endpaper
- `p0212`: back cover (LC barcode)
- `p0213`: colour card (`hidden_leaves`)

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), 13 full-size leaves (`p0005`, `p0007`, `p0008`, `p0009`, `p0015`, `p0052`, `p0089`, `p0104`, `p0140`, `p0160`, `p0194`, `p0202`, `p0206`), and a pixel-height/width scan of all 214 leaves checked 2026-12-22; problems: none (0 missing, duplicated, clipped, or torn pages; crisp 300 ppi print throughout; no illustrations or ornaments).

## Decisions
- Transcription range: `p0005`–`p0206` (202 leaves: half-title through `THE END.`, omitting outer library boards, colour cards, and blank endpapers).
- `images/cover.jpg`: full-colour crop of title page `p0007` (565×1000, front cover is an untitled library rebinding).
- Chapter openings use initial capital + small capitals (e.g. `P<sc>eace</sc>`, `O<sc>ne</sc>`, `T<sc>hus</sc>`, `A<sc>my</sc> F<sc>itzgerald</sc>`).
- Single quotation marks are used throughout dialogue; double quotation marks appear for nested quotes and on the title page.
- All 11 Flash inline-markup edits (`p0057`, `p0059`, `p0067`, `p0069`, `p0136`, `p0144`, `p0146`, `p0148`, `p0153`, `p0191`, `p0205`) were inspected on magnified scan crops; all 11 were bogus Flash changes and restored to Pro’s verified markup.
- All 4 `judge` `sure: medium` spots (`p0016`, `p0027`, `p0078`, `p0179`), all 4 `quote-balance` spots (`p0083`, `p0088`, `p0091`/`p0092`, `p0107`), and all `misprints`/`rare-forms`/digit-sweep spots were verified on magnified scan crops:
  - Fixed 5 transcription errors (`p0075` `iu`→`in`, `p0136` `remembrauce`→`remembrance`, and 3 single-quote closing marks after `?` on `p0083`, `p0092`, `p0107`).
  - Marked 12 verified printer’s errors with `[[corr]]`: `p0009` `their their`→`their`, `p0015` `stiking`→`striking` and `1`→`I`, `p0024` `crowed`→`crowded` and `1`→`I`, `p0031` `steming`→`stemming`, `p0051` `bonuded`→`bounded`, `p0060` `despondng`→`desponding`, `p0088` `’`→`”`, `p0146` `recollectious`→`recollections`, `p0160` `whieh`→`which`, `p0199` `carlessness`→`carelessness`.
  - Removed drop-head title `MY ADVENTURES.` on `p0009` and formatted `p0007` title page line-by-line.
  - Confirmed remaining `preflight` observe items are benign: `hyphen-joins` (7 normal words split at page breaks), `joins` (1: `p0015` prose resuming after `<verse>` at foot of `p0014`), `serial-commas` (2 two-item pairs in summary), `missing-stop` (3 reverential `His`/`He` pronouns for God/Christ).
- `worddiff.py` against IA `myearlyadventure00bunb_djvu.txt`: 46,618 words, 0 dropped lines/words (4 flagged items are DjVu OCR noise on front/back endpapers and spaced `B O S T O N` on title page).
- Built HTML pages (`index.html`, `01.html` Title Page, `02.html` Chapter I, `15.html` Conclusion) visually inspected: clean layout, cover, TOC, display controls, corrections table, and IA page links.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-22 | Gemini Pro (`gemini-4-neon-medium`) | 202 (`p0005`–`p0206`) | 8 batches; 0 recitation blocks, 0 fallback pages; normalized (`35` files) |
| Verify | 2026-12-22 | Gemini Flash (`gemini-3.8-flash-tiered`) | 202 (`p0005`–`p0206`) | 8 batches; 51 corrections applied, 0 skipped; 11 markup edits checked on crops (all 11 reverted to Pro) |
| Judge | 2026-12-22 | Gemini Pro (`gemini-4-neon-medium`) | 34 pages (40 spots) | Blind A/B: 34 draft, 6 verified; 4 medium-confidence + quote/rare-form spots checked on magnified crops |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-22 | `preflight PASS: my-early-adventures-bunbury v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, joins 1, serial-commas 2, missing-stop 3 — tools@fef3964ca 2026-12-22` | — | Ready for publication |

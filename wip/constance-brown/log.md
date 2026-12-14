# Constance; or, The Merchant’s Daughter: A Tale of Our Times — John Walker Brown (1841)

IA: `constanceormerch00browiala` (University of California Libraries [UCLA]; 172 leaves, 400 ppi).
Eligibility: re-checked 2026-12-13 (see `data/queue.json`): original English domestic novel published anonymously in 1841 (copyright 1840; New York: Gould, Newman, and Saxton; Boston: Ives and Dennet, 1 vol., first ed.; by Rev. John Walker Brown, 1814–1849). Complete 400 ppi UCLA scan (`_jp2.zip` present), no free digital reading edition elsewhere, no post-1914 reset print edition (POD scan replicas only), published before 1914.

## Status
Stage reached: Stage 2 complete (`draft/` normalized, `verify/` batches prepared) | Next step: Gemini Flash verification on `wip/constance-brown/verify/batches/batch-01.md`..`batch-07.md`.

## Page map
- `p0001`: front cover (dark ribbed cloth, gilt-stamped “MERCHANT’S / DAUGHTER.”, UCLA barcode sticker top-left)
- `p0002`: University of California Los Angeles library bookplate
- `p0003`–`p0004`: blank front flyleaves (pencil call number on `p0003`)
- `p0005`: title page (“CONSTANCE, / OR / THE MERCHANT’S DAUGHTER. / A TALE OF OUR TIMES.”; epigraph; New York: Gould, Newman, and Saxton; Boston—Ives and Dennet. 1841.) — printed p. [1]
- `p0006`: copyright verso (“Entered according to the Act of Congress, in the year 1840, by GOULD, NEWMAN, AND SAXTON…”; “S. W. BENEDICT, PRINT.”) — printed p. [2]
- `p0007`: dedication (“TO ALL WHO ARE CHARGED WITH THE HIGH AND SACRED TRUST OF WOMAN’S EDUCATION, THIS LITTLE VOLUME IS RESPECTFULLY INSCRIBED.”; pencil call number and stamp `1732005`) — printed p. [3]
- `p0008`: epigraph poem (20 lines from Wordsworth, “I saw her upon nearer view…”) — printed p. [4]
- `p0009`: Preface — printed p. [5]
- `p0010`: blank verso of Preface — printed p. [6]
- `p0011`: Contents (Chapters I–XIV, pp. 9–151) — printed p. [7]
- `p0012`: blank verso of Contents — printed p. [8]
- `p0013`–`p0164`: novel text, Chapters I–XIV, pp. [9]–160 (152 pages, continuous pagination `leaf = printed + 4`, zero missing, duplicated, clipped, or torn pages):
  - Ch. I “Evil Tidings”: `p0013`–`p0027` (pp. [9]–23)
  - Ch. II “The Merchant in his Chamber”: `p0028`–`p0031` (pp. [24]–27)
  - Ch. III “A Family Scene”: `p0032`–`p0043` (pp. [28]–39)
  - Ch. IV “Hopes and Fears”: `p0044`–`p0054` (pp. [40]–50)
  - Ch. V “An Announcement—Sorrow and Consolation”: `p0055`–`p0063` (pp. [51]–59)
  - Ch. VI “A Proposal”: `p0064`–`p0071` (pp. [60]–67)
  - Ch. VII “A Mother’s Letter”: `p0072`–`p0081` (pp. [68]–77)
  - Ch. VIII “The Proposal Answered”: `p0082`–`p0087` (pp. [78]–83)
  - Ch. IX “The New Home”: `p0088`–`p0099` (pp. [84]–95)
  - Ch. X “New Friends—Good and Bad”: `p0100`–`p0119` (pp. [96]–115)
  - Ch. XI “The Country Church”: `p0120`–`p0134` (pp. [116]–130)
  - Ch. XII “The Sick Chamber—New Trials”: `p0135`–`p0144` (pp. [131]–140)
  - Ch. XIII “Death”: `p0145`–`p0154` (pp. [141]–150)
  - Ch. XIV “Mary Gregory’s Letter—Conclusion”: `p0155`–`p0164` (pp. [151]–160; concludes cleanly with `and ‘the still waters.’`)
- `p0165`: blank rear flyleaf
- `p0166`: UCLA date-due slip
- `p0167`: rear pastedown with library pocket and barcode
- `p0168`: rear cloth cover (blind-stamped)
- (`p0169` absent from IA archive and `scandata.xml`)
- `p0170`–`p0171`: colour calibration cards (`addToAccessFormats="false"`)
- `p0172`–`p0173`: white calibration cards (`addToAccessFormats="false"`)

Scan check: all 5 contact sheets (`sheet-01.jpg`–`sheet-05.jpg`), row-wise Pillow pixel-extent height scan across all 124 non-boundary body pages (`anomalies: []`, median text-block height 0.868), `scandata.xml` inside `scandata.zip` (zero `Delete` leaves; leaf numbering starts at `1`, `169` absent, `170`–`173` calibration cards hidden), `hocr_pageindex.json.gz` / `hocr_searchtext.txt.gz` viewer index verification (`p0005` = IA viewer `n4`), and 14 full-size leaves (`p0001`, `p0005`–`p0009`, `p0011`, `p0013`, `p0028`, `p0064`, `p0088`, `p0110`, `p0135`, `p0164`) inspected 2026-12-14; problems: none.

## Decisions
- `source.hidden_leaves`: `[0, 169, 170, 171, 172, 173]` — IA’s `_jp2.zip` and `scandata.xml` begin at leaf `1` (`0` absent), so including `0` aligns `render_html.py`’s 0-based IA viewer URLs (`p0005` → `n4`, `p0013` → `n12`, `p0164` → `n163`, verified against `hocr_pageindex.json.gz` and `hocr_searchtext.txt.gz`); `169` is absent and `170`–`173` have `addToAccessFormats="false"`.
- `images/cover.jpg`: full-colour title page (`p0005`) rather than the front cloth board (`p0001`), because `p0001` carries a prominent white UCLA barcode sticker across the upper-left corner and stamps only “MERCHANT’S DAUGHTER.” rather than the full title. No illustrations or decorative ornaments appear in the book.
- Draft range `--pages p0005-p0164` (160 leaves across 7 batches of 25): includes title page through final page (`p0010` and `p0012` are blank versos); excludes cover, library bookplate, blank endpapers, due-date slip, rear board, and calibration cards (`p0001`–`p0004`, `p0165`–`p0173`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (scan & cache) | 2026-12-14 | — | 172 | Scan 100% clean; Drive folder `1rrayZi6Dx6TVqKBEuP8LmpCSn8Ivy7t2` (5 parts, 38.5 MB); `images/cover.jpg` verified; 7 draft batches prepared (`p0005-p0164`) |
| Stage 2 (draft) | 2026-12-14 | Gemini Pro | 160 | 7/7 batches complete (`0` recitation blocks); `check-draft` 160/160, 0 folio mismatches, 0 `〓`; `normalize.py` updated 42 files; 7 verify batches prepared |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

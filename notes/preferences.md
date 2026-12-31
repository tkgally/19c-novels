# Tom’s decisions

## 2026-11-26 (project set-up)

- **Purpose:** a public, open-ended digital-editions project making lesser-known and forgotten novels written in English available to a wider public in readable, reliable formats (HTML web pages, EPUB, ODT, and JSON), dedicated to the public domain (CC0 1.0). (Updated 2026-12-24: now has a tentative target of 1,500 published novels; see below.)
- **Site name:** **Forgotten Novels** (`https://tkgally.github.io/19c-novels/`), covering novels published between 1700 and 1914 and echoing Tom’s July 14, 2021 Internet Archive blog post, [“Forgotten Novels of the 19th Century”](https://blog.archive.org/2021/07/14/forgotten-novels-of-the-19th-century/).
- **Starting seed list:** the fifty 19th-century novels in Tom’s 2021 Internet Archive blog post serve as a starting point **if they still qualify** under the four selection conditions (unlike JATSI in `travel-books`, the blog-post list is not an exemption from the eligibility rules).
- **Selection conditions (all required):**
  1. Complete, readable scans of the novel are available on the Internet Archive.
  2. Written in English and published between 1700 and 1914.
  3. Not available in digital reader editions elsewhere (such as Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or A Celebration of Women Writers; raw OCR and scholarly/subscription databases not formatted for immersive reading, such as EEBO-TCP and ECCO-TCP, do not count).
  4. Not republished in print since 1914 (print-on-demand scan reprints do not count; real reset, publisher’s, or scholarly editions do).
  5. Public domain: following Tom’s standing rule (2026-11-26), any author, artist, or illustrator of a book published before 1914 is assumed to have died more than 70 years ago.
- **Variety:** Gemini selects qualifying novels aiming for a wide variety of authors, themes, settings, and decades of publication, without preferring any particular demographic group.
- **Multi-volume novels (“three-deckers” and other multi-volume sets):** combined and published digitally as **single volumes**. In the HTML, EPUB, and ODT reading editions, the book opens with Volume I’s title page, and Volumes I, II, III, etc. are presented as Parts keeping each volume’s own chapter numbering underneath; later volumes’ title pages and front matter are preserved in the JSON only.
- **Design and adaptation from `travel-books`:** workflow, scripts, skills, editorial conventions, quality checks (`preflight.py`, `epubcheck`, LibreOffice ODT conversion, planted-error sampled audits), and website design are adapted from `tkgally/travel-books`, excluding parts specific to travel books (such as JATSI, travel route regions, and journey dates). The `travel-books` repository itself is never modified by this project.
- **Website lists and metadata:** each novel’s list entry shows a brief setting and time-period line under its title, author, and publication year; browse lists are organized by author and by publication decade (`dates.html`), with `books.html` listing all novels (and switching to newest + full lists as the shelf grows). EPUB and ODT downloads are hosted on GitHub Releases so the GitHub Pages site remains well under 1 GB.
- **Google Drive scan cache:** Internet Archive downloads and prepared working page images are cached in Tom’s Google Drive folder **“19C Novels”** (`1ecaIjeQldRJ8cfAD1-mGtNbofezQLbcy`), one subfolder per novel slug, so the Internet Archive’s servers are not hit repeatedly. Scans and working page archives are never committed to git.
  - **2026-11-28 (Tom):** Some previous sessions left Google Drive cache files unsorted at the root of “19C Novels” instead of inside per-book subfolders. Organize all unsorted Drive files into separate folders by book (one folder per novel slug), and update the documentation (and tooling if needed) so that Drive folder organization is always done properly in the future.
- **Models and multi-pass verification:** run by Gemini in Antigravity. Subagents use **Gemini Pro** (`pro`) for drafting, blind judging of disagreements, and planted-error sampled audits, and **Gemini Flash** (`flash`) for the second-pass verification check so two distinct models check each page, backed by Tesseract OCR comparisons, scan-crop inspection, and mechanical `preflight.py` checks.
  - **2026-11-28 (Tom, session with Claude as main model):** this session’s main agent is Claude Opus (Tom’s first Antigravity session with a non-Gemini main model), so `inherit` subagents are not Gemini and are not used for text roles. Because Gemini Pro drafts of *Loyal Traitors* kept hitting the recitation filter, Tom asked for a test of drafting one batch with the **Flash** tier; if Flash passes, it may draft the remaining pages, and then **Pro does the second pass on those pages** (never the same model as writer and sole checker). If Flash is also blocked, proceed with `ocr_fallback.py` and finish the novel at the project’s usual accuracy. (Flash passed the 7-page test with no blocks, so per Tom’s instruction to “run the other batches through” the passing model, the pages Pro had refused were also drafted by Flash, a different model, before any fallback; pages Flash also refuses go to `ocr_fallback.py`.)
- **Continuous evaluation and live deployment:** continuously monitor and evaluate transcription accuracy and pipeline performance, keep repository documentation (`RESUME.md`, `notes/`) current with the latest findings, and merge and deploy to `main` once all preflight checks and audits pass.

## 2026-12-06 (sampled re-transcription quality audits)

- **Replace planted-error audit with sampled re-transcription:** retire the per-book planted-error check (`audit_sample.py`) as the main quality measure and mandatory pre-publication gate. Instead, measure real residual error rates in already-published books via periodic stratified sampled re-transcription:
  1. Draw a reproducible (seeded) random sample of already-published pages across books, stratified by pipeline age (older vs. newer published books), print era/typography, OCR-fallback vs. direct drafting, and scan quality.
  2. Re-transcribe each sampled page independently from the page image, blind to the published text (routing any recitation-blocked page through `ocr_fallback.py` rather than dropping it).
  3. Compare the re-transcription against the published text word-by-word and markup-by-markup; inspect every discrepancy on the page image (magnified crops, blind A/B adjudication) to classify it as a confirmed published error, a re-transcription error, or genuinely ambiguous.
  4. Report confirmed published errors per 1,000 words, overall and per book, with 95% confidence intervals, classified by error type (misread letters, wrong words, modernized spellings, dropped/doubled words, punctuation, line-break hyphenation, italics/small capitals, structure/markup).
  5. Fix all confirmed errors in the published books (bumping versions and republishing) and feed recurring patterns back into transcription/proofreading prompts, lessons, or preflight checks.
  6. Maintain a running audit log in the repository (`data/audits.json`, `notes/audits.md`) and display the latest error rate, trend, and a short plain explanation of the method on the public About page (`site/about.md` / `tools/build_site.py`).
- **Sample size and cadence:** **96 pages (12 books × 8 pages)** for Audit #1 (baseline) and **60 pages (12 books × 5 pages)** every 10 newly published novels thereafter (subject to adjustment after Audit #1’s findings, balancing accurate transcriptions and adding more books equally).
- **Multi-model comparison to probe correlated blind spots:** in Audit #1 and once every five audit runs thereafter (and whenever Google releases relevant new models), re-transcribe using both **Gemini Pro** and a second model/tier (**Gemini Flash**) to compare speed, cost, and accuracy and check for model-specific correlated errors, deciding which model or models to use going forward based on the evidence.

## 2026-12-24 (tentative target and hosting limit)

- **Tentative target:** the project now has a tentative target of 1,500 published novels (previously open-ended).
- **Checking in near the target:** when the number of published novels starts to approach 1,500, ask Tom how long he wants to continue the project.
- **No end dates:** do not mention or calculate an end date anywhere in the repository or on the site; Tom will adjust the rate at which novels are added from time to time based on his token budget.
- **Flexible hosting limit:** treat Cloudflare’s current 100,000-file limit as flexible. Tom expects to be able to raise it by changing his hosting plan, so it is not a reason to stop adding novels or to choose novels with fewer volumes, chapters, or pictures.

## 2026-12-31 (one edition per novel and duplicate blocking)

- **One edition per novel:** publish only one edition of any given novel; do not publish reissues, revised editions, or retitled printings of a novel already on the site.
- **Strathmay duplicate (`strathmay-scott` / `castle-of-strathmay-scott`):** Honoria Scott’s *Strathmay; or, Scenes in the North* (1813, `strathmay-scott`) and *The Castle of Strathmay* (1814, `castle-of-strathmay-scott`) are the same novel reissued under a new title. Keep the 1814 edition (`castle-of-strathmay-scott`) after checking the 1813 corrections against the 1814 scan, noting its 1813 first appearance in `notes_on_text`, and republishing it. Remove the 1813 edition (`books/strathmay-scott/`, its carousel image, its entries in `data/published.json` and `data/carousel.json`, and its GitHub Release), move its `data/queue.json` row from `books` to `rejected` naming `castle-of-strathmay-scott`, and redirect its old web address to the 1814 edition if supported by the site setup. Leave past audit, metrics, and session records untouched, and do not touch its Google Drive folder.
- **Blocking repeats going forward:**
  - Add a tested tool comparing a novel’s text against every published novel by shared 8-word sequences (ignoring case, punctuation, and markup), measuring the share of the shorter text’s sequences found in the other and flagging matches at 10% or more.
  - Run the repeat check at two points: on the Internet Archive OCR text when vetting a candidate (before any transcription) and inside `tools/publish.py`, which must refuse to publish a match.
  - When vetting candidates, also check `books` and `rejected` in `data/queue.json` for the same author and for reissues under other titles.

## Questions for Tom

*(None at present.)*

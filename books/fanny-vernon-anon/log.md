# Fanny Vernon, or The Forlorn Hope; A Tale of Woe — Anonymous (1789)

IA: `bim_eighteenth-century_fanny-vernon-or-the-for_1789` (Internet Archive / Harvard College Library copy via Eighteenth Century microfilm `IA40313510-30`, N008353; 243 leaves, 800 ppi).
Eligibility: pre-1914 English novel (1789); complete, crisp 800 ppi scan on IA.

## Status
Stage reached: Published v1 (2026-12-15) | Next step: None.

## Page map
- `p0000`: Title page (`[i]`: *FANNY VERNON, OR THE FORLORN HOPE; A TALE OF WOE: CONTAINING Scenes of Horror and Distress that happened during the War in America.* / epigraphs from Otway and *Othello* / *LONDON: Printed for T. AXTELL, Cornhill. M.DCC.LXXXIX.*).
- `p0001`: Blank title-page verso (`[ii]`, with Harvard College Library `MAR 27 1922 / Subscription fund` stamp and shelfmark `19463...`; `[[blank]]`).
- `p0002`–`p0003`: *Introduction. An Allegory.* (pp. `[iii]`–`[ iv ]`).
- `p0004`–`p0143`: *Fanny Vernon, a Tale of Woe.* (pp. `[1]`–`[ 140 ]`, continuous narrative with no chapter breaks; bottom-right catchword on p. 140 is `THE`).
- `p0144`: Half-title *THE SOMERSETSHIRE STORY.* (unnumbered `[141]`, `reading: false`).
- `p0145`: Blank verso of half-title (`[142]`; `[[blank]]`).
- `p0146`–`p0240`: *The Somersetshire Story.* (pp. `[ 143 ]`–`[ 237 ]`, continuous narrative with no chapter breaks; ends with `FINIS.` on p. 237 followed below a horizontal rule by a publisher’s advertisement for *The Child of Woe*).
- `p0241`: Publisher’s advertisements (`NEW NOVELS, Just Published`: *Illusions of Sentiment* and *William of Normandy*, unnumbered `[238]`, `advertisements`).
- `p0242`: Blank verso of advertisement leaf (excluded).

**Page files:** 242 (`p0000`–`p0241`, incl. `p0001` & `p0145` `[[blank]]`; 240 transcribed text leaves; 35,993 words).

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), full header-strip verification of every printed page number (`[ iv ]`, `[ 2 ]`–`[ 237 ]`), 20 full-size leaves (`p0000`–`p0004`, `p0007`–`p0008`, `p0025`, `p0028`, `p0052`, `p0098`, `p0102`, `p0128`, `p0143`–`p0144`, `p0146`, `p0168`, `p0172`, `p0190`, `p0239`–`p0242`), and automated pixel-extent height/width/density scans across all 243 leaves checked 2026-12-15.
Problems: **none**. All 237 printed pages run continuously with zero missing, duplicated, torn, folded, or clipped leaves. Mild paper show-through on some thin leaves (e.g., `p0025`, `p0028`, `p0172`, `p0239`) remains completely legible at 800 ppi. On `p0028` (p. 25), an old reader’s ink stroke crosses through printed `regret` with a caret and marginal `negle[ct]` (transcribed printed `regret`, omitted manuscript mark).

## Typographic notes (1789 print)
- Long s (`ſ`) throughout -> normalized to `s`; full `f↔s` rare-word/confusable sweep + 91k-word corpus-vocabulary sweep completed in Stage 4.
- Centered bracketed page numbers (`[ 5 ]`, `[ iv ]`), no running heads.
- Bottom-right catchwords (including leading `“` on quoted catchwords) and centered printer’s signatures (`B`, `B 3`, `C`, `D`, `F 2`, `I`, etc.) omitted.
- Frequent running `“` repeated down the left margin of multi-line speeches and letters stripped to standard opening/closing quotation marks.
- Drop-cap openings followed by full capitals (`IF` on p. [iii], `THE` on p. [1] and p. 143) transcribed as plain capitals (`IF`, `THE`).
- Verse passages (rock epitaph on pp. 125–126) and epigraphs (title page Otway & *Othello*, Shakespeare on p. 5).
- No illustrations or pictorial ornaments (only plain horizontal rules).

## Decisions
- Complete 1789 single-volume edition contains both *Fanny Vernon, a Tale of Woe* (pp. 1–140) and *The Somersetshire Story* (pp. 143–237), continuously paginated with catchword `THE` on p. 140 linking directly to `THE SOMERSETSHIRE STORY.` on p. 141; both tales are included as reading divisions (`p0144` half-title + `p0145` blank verso marked `reading: false`).
- `p0240` (p. 237) carries the final 6 lines + `FINIS.` followed below a rule by a brief notice for *The Child of Woe*; kept on `p0240` as printed, with `p0241` marked `advertisements` (`reading: false`).
- `keep_hyphens`: `["p0073"]` (`mouse-deer`).
- All 11 judge spots, 4 draft `[[corr]]` marks, 22+ rare/unseen corpus words, 2–6 word repetitions, and all 7 `quote-balance` items verified on zoomed scan crops: fixed Flash/judge misread `œconomical` -> `economical` (`p0028`) and dropped resuming running `“` on `p0048`; retained printed `end` (`p0033`), `eft` (`p0108`), `Polly’s fame` (`p0207`), `FRANCES.”` (`p0093`), `linman` (`p0166`), and authentic 18c spellings/dialect; marked **29 unmistakable 1789 printer’s errors** with `[[corr printed|corrected]]`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 2 Draft | 2026-12-15 | Gemini Pro | 240 (`p0000,p0002-p0144,p0146-p0241`) | 10 batches, 0 recitation blocks; `check-draft` 240/240 OK; `normalize.py` changed 218 files; 0 folio mismatches, 0 `ſ`, 0 `〓`, 0 duplicates. |
| Stage 3 Verify | 2026-12-15 | Gemini Flash | 240 | 10 batches, `apply-verify` 240/240 (11 edits applied, 0 skipped, 0 unjudged markup/cont edits, 0 outliers); `review.py` -> 11 spots on 11 pages (`words: 7, punctuation: 4`). |
| Stage 3 Judge | 2026-12-15 | Gemini Pro (blind) | 11 spots / 11 pages | `verified: 8, draft: 3`; all 11 spots double-checked on zoomed scan crops (`p0028` restored `economical`; `p0008` `filently`, `p0066` `filk`, `p0134` `fought` confirmed wrong-sort `f` -> `[[corr]]`; `p0048` dropped resuming running `“`). |
| Stage 4 Review & Preflight | 2026-12-15 | Main worker + tools | 242 (`p0000`–`p0241`) | Added `[[blank]]` `p0001`/`p0145`; full `_djvu.txt` `worddiff.py` (0 dropped lines); `f↔s` + 91k-word corpus sweep + 2–6 word repetition sweep + zoomed crop verification -> 29 `[[corr]]` marks; `keep_hyphens: ["p0073"]`; visual Chrome HTML check of `index.html` and `01.html`–`04.html`; full `preflight.py` (with `epubcheck` 0/0/0 + LibreOffice ODT) PASS. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-15 | `preflight PASS: fanny-vernon-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, quote-balance 2, verse-joins 1, rare-forms 1, serial-commas 1 — tools@e3af23949 2026-12-15` | pending periodic corpus audit | First publication (35,993 words, 242 pages, 29 `[[corr]]`, 0 waivers). |

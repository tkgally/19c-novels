# Fanny Vernon, or The Forlorn Hope; A Tale of Woe — Anonymous (1789)

IA: `bim_eighteenth-century_fanny-vernon-or-the-for_1789` (Internet Archive / Harvard College Library copy via Eighteenth Century microfilm `IA40313510-30`, N008353; 243 leaves, 800 ppi).
Eligibility: pre-1914 English novel (1789); complete, crisp 800 ppi scan on IA.

## Status
Stage reached: Stage 2 complete (`240/240` Pro direct drafts normalized, 0 recitation blocks, 10 Flash verify batches prepared) | Next step: Stage 3 Flash verification via `@coordinator`.

## Page map
- `p0000`: Title page (`[i]`: *FANNY VERNON, OR THE FORLORN HOPE; A TALE OF WOE: CONTAINING Scenes of Horror and Distress that happened during the War in America.* / epigraphs from Otway and *Othello* / *LONDON: Printed for T. AXTELL, Cornhill. M,DCC,LXXXIX.*).
- `p0001`: Blank title-page verso (`[ii]`, with Harvard College Library `MAR 27 1922 / Subscription fund` stamp and shelfmark `19463...`; omitted from transcription).
- `p0002`–`p0003`: *Introduction. An Allegory.* (pp. `[iii]`–`[ iv ]`).
- `p0004`–`p0143`: *Fanny Vernon, a Tale of Woe.* (pp. `[1]`–`[ 140 ]`, continuous narrative with no chapter breaks; bottom-right catchword on p. 140 is `THE`).
- `p0144`: Half-title *THE SOMERSETSHIRE STORY.* (unnumbered `[141]`).
- `p0145`: Blank verso of half-title (`[142]`; omitted from transcription).
- `p0146`–`p0240`: *The Somersetshire Story.* (pp. `[ 143 ]`–`[ 237 ]`, continuous narrative with no chapter breaks; ends with `FINIS.` on p. 237 followed below a horizontal rule by a publisher’s advertisement for *The Child of Woe*).
- `p0241`: Publisher’s advertisements (`NEW NOVELS, Just Published`: *Illusions of Sentiment* and *William of Normandy*, unnumbered `[238]`).
- `p0242`: Blank verso of advertisement leaf (omitted from transcription).

**Transcribed range:** `0,2-144,146-241` (240 leaves: excludes only the 3 blank versos `p0001`, `p0145`, `p0242`).

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), full header-strip verification of every printed page number (`[ iv ]`, `[ 2 ]`–`[ 237 ]`), 20 full-size leaves (`p0000`–`p0004`, `p0007`–`p0008`, `p0025`, `p0028`, `p0052`, `p0098`, `p0102`, `p0128`, `p0143`–`p0144`, `p0146`, `p0168`, `p0172`, `p0190`, `p0239`–`p0242`), and automated pixel-extent height/width/density scans across all 243 leaves checked 2026-12-15.
Problems: **none**. All 237 printed pages run continuously with zero missing, duplicated, torn, folded, or clipped leaves. Mild paper show-through on some thin leaves (e.g., `p0025`, `p0028`, `p0172`, `p0239`) remains completely legible at 800 ppi. On `p0028` (p. 25), an old reader’s ink stroke crosses through printed `regret` with a caret and marginal `negle[ct]` (transcribe printed `regret`, omit manuscript mark).

## Typographic notes (1789 print)
- Long s (`ſ`) throughout -> normalize to `s`; run `f↔s` rare-word and proper-name sweep in Stage 4.
- Centered bracketed page numbers (`[ 5 ]`, `[ iv ]`), no running heads.
- Bottom-right catchwords (including leading `“` on quoted catchwords such as `“D we`, `“I have`, `“more`) and centered printer’s signatures (`B`, `B 3`, `C`, `D`, `F 2`, `I`, etc.) -> omit all.
- Frequent running `“` repeated down the left margin of multi-line speeches and letters (e.g., pp. 4–6, 49–52, 95–102, 236) -> strip repeats (`running_quotes.py`).
- Drop-cap openings followed by full capitals (`IF` on p. [iii], `THE` on p. [1] and p. 143) -> transcribe as plain capitals (`IF`, `THE`), not small caps.
- Verse passages (e.g., epitaph on pp. 125–126) and epigraphs (title page, Shakespeare extract on p. 5).
- No illustrations or pictorial ornaments (only plain horizontal rules).

## Decisions
- Complete 1789 single-volume edition contains both *Fanny Vernon, a Tale of Woe* (pp. 1–140) and *The Somersetshire Story* (pp. 143–237), continuously paginated with catchword `THE` on p. 140 linking directly to `THE SOMERSETSHIRE STORY.` on p. 141; both tales are transcribed in full as part of the volume.
- `p0240` (p. 237) carries both the final 6 lines + `FINIS.` and a publisher’s advertisement below a rule; transcribe full page in Stage 2 and decide exact handling of the trailing ad block in Stage 4.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 2 Draft | 2026-12-15 | Gemini Pro | 240 (`p0000,p0002-p0144,p0146-p0241`) | 10 batches, 0 recitation blocks; `check-draft` 240/240 OK; `normalize.py` changed 218 files; 0 folio mismatches, 0 `ſ`, 0 `〓`, 0 duplicates, 4 `[[corr]]` marks (`p0104`, `p0121`) to check in Stage 4. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

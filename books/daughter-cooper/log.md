# The Daughter: Or, The History of Miss Emilia Royston, and Miss Harriet Ayres — Maria Susanna Cooper (1775)

IA: `bim_eighteenth-century_the-daughter-or-the-his_cooper-maria-susanna_1775` (British Library; 289 leaves, 800 ppi).
Eligibility: re-checked 2026-12-04: complete 800 ppi BL scan on IA (`_jp2.zip`; 0 scandata gaps, 0 internal Deletes, continuous pp. [i]–vi, [1]–280 ending `FINIS.`); original 1775 English epistolary novel (revised from 1762 *Letters between Emilia and Harriet*; neither version on PG, Standard Ebooks, Wikisource, Faded Page, OBP, or CWW; only Gale ECCO / Kessinger POD facsimiles).

## Status
Stage reached: Published v1 | Next step: done

## Page map
- `p0000` title page (recto, unnumbered; source for `images/cover.jpg`)
- `p0001` blank verso (British Museum 1912 stamp)
- `p0002`–`p0005` Dedication (`To Lady Beauchamp Proctor.`, signed `Maria Susanna Cooper.`, pp. `[i]`–`iv`; headpiece ornament `p0002-1` on `p0002`)
- `p0006`–`p0007` Preface (`THE PREFACE.`, italic, pp. `[v]`–`vi`; headpiece `p0006-1` on `p0006`, tailpiece `p0007-1` on `p0007`)
- `p0008`–`p0287` Body text, pp. `[1]`–`280`, Letters I–XLIII ending `FINIS.` (headpiece `p0008-1` on `p0008`; drop-head title `THE DAUGHTER.` omitted)
- `p0288` blank rear flyleaf (omitted from transcription)

Scan check: all 8 contact sheets and 47 full-size leaves inspected 2026-12-04; problems: none blocking (minor under-inking at left margin of `p0284`–`p0285`, unambiguous in context and marked `[[supplied ...]]`).

## Decisions
- `images/cover.jpg` cropped from `p0000` (title page; no board/cover scan in archive).
- Four printer’s-ornament headpieces/tailpieces cropped from `p0002`, `p0006`, `p0007`, `p0008` (listed in `ornaments` so `p0006-1` and `p0008-1` follow `# The Preface.` and `# Letter I.`); single-row fleuron letter dividers omitted as typographic rules.
- Long `ſ` → `s`; omit bottom-right catchwords, running heads, signatures, and `p0008` drop-head title `THE DAUGHTER.`.
- Dedication `p0002` marked `"kind": "dedication"` so it renders in the reading editions; explicit TOC division title added for Letter VIII (`p0069`) where `Inclosed in the foregoing.` precedes `[[subtitle]]`.
- Stage 4 scan crops verified all 6 `judge/report.txt` items (resolving `p0268` `M<sc>r</sc>.`), removed kept catchword `you` on `p0146`, removed 9 stanza-break `[[cont]]` marks (`p0045`–`p0047`, `p0128`–`p0129`, `p0137`–`p0140`), formatted the 11-line blank-verse footnote continuation on `p0139` with ` / ` and `[[corr happy.|happy.”]]`, confirmed `keep_hyphens: ["p0094"]` (`ill-treated`), and marked 34 unmistakable 1775 printer’s errors with `[[corr]]`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-04 | Gemini Pro | 288 (`p0000`–`p0287`) | 0 recitation blocks, 0 fallback pages |
| Second pass | 2026-12-04 | Gemini Flash | 288 | 83 corrections applied, `0` skipped; `p0159` `[[cont]]` removal confirmed on scan |
| Blind judge | 2026-12-04 | Gemini Pro | 38 (65 spots) | 5 draft / 59 verified / 1 `neither` (`p0268` `M<sc>r</sc>.` resolved on crop) |
| Stage 4 checks | 2026-12-04 | Gemini Pro + tools | 288 | `worddiff.py` 0 dropped lines across 50,826 words; full long-`ſ` `f↔s` sweep clean; 9 stanza-break `[[cont]]` removed; `p0146` kept catchword removed; 34 `[[corr]]` marks; 1 `keep_hyphens` (`p0094`); 4 ornaments verified |
| Blind audit | 2026-12-04 | Gemini Pro | 6 (`--min-chars 450`: `p0101`, `p0112`, `p0171`, `p0225`, `p0248`, `p0284`) | `29/29` (`100%`) planted-error recall, `0` candidates, `0` real residual errors (5× crop confirmed `p0284` `[[supplied i]]n` already tagged) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-04 | `preflight PASS: daughter-cooper v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, verse-joins 8, rare-forms 9 — tools@efdfa1a8 2026-12-04` | `29/29` (100%), 0 real errors | First publication (54th published novel); 46 reading divisions (Title Page, Dedication, The Preface, Letters I–XLIII) |

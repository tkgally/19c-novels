# Second-Pass Verification Batch 5 (2 pages)

1. Read `/home/antigravity/tkgally/19c-novels/prompts/verify.md` carefully.
2. For each page below, view the scan image (`view_file`) AND view the draft `.txt` file (`view_file`), comparing every word, letter, punctuation mark, italic/small-caps tag, heading, paragraph join (`[[cont]]`), and footnote against the scan.
3. Write ONLY the corrections output to the `.corr` file: either the single word `NONE` if the draft matches the scan under the rules, or one JSON object per line: `{"find": "exact unique substring from draft", "replace": "corrected text"}`.
4. Never modernize old spellings (`shew`, `connexion`, `to-day`), and never pull roman brackets/parentheses inside `<i>…</i>`.

## Pages in this batch

- `p0100`: image `/tmp/novels/female-politician-anon/pages/p0100.jpg` | draft `/home/antigravity/tkgally/19c-novels/wip/female-politician-anon/draft/p0100.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/female-politician-anon/verify/p0100.corr`
- `p0101`: image `/tmp/novels/female-politician-anon/pages/p0101.jpg` | draft `/home/antigravity/tkgally/19c-novels/wip/female-politician-anon/draft/p0101.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/female-politician-anon/verify/p0101.corr`

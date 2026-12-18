# Second-Pass Verification Batch 14 (1 pages)

1. Read `/home/antigravity/tkgally/19c-novels/prompts/verify.md` carefully.
2. For each page below, view the scan image (`view_file`) AND view the draft `.txt` file (`view_file`), comparing every word, letter, punctuation mark, italic/small-caps tag, heading, paragraph join (`[[cont]]`), and footnote against the scan.
3. Write ONLY the corrections output to the `.corr` file: either the single word `NONE` if the draft matches the scan under the rules, or one JSON object per line: `{"find": "exact unique substring from draft", "replace": "corrected text"}`.
4. Never modernize old spellings (`shew`, `connexion`, `to-day`), and never pull roman brackets/parentheses inside `<i>…</i>`.

## Pages in this batch

- `p0332`: image `/tmp/novels/death-trust-halstead/pages/p0332.jpg` | draft `/home/antigravity/tkgally/19c-novels/wip/death-trust-halstead/draft/p0332.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/death-trust-halstead/verify/p0332.corr`

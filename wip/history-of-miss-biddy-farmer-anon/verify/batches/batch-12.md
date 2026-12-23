# Second-Pass Verification Batch 12 (1 pages)

1. Read `/home/antigravity/tkgally/19c-novels/prompts/verify.md` carefully.
2. For each page below, view the scan image (`view_file`) AND view the draft `.txt` file (`view_file`), comparing every word, letter, punctuation mark, italic/small-caps tag, heading, paragraph join (`[[cont]]`), and footnote against the scan.
3. Write ONLY the corrections output to the `.corr` file: either the single word `NONE` if the draft matches the scan under the rules, or one JSON object per line: `{"find": "exact unique substring from draft", "replace": "corrected text"}`.
4. Never modernize old spellings (`shew`, `connexion`, `to-day`), and never pull roman brackets/parentheses inside `<i>…</i>`.

## Pages in this batch

- `p0275`: image `/tmp/novels/history-of-miss-biddy-farmer-anon/pages/p0275.jpg` | draft `/home/antigravity/tkgally/19c-novels/wip/history-of-miss-biddy-farmer-anon/draft/p0275.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-miss-biddy-farmer-anon/verify/p0275.corr`

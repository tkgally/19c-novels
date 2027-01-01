# Second-Pass Verification Batch 7 (2 pages)

1. Read `/home/antigravity/tkgally/19c-novels/prompts/verify.md` carefully.
2. For each page below, view the scan image (`view_file`) AND view the draft `.txt` file (`view_file`), comparing every word, letter, punctuation mark, italic/small-caps tag, heading, paragraph join (`[[cont]]`), and footnote against the scan.
3. Write ONLY the corrections output to the `.corr` file: either the single word `NONE` if the draft matches the scan under the rules, or one JSON object per line: `{"find": "exact unique substring from draft", "replace": "corrected text"}`.
4. Never modernize old spellings (`shew`, `connexion`, `to-day`), and never pull roman brackets/parentheses inside `<i>…</i>`.

## Pages in this batch

- `p0157`: image `/tmp/novels/is-marriage-a-failure-jean/pages/p0157.jpg` | draft `/home/antigravity/tkgally/19c-novels/wip/is-marriage-a-failure-jean/draft/p0157.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/is-marriage-a-failure-jean/verify/p0157.corr`
- `p0158`: image `/tmp/novels/is-marriage-a-failure-jean/pages/p0158.jpg` | draft `/home/antigravity/tkgally/19c-novels/wip/is-marriage-a-failure-jean/draft/p0158.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/is-marriage-a-failure-jean/verify/p0158.corr`

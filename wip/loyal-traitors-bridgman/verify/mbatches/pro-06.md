# Second-pass verification pro 6 (4 pages)

1. Read `/home/antigravity/tkgally/19c-novels/prompts/verify.md` carefully.
2. For each page below, view the scan image (`view_file`) AND view the draft `.txt` file (`view_file`), comparing every word, letter, punctuation mark, italic/small-caps tag, heading, paragraph join (`[[cont]]`), and footnote against the scan.
3. Write ONLY the corrections output to the `.corr` file: either the single word `NONE` if the draft matches the scan under the rules, or one JSON object per line: `{"find": "exact unique substring from draft", "replace": "corrected text"}`.
4. Never modernize old spellings (`shew`, `connexion`, `to-day`), and never pull roman brackets/parentheses inside `<i>…</i>`.

## Pages in this batch

- `p0315`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0315.jpg` | draft `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0315.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/verify/p0315.corr`
- `p0317`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0317.jpg` | draft `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0317.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/verify/p0317.corr`
- `p0319`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0319.jpg` | draft `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0319.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/verify/p0319.corr`
- `p0320`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0320.jpg` | draft `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0320.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/verify/p0320.corr`

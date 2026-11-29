# Flash draft batch 3

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation", "model": "flash"}` to `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p0092`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0092.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0092.txt`
- `p0094`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0094.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0094.txt`
- `p0095`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0095.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0095.txt`
- `p0096`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0096.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0096.txt`
- `p0097`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0097.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0097.txt`
- `p0101`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0101.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0101.txt`
- `p0112`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0112.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0112.txt`
- `p0114`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0114.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0114.txt`
- `p0115`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0115.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0115.txt`
- `p0118`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0118.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0118.txt`
- `p0120`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0120.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0120.txt`
- `p0121`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0121.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0121.txt`

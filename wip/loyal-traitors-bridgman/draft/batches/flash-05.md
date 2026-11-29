# Flash draft batch 5

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation", "model": "flash"}` to `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p0159`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0159.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0159.txt`
- `p0172`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0172.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0172.txt`
- `p0189`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0189.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0189.txt`
- `p0192`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0192.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0192.txt`
- `p0193`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0193.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0193.txt`
- `p0195`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0195.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0195.txt`
- `p0196`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0196.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0196.txt`
- `p0197`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0197.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0197.txt`
- `p0199`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0199.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0199.txt`
- `p0200`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0200.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0200.txt`
- `p0203`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0203.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0203.txt`
- `p0204`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0204.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0204.txt`

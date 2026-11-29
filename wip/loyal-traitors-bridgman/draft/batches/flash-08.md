# Flash draft batch 8

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation", "model": "flash"}` to `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p0292`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0292.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0292.txt`
- `p0294`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0294.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0294.txt`
- `p0303`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0303.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0303.txt`
- `p0308`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0308.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0308.txt`
- `p0311`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0311.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0311.txt`
- `p0314`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0314.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0314.txt`
- `p0315`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0315.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0315.txt`
- `p0317`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0317.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0317.txt`
- `p0319`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0319.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0319.txt`
- `p0320`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0320.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0320.txt`

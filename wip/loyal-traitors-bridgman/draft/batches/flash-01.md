# Flash draft batch 1

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation", "model": "flash"}` to `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p0018`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0018.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0018.txt`
- `p0036`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0036.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0036.txt`
- `p0037`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0037.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0037.txt`
- `p0039`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0039.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0039.txt`
- `p0040`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0040.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0040.txt`
- `p0045`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0045.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0045.txt`
- `p0047`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0047.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0047.txt`
- `p0049`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0049.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0049.txt`
- `p0050`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0050.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0050.txt`
- `p0069`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0069.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0069.txt`
- `p0074`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0074.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0074.txt`
- `p0075`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0075.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0075.txt`

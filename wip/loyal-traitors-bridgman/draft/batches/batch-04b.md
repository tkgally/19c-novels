# Draft Transcription Batch 04b Flash test (7 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/log.jsonl` and continue to the next page.

- `p0102`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0102.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0102.txt`
- `p0103`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0103.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0103.txt`
- `p0104`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0104.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0104.txt`
- `p0105`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0105.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0105.txt`
- `p0106`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0106.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0106.txt`
- `p0107`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0107.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0107.txt`
- `p0108`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0108.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0108.txt`

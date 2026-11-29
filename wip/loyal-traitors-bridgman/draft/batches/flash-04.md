# Flash draft batch 4

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation", "model": "flash"}` to `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p0125`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0125.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0125.txt`
- `p0126`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0126.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0126.txt`
- `p0127`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0127.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0127.txt`
- `p0129`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0129.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0129.txt`
- `p0130`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0130.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0130.txt`
- `p0131`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0131.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0131.txt`
- `p0132`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0132.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0132.txt`
- `p0133`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0133.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0133.txt`
- `p0147`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0147.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0147.txt`
- `p0148`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0148.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0148.txt`
- `p0157`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0157.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0157.txt`
- `p0158`: image `/tmp/novels/loyal-traitors-bridgman/pages/p0158.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/loyal-traitors-bridgman/draft/p0158.txt`

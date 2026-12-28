# OCR Fallback Corrections Task

Read `/home/antigravity/tkgally/19c-novels/prompts/verify.md`. Each page below was first read by local Tesseract OCR (`*.raw.txt`), so running heads, page numbers, italics, small capitals, `[[cont]]`, headings, and misread letters need to be corrected against the scan image (`view_file`) using ONLY JSONL `{"find": ..., "replace": ...}` lines written to `*.corr`.

- `p0015`: image `/tmp/novels/wynville-madden/pages/p0015.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/wynville-madden/draft/_fallback/p0015.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/wynville-madden/draft/_fallback/p0015.corr`
- `p0017`: image `/tmp/novels/wynville-madden/pages/p0017.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/wynville-madden/draft/_fallback/p0017.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/wynville-madden/draft/_fallback/p0017.corr`
- `p0018`: image `/tmp/novels/wynville-madden/pages/p0018.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/wynville-madden/draft/_fallback/p0018.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/wynville-madden/draft/_fallback/p0018.corr`
- `p0019`: image `/tmp/novels/wynville-madden/pages/p0019.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/wynville-madden/draft/_fallback/p0019.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/wynville-madden/draft/_fallback/p0019.corr`
- `p0020`: image `/tmp/novels/wynville-madden/pages/p0020.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/wynville-madden/draft/_fallback/p0020.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/wynville-madden/draft/_fallback/p0020.corr`

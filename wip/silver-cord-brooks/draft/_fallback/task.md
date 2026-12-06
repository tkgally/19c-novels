# OCR Fallback Corrections Task

Read `/home/antigravity/tkgally/19c-novels/prompts/verify.md`. Each page below was first read by local Tesseract OCR (`*.raw.txt`), so running heads, page numbers, italics, small capitals, `[[cont]]`, headings, and misread letters need to be corrected against the scan image (`view_file`) using ONLY JSONL `{"find": ..., "replace": ...}` lines written to `*.corr`.

- `p1042`: image `/tmp/novels/silver-cord-brooks/pages/p1042.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/silver-cord-brooks/draft/_fallback/p1042.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/silver-cord-brooks/draft/_fallback/p1042.corr`

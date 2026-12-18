# OCR Fallback Corrections Task

Read `/home/antigravity/tkgally/19c-novels/prompts/verify.md`. Each page below was first read by local Tesseract OCR (`*.raw.txt`), so running heads, page numbers, italics, small capitals, `[[cont]]`, headings, and misread letters need to be corrected against the scan image (`view_file`) using ONLY JSONL `{"find": ..., "replace": ...}` lines written to `*.corr`.

- `p0220`: image `/tmp/novels/vestal-gray/pages/p0220.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/vestal-gray/draft/_fallback/p0220.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/vestal-gray/draft/_fallback/p0220.corr`

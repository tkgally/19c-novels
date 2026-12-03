# OCR Fallback Corrections Task

Read `/home/antigravity/tkgally/19c-novels/prompts/verify.md`. Each page below was first read by local Tesseract OCR (`*.raw.txt`), so running heads, page numbers, italics, small capitals, `[[cont]]`, headings, and misread letters need to be corrected against the scan image (`view_file`) using ONLY JSONL `{"find": ..., "replace": ...}` lines written to `*.corr`.

- `p0076`: image `/tmp/novels/white-passion-teetgen/pages/p0076.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/white-passion-teetgen/draft/_fallback/p0076.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/white-passion-teetgen/draft/_fallback/p0076.corr`
- `p0077`: image `/tmp/novels/white-passion-teetgen/pages/p0077.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/white-passion-teetgen/draft/_fallback/p0077.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/white-passion-teetgen/draft/_fallback/p0077.corr`
- `p0078`: image `/tmp/novels/white-passion-teetgen/pages/p0078.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/white-passion-teetgen/draft/_fallback/p0078.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/white-passion-teetgen/draft/_fallback/p0078.corr`
- `p0079`: image `/tmp/novels/white-passion-teetgen/pages/p0079.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/white-passion-teetgen/draft/_fallback/p0079.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/white-passion-teetgen/draft/_fallback/p0079.corr`

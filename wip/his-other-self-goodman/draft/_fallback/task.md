# OCR Fallback Corrections Task

Read `/home/antigravity/tkgally/19c-novels/prompts/verify.md`. Each page below was first read by local Tesseract OCR (`*.raw.txt`), so running heads, page numbers, italics, small capitals, `[[cont]]`, headings, and misread letters need to be corrected against the scan image (`view_file`) using ONLY JSONL `{"find": ..., "replace": ...}` lines written to `*.corr`.

- `p0028`: image `/tmp/novels/his-other-self-goodman/pages/p0028.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/his-other-self-goodman/draft/_fallback/p0028.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/his-other-self-goodman/draft/_fallback/p0028.corr`
- `p0145`: image `/tmp/novels/his-other-self-goodman/pages/p0145.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/his-other-self-goodman/draft/_fallback/p0145.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/his-other-self-goodman/draft/_fallback/p0145.corr`

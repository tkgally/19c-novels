# Twice Married: A Story of Connecticut Life — Calvin Wheeler Philleo (1855)

IA: twicemarriedstor00philiala (University of California Libraries; 296 leaves, numbered p0001–p0292, p0294–p0297).
Eligibility: re-checked 2026-12-21 (from queue.json): complete 400 ppi CDL scan with `_jp2.zip`; original English novel first published 1855 (anonymously; previously serialized in *Putnam’s Monthly*); no free digital reading edition elsewhere; no post-1914 trade or scholarly print edition; pre-1914 author rule met (Calvin Wheeler Philleo, 1822–1858).

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: Stage 5 publication (`tools/publish.py twice-married-philleo`)

## Page map
- p0001 front cover (blind-stamped cloth, untitled) · p0002 inside front cover (paste-down endpaper) · p0003 front free endpaper · p0004–p0006 blank flyleaves (p0005 has pencil "Philleo")
- p0007 title page (*TWICE MARRIED: A STORY OF CONNECTICUT LIFE.*, New York: Dix & Edwards, 10 Park Place; London: Sampson Low & Son, 1855; pencil "By C. W. Philleo") · p0008 copyright (Dix & Edwards, 1855) and printer imprint (Holman & Gray, Printers and Stereotypers)
- p0009 Advertisement (publishers' note on serialization in *Putnam’s Monthly*) · p0010 blank verso
- p0011–p0013 Preface (pp. [v]–vii, dated Suffield, Conn., Aug. 10, 1855) · p0014 blank verso
- p0015–p0044 Chapter I (pp. [1]–30)
- p0045–p0064 Chapter II (pp. [31]–50)
- p0065–p0082 Chapter III (pp. [51]–68)
- p0083–p0112 Chapter IV (pp. [69]–98)
- p0113–p0123 Chapter V (pp. [99]–109)
- p0124–p0153 Chapter VI (pp. [110]–139)
- p0154–p0178 Chapter VII (pp. [140]–164)
- p0179–p0195 Chapter VIII (pp. [165]–181)
- p0196–p0229 Chapter IX (pp. [182]–215)
- p0230–p0278 Chapter X (pp. [216]–264, ends cleanly)
- p0279–p0286 publishers' advertisements (*Putnam’s Monthly*, *Household Words*, Dix & Edwards)
- p0287–p0290 blank endpapers · p0291 inside back cover (library barcode) · p0292 back cover · p0294–p0295 colour/calibration targets · p0296–p0297 blank grey sheets

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), pixel-dimension check (0 outliers among 296 leaves, median 1079×1800), and 14 full-size leaves (`p0007`, `p0008`, `p0009`, `p0011`, `p0013`, `p0015`, `p0045`, `p0083`, `p0124`, `p0160`, `p0196`, `p0230`, `p0255`, `p0278`) checked 2026-12-21; printed pagination runs strictly continuously pp. [1]–264 (`printed_page = leaf - 14`) with 0 missing, duplicated, clipped, or torn text pages.

## Decisions
- Cover image (`images/cover.jpg`) taken from full-colour title page (`p0007`, 579×1000 px) because the front cloth cover (`p0001`) has no readable title. Carousel kind: `title`.
- No illustrations in the volume (only standard printer's rules on `p0009`, `p0011`, `p0015`).
- IA metadata misattributes author dates as `1787-1874` (his father, Reverend Calvin Philleo); the author is Calvin Wheeler Philleo (1822–1858).
- Transcribed `p0007-p0278` (272 leaves: title page, copyright, Advertisement, Preface pp. [v]–vii, Chapters I–X pp. [1]–264; omits boards, endpapers, trailing Dix & Edwards ads `p0279`–`p0286`, and calibration cards).
- Omitted drop-head title `TWICE MARRIED.` above `# Chapter I.` on `p0015` and restored `I<sc>n</sc>` opening small caps matching the scan and all other chapters.
- Configured `keep_hyphens: ["p0107", "p0235", "p0236"]` (`ever-present`, `old-fashioned`, `well-spiced`).
- Marked 15 verified original printer's errors with `[[corr]]` after scan inspection:
  - `p0056`: `[[corr possesion|possession]]`, `[[corr farm|farm.]]`
  - `p0065`: `[[corr form any|for many]]`
  - `p0069`: `[[corr burinng|burning]]`
  - `p0100`: `[[corr Cherry,|“Cherry,]]`
  - `p0101`: `[[corr She|“She]]`
  - `p0133`: `[[corr door|door.]]`
  - `p0196`: `[[corr asudden|a sudden]]`
  - `p0210`: `[[corr adozen|a dozen]]`
  - `p0215`: `[[corr him.|him.”]]`, `[[corr it splace|its place]]`
  - `p0225`: `[[corr asp lain|as plain]]`
  - `p0236`: `[[corr when|who]]`
  - `p0262`: `[[corr Why!”|Why!]]`
  - `p0278`: `[[corr lock|look]]`
- Kept Yankee dialect forms (`trowses`, `promp’`, `choosin’`, `larns`, `def`, `curous`, `ketches`, `wishin’`, `disappinted`, `’lotted`, `deceivin’`, `plottin’`, `reglarly`) and valid 19c words (`teats`, `swarth`) unmarked.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, check, cache, cover, prepare-draft) | 2026-12-21 | — | p0007–p0278 (272 leaves) | 296 total leaves; 0 scan defects; 8 draft batches prepared |
| Stage 2 (Pro draft + normalize) | 2026-12-21 | Gemini Pro | p0007–p0278 (272/272) | 0 recitation blocks |
| Stage 3 (Flash verify + blind Pro judge) | 2026-12-21 | Gemini Flash / Gemini Pro | p0007–p0278 (272/272) | 5 corrections, 0 skipped; judge 5/5 (4 verified, 1 draft) |
| Stage 4 (spot-reads, worddiff, preflight, HTML check) | 2026-12-21 | — | p0007–p0278 (272 leaves) | `worddiff.py`: 50,834 words, 0 dropped lines (only trailing ads after p0278); 15 `[[corr]]` marked; HTML visually checked; `preflight PASS` (epubcheck 0/0/0, ODT ok) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: twice-married-philleo v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, rare-forms 15, serial-commas 1, catchwords 1 — tools@8c77db863 2026-12-21` | — | Ready to publish |

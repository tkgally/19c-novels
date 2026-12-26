# The Garden at Monkholme: A Novel — log

- **Author:** Annie Armitt (1850–1933)
- **Published:** London: Samuel Tinsley & Co., 1878 (3 vols., first edition)
- **IA items:** `gardenatmonkholm01armi` (Vol. I, 298 leaves, 500 ppi UIUC), `gardenatmonkholm02armi` (Vol. II, 294 leaves, 500 ppi UIUC), `gardenatmonkholm03armi` (Vol. III, 320 leaves, 500 ppi UIUC) — 912 leaves total
- **Status:** Stage 3/4 complete — `preflight PASS: garden-at-monkholme-armitt v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, folios 4, rare-forms 1, serial-commas 2, missing-stop 1 — tools@ee1919f92 2026-12-26` (pending coordinator's 3-spot blind Pro judge at `wip/garden-at-monkholme-armitt/judge/tasks/INSTRUCTIONS.md` for `p0135`, `p2170`, `p2278` before publish)

## Eligibility re-check (2026-12-26)

- All three IA items present with `_jp2.zip`, `_scandata.xml`, and `_djvu.txt` (500 ppi UIUC scans).
- Title pages verified in order: `gardenatmonkholm01armi` (`p0005`) = `VOL. I.`, `gardenatmonkholm02armi` (`p1005`) = `VOL. II.`, `gardenatmonkholm03armi` (`p2005`) = `VOL. III.`.
- Endings verified: `p0287` = `END OF VOL. I.`, `p1284` = `END OF VOL. II.`, `p2278` = `THE END.` (each with Billing and Sons, Printers, Guildford, Surrey colophon).
- `scandata.xml` pageNumber continuity: zero gaps in Vols. I and II; only jump in Vol. III is body p. 270 -> publisher catalogue p. 4 (leaf 282).
- Pixel-extent scan across all 912 prepared leaves (`1107×1800`, height min=1800, max=1800, zero aspect outliers >0.05; shortest of 825 body leaves spans 1424 px vertically). All 23 contact sheets inspected visually — no torn, missing, duplicated, clipped, or blurred text leaves.

## Complete leaf / page map

### Volume I (`gardenatmonkholm01armi`, offset 0, `p0000`–`p0297`)
- `p0000`–`p0001`: Delete card, blind-stamped dark front cover (no readable title) — excluded
- `p0002`: Tipped-in later publisher’s review slip (`OPINIONS OF THE PRESS`, calling author “Author of ‘In Shallow Waters,’ &c.” [1885]; pencil note: “Continued on rear cover of Volume iii” -> `p2313`) — excluded
- `p0003`: Blank flyleaf with handwritten note — excluded
- `p0004`: Library bookplate (`University of Illinois`, `823 Ar54g v.1`) — excluded
- `p0005`: Title page (`VOL. I.`, 1878, Samuel Tinsley & Co., publisher monogram device) — KEEP (`cover.jpg` source)
- `p0006`: Blank verso of title page — excluded
- `p0007`: Contents of Vol. I (Part I Ch. I–V, Part II Ch. I–VI) — KEEP
- `p0008`: Blank verso of contents — excluded
- `p0009`: Part I half-title (`AN ALIEN LIFE`, epigraph Mrs. E. B. Browning; printed p. [1]) — KEEP
- `p0010`: Blank verso (printed p. [2]) — excluded
- `p0011`–`p0136`: Part I body text (printed pp. 3–128) — KEEP
- `p0137`: Part II half-title (`LOVE INSTEAD OF SOLITUDE`, epigraph Mrs. E. B. Browning; printed p. [129]) — KEEP
- `p0138`: Blank verso (printed p. [130]) — excluded
- `p0139`–`p0287`: Part II Ch. I–VI body text (printed pp. 131–279; ends `END OF VOL. I.` + colophon) — KEEP
- `p0288`–`p0297`: Blank endpapers, barcode, back cover, Delete card, Color/White cards — excluded

### Volume II (`gardenatmonkholm02armi`, offset 1000, `p1000`–`p1293`)
- `p1000`–`p1004`: Delete card, cover, blank, bookplate, blank — excluded
- `p1005`: Title page (`VOL. II.`) — KEEP (`reading: false`)
- `p1006`: Blank verso — excluded
- `p1007`: Contents of Vol. II (Part II Ch. VII–XII, Part III Ch. I–V) — KEEP (`reading: false`)
- `p1008`: Blank verso — excluded
- `p1009`–`p1164`: Part II Ch. VII–XII body text (printed pp. 1–156) — KEEP
- `p1165`: Part III half-title (`A LOST HAPPINESS`, epigraph Mrs. E. B. Browning; printed p. [157]) — KEEP
- `p1166`: Blank verso (printed p. [158]) — excluded
- `p1167`–`p1284`: Part III Ch. I–V body text (printed pp. 159–276; ends `END OF VOL. II.` + colophon) — KEEP
- `p1285`–`p1293`: Blank endpapers, barcode, back cover, Delete card, Color/White cards — excluded

### Volume III (`gardenatmonkholm03armi`, offset 2000, `p2000`–`p2319`)
- `p2000`–`p2004`: Delete card, cover, blank, bookplate, blank — excluded
- `p2005`: Title page (`VOL. III.`) — KEEP (`reading: false`)
- `p2006`: Blank verso — excluded
- `p2007`: Contents of Vol. III (Part III Ch. VI–XII, Part IV Ch. I–VIII) — KEEP (`reading: false`)
- `p2008`: Blank verso — excluded
- `p2009`–`p2138`: Part III Ch. VI–XII body text (printed pp. 1–130) — KEEP
- `p2139`: Part IV half-title (`WHAT WAS LEFT`, epigraph Mrs. E. B. Browning; printed p. [131]) — KEEP
- `p2140`: Blank verso (printed p. [132]) — excluded
- `p2141`–`p2278`: Part IV Ch. I–VIII body text (printed pp. 133–270; ends `THE END.` + colophon) — KEEP
- `p2279`–`p2312`: Samuel Tinsley & Co.’s October 1878 32-page publisher’s catalogue (plus title/notice leaves) — excluded
- `p2313`: Continuation of tipped-in `OPINIONS OF THE PRESS` review slip — excluded
- `p2314`–`p2319`: Barcode, back cover, Delete card, Color/White cards — excluded

## Notes / quirks

- **Four-part internal structure across three volumes:** The novel is divided into Parts I–IV (each with a Mrs. E. B. Browning epigraph on its own half-title leaf), where Part II continues from Vol. I into Vol. II (`Ch. VII–XII`) and Part III continues from Vol. II into Vol. III (`Ch. VI–XII`). During Stage 4, check whether `book.json` should keep the printed `Part I–IV` divisions as the primary `part` divisions (so chapter numbering `I–V`, `I–XII`, `I–XII`, `I–VIII` stays clean without duplicating chapters) and record volume boundaries in JSON/notes, or nest under Volumes I–III.
- **No interior illustrations:** Only the Samuel Tinsley & Co. monogram device (“MIND IS STRONGER THAN MATTER” / ST) on each title page and small decorative rules at Part/Chapter openings.
- **Later review slip:** `p0002` and `p2313` are from a later library-bound review slip referencing *In Shallow Waters* (1885); excluded.
- **Draft leaves:** 827 leaves total (`279` Vol. I + `277` Vol. II + `271` Vol. III).

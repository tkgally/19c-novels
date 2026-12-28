# The site as it grows

Built by `tools/build_site.py` into `_site/` and deployed to Cloudflare by `.github/workflows/pages.yml`, and served at `https://www.gally.net/forgotten-novels/` (since 2026-12-12; GitHub Pages before).

## Pages

| Page | Purpose | Built from |
|---|---|---|
| `index.html` | cover carousel (`carousel_html`), hidden `<h1>Forgotten Novels</h1>`, two short introductory paragraphs, link to `about.html` | `data/carousel.json`, `site/carousel/` |
| `books.html` | up to 30 novels: all novels by author + link to `dates.html` + queue; above 30 novels: 10 newest + links to `authors.html` and `dates.html` + queue | `books/*/book.json`, `data/queue.json`, `data/published.json` |
| `dates.html` | novels grouped by decade of publication (`1700s` … `1910s`) | `year` in `book.json` |
| `authors.html` | novels grouped alphabetically by author surname (written once more than 30 novels are published) | `authors[0].sort` |
| `about.html`, `json-format.html` | project explanation, editorial rules, Display settings, and JSON schema | `site/about.md`, `site/json-format.md` |
| `sitemap.xml` | the list of every page, for search engines; https://www.gally.net/sitemap.xml points to it (Tom, 2026-12-28) | the built site: `tools/make_sitemap.py`, run by the Pages workflow; tests `tests/test_make_sitemap.py` |
| `books/<id>/…` | novel index page (`index.html`), reading pages (`01.html`…), `<id>.json`, `images/` | `books/<id>/` |
| GitHub Releases (`book-<id>`) | `<id>-v<N>.epub` and `<id>-v<N>.odt` uploaded and removed from `_site/` by `tools/releases.py` so the site stays small (Cloudflare currently allows 100,000 files, none over 25 MiB; Tom expects to be able to raise the file limit by changing his hosting plan, and Gemini should tell him if the deploy workflow warns that the site has passed 90,000 files) | `_site/` during Actions build |

Each novel line in the lists shows `<cite>Short Title</cite>, Author (Year)` and on the second line `<span class="meta">Setting · Period</span>`.

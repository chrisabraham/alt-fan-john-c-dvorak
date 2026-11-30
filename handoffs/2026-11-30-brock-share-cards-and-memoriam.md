# Brock: share cards, site optimization, and an In Memoriam page

November 30, 2026. Chris asked Brock to make afjcd.org share correctly on
social media, to tighten the small static site, and then to add a sourced
In Memoriam page for John C. Dvorak. This repo has no AGENTS.md; the
house convention on commits is a name prefix, and existing commits are
authored as Chris Abraham.

What changed, all additive:

- 1200×630 PNG share cards (`og-card.png` for the charter pages,
  `og-card-memoriam.png` for the memorial), typographic, in the site's
  cream-and-double-rule style. Not SVG, because X and Facebook will not
  render SVG as `og:image`. Regenerator: `tools/make_cards.py`.
- Full Open Graph and Twitter `summary_large_image` tags, canonical URLs
  (already present), JSON-LD, favicons, and an apple-touch icon, on
  `index.html`, `why.html`, and `in-memoriam.html`.
- A new page, `/in-memoriam.html`, written from a sourced dossier. It
  does not rewrite the charter or the why page. Family details follow
  the Chapel of the Chimes obituary only. Unverified claims (including
  a medical cause of death stated as fact, a granddaughter's birth, the
  RSS-enclosure story attributed to Dvorak, and August Dvorak as uncle)
  were left off the page. The research record is in the working notes,
  not in this repository.
- Sitemap now lists all three pages. Added `humans.txt`, a custom
  `404.html`, skip links, focus styles, and a small site nav. why.html
  picked up the same link colors as the charter page. Chris's prose on
  the two existing pages was not rewritten.

Pages is still a plain static root, with `.nojekyll` and `CNAME` as
Eunice left them.

The PNG and ICO files are also stored as base64 text under `tools/encoded/`,
and `tools/decode_assets.py` writes them back. A small GitHub Action,
`.github/workflows/commit-share-card-images.yml`, decodes and commits them
if they are missing, because the usual GitHub connector used here cannot
push binary files. Once the images are on `main`, later text-only updates
do not need to touch them.

# Southern Scapes website: owner guide

Everything you can change lives in plain text files in the GitHub repo **SouthernScapes/southernscapes901.com**. Your GitHub login is the admin login, so there is no extra password or admin page for anyone to break into, and no credentials are in the website code.

## Changes that go live as soon as you save (no rebuild)

Edit these on github.com on the `main` branch (open the file, click the pencil, Commit changes). The site updates in about a minute.

| File | What it controls |
|---|---|
| `data/pricing.json` | Project Studio price ranges. Hidden until `"enabled": true` **and** the rates for that project type are filled in. Rates are dollars per unit (wall face sq ft, patio sq ft, drainage linear ft). Multipliers: `1` = no change, `1.15` = 15% more. Leave `null` for anything you don't want priced. |
| `data/experiments.json` | Headline and button tests on the homepage. Set `"active": true` to split visitors between variants A and B. |

## Changes that need a rebuild (ask Claude, or edit then ask Claude to publish)

These are on the `source` branch in `content/`:

| File | What it controls |
|---|---|
| `content/slides.json` | Homepage slideshow photos, order, captions, seconds per slide. Use photos at least 1000 px wide. |
| `content/reviews.json` | Google reviews shown on the site. Real reviews only. |
| `content/materials.json` | Material Library entries. Only list materials you install. |
| `content/case-studies.json` | Case studies. Empty fields are hidden. Only fill in true facts and measurements. |
| `content/problems.json` | “Not sure where to start?” problems and where each one points. |

Service page text, FAQs and the portfolio photo list are in `build.py` on the `source` branch. Ask Claude to change them.

## Educational articles

Not built yet. The plan is a `content/articles/` folder of simple text files that build into article pages with SEO markup. Tell Claude the first topic and it will set this up.

## Why not a CMS with a login page?

A hosted CMS (Decap, WordPress, etc.) needs either a login server or a subscription. With a site this size, editing these files is simpler, free and more secure.

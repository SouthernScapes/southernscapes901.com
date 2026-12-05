# Southern Scapes — Phase IV: Search visibility log

Status (2026-12-05): **on-site work LIVE** (commit `8dc8799`, approved by Kyle). Verified on the live domain: new titles, old indexed URLs 200, `/services/` + favicon fixed, sitemap 12 URLs / 210 images, no broken images, preview removed. **IndexNow:** key file live, all 12 public URLs submitted to Bing/IndexNow (HTTP 200, 2026-12-05).
Labels used below: **[Measured]** = observed directly, with source. **[Recommendation]** = my judgment. **[Needs Kyle]** = needs your account, answer or action.

---

## 1. Baseline audit (before)

### Indexing — [Measured, Google `site:` search in Kyle's browser, 2026-12-05]
- Google shows **4 pages** of southernscapes901.com: the homepage, /services/excavation, /services/custom-retaining-walls and /services/lawn-and-landscape.
- All 4 still show **old Jobber-era titles and descriptions** ("Excavation - Southern Scapes LLC"; homepage snippet mentions tree trimming, outdoor lighting and Mississippi). Google has not recrawled the new site yet.
- Not yet indexed: hardscaping, drainage, landscape design, Our Work, Materials, Studio, Piperton case study.
- Old URLs are safe: the indexed extensionless paths (`/services/excavation`) still return 200 with the new pages, so no redirects are needed and no authority is lost.

### Rankings — [Measured, Google in Kyle's browser near Eads; results vary by location and device]
| Search | Southern Scapes in top 20? | Who ranks |
|---|---|---|
| retaining wall contractor memphis tn | No | memphislandscapellc.com, BBB, downtobid, sanchezzlandscaping, Yelp, pictureperfectlandscapes, green-earthllc |
| retaining walls collierville tn | No | pippingerlandscapes, outdoorlivingmemphis, Yelp, BBB, green-earthllc, memphislandscapellc, Angi, pictureperfectlandscapes |
| hardscaping contractor memphis tn | No | Yelp, landscapeworkshop, lawhonlandscapedesign, BBB, green-earthllc, victorylandscapeservices, Houzz, hatcherlandscape |
| drainage contractor memphis tn | No | drainagesolutionsmemphis, memphistn.gov, shelbyyard, YellowPages, woodlandtree, memphislandscapellc, BBB |
| Southern Scapes LLC Eads TN (brand) | Yes, #1 + Business Profile | Shares the page with 5+ unrelated "Southern Scapes" companies |

No keyword volume, traffic or backlink figures are reported, because no tool with real data (Search Console, Ahrefs/Semrush) is connected. Nothing here is estimated.

### Google Business Profile — [Measured, public Google results]
- Exists and is verified: **SOUTHERN SCAPES LLC**, category **Landscaper**, **5.0 ★ from 5 reviews**, phone (901) 860-8957, website linked.
- **Hours show "Open 24 hours"**, which conflicts with the website's Mon–Fri 7:00–5:00.
- The description says "locally owned lawn care and landscaping company based in Eads, TN…" and leads with lawn care, which is the lowest-value service.
- Google's AI Overview shows a **$100-off "SCAPES100" offer through Dec 31, 2026** pulled from somewhere online. Confirm it is still valid.
- **Brand collision:** Google mixes in other "Southern Scapes" businesses (Columbia TN (931) number, Nashville, Huntsville AL, Lafayette LA).

### Directory / citation presence — [Measured, web search]
- HomeAdvisor has listings named "Southern Scapes LLC" (one mentions fence work and 10 years' experience; one lists excavation and landscape design). **[Needs Kyle]** confirm which are yours. The "10 years" claim conflicts with the site's founding date of 2023.
- None found yet on BBB, Houzz, Yelp or Angi for this business.

### Technical — [Measured, local build + live server checks]
| Check | Before | After |
|---|---|---|
| http→https, www→non-www | OK (single redirect) | unchanged |
| robots.txt | allows all, points to sitemap | unchanged (all crawlers, including AI search crawlers, allowed) |
| sitemap.xml | 12 URLs, every lastmod = build date | 12 URLs, real per-page lastmod (changes only when content changes), **210 images** |
| Canonicals | present, self-referencing | unchanged |
| Accidental noindex | none (404 page noindex on purpose) | none |
| /services/ | **404** | redirects to homepage services (noindex) |
| /favicon.ico | **404** | added |
| Unique titles / descriptions | yes | yes, rewritten to the keyword map |
| One H1 per page | yes | yes |
| Structured data | Business, Service, FAQ, Breadcrumb, Article | + WebPage on every page, service catalog, 12-town service area with states, Service images, logo object, contact point |
| Content without JavaScript | yes (static HTML) | yes |
| Photo filenames | 32 photos with random IDs (`b1y2pbk…webp`) | descriptive names (`sdr-35-pvc-drain-line-installation.webp`); old URLs still work |
| Lighthouse SEO | 100 on all public pages (Phase III) | re-verified after deploy |
| CLS | 0 | 0 |

### Competitor pattern — [Measured]
- **Directories own most of page one** (BBB, Yelp, Angi, Houzz, YellowPages, downtobid). Being listed on them is a direct route onto page one.
- **memphislandscapellc.com** appears for 3 of 4 priority searches. Its edge is structure, not quality: one narrow page per service (retaining wall installation, paver installation, drainage installation, grading, plus "commercial" versions) and 8 town pages (Collierville, Germantown, Piperton, Eads, Cordova, Bartlett, Southaven, Olive Branch). Its homepage has 4 H1 tags, about 580 words and basic schema.
- **pictureperfectlandscapes.com** promotes being a Belgard Authorized Contractor.
- Our advantage: deeper real content (construction anatomy, SDR 35 explanation, real job photos, the start-to-finish build story), faster pages and complete structured data. Our gaps: few reviews, a young domain, no directory listings, and fewer pages per service and town.

---

## 2. Keyword map (one primary theme per page, no overlap)
Priorities set by Kyle on 2026-12-05. Demand and competition are not measured; ask again once Search Console has data.

| Page | Primary theme | Supporting themes | Priority |
|---|---|---|---|
| Retaining walls | retaining wall contractor Memphis TN | retaining walls Collierville / Germantown, retaining wall repair & replacement, block retaining wall (Allan Block, Keystone, Belgard, Techo-Bloc), commercial retaining walls | Highest |
| Hardscaping | hardscaping contractor Memphis TN | paver patio installation, hardscaping Germantown TN, outdoor living areas, fire pits, steps, water features | Highest |
| Drainage | drainage contractor Memphis TN | French drain installation, standing water in yard, yard drainage, erosion control, dry wells, dry creek beds | Highest |
| Excavation | excavation contractor Memphis TN | grading contractor, yard leveling, land clearing, site preparation | High |
| Landscape design | landscape installation Memphis TN | landscape design Germantown / Collierville, sod installation, flower beds | Medium |
| Lawn & landscape | lawn care service | mowing, edging, seasonal cleanup | Lower |
| Home | Southern Scapes (brand) + outdoor construction Memphis | the three Highest themes as links | — |
| Our Work | retaining wall / patio / drainage projects | project photos (Google Images) | — |
| Materials | Allan Block / Keystone / Belgard / Techo-Bloc installer Memphis | flagstone, fieldstone, limestone, river rock | — |
| Piperton case study | retaining wall Piperton TN | raised patio | — |

## 3. Metadata (after)
| Page | Title | Description |
|---|---|---|
| Home | Retaining Walls, Patios & Drainage in Memphis, TN \| Southern Scapes | (unchanged, already strong) |
| Retaining walls | Retaining Wall Contractor in Memphis & Collierville, TN \| Southern Scapes | New retaining walls and failing-wall replacement in Memphis, Collierville, Germantown and Piperton. Compacted base, drainage stone and geogrid. Free estimates. |
| Hardscaping | Hardscaping & Paver Patios in Memphis & Germantown, TN \| Southern Scapes | Paver patios, outdoor living areas, fire pits, steps, walkways and water features in Memphis, Germantown and Collierville. Built on a compacted base. |
| Drainage | French Drain & Yard Drainage Contractor in Memphis, TN \| Southern Scapes | Standing water in your yard? French drains, catch basins, dry wells, dry creek beds and erosion control in Memphis and Collierville, built with SDR 35 pipe. |
| Excavation | Excavation, Grading & Land Clearing in Memphis, TN \| Southern Scapes | Excavation, grading, yard leveling, land clearing and site prep for homes and businesses in Memphis, Collierville, Eads and West Tennessee. |
| Landscape | Landscape Installation & Design in Memphis, TN \| Southern Scapes | Flower bed design and installation, sod, plants, stone borders and raised planters in Memphis, Germantown and Collierville, planned around your hardscape. |
| Lawn | Lawn Care & Landscape Maintenance in Memphis, TN \| Southern Scapes | (unchanged) |
| Our Work | Our Work: Retaining Wall, Patio & Drainage Projects \| Southern Scapes | (unchanged) |
| Materials | Allan Block, Keystone, Belgard & Techo-Bloc Installer in Memphis \| Southern Scapes | (unchanged) |
| Studio | Plan Your Retaining Wall, Patio or Drainage Project \| Southern Scapes | (unchanged) |
| Piperton | Retaining Wall & Raised Patio in Piperton, TN \| Southern Scapes | How Southern Scapes built a segmental block retaining wall and raised, level patio in Piperton, TN, photographed one year after install. |

Open Graph tags follow the titles and descriptions automatically.

## 4. On-site changes made (all built, tested, not yet live)
1. **Service area:** 12 owner-confirmed towns (Memphis, Collierville, Germantown, Piperton, Eads, Cordova, Lakeland, Arlington, Bartlett, Oakland, Rossville, Olive Branch MS) in the footer, homepage FAQ, the "communities served" count and all structured data, each with the correct state. West Memphis stays only where there is a real project.
2. **Location:** service-area business; town-level location (Eads, TN) only, no street address (owner decision).
3. **Homepage H1:** briefly changed to "Retaining walls, patios & drainage in Memphis, Tennessee"; **restored to the original "Expert landscaping, masonry & drainage in Memphis, Tennessee" at Kyle's request (2026-12-05).** The search title still leads with retaining walls.
4. **Owner-confirmed services added to content:** retaining wall repair/replacement, commercial work, outdoor living areas, fire pits, water features, yard leveling, land clearing, erosion control.
5. **14 new direct-answer FAQs**, all drawn from methods the site already documents (no invented credentials, prices or claims):
   - Retaining walls: block brands, why walls fail, commercial.
   - Hardscaping: why patios sink, pavers installed, outdoor living and water features, commercial.
   - Drainage: standing water, SDR 35 vs corrugated, French drain vs dry well, erosion control.
   - Excavation: land clearing and erosion.
   - Landscape: sod, designing around hardscape.
6. **Structured data:**
   - Business entity: alternateName, longer factual description, logo ImageObject, contactPoint, knowsAbout, 13-service OfferCatalog linking to service pages, 12 cities with states.
   - Every service: @id and image.
   - Every page: WebPage node.
   - No ratings or review markup (Google doesn't allow self-serving review stars for a business on its own site).
7. **Internal links:** retaining-wall page → Piperton case study (descriptive anchor). Wall and hardscape FAQs → Material Library.
8. **Image SEO:**
   - 32 Jobber photos now served as descriptive filenames (`/img/p/…`).
   - Service hero alt text now describes the actual photo.
   - All 210 project images listed in the sitemap for Google Images.
9. **Sitemap:** real lastmod dates kept in `content/lastmod.json`; image entries added.
10. **Fixes:** `/services/` 404 now redirects; `/favicon.ico` added.

Not changed: design, layout, animations, Studio, Jobber links, analytics.

## 5. Recommendation for approval: a few town pages (not built)
- Competitors rank partly on town pages. Google penalizes near-identical "doorway" pages, so I recommend **2–3 pages only, each built on real projects in that town**: Collierville and Piperton first (your stated main areas), then Germantown once there is a project to show there.
- Each page would show photos and descriptions of real jobs in that town, its typical soil and slope problems, and links to the service pages.
- **[Needs Kyle]** Approve, and tell me which jobs happened in which town.

## 6. Google Business Profile — recommendations (do NOT edit without approval)
1. **Fix hours:** change "Open 24 hours" to your real hours (the website says Mon–Fri 7:00 AM–5:00 PM).
2. **Categories:** Google allows 1 primary and up to 9 secondary categories. Type each into the editor and keep only those Google offers that truly match your work:
   - Primary: **Hardscaping contractor** if it appears in the list, otherwise keep **Landscaper**.
   - Secondary: Landscaper, Landscape designer, Excavating contractor, Drainage service, Masonry contractor, Lawn care service.
   - Don't add supplier categories (like "Retaining wall supplier"). You install walls; you don't sell block.
3. **Services list:** retaining wall installation, retaining wall repair & replacement, paver patio installation, outdoor living areas & fire pits, water features, French drain installation, yard drainage, erosion control, excavation, grading & yard leveling, land clearing, sod installation, landscape installation, lawn maintenance.
4. **Service areas:** the same 12 towns as the website. Keep the address hidden.
5. **Description (≤750 characters), draft:**
   > Southern Scapes LLC is a locally owned outdoor construction company based in Eads, TN. We build retaining walls, paver patios and outdoor living areas, and we handle excavation, grading, land clearing, French drains and yard drainage for homes and businesses across Memphis, Collierville, Germantown, Piperton, Cordova, Lakeland, Arlington, Bartlett, Oakland, Rossville and Olive Branch. Every wall and patio starts with a compacted base and proper drainage, so it stays level and holds up for decades. We install Allan Block, Keystone, Belgard and Techo-Bloc block and pavers along with natural stone. Request a free estimate online or call (901) 860-8957.
6. **Photos:** upload the same real project photos as the website, a few per month (they're already named and captioned).
7. **Posts (weekly or every other week):** one finished project with 2–3 photos and the town; seasonal topics (spring drainage checks before storms, fall patio and wall building); the Studio link. No stock images.
8. **Website link:** use the plain homepage URL. Optionally add `?utm_source=google&utm_medium=organic&utm_campaign=gbp` so GoatCounter can separate Maps visits from search visits.

### Review strategy (authentic only)
- Ask every finished customer, the same day, by text, with the direct review link (GBP → "Ask for reviews" → copy link).
- Never offer discounts or gifts for reviews; Google's policy prohibits it. Never write reviews for customers or filter who gets asked.
- Target: a steady flow (for example 2–4 per month) beats a burst. Mention the service and town in your reply.
- **Text template:**
  > Hi [Name], thanks again for trusting Southern Scapes with your [retaining wall / patio / drainage] project. If you have a minute, a Google review helps other homeowners in [town] find us: [link]. Thank you! – Kyle
- **Reply template (positive):**
  > Thank you, [Name]! We enjoyed building your [project] in [town]. Glad it's holding up well, and we're here if you ever need anything else.
- **Reply template (negative):**
  > [Name], thank you for telling us. I'm sorry the [issue] didn't meet your expectations. I'd like to make it right. Please call me directly at (901) 860-8957 so we can set up a time to look at it. – Kyle

## 7. Citation plan (consistent name, phone, website everywhere)
**Standard listing:** Southern Scapes LLC · (901) 860-8957 · https://southernscapes901.com · service-area business, Eads TN, no street address · same hours everywhere.

| Priority | Platform | Action | Cost |
|---|---|---|---|
| 1 | Google Business Profile | fix hours, categories, services, description (above) | free |
| 1 | Bing Places | import from Google Business Profile | free |
| 1 | Apple Business Connect | claim/create; feeds Apple Maps and Siri | free |
| 1 | Facebook page | match name, phone, website, hours, service area; add website link | free |
| 2 | BBB | free basic listing (accreditation is paid; your choice) | free / paid |
| 2 | Houzz | free pro profile with project photos (Houzz ranks for "hardscaping Memphis") | free |
| 2 | Yelp | claim free page (ranks for "retaining wall contractor Memphis"); ignore ad upsells | free |
| 2 | Nextdoor | free business page; neighbors recommend locally | free |
| 2 | HomeAdvisor / Angi | **[Needs Kyle]** verify which "Southern Scapes LLC" listings are yours; fix the name, phone, website and the "10 years" claim, or remove duplicates. Lead fees are optional | free profile |
| 3 | Chambers | Collierville, Germantown Area, Fayette County (Oakland/Rossville) chambers; membership is paid and includes a directory link | paid |

Avoid bulk citation services and low-quality directory blasts.

## 8. Backlink strategy (earned links only; no outreach sent without approval)
1. **Manufacturer contractor locators:** Belgard, Techo-Bloc, Allan Block and Keystone each run installer/contractor programs. Apply only for programs whose requirements you actually meet. A listing gives a high-authority, highly relevant link. (Picture Perfect Landscapes uses "Belgard Authorized Contractor" as a selling point.)
2. **Your suppliers:** **[Needs Kyle]** which stone yards and block dealers do you buy from? Many show local installers or project photos. Offer finished-project photos of their product.
3. **Chambers of commerce** (above): directory link plus local credibility.
4. **Local press and community:** sponsor a youth team or community event in Collierville or Eads (sponsor pages link out). Pitch a "how to keep your yard from flooding" tip to local news after big storms.
5. **Houzz project pages and Nextdoor** recommendations.
6. **Never:** buy links, use link networks or link exchanges, or post spam comments.

Draft outreach (for approval, not sent):
> Hi [Name], I'm Kyle with Southern Scapes in Eads. We install [Belgard/Techo-Bloc/…] that we buy from you, and we recently finished a [project] in [town]. If you ever feature local installers or customer projects, we'd be glad to share professional photos and details. Thanks, Kyle · (901) 860-8957 · southernscapes901.com

## 9. Search Console, Bing and measurement
**Status: not set up [Needs Kyle].** Steps (about 10 minutes):
1. Go to search.google.com/search-console and sign in with the Google account that manages the Business Profile.
2. Add property → **URL prefix** → `https://southernscapes901.com/`.
3. Choose **HTML file** verification and send me the file Google gives you (e.g. `google1234abcd.html`). I'll add it to the site with your OK. That avoids any DNS change.
4. After it verifies: Sitemaps → submit `sitemap.xml`. URL Inspection → "Request indexing" for the homepage and the 4 highest-priority pages (retaining walls, hardscaping, drainage, excavation).
5. Bing Webmaster Tools → "Import from Google Search Console" (1 click).

**Measurement:**
- GoatCounter (already live) counts visits, referrers, phone taps, estimate-button clicks and design-tool clicks. These are interest, not customers.
- Completed estimate requests are counted in Jobber (Requests), which is the real lead number.
- Each month, log: Search Console clicks and impressions by page and query, Business Profile calls and website clicks, GoatCounter estimate and phone clicks, Jobber requests, and jobs booked (from Jobber quotes approved).
- No new tracking was added.

## 10. 90-day plan
| Window | I can do (with your OK) | You do |
|---|---|---|
| Days 1–30 | ~~Publish Phase IV~~ (done); ~~IndexNow submission~~ (done; repeat after content changes); add the Search Console file; submit the sitemap; request indexing; fix anything Search Console reports | Set up Search Console; fix GBP hours, categories, services and description; claim Bing, Apple and Facebook consistency; start asking every customer for a review |
| Days 31–60 | Build 2–3 approved town pages from real projects; expand the Piperton case study; add a second case study (the 6-photo wall build) | Houzz, Yelp, Nextdoor and BBB listings; verify the HomeAdvisor duplicates; contact suppliers and manufacturers; send project details for case studies |
| Days 61–90 | Read Search Console: pages with impressions but low clicks get title/description rewrites; pages ranking 8–20 get content and internal-link help; Lighthouse re-check | Keep reviews and GBP posts steady; decide on chamber membership |

No ranking timeline is guaranteed. Map rankings also depend heavily on how close the searcher is to the business, which no website change can alter.

## 11. Outstanding — needs Kyle
1. ~~Approve publishing Phase IV.~~ Done 2026-12-05.
2. Set up Search Console and send the verification file.
3. Approve and make the Google Business Profile edits (hours first).
4. Confirm real business hours.
5. Is the SCAPES100 offer valid through 12/31/2026?
6. Which HomeAdvisor "Southern Scapes LLC" listings are yours?
7. Supplier and manufacturer names for backlink outreach.
8. Piperton case study details: wall length/height, block brand, the problem before, challenges.
9. Where was the 6-photo construction-story job (town only)? It could become a second case study.
10. Approve 2–3 town pages, and say which jobs were in which town.

## 12. Rollback
- Live before Phase IV: `df8a1bc`. Revert the Phase IV publish commit, or reset to `df8a1bc`, and push. Pages restore in about a minute.
- Old image URLs (`/img/j/`) and all old page URLs keep working after Phase IV, so a rollback can't break anything already indexed.

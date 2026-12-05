# Phase III — The Pursuit of Perfection: progress log

Scope: audit, refine and verify the existing site. No new features.
Status: **technical pass complete; on /preview/ awaiting owner approval. Live site unchanged.**

## Rollback
- Live (`main`) before Phase III: commit `4e4b44d` ("Portfolio captions from owner"). Phase III has not touched `main` except the noindex `/preview/` folder.
- To undo a later publish: `git revert <publish commit>` on `main` (or `git reset --hard 4e4b44d && git push --force-with-lease`), then wait about a minute for GitHub Pages.
- Source for every state is on the `source` branch.

## Measurement method
Lighthouse 12 (mobile simulation: Moto G Power, slow 4G), local static server. Best Practices is 96 everywhere only because the test environment cannot reach the GoatCounter script (one console network error). The 404 page is noindex on purpose, so its SEO score is expected to be low.

## Before → after (Lighthouse, mobile)
| Page | Perf | Accessibility | Page weight |
|---|---|---|---|
| Home | 94 → 95 | 97 → 100 | 477 KB → 735 KB* |
| Our Work | 95 → 97 | 91 → 100 | 11.7 MB → 0.96 MB |
| Materials | 100 → 100 | 84 → 100 | 3.6 MB → 2.6 MB |
| Studio | 98 → 100 | 92 → 100 | 774 KB → 757 KB |
| Retaining walls | 91 → 96 | 96 → 100 | 482 KB → 458 KB |
| Drainage | 80 → 88 | 100 → 100 | 1.4 MB → 0.77 MB |
| Piperton case study | 80 → 95 | 96 → 100 | not recorded → 0.55 MB |

\* The home page grew because self-hosted fonts replaced Google Fonts (one less third-party connection, no layout shift) and later slides now load on demand at the right size.

All 13 pages: Accessibility 100, SEO 100 (except intentional noindex 404), CLS 0.

## Fixes made
### Performance
- Responsive images everywhere: generated 700/1200 sizes for every Jobber photo, srcset + accurate `sizes` on gallery, slideshow, case studies, service heroes, materials and cards.
- Intrinsic width/height added to every `<img>` at build time. This fixed lazy loading on the portfolio, where dimensionless images had collapsed and *all 50 were downloading*.
- Case study and CTA band now use WebP instead of 530–560 KB JPEGs.
- Slideshow: first slide preloads with `imagesrcset`; later slides load with srcset when shown.
- Above-the-fold case-study card is no longer lazy (it is the LCP).
- Re-encoded 8 heavy Jobber originals (−272 KB).
- Self-hosted fonts with preload; removed the Google Fonts round trip.

### Accessibility / WCAG 2.2 AA
- Contrast: bronze text on light backgrounds → `--bronze-tx #7d5e35`; gold buttons use dark text; case-study headings fixed.
- Studio secondary buttons showed white text on the browser's grey default. Fixed.
- Heading order fixed (screen-reader h2s on materials, work and 404).
- Saved button: accessible name now matches its visible label.
- Breadcrumb links underlined; `aria-current` on the current page in menus.
- Tap targets ≥24 px (slideshow controls, hero meta, story progress).
- Content stays visible with JavaScript off (0 of 27 reveal blocks hidden).

### Hero / layout
- Slide order and per-device crops (`pos` / `pos_m`); chip no longer stretches full width; slideshow arrows aligned; headline wrap fixed.

### Studio
- Number boxes now snap back to the allowed range when you leave the field (typing −50 or 999999 used to leave the bad text showing).

### Code
- Removed a dead duplicate line in `est()`; removed one-off edit scripts. Rebuilt output was byte-identical.

## Verified (pass)
- 9 widths (320, 375, 390, 430, 768, 1024, 1440, 1920, 2560) × 13 pages: 0 horizontal overflow.
- 13 pages desktop + mobile: 0 JavaScript errors, including with analytics blocked.
- Studio: all 6 project types; invalid input (negative, huge, zero, empty, 1e9) → no NaN/undefined; no prices shown (pricing.json disabled); state survives reload; brief downloads; works with storage blocked.
- Jobber estimate form and client-login links open correctly (loaded only; nothing submitted).
- Slideshow advances on desktop and phone with right-sized images.

## Known gaps / honest notes
- Drainage (88), Landscape design (89) and Lawn (92) are below 95 on simulated slow-4G. Their hero photos are 1050 px Jobber originals that phones need at roughly 720 px. Getting higher would mean visibly softer photos. Real-device load on GitHub's CDN is faster than the simulation.
- Cross-browser: tested in Chrome only. Safari, Firefox and real iOS/Android are untested from this environment; the owner should spot-check on an iPhone.
- The Jobber client hub lists a Cordova address, while the site says Eads. That's an owner decision.

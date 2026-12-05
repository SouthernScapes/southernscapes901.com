# Measurement plan

Nothing is tracked yet. The site only pushes events into `window.dataLayer`, which does nothing until an analytics tool is connected with your approval.

## Three kinds of numbers. Don't mix them up.

1. **Intent (clicks).** Someone tapped a button. Not a lead.
2. **Leads.** A request actually arrived: a Jobber request was submitted, a text came in, a call connected.
3. **Revenue.** A quote turned into a booked job in Jobber.

## Events already on the site

| Event | Kind | Fires when |
|---|---|---|
| `phone_click` | Intent | Any phone number is tapped (`link_location` says which one) |
| `estimate_click` | Intent | Any Request an Estimate button is tapped |
| `design_tool_click` | Intent | Yard designer link is tapped |
| `studio_type`, `studio_step` | Engagement | Project type chosen / each Studio step first used |
| `studio_send_intent` | Intent | Text brief, or Copy brief & open form, tapped (`method`) |
| `studio_download`, `studio_share` | Engagement | Brief downloaded / share link copied |
| `problem_select` | Engagement | A “Not sure where to start?” problem picked |
| `anatomy_part`, `anatomy_explode` | Engagement | Construction anatomy used |
| `collection_save`, `collection_open` | Engagement | Photo/material saved, collection opened |
| `material_compare` | Engagement | Material added to compare |
| `hero_slide_change` | Engagement | Visitor changed slideshow photo |
| `experiment_view` | Test | Visitor saw headline variant A or B |

## Measuring actual leads

- **Estimate requests.** The form is on Jobber's site, so this site can't see submissions. Count them in Jobber (Requests). To attribute them, ask Jobber support whether the request form can redirect to a thank-you page after submit. If it can, add `southernscapes901.com/thanks.html` and count visits to it as completed requests.
- **Phone calls.** A tap isn't a call. For real call counts, use a call-tracking number (CallRail or similar, paid) or Google Business Profile call stats.
- **Texted Studio briefs.** These arrive as texts on your phone. Each brief has a "Plan link" line, so you can tell which texts came from the Studio.
- **Booked jobs.** In Jobber, record where each client came from ("Website", "Google", "Facebook"…). Compare jobs by source monthly.

## To turn on analytics (needs your OK)

1. Create a free Google Analytics 4 property and a Google Tag Manager container.
2. Give Claude the GTM container ID. It adds the GTM snippet and maps the events above to GA4 events.
3. Mark `estimate_click`, `phone_click` and `studio_send_intent` as key events, labeled as intent.
4. Connect Google Search Console for search traffic and keywords.

## Testing headlines and buttons

`data/experiments.json` → `"active": true`. Each visitor gets variant A or B and keeps it. Compare `estimate_click` per visitor between variants in GA4 over at least 4 weeks and a few hundred visitors per variant before deciding. Don't call a winner on small numbers.

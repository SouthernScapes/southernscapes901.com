#!/usr/bin/env python3
"""Southern Scapes site generator. Run: python3 build.py [outdir]
Optional: set SS_EMAIL to show a contact email in the footer and business data."""
import html, json, os, re, shutil, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
SITE = "https://southernscapes901.com"
CF = "https://d13cw1lxlociqy.cloudfront.net/"
LOGO = CF + "0u2lvlkdppscua3dp1kuhgfzr9o8"
EST = "https://clienthub.getjobber.com/hubs/fea1fa29-923f-487a-bf44-989da8cf4bed/public/requests/1830272/embedded_new"
LOGIN = "https://clienthub.getjobber.com/client_hubs/fea1fa29-923f-487a-bf44-989da8cf4bed/login/new?source=share_login"
DES = "https://design.aquihere.com/embed.html?partner=soutgr9dwx"
TEL, TELH = "(901) 860-8957", "tel:+19018608957"
EMAIL = os.environ.get("SS_EMAIL", "").strip()
FB = "https://www.facebook.com/profile.php?id=61575877397636"
IG = "https://www.instagram.com/southernscapes901/"
AREAS = ["Memphis", "Germantown", "Collierville", "Bartlett", "Cordova", "Lakeland", "Arlington", "Eads", "Piperton"]
TODAY = datetime.date.today().isoformat()
e = html.escape

def im(x):
    return x if x.startswith('img/') else CF + x

PHOTOS = [  # (src, caption, category)
 ("img/hero.jpg", "Segmental block retaining wall, one year after install. Piperton, TN", "walls"),
 ("img/wall-side.jpg", "Raised patio and retaining wall system. Piperton, TN", "walls"),
 ("rlbocs0aio5hwh7x788akqzs7trs", "Lakeside retaining wall by a dock", "walls"),
 ("cqtxfbfhabf6obolihm2g2nx9r0r", "Patio wall at sunset", "walls"),
 ("c18ilhbqxu5op26df3zfy5zjlhwk", "Front yard wall at a brick home", "walls"),
 ("z7inpjinhua50il82bydo72sy0li", "Retaining wall project", "walls"),
 ("g9srp16iqps968mreragb905hzpt", "Wood retaining wall beside a brick house", "walls"),
 ("8oktomi87ob2mi7klgvjhzbqw6fi", "Retaining wall project", "walls"),
 ("h1bxhxiwy3k7m7idgjbv5theom41", "Retaining wall project", "walls"),
 ("bw9s64obcpdcehcicek9m3birywi", "Retaining wall project", "walls"),
 ("2f2e0i5cbf4c2xw524hg7o8vi2eg", "Paver patio with outdoor bar and stacked stone fireplace", "hardscape"),
 ("cyuud5nagzztcti9oc45uwtfh5yu", "Gray paver patio with a seat wall and stone veneer", "hardscape"),
 ("o2hxcihh9asbk5en9mkvth66ytox", "Oklahoma steps for easy patio access", "hardscape"),
 ("ek3mfxivk0cew04oj7l348dmegyc", "Two-tier paver entry with a charcoal border", "hardscape"),
 ("9flyawg20p29542ranwntbjenctr", "Side yard pavers with slate rock beds and turf", "hardscape"),
 ("d7m630dyn0jnyk0b0aldolz1s7vl", "Tan paver walkway with new sod", "hardscape"),
 ("img/patio.jpg", "Courtyard paver patio with a charcoal soldier course border", "hardscape"),
 ("35kzt6tut6kt7vf954ki96ffvfom", "Hardscape project", "hardscape"),
 ("agpp22nuddqeskw0x9b4f0vlsc0l", "Hardscape project", "hardscape"),
 ("qqltpvgamkal5aixxf1d98fkd25r", "Hardscape project", "hardscape"),
 ("urbqwbxa1g5hgf651opel85os3no", "River rock dry creek bed", "drainage"),
 ("pqjbpip5tn2dns1tip9mjgazy9ag", "SDR 35 PVC drain line installation", "drainage"),
 ("47t8idair957fxtk2gvvrj3id93y", "Dry well installation", "drainage"),
 ("l56so3f8p17myjbgf1kuqh7i03wq", "Drainage project", "drainage"),
 ("drrdi1sb39h7zgpbv2thbm8uywci", "Drainage project", "drainage"),
 ("b1y2pbk2pqiplgafmepgyuy84rc8", "Drainage project", "drainage"),
 ("ca1pdafl12upp7e1v70dix9kjann", "Grading and excavation project", "excavation"),
 ("u4xctcz4wh1ee6j56kuh0nf2z8h4", "Grading and excavation project", "excavation"),
 ("5xu5em8vwe5g052yfvxlm4yfkvhn", "Grading and excavation project", "excavation"),
 ("r6qdqc4icgrvikl18itj4idptngq", "Raised planter wall with built-in lights", "landscape"),
 ("dj5eonokdsdz6rq6ccjaaygf9mxo", "Stacked stone flower bed", "landscape"),
 ("yi3pdigaocit8j9adxzsz4ef80xh", "Privacy flower bed, West Memphis", "landscape"),
 ("zzz5ssl5wlqh7rd803irhehcu7we", "Freshly mowed lawn with striped patterns", "lawn"),
 ("ylyrnyehk8o6ro2w1rpt4xhxxv7u", "Mower on a freshly striped lawn", "lawn"),
 ("gvpvdbxdneyqea3vzjpe3avte2ay", "Maintained lawns along a suburban street", "lawn"),
 ("xrpcj2rlm9sq5nb8s3mokyfq4zu6", "Lawn maintenance", "lawn"),
 ("9udr2sheubnugnbekmy5beeqxx9o", "Lawn maintenance", "lawn"),
 ("nfyj2zvmvefqp050azzh8js1zel8", "Lawn maintenance", "lawn"),
]
CATS = [("walls", "Retaining Walls"), ("hardscape", "Hardscaping"), ("drainage", "Drainage"),
        ("excavation", "Excavation"), ("landscape", "Landscape"), ("lawn", "Lawn")]
CATNAME = dict(CATS)

WALL_LEGEND = [("Capstone", "Secured with adhesive for a clean, finished top."),
 ("Wall blocks", "Each course steps back slightly into the hill to resist soil pressure."),
 ("Geogrid", "Reinforcement layers tie taller walls into the soil behind them."),
 ("Drainage stone", "Clean gravel lets water drain instead of building pressure."),
 ("Filter fabric", "Keeps soil from clogging the drainage stone."),
 ("Compacted backfill", "Placed and compacted in layers."),
 ("Perforated drain pipe", "Carries water out at the base of the wall."),
 ("Buried first course", "Locks the bottom of the wall in place."),
 ("Leveling pad", "Compacted gravel set level so the wall starts true.")]
PATIO_LEGEND = [("Pavers", "Laid tight in your pattern and border."),
 ("Polymeric sand joints", "Lock pavers together and resist weeds."),
 ("Bedding sand", "A thin, screeded layer the pavers settle into."),
 ("Compacted base", "Crushed stone compacted in layers. This is what keeps a patio from sinking."),
 ("Geotextile fabric", "Separates the base from the soil so it stays firm."),
 ("Compacted subgrade", "Native soil excavated and compacted."),
 ("Edge restraint", "Holds the border so pavers can't spread."),
 ("Slope away from the house", "Built-in fall so rain runs off, away from your foundation.")]

def legend(items):
    return '<ol class="legend">' + ''.join(f'<li><span><b>{e(a)}</b>{e(b)}</span></li>' for a, b in items) + '</ol>'

def diagram_block(p, which=("wall", "patio"), uid="d"):
    data = {"wall": ("Retaining wall", "wall-section.svg", "Cross-section of a segmental block retaining wall", WALL_LEGEND, 660, 560),
            "patio": ("Paver patio", "patio-section.svg", "Cross-section of a paver patio", PATIO_LEGEND, 660, 400)}
    tabs, panels = '', ''
    for i, k in enumerate(which):
        name, f, alt, lg, w, h = data[k]
        if len(which) > 1:
            tabs += f'<button role="tab" id="{uid}-t{i}" aria-selected="{str(i==0).lower()}" aria-controls="{uid}-p{i}">{e(name)}</button>'
        lab = f' aria-labelledby="{uid}-t{i}"' if len(which) > 1 else f' aria-label="{e(name)} diagram"'
        panels += (f'<div class="panel" id="{uid}-p{i}" role="tabpanel"{lab}{"" if i==0 else " hidden"}>'
                   f'<div class="diagram"><img src="{p}img/{f}" alt="{e(alt)}" width="{w}" height="{h}">{legend(lg)}'
                   f'<p class="diagram-note">Typical section for illustration. Final design depends on height, soil and site conditions.</p></div></div>')
    t = f'<div class="tabs" role="tablist" aria-label="Construction diagrams">{tabs}</div>' if tabs else ''
    return t + panels

SERV = [
 dict(slug="custom-retaining-walls", name="Custom Retaining Walls", short="Retaining Walls", cat="walls",
  card="8oktomi87ob2mi7klgvjhzbqw6fi", hero="img/hero.jpg",
  blurb="Standard and engineered walls with proper base preparation, reinforcement and drainage, built to hold grade for the long run.",
  title="Retaining Wall Contractor in Memphis, TN | Southern Scapes",
  desc="Custom retaining walls in Memphis, Collierville, Germantown and West Tennessee. Proper base prep, drainage and reinforcement. Call (901) 860-8957.",
  h1="Custom retaining walls in Memphis, TN",
  sub="Engineered for strength, proper drainage, and long-term durability while enhancing the structure and appearance of your property.",
  intro="A retaining wall is only as good as what's behind and beneath it.",
  problems=["Sloped yards with little usable space", "Soil washing out and eroding a grade", "Leaning, bulging or failing walls", "Elevation changes between the house, patio and lawn", "New walls that need to match an existing home or wall"],
  approach=("diagram", ("wall",)),
  feats=[("Structural Integrity", ["Our retaining walls are built with structural integrity as the top priority. We construct both standard and engineered retaining walls designed to meet structural requirements and handle significant soil pressure when needed. With proper base preparation, reinforced construction methods, and integrated drainage systems, every wall is built for long-term stability, performance, and durability."]),
   ("Increased Property Value", ["A professionally built retaining wall not only solves grading and elevation challenges, but also enhances curb appeal and overall property value. By creating usable space, improving drainage, and adding clean structural lines to your landscape, a properly constructed retaining wall becomes both a functional solution and a long-term investment in your property."]),
   ("Maximize Your Usable Outdoor Space", ["Our specialized retaining walls are designed to transform sloped or uneven areas into functional, usable space. By creating level surfaces and properly managing elevation changes, we help you reclaim more of your yard for patios, landscaping, or open lawn areas, all while ensuring long-term structural stability and proper drainage."])],
  faqs=[("Do you offer lighting with your retaining walls?", "<p>Yes. We can incorporate professional landscape lighting directly into your retaining wall design. From integrated wall lights and step lighting to accent fixtures that highlight stonework and surrounding features, our lighting solutions enhance visibility, safety, and overall curb appeal while complementing the structure of the wall.</p>"),
   ("Do you remove and replace failing retaining walls?", "<p>Yes. We remove and replace failing or improperly installed retaining walls with structurally sound solutions built for long-term performance. Our process includes evaluating the cause of failure, such as poor drainage, inadequate base preparation, or soil pressure, and rebuilding the wall with proper compaction, reinforcement, and drainage systems to prevent future issues.</p>"),
   ("Can you match the existing wall or home exterior?", "<p>Yes. We can match existing retaining walls or complement your home's exterior using a variety of materials, colors, textures, and design options. Whether you're looking to maintain a consistent look or upgrade the overall appearance, we offer solutions that blend seamlessly with your property while maintaining structural strength and durability.</p>")],
  cta="Schedule a retaining wall estimate"),
 dict(slug="hardscaping-and-masonry", name="Hardscaping & Masonry", short="Hardscaping", cat="hardscape",
  card="35kzt6tut6kt7vf954ki96ffvfom", hero="2f2e0i5cbf4c2xw524hg7o8vi2eg",
  blurb="Paver patios, walkways, steps, seat walls and stonework set on a compacted base so they stay level and sharp for decades.",
  title="Hardscaping & Paver Patios in Memphis, TN | Southern Scapes",
  desc="Paver patio installation, walkways, steps, seat walls and stone masonry in Memphis, Germantown, Collierville and West Tennessee. Call (901) 860-8957.",
  h1="Hardscaping & paver patios in Memphis, TN",
  sub="Hardscaping designed around your yard and built to hold up for decades.",
  intro="Most patio failures start underground.",
  problems=["Bare or worn areas that should be usable outdoor space", "Patios and walkways that have sunk or shifted", "Entries and walkways that need clean structure", "Steps between levels of the yard", "Seat walls, outdoor bars and fireplaces"],
  approach=("diagram", ("patio",)),
  feats=[("Longevity", ["Stone and pavers hold up to heat, freezes, and heavy use for decades. No rot, no warping, no constant upkeep. Just an outdoor space that looks as good in 20 years as it does today."]),
   ("Local Expertise in Tennessee", ["Serving Shelby and Fayette County with trusted knowledge of local climate and styles."])],
  faqs=[], cta="Plan your patio or hardscape project"),
 dict(slug="excavation", name="Grading & Excavation", short="Excavation", cat="excavation",
  card="u4xctcz4wh1ee6j56kuh0nf2z8h4", hero="ca1pdafl12upp7e1v70dix9kjann",
  blurb="Land clearing, grading, trenching and site preparation with the right equipment and careful elevation control.",
  title="Excavation & Grading Contractor in Memphis, TN | Southern Scapes",
  desc="Land clearing, grading, trenching and site prep for residential and commercial projects in Memphis and West Tennessee. Call (901) 860-8957.",
  h1="Grading & excavation in Memphis, TN",
  sub="Southern Scapes LLC provides reliable excavation solutions for your land development needs.",
  intro="Every lasting project depends on correct grade.",
  problems=["Overgrown lots that need clearing", "Uneven ground and poor slope", "Water that pools because of grade", "Site prep for patios, walls, driveways and pads", "Trenching for drainage"],
  approach=("steps", [("Evaluate the site", "Soil conditions, existing grade and surrounding structures."),
                      ("Clear", "Underbrush, small trees and unwanted vegetation removed safely."),
                      ("Grade", "Slope and elevation shaped for drainage and stability."),
                      ("Prepare", "A clean, stable surface ready for hardscape, landscape or construction.")]),
  feats=[("Land Clearing", ["Our land clearing services prepare your property for new construction, landscape installation, or site development. We remove underbrush, small trees, and unwanted vegetation efficiently and safely, leaving a clean, workable surface ready for grading or building."]),
   ("Expert Grading and Site Preparation", ["Our expert grading services ensure your property has the proper slope, elevation, and foundation for long-term stability and performance. Every site is evaluated and adjusted with attention to soil conditions and surrounding structures, ensuring accurate elevation control and a finished surface that performs reliably over time."]),
   ("Reliable and Safe Operations", ["We operate with well-maintained equipment, clear planning, and disciplined jobsite practices to ensure each job is completed efficiently and responsibly. Our team prioritizes safe execution, organized work areas, and consistent communication."])],
  faqs=[("What types of excavation projects does Southern Scapes handle?", "<p>Southern Scapes handles a wide range of residential and commercial excavation projects. Our services include site preparation, grading and leveling, drainage correction, trenching, land clearing, foundation prep, driveway and pad preparation, and excavation for hardscape and retaining wall installations.</p>"),
   ("Are your excavation services suitable for both small and large projects?", "<p>Yes. Southern Scapes handles excavation projects of all sizes, from minor drainage corrections and trenching to full site preparation, grading, and land clearing operations. Every project is approached with the same level of precision, planning, and attention to detail.</p>")],
  cta="Start your site work the right way"),
 dict(slug="drainage-solutions", name="Drainage Solutions", short="Drainage", cat="drainage",
  card="l56so3f8p17myjbgf1kuqh7i03wq", hero="urbqwbxa1g5hgf651opel85os3no",
  blurb="French drains, catch basins, channel drains, dry wells and dry creek beds that move water away from your home for good.",
  title="Drainage Contractor in Memphis, TN | French Drains | Southern Scapes",
  desc="French drains, catch basins, channel drains, dry wells and dry creek beds in Memphis and West Tennessee. Built with SDR 35 pipe. Call (901) 860-8957.",
  h1="Drainage solutions in Memphis, TN",
  sub="Professionally installed French drains, catch basins, channel drains, dry wells, and more, built to keep water away from your foundation and your yard dry year-round.",
  intro="Drainage is a system, not just a pipe.",
  problems=["Standing water after rain", "Soggy spots that never dry out", "Runoff toward your foundation", "Downspouts with nowhere to drain", "Erosion from concentrated runoff"],
  approach=("steps", [("Find the source", "Roof runoff, grade, low spots and where water collects."),
                      ("Choose the system", "French drain, catch basin, channel drain, dry well or dry creek bed, matched to the property."),
                      ("Use pipe that lasts", "Rigid SDR 35 PVC holds its slope and resists crushing where corrugated pipe sags."),
                      ("Send it somewhere safe", "Water is carried to a proper outlet or dispersed through a dry well.")]),
  feats=[("Built to last", ["Corrugated pipe sags, crushes, and clogs. SDR 35 is rigid, smooth-wall PVC that holds its slope, resists crushing, and keeps water flowing for decades."]),
   ("Dry wells", ["Dry wells are a great way to disperse water when there are no other options."]),
   ("Dry riverbeds", ["Aesthetics and functionality: a river rock bed moves runoff away and looks great doing it."])],
  faqs=[], cta="Fix the water problem at the source"),
 dict(slug="landscape-design-and-installation", name="Landscape Design & Installation", short="Landscape Design", cat="landscape",
  card="dj5eonokdsdz6rq6ccjaaygf9mxo", hero="r6qdqc4icgrvikl18itj4idptngq",
  blurb="Flower bed design, plants, sod, mulch, stone borders and raised planters, planned to work with your hardscape.",
  title="Landscape Design & Installation in Memphis, TN | Southern Scapes",
  desc="Flower bed design and installation, sod, plants, mulch, stone borders and raised planters in Memphis and West Tennessee. Call (901) 860-8957.",
  h1="Landscape design & installation in Memphis, TN",
  sub="Full flower bed design and installation, sod, plants and stone, planned around your property and built to last.",
  intro="Good planting starts with good structure.",
  problems=["Empty or tired flower beds", "Bare soil that needs new sod", "Privacy along a property line", "Beds that need stone borders or raised planters", "Lighting to show off the work at night"],
  approach=("steps", [("Plan the layout", "Bed shapes, plant choices and stonework that fit the property."),
                      ("Prepare the ground", "Old growth removed, soil prepped and edges defined."),
                      ("Install", "Plants, sod, stone borders and mulch."),
                      ("Finish clean", "Crisp edges and a cleaned-up site.")]),
  feats=[("Planned around your property", ["Beds, borders and plantings laid out to frame the house, add privacy where you want it, and work with the way you use the yard."]),
   ("Hardscape and planting together", ["Because we build walls, patios and drainage too, the planting plan and the structure underneath it are designed as one project."]),
   ("Finished details", ["Stacked stone borders, raised planters and built-in lighting give beds a finished, permanent look."])],
  faqs=[], cta="Plan your new landscape"),
 dict(slug="lawn-and-landscape", name="Lawn & Landscape Maintenance", short="Lawn Maintenance", cat="lawn", minor=True,
  card="xrpcj2rlm9sq5nb8s3mokyfq4zu6", hero="zzz5ssl5wlqh7rd803irhehcu7we",
  blurb="Mowing, edging, trimming, mulch and seasonal cleanups to keep the property sharp year-round.",
  title="Lawn & Landscape Maintenance in Memphis, TN | Southern Scapes",
  desc="Professional mowing, edging, shrub trimming, mulch and seasonal cleanups in Memphis, Lakeland, Germantown, Collierville and Bartlett. Call (901) 860-8957.",
  h1="Lawn & landscape maintenance in Memphis, TN",
  sub="Consistent mowing, detailed edging, fresh mulch and seasonal cleanups that keep your property sharp all year.",
  intro="Maintenance is about consistency.",
  problems=["Lawns that need consistent, even mowing", "Edges that need defining", "Leaves and debris after each season", "Beds that need fresh mulch", "Shrubs that need trimming"],
  approach=("steps", [("Mow right", "Proper cutting height and sharp blades for healthy turf."),
                      ("Edge and trim", "Detailed edging for a clean, defined finish."),
                      ("Seasonal cleanups", "Leaf removal and debris cleanup as the seasons change."),
                      ("Refresh beds", "Mulch and bed upkeep to keep the landscape organized.")]),
  feats=[("Professional Mowing", ["Our professional mowing services are designed to keep your lawn clean, even, and consistently maintained throughout the season. We focus on proper cutting height, sharp blade performance, and detailed edging to promote healthy turf growth and a well-defined finish."]),
   ("Enhance Curb Appeal", ["A well-maintained lawn and landscape make a strong first impression. Our services are designed to keep your property clean, manicured, and visually appealing through consistent mowing, detailed edging, fresh mulch, and seasonal cleanups."]),
   ("Seasonal Maintenance & Care", ["From leaf removal and debris cleanups to bed refreshing and routine landscape upkeep, we ensure your lawn and landscape stay healthy, organized, and prepared for each season."])],
  faqs=[("What areas do you serve for lawn and landscape services?", "<p>Southern Scapes LLC proudly serves West Memphis AR, Memphis TN, Lakeland TN, Germantown TN, Cordova TN, Collierville TN, Bartlett TN, and Arlington TN.</p>"),
   ("What types of landscaping services do you offer?", "<p>We provide complete outdoor solutions, from routine maintenance to large-scale landscape construction:</p><ul><li>Professional lawn mowing and routine maintenance</li><li>Seasonal leaf cleanups and property cleanups</li><li>Shrub trimming and landscape maintenance</li><li>Grading and drainage correction</li><li>Erosion control and water management solutions</li><li>Custom hardscaping, including patios and walkways</li><li>Retaining wall construction</li><li>Full flower bed design and installation</li><li>Mulch, sod, and plant installation</li></ul>")],
  cta="Keep your property sharp year-round"),
]

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'

def est(cls, label="Request an Estimate", loc=""):
    c = f' class="{cls}"' if cls else ''
    c = f' class="btn {cls}"' if cls else ''
    return f'<a{c} href="{EST}" target="_blank" rel="noopener" data-track="estimate_click" data-loc="{loc}">{label}</a>'
def tel(cls, label=TEL, loc=""):
    c = f' class="{cls}"' if cls else ''
    return f'<a{c} href="{TELH}" data-track="phone_click" data-loc="{loc}">{label}</a>'
def tool(cls, label="Design Your Yard Free", loc=""):
    c = f' class="{cls}"' if cls else ''
    return f'<a{c} href="{DES}" target="_blank" rel="noopener" data-track="design_tool_click" data-loc="{loc}">{label}</a>'

BUSINESS = {
 "@type": "HomeAndConstructionBusiness", "@id": SITE + "/#business", "name": "Southern Scapes LLC",
 "url": SITE + "/", "logo": LOGO, "image": SITE + "/img/hero.jpg", "telephone": "+1-901-860-8957",
 "description": "Locally owned outdoor construction company serving Memphis and West Tennessee: retaining walls, hardscaping, excavation, grading, drainage and landscape installation.",
 "address": {"@type": "PostalAddress", "addressLocality": "Eads", "addressRegion": "TN", "addressCountry": "US"},
 "areaServed": [{"@type": "City", "name": f"{a}, TN"} for a in AREAS],
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:00", "closes": "17:00"}],
 "foundingDate": "2023", "sameAs": [FB, IG]}
if EMAIL: BUSINESS["email"] = EMAIL

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", **obj}, ensure_ascii=False).replace("</", "<\\/") + '</script>'

def head(title, desc, path, p, schema, ogimg=SITE + "/img/hero.jpg", noindex=False):
    url = SITE + "/" + path
    canon = '<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{canon}
<meta name="theme-color" content="#1c3a27">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Southern Scapes LLC">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{ogimg}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{LOGO}">
<link rel="apple-touch-icon" href="{LOGO}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://d13cw1lxlociqy.cloudfront.net">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}css/site.css?v=3">
{ld(schema)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

def header(p):
    subs = ''.join(f'<li><a href="{p}services/{s["slug"]}.html">{e(s["name"])}</a></li>' for s in SERV)
    msubs = ''.join(f'<a href="{p}services/{s["slug"]}.html">{e(s["name"])}</a>' for s in SERV)
    return f'''<header class="site-header">
  <div class="wrap nav">
    <a class="brand" href="{p}index.html" aria-label="Southern Scapes LLC home"><img src="{LOGO}" alt="Southern Scapes LLC" width="120" height="54"></a>
    <nav aria-label="Main">
      <ul class="menu">
        <li class="has-sub"><a href="{p}index.html#services">Services</a><ul class="sub">{subs}</ul></li>
        <li><a href="{p}work.html">Our Work</a></li>
        <li class="hide-md"><a href="{p}index.html#process">Process</a></li>
        <li class="hide-md"><a href="{p}index.html#reviews">Reviews</a></li>
        <li>{tel("tel", TEL, "header")}</li>
        <li>{est("btn-forest", "Free Estimate", "header")}</li>
      </ul>
    </nav>
    <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button>
  </div>
</header>
<nav class="mnav" id="mnav" aria-label="Mobile">
  <a href="{p}index.html#services">Services</a><div class="small">{msubs}</div>
  <a href="{p}work.html">Our Work</a>
  <a href="{p}index.html#process">Process</a>
  <a href="{p}index.html#reviews">Reviews</a>
  {tool("", "Design Your Yard Free", "mobile_menu")}
  {tel("", TEL, "mobile_menu")}
  {est("btn-forest", "Request an Estimate", "mobile_menu")}
</nav>
'''

def footer(p):
    links = ''.join(f'<a href="{p}services/{s["slug"]}.html">{e(s["name"])}</a>' for s in SERV)
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ''
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div><p class="big">Strong foundations.<br>Lasting results.</p><p>Locally owned outdoor construction serving Memphis and West Tennessee since 2023.</p></div>
    <div><h3>Services</h3>{links}</div>
    <div><h3>Contact</h3>{tel("", TEL, "footer")}{mail}<h3 style="margin-top:22px">Hours</h3>Mon–Fri 7:00 AM – 5:00 PM<br>Sat–Sun closed</div>
    <div><h3>Clients</h3><a href="{LOGIN}" target="_blank" rel="noopener" data-track="client_login_click">Client Login</a>{est("", "Request an Estimate", "footer")}{tool("", "Design Your Yard", "footer")}<a href="{p}work.html">Project Portfolio</a><h3 style="margin-top:22px">Follow</h3><a href="{FB}" target="_blank" rel="noopener">Facebook</a><a href="{IG}" target="_blank" rel="noopener">Instagram</a></div>
    <div class="fine"><span>© <span id="yr">2026</span> Southern Scapes LLC. All rights reserved.</span><span>{" · ".join(AREAS)}</span></div>
  </div>
</footer>
<div class="mbar">{tel("btn btn-line", PHONE + " Call", "mobile_bar")}{est("btn-gold", "Free Estimate", "mobile_bar")}</div>
<script src="{p}js/site.js?v=3" defer></script>
</body>
</html>
'''

def faq_html(faqs):
    return ''.join(f'<details><summary>{e(q)}</summary><div class="ans">{a}</div></details>' for q, a in faqs)

def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', a)).strip()}} for q, a in faqs]}

def fig(src, cap, cat=None, p='', cls='', lazy=True):
    c = f' data-cat="{cat}"' if cat else ''
    small = f'<small>{CATNAME[cat]}</small>' if cat else ''
    url = (p + src) if src.startswith('img/') else im(src)
    lz = ' loading="lazy"' if lazy else ''
    return f'<figure{c} class="{cls}"><img src="{url}" alt="{e(cap)}"{lz} decoding="async"><figcaption>{small}{e(cap)}</figcaption></figure>'

def write(path, s):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(s)

HOME_FAQ = [
 ("What areas do you serve?", "<p>We work throughout Memphis and the surrounding West Tennessee communities, including " + ", ".join(AREAS[1:-1]) + " and Piperton. Not sure if you're in range? Call (901) 860-8957.</p>"),
 ("How do I get an estimate?", "<p>Request one online through our estimate form or call (901) 860-8957, Monday through Friday, 7:00 AM to 5:00 PM.</p>"),
 ("Can I see a design before you build?", "<p>Yes. Our free yard designer lets you upload a photo of your space and try new beds, walls, patios and stone on your actual yard. When you find a look you like, send it to us and we'll quote it.</p>"),
 ("Do you remove and replace failing retaining walls?", SERV[0]['faqs'][1][1]),
 ("What types of excavation projects do you handle?", SERV[2]['faqs'][0][1]),
 ("Do you offer lighting with your retaining walls?", SERV[0]['faqs'][0][1]),
]

def final_cta(title, p):
    return f'''<section class="final" aria-labelledby="final-h">
  <img src="{p}img/wall-side.jpg" alt="" loading="lazy">
  <div class="wrap">
    <span class="eyebrow">Start your project</span>
    <h2 class="h-l" id="final-h" style="margin-top:18px;max-width:900px">{e(title)}</h2>
    {tel("phone", TEL, "final_cta")}
    <div class="ctas">{est("btn-gold", "Request an Estimate", "final_cta")}{tool("btn btn-line", "Design Your Yard Free", "final_cta")}</div>
    <div class="next">
      <div><b>Request</b>Send the estimate form or call. It takes a couple of minutes.</div>
      <div><b>Hours</b>Monday–Friday, 7:00 AM – 5:00 PM.</div>
      <div><b>Already a client?</b><a href="{LOGIN}" target="_blank" rel="noopener" style="color:#fff">Log in to your client hub →</a></div>
    </div>
  </div>
</section>'''

def home():
    p = ''
    rows = ''
    for i, s in enumerate(SERV, 1):
        rows += (f'<a class="svc-row rv{" minor" if s.get("minor") else ""}" href="services/{s["slug"]}.html">'
                 f'<span class="num">0{i}</span><div><h3>{e(s["name"])}</h3><p>{e(s["blurb"])}</p></div>'
                 f'<span class="go" aria-hidden="true">→</span><div class="thumb"><img src="{im(s["card"])}" alt="" loading="lazy" decoding="async"></div></a>')
    feat_ids = ["img/hero.jpg", "2f2e0i5cbf4c2xw524hg7o8vi2eg", "cyuud5nagzztcti9oc45uwtfh5yu", "rlbocs0aio5hwh7x788akqzs7trs", "o2hxcihh9asbk5en9mkvth66ytox", "urbqwbxa1g5hgf651opel85os3no"]
    pm = {s: (c, k) for s, c, k in PHOTOS}
    proj = ''.join(fig(i, pm[i][0], pm[i][1], p, 'rv-img') for i in feat_ids)
    schema = {"@graph": [BUSINESS, {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Southern Scapes LLC", "publisher": {"@id": SITE + "/#business"}}, faq_schema(HOME_FAQ)]}
    body = f'''<main id="main">
<section class="hero">
  <div class="hero-media"><img src="img/hero.jpg" alt="Segmental block retaining wall and raised patio built by Southern Scapes in Piperton, TN" fetchpriority="high" width="1800" height="1350"></div>
  <div class="wrap">
    {tool("chip", "<b>Free</b> Design your yard online and see it before we build it →", "hero_chip")}
    <h1 class="h-xl">Expert landscaping, masonry &amp; drainage in Memphis, Tennessee</h1>
    <p class="lead">Retaining walls, hardscaping, grading and drainage built correctly from the ground up, for homeowners across Memphis and West Tennessee.</p>
    <div class="ctas">{est("btn-gold", "Request an Estimate", "hero")}<a class="btn btn-line" href="#work">Explore Our Work</a></div>
    <div class="hero-meta">
      <span><span class="stars" aria-hidden="true">★★★★★</span> <strong>5.0</strong> on Google</span>
      <span>Call {tel("", "<strong>" + TEL + "</strong>", "hero_meta")}</span>
      <span>Locally owned · <strong>West Tennessee</strong></span>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="intro">
      <h2 class="stmt rv">Exceptional work begins <em>below the surface.</em></h2>
      <div class="rv d1">
        <p>Southern Scapes is built on precision, hard work, and doing projects the right way from the ground up. As a locally owned and operated company serving West Tennessee, we specialize in structural hardscaping, expert grading, excavation, retaining walls, drainage solutions, and professional landscape installations.</p>
        <p>We focus on solid foundations, clean execution, and long-term durability, and we treat every property as if it were our own.</p>
        <a class="link-arrow" href="#build">How we build <span>→</span></a>
      </div>
    </div>
    <div class="facts">
      <div class="rv"><b>2023</b><span>Serving West Tennessee since</span></div>
      <div class="rv d1"><b>5.0</b><span>Rating on Google</span></div>
      <div class="rv d2"><b>9</b><span>Communities served across the Memphis area</span></div>
    </div>
  </div>
</section>

<section class="sec lime" id="services" aria-labelledby="svc-h">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">What we build</span><h2 class="h-l" id="svc-h" style="margin-top:18px">Outdoor construction, done right.</h2></div>
      <p class="lead">Structural work comes first: walls, hardscape, grading and drainage. Planting and maintenance finish the job.</p>
    </div>
    <div class="svc-list">{rows}</div>
  </div>
</section>

<section class="sec" id="work" aria-labelledby="work-h">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Featured work</span><h2 class="h-l" id="work-h" style="margin-top:18px">Craftsmanship you can see.</h2></div>
      <div><p class="lead" style="margin-bottom:20px">Real projects from around the Memphis area. Tap any photo to view it full screen.</p><a class="link-arrow" href="work.html">View the full portfolio <span>→</span></a></div>
    </div>
    <div class="proj" data-lightbox>{proj}</div>
  </div>
</section>

<section class="sec dark" id="build" aria-labelledby="build-h">
  <div class="wrap build">
    <div class="rv">
      <span class="eyebrow">Our construction approach</span>
      <h2 class="h-l" id="build-h" style="margin-top:18px">Strong foundations. Lasting results.</h2>
      <p class="lead" style="margin-top:22px">What you see is the last few inches. What makes it last is everything underneath.</p>
      <ul class="principles">
        <li><h3>Base preparation</h3><p>Excavated to firm ground and built up with compacted stone, so walls stay straight and patios stay level.</p></li>
        <li><h3>Drainage management</h3><p>Water is planned for from the start, with drainage stone, pipe and slope that send it away from the structure and your home.</p></li>
        <li><h3>Compaction and structure</h3><p>Material placed and compacted in layers, with reinforcement where the design calls for it.</p></li>
      </ul>
    </div>
    <div class="rv d1">{diagram_block(p, ("wall", "patio"), "hd")}</div>
  </div>
</section>

<section class="sec" aria-labelledby="tool-h">
  <div class="wrap tool">
    <div class="rv">
      <span class="eyebrow">Free yard designer</span>
      <h2 class="h-l" id="tool-h" style="margin-top:18px">See it before we build it.</h2>
      <p class="lead" style="margin:22px 0 34px">Upload a photo of your yard and try new beds, walls, patios and stone on your actual space. Find a look you like, send it to us, and we'll quote it.</p>
      {tool("btn btn-forest", "Design Your Yard Free " + ARROW, "tool_section")}
    </div>
    <ol class="steps rv d1">
      <li><div><b>Snap a photo</b><span>Stand back far enough to get the whole area in frame.</span></div></li>
      <li><div><b>Try new looks</b><span>Explore designs on your actual yard. No cost, no commitment.</span></div></li>
      <li><div><b>Get it built</b><span>Send us your favorite and we'll make it real.</span></div></li>
    </ol>
  </div>
</section>

<section class="sec char" id="reviews" aria-labelledby="rev-h">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Client reviews</span><h2 class="h-l" id="rev-h" style="margin-top:18px">Quality you can trust.</h2></div>
      <div class="rating"><b>5.0</b><div><span class="stars" aria-label="5 out of 5 stars">★★★★★</span><br><span style="color:rgba(255,255,255,.7);font-size:15px">Rating on Google</span></div></div>
    </div>
    <div class="quotes">
      <blockquote class="quote rv"><span class="stars" aria-label="5 stars">★★★★★</span><p>“Need something done? These guys will do it for the best price around! They are legit! 10/10 service!”</p><cite>Gas Clothing · Google review</cite></blockquote>
      <blockquote class="quote rv d1"><span class="stars" aria-label="5 stars">★★★★★</span><p>“Very professional and did exactly what I was looking for.”</p><cite>Josh Likes · Google review</cite></blockquote>
      <blockquote class="quote rv d2"><span class="stars" aria-label="5 stars">★★★★★</span><p>Five-star rating.</p><cite>Scott Anderton · Google review</cite></blockquote>
    </div>
  </div>
</section>

<section class="sec" id="process" aria-labelledby="proc-h">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Our process</span><h2 class="h-l" id="proc-h" style="margin-top:18px">Clear from the first call.</h2></div>
      <p class="lead">You'll know what's being built, how, and what it costs before any work starts.</p>
    </div>
    <ol class="process">
      <li class="rv"><h3>Request an estimate</h3><p>Send a request online or call {TEL}. Tell us about the project and the property.</p></li>
      <li class="rv d1"><h3>Site visit</h3><p>We walk the property, look at grade, drainage and soil, and talk through what you want.</p></li>
      <li class="rv d2"><h3>Written quote</h3><p>You get a detailed quote with the scope of work before anything starts.</p></li>
      <li class="rv d3"><h3>Build and walkthrough</h3><p>We build it right from the ground up and walk the finished work with you.</p></li>
    </ol>
  </div>
</section>

<section class="sec lime" aria-labelledby="area-h">
  <div class="wrap">
    <span class="eyebrow">Service area</span>
    <h2 class="h-m" id="area-h" style="margin:18px 0 34px;max-width:760px">Serving Memphis and West Tennessee.</h2>
    <p class="areas rv">{"".join(f"<span>{a}</span>" for a in AREAS)}</p>
  </div>
</section>

<section class="sec" aria-labelledby="faq-h">
  <div class="wrap faq-grid">
    <div><span class="eyebrow">FAQ</span><h2 class="h-l" id="faq-h" style="margin:18px 0 24px">Questions, answered.</h2><p class="lead">Still have one? Call {tel("", TEL, "faq")}.</p></div>
    <div class="faq">{faq_html(HOME_FAQ)}</div>
  </div>
</section>

{final_cta("Outdoor construction without compromise.", p)}
</main>
'''
    write("index.html", head("Southern Scapes | Retaining Walls, Hardscaping & Drainage in Memphis, TN",
        "Retaining walls, paver patios, grading, excavation and drainage in Memphis, Germantown, Collierville and West Tennessee. Locally owned. Call (901) 860-8957.",
        "", p, schema) + header(p) + body + footer(p))

def service(s):
    p = '../'
    path = f"services/{s['slug']}.html"
    gal = [x for x in PHOTOS if x[2] == s['cat']]
    galh = ''.join(fig(src, cap, None, p) for src, cap, _ in gal)
    feats = ''.join(f'<div class="feat rv"><h3>{e(t)}</h3>' + ''.join(f'<p>{e(x)}</p>' for x in ps) + '</div>' for t, ps in s['feats'])
    probs = ''.join(f'<li>{e(x)}</li>' for x in s['problems'])
    kind, val = s['approach']
    if kind == 'diagram':
        appr = diagram_block(p, val, "sd")
    else:
        appr = '<ol class="approach">' + ''.join(f'<li><div><b>{e(a)}</b><span>{e(b)}</span></div></li>' for a, b in val) + '</ol>'
    rel = ''.join(f'<a href="{o["slug"]}.html"><img src="{im(o["card"])}" alt="" loading="lazy"><span>{e(o["name"])}</span></a>' for o in SERV if o is not s)
    faqs = s['faqs']
    faqsec = f'''<section class="sec" aria-labelledby="faq-h"><div class="wrap faq-grid"><div><span class="eyebrow">FAQ</span><h2 class="h-m" id="faq-h" style="margin-top:18px">{e(s["name"])} questions</h2></div><div class="faq">{faq_html(faqs)}</div></div></section>''' if faqs else ''
    graph = [BUSINESS,
             {"@type": "Service", "name": s['name'], "serviceType": s['name'], "description": s['desc'], "url": SITE + "/" + path,
              "provider": {"@id": SITE + "/#business"}, "areaServed": [{"@type": "City", "name": f"{a}, TN"} for a in AREAS]},
             {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                                                             {"@type": "ListItem", "position": 2, "name": s['name'], "item": SITE + "/" + path}]}]
    if faqs: graph.append(faq_schema(faqs))
    local = s['hero'].startswith('img/')
    heroimg = (p + s['hero']) if local else im(s['hero'])
    ogimg = (SITE + '/' + s['hero']) if local else im(s['hero'])
    dark_head = "How we build it" if kind == 'diagram' else "Our approach"
    body = f'''<main id="main">
<section class="phero">
  <img src="{heroimg}" alt="{e(s['name'])} by Southern Scapes" fetchpriority="high">
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb"><a href="../index.html">Home</a> / <a href="../index.html#services">Services</a> / {e(s['name'])}</nav>
    <h1 class="h-xl" style="max-width:900px">{e(s['h1'])}</h1>
    <p class="lead">{e(s['sub'])}</p>
    <div class="ctas">{est("btn-gold", "Request an Estimate", "service_hero")}{tel("btn btn-line", PHONE + " " + TEL, "service_hero")}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap split">
    <div class="rv"><span class="eyebrow">Problems we solve</span><h2 class="h-m" style="margin-top:18px">{e(s['intro'])}</h2></div>
    <ul class="problems rv d1">{probs}</ul>
  </div>
</section>

<section class="sec dark" aria-labelledby="ap-h">
  <div class="wrap build">
    <div class="rv"><span class="eyebrow">{dark_head}</span><h2 class="h-l" id="ap-h" style="margin-top:18px">Built correctly from the ground up.</h2><p class="lead" style="margin-top:22px">{e(s['blurb'])}</p></div>
    <div class="rv d1">{appr}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">Why Southern Scapes</span><h2 class="h-l" style="margin-top:18px">Why choose us for {e(s['short'].lower())}.</h2></div></div>
    <div class="feats">{feats}</div>
  </div>
</section>

<section class="sec lime" aria-labelledby="gal-h">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">Our work</span><h2 class="h-l" id="gal-h" style="margin-top:18px">{e(s['short'])} projects.</h2></div><div><a class="link-arrow" href="../work.html">See all projects <span>→</span></a></div></div>
    <div class="pgrid" data-lightbox>{galh}</div>
  </div>
</section>

{faqsec}

<section class="sec" aria-labelledby="rel-h"{' style="padding-top:0"' if faqs else ''}>
  <div class="wrap"><span class="eyebrow">Related services</span><h2 class="h-m" id="rel-h" style="margin:18px 0 34px">More from Southern Scapes</h2><div class="related">{rel}</div></div>
</section>

{final_cta(s['cta'] + ".", p)}
</main>
'''
    write(path, head(s['title'], s['desc'], path, p, {"@graph": graph}, ogimg) + header(p) + body + footer(p))

def work():
    p = ''
    btns = '<button data-f="all" aria-pressed="true">All</button>' + ''.join(f'<button data-f="{k}" aria-pressed="false">{v}</button>' for k, v in CATS)
    grid = ''.join(fig(src, cap, cat, p) for src, cap, cat in PHOTOS)
    schema = {"@graph": [BUSINESS, {"@type": "CollectionPage", "name": "Southern Scapes project portfolio", "url": SITE + "/work.html", "about": {"@id": SITE + "/#business"}},
              {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Our Work", "item": SITE + "/work.html"}]}]}
    body = f'''<main id="main">
<section class="phero plain">
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a> / Our Work</nav>
    <h1 class="h-xl">Our work</h1>
    <p class="lead">Retaining walls, patios, stonework, grading and drainage from around Memphis and West Tennessee. Every photo is a Southern Scapes project.</p>
  </div>
</section>
<section class="sec" style="padding-top:56px">
  <div class="wrap">
    <div class="filters" role="group" aria-label="Filter projects">{btns}</div>
    <p class="count" aria-live="polite">{len(PHOTOS)} project photos</p>
    <div class="pgrid" data-lightbox>{grid}</div>
  </div>
</section>
{final_cta("Ready to start yours?", p)}
</main>
'''
    write("work.html", head("Project Portfolio: Retaining Walls, Patios & Drainage | Southern Scapes",
          "Photos of retaining walls, paver patios, stonework, grading and drainage projects built by Southern Scapes in Memphis and West Tennessee.",
          "work.html", p, schema) + header(p) + body + footer(p))

def notfound():
    p = '/'
    rel = ''.join(f'<a href="/services/{o["slug"]}.html"><img src="{im(o["card"])}" alt="" loading="lazy"><span>{e(o["name"])}</span></a>' for o in SERV)
    body = f'''<main id="main"><section class="sec nf"><div class="wrap"><span class="eyebrow">Page not found</span><h1 class="h-l" style="margin:18px 0 24px">That page moved or doesn't exist.</h1><p class="lead" style="margin-bottom:30px">Try one of these instead, or call {TEL}.</p><div class="related">{rel}</div><p style="margin-top:34px"><a class="link-arrow" href="/">Back to the homepage <span>→</span></a></p></div></section></main>'''
    write("404.html", head("Page not found | Southern Scapes", "This page could not be found.", "404.html", p, BUSINESS, noindex=True) + header(p) + body + footer(p))

def seo_files():
    urls = [("", "1.0"), ("work.html", "0.8")] + [(f"services/{s['slug']}.html", "0.9") for s in SERV]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url><loc>{SITE}/{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n' for u, pr in urls) + '</urlset>\n'
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    write("CNAME", "southernscapes901.com\n")
    write(".nojekyll", "")

if __name__ == '__main__':
    if os.path.exists(OUT):
        for n in os.listdir(OUT):
            if n in ('.git', 'README.md'): continue
            fp = os.path.join(OUT, n)
            shutil.rmtree(fp) if os.path.isdir(fp) else os.remove(fp)
    shutil.copytree(os.path.join(HERE, 'static'), OUT, dirs_exist_ok=True)
    home(); work(); notfound(); seo_files()
    for s in SERV: service(s)
    print("built", OUT)

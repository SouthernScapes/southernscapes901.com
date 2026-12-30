#!/usr/bin/env python3
"""Southern Scapes site generator. Run: python3 build.py [outdir]
Optional: set SS_EMAIL to show a contact email in the footer and business data."""
import html, json, os, re, shutil, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
SITE = "https://southernscapes901.com"
CF = "/img/j/"   # project photos moved off Jobber into the repo
LOGO = "/img/logo.webp"
EST = "https://clienthub.getjobber.com/hubs/fea1fa29-923f-487a-bf44-989da8cf4bed/public/requests/1830272/embedded_new"
LOGIN = "https://clienthub.getjobber.com/client_hubs/fea1fa29-923f-487a-bf44-989da8cf4bed/login/new?source=share_login"
DES = "https://design.aquihere.com/embed.html?partner=soutgr9dwx"
TEL, TELH = "(901) 860-8957", "tel:+19018608957"
EMAIL = os.environ.get("SS_EMAIL", "").strip()
FB = "https://www.facebook.com/profile.php?id=61575877397636"
IG = "https://www.instagram.com/southernscapes901/"
AREA_ST = [("Collierville", "TN"), ("Germantown", "TN"), ("East Memphis", "TN"), ("Lakeland", "TN"), ("Piperton", "TN"), ("Rossville", "TN"),
           ("Memphis", "TN"), ("Cordova", "TN"), ("Eads", "TN"), ("Arlington", "TN"), ("Bartlett", "TN"), ("Oakland", "TN"), ("Olive Branch", "MS")]
AREAS = [a for a, _ in AREA_ST]
def area_schema():
    st = {"TN": "Tennessee", "MS": "Mississippi"}
    return [{"@type": "City", "name": f"{a}, {s}", "containedInPlace": {"@type": "State", "name": st[s]}} for a, s in AREA_ST]
TODAY = datetime.date.today().isoformat()
e = html.escape
def _c(n): return json.load(open(os.path.join(HERE, 'content', n)))
SLIDES, REVIEWS, MATS, CASES, PROBS = _c('slides.json'), _c('reviews.json'), _c('materials.json'), _c('case-studies.json'), _c('problems.json')
STUDIO_TYPE = {"walls": "walls", "hardscape": "patio", "drainage": "drainage", "excavation": "excavation", "landscape": "landscape", "lawn": "landscape"}

APPROVED = {a['slug']: a for a in json.load(open(os.path.join(HERE, 'content', 'approved-photos.json')))}
def wpath(slug, maxw=1200):
    a = APPROVED[slug]; ok = [s for s in sorted(a['sizes']) if s <= maxw] or sorted(a['sizes'])[:1]
    return f"img/work/{slug}-{ok[-1]}.webp"
def wsrcset(slug, p=''):
    return ', '.join(f"{p}img/work/{slug}-{s}.webp {s}w" for s in sorted(APPROVED[slug]['sizes']))
JSIZES = json.load(open(os.path.join(HERE, 'content', 'jobber-sizes.json')))
def jsrcset(pid):
    s = sorted(JSIZES.get(pid, []))
    if len(s) < 2: return ''
    return ', '.join(f"{jbase(pid)}{'' if w == s[-1] else '-' + str(w)}.webp {w}w" for w in s)
def isrc(x, w=700):
    """best single file for a target width (thumbnails, cards)"""
    if x.startswith('work:'): return wpath(x[5:], w)
    if x in ('img/hero.jpg', 'img/wall-side.jpg'): return x.replace('.jpg', '-700.webp' if w <= 700 else '-1100.webp')
    if x.startswith('img/'): return x
    s = sorted(JSIZES.get(x, []))
    if not s: return CF + x + '.webp'
    ok = [v for v in s if v >= w] or s[-1:]
    return f"{jbase(x)}{'' if ok[0] == s[-1] else '-' + str(ok[0])}.webp"
_DIM = {}
def dims(x):
    """intrinsic width/height of an image ref, for CLS + lazy-loading layout"""
    if x in _DIM: return _DIM[x]
    from PIL import Image
    if x.startswith('work:'): f = os.path.join(HERE, 'static', wpath(x[5:], 700).lstrip('/'))
    elif x.startswith('img/'): f = os.path.join(HERE, 'static', x)
    else: f = os.path.join(HERE, 'static', 'img', 'j', x + '.webp')
    try:
        with Image.open(f) as i: _DIM[x] = i.size
    except Exception: _DIM[x] = None
    return _DIM[x]
def wh(x):
    d = dims(x)
    return f' width="{d[0]}" height="{d[1]}"' if d else ''
def im(x):
    if x.startswith('work:'): return wpath(x[5:])
    return x if x.startswith('img/') else jbase(x) + '.webp'

PHOTOS_BASE = [  # (src, caption, category)
 ("img/hero.jpg", "Segmental block retaining wall, one year after install. Piperton, TN", "walls"),
 ("img/wall-side.jpg", "Raised patio and retaining wall system. Piperton, TN", "walls"),
 ("rlbocs0aio5hwh7x788akqzs7trs", "Lakeside retaining wall by a dock", "walls"),
 ("cqtxfbfhabf6obolihm2g2nx9r0r", "Patio wall at sunset", "walls"),
 ("c18ilhbqxu5op26df3zfy5zjlhwk", "Cross tie wall along a front walk", "walls"),
 ("z7inpjinhua50il82bydo72sy0li", "Earthblend Keystone retaining wall", "walls"),
 ("g9srp16iqps968mreragb905hzpt", "Wood retaining wall beside a brick house", "walls"),
 ("h1bxhxiwy3k7m7idgjbv5theom41", "Patio wall and steps at sunset", "walls"),
 ("bw9s64obcpdcehcicek9m3birywi", "Lakeside retaining wall", "walls"),
 ("2f2e0i5cbf4c2xw524hg7o8vi2eg", "Paver patio with outdoor bar and stacked stone fireplace", "hardscape"),
 ("cyuud5nagzztcti9oc45uwtfh5yu", "Gray paver patio with a seat wall and stone veneer", "hardscape"),
 ("o2hxcihh9asbk5en9mkvth66ytox", "Oklahoma steps for easy patio access", "hardscape"),
    ("35kzt6tut6kt7vf954ki96ffvfom", "Cheswick Belgard pavers with a charcoal border", "hardscape"),
 ("agpp22nuddqeskw0x9b4f0vlsc0l", "Cheswick Belgard pavers with a charcoal border", "hardscape"),
 ("qqltpvgamkal5aixxf1d98fkd25r", "Paver patio with fire pit and seat walls", "hardscape"),
 ("urbqwbxa1g5hgf651opel85os3no", "River rock dry creek bed", "drainage"),
 ("pqjbpip5tn2dns1tip9mjgazy9ag", "SDR 35 PVC drain line installation", "drainage"),
 ("47t8idair957fxtk2gvvrj3id93y", "Dry well installation", "drainage"),
 ("drrdi1sb39h7zgpbv2thbm8uywci", "Tennessee river stone riverbed", "drainage"),
 ("b1y2pbk2pqiplgafmepgyuy84rc8", "Drain line installation", "drainage"),
 ("ca1pdafl12upp7e1v70dix9kjann", "Clearing an overgrown lot with a mini excavator", "excavation"),
 ("u4xctcz4wh1ee6j56kuh0nf2z8h4", "Mini excavator on a lakeside job at sunset", "excavation"),
 ("5xu5em8vwe5g052yfvxlm4yfkvhn", "Excavator on a lakeside site at sunset", "excavation"),
 ("r6qdqc4icgrvikl18itj4idptngq", "Raised planter wall with built-in lights", "landscape"),
 ("dj5eonokdsdz6rq6ccjaaygf9mxo", "Stacked stone flower bed", "landscape"),
 ("yi3pdigaocit8j9adxzsz4ef80xh", "Privacy flower bed, West Memphis", "landscape"),
 ("zzz5ssl5wlqh7rd803irhehcu7we", "Freshly mowed lawn with striped patterns", "lawn"),
 ("ylyrnyehk8o6ro2w1rpt4xhxxv7u", "Mower on a freshly striped lawn", "lawn"),
 ("gvpvdbxdneyqea3vzjpe3avte2ay", "Maintained lawns along a suburban street", "lawn"),
 ("xrpcj2rlm9sq5nb8s3mokyfq4zu6", "Bush trimming and maintenance", "lawn"),
 ("9udr2sheubnugnbekmy5beeqxx9o", "Flower bed installation", "landscape"),
 ("nfyj2zvmvefqp050azzh8js1zel8", "Front yard with fresh beds and edged lawn", "lawn"),
]
# descriptive, search-friendly filenames for the photos that came from Jobber (served at /img/p/<name>.webp)
def _slugify(t):
    t = re.sub(r"[^a-z0-9]+", "-", t.lower().replace("&", " and ")).strip("-")
    t = "-" + t + "-"
    while True:
        n = re.sub(r"-(a|an|the|with|on|of|for|by|along|beside)-", "-", t)
        if n == t: return t.strip("-")
        t = n
PNAME = {"8oktomi87ob2mi7klgvjhzbqw6fi": "timber-lakeside-retaining-wall", "l56so3f8p17myjbgf1kuqh7i03wq": "river-rock-dry-creek-bed-new-sod"}
for _pid, _cap, _ in PHOTOS_BASE + [(s["src"], s["caption"], "") for s in SLIDES["slides"]]:
    if re.fullmatch(r"[a-z0-9]{28}", _pid) and _pid not in PNAME:
        _n = _slugify(_cap.split(".")[0])[:60].strip("-")
        while _n in PNAME.values(): _n += "-2"
        PNAME[_pid] = _n
PNAME_REV = {v: k for k, v in PNAME.items()}
PCAP = {k: c for k, c, _ in PHOTOS_BASE + [(s["src"], s["caption"], "") for s in SLIDES["slides"]]}
def jbase(pid): return f"/img/p/{PNAME[pid]}" if pid in PNAME else f"/img/j/{pid}"
_order = ["walls", "hardscape", "drainage", "excavation", "landscape", "lawn"]
PHOTOS = []
for _c_ in _order:
    PHOTOS += [("work:" + a["slug"], a["caption"], a["category"]) for a in APPROVED.values() if a["category"] == _c_ and a["slug"] != "retaining-wall-build"]
    if _c_ == "walls": PHOTOS.insert(2, ("work:retaining-wall-build", APPROVED["retaining-wall-build"]["caption"], "walls"))
    PHOTOS += [x for x in PHOTOS_BASE if x[2] == _c_]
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
 ("#8 stone bedding", "A thin, screeded layer of #8 stone the pavers settle into. Water passes through it instead of washing it out."),
 ("Open-graded clean stone base", "Clean stone with no fines, compacted. Water drains down through it instead of sitting under the patio, and it won't pump or wash out."),
 ("Geotextile fabric", "Separates the base from the soil so it stays firm."),
 ("Compacted subgrade", "Native soil excavated and compacted."),
 ("Mortar edge restraint", "A sloped mortar collar along the border pavers, set on the base. It holds the edge so pavers can't spread, with no plastic edging or spikes."),
 ("Slope away from the house", "Built-in fall so rain runs off, away from your foundation.")]

def legend(items):
    return '<ol class="legend">' + ''.join(f'<li><span><b>{e(a)}</b>{e(b)}</span></li>' for a, b in items) + '</ol>'

def diagram_block(p, which=("wall", "patio"), uid="d"):
    data = {"wall": ("Retaining wall", "wall-section.svg", "Cross-section of a segmental block retaining wall", WALL_LEGEND, 900, 490),
            "patio": ("Paver patio", "patio-section.svg", "Cross-section of a paver patio", PATIO_LEGEND, 900, 400)}
    tabs, panels = '', ''
    for i, k in enumerate(which):
        name, f, alt, lg, w, h = data[k]
        if len(which) > 1:
            tabs += f'<button role="tab" id="{uid}-t{i}" aria-selected="{str(i==0).lower()}" aria-controls="{uid}-p{i}">{e(name)}</button>'
        lab = f' aria-labelledby="{uid}-t{i}"' if len(which) > 1 else f' aria-label="{e(name)} diagram"'
        panels += (f'<div class="panel" id="{uid}-p{i}" role="tabpanel"{lab}{"" if i==0 else " hidden"}>'
                   f'<div class="diagram"><div class="diag-zoom" data-lightbox><figure><img src="{p}img/{f}?v=3" alt="{e(alt)}" width="{w}" height="{h}"></figure><span class="diag-hint" aria-hidden="true">Tap to enlarge</span></div>{legend(lg)}'
                   f'<p class="diagram-note">Typical section for illustration. Final design depends on {"height, soil and site conditions" if k == "wall" else "soil, use and site conditions"}.</p></div></div>')
    t = f'<div class="tabs" role="tablist" aria-label="Construction diagrams">{tabs}</div>' if tabs else ''
    return t + panels

SERV = [
 dict(slug="custom-retaining-walls", ap_title="What goes into a wall that lasts.", gal="Retaining wall", name="Custom Retaining Walls", short="Retaining Walls", cat="walls",
  card="8oktomi87ob2mi7klgvjhzbqw6fi", hero="img/hero.jpg",
  blurb="New walls and failing-wall replacement, with proper base preparation, reinforcement and drainage, built to hold grade for the long run.",
  title="Retaining Wall Contractor in Collierville & Germantown, TN | Southern Scapes",
  desc="New retaining walls and failing-wall replacement in Collierville, Germantown, Piperton, Lakeland and across Shelby & Fayette Counties. Compacted base, drainage stone and geogrid. Request a consultation.",
  h1="Custom retaining walls across Shelby & Fayette Counties",
  sub="Engineered for strength, proper drainage, and long-term durability while enhancing the structure and appearance of your property.",
  intro="A retaining wall is only as good as what's behind and beneath it.",
  problems=["Sloped yards with little usable space", "Soil washing out and eroding a grade", "Leaning, bulging or failing walls that need repair or replacement", "Elevation changes between the house, patio and lawn", "New walls that need to match an existing home or wall"],
  approach=("diagram", ("wall",)),
  feats=[("Structural Integrity", ["Our retaining walls are built with structural integrity as the top priority. We construct both standard and engineered retaining walls designed to meet structural requirements and handle significant soil pressure when needed. With proper base preparation, reinforced construction methods, and integrated drainage systems, every wall is built for long-term stability, performance, and durability."]),
   ("Increased Property Value", ["A professionally built retaining wall not only solves grading and elevation challenges, but also enhances curb appeal and overall property value. By creating usable space, improving drainage, and adding clean structural lines to your landscape, a properly constructed retaining wall becomes both a functional solution and a long-term investment in your property."]),
   ("Maximize Your Usable Outdoor Space", ["Our specialized retaining walls are designed to transform sloped or uneven areas into functional, usable space. By creating level surfaces and properly managing elevation changes, we help you reclaim more of your yard for patios, landscaping, or open lawn areas, all while ensuring long-term structural stability and proper drainage."])],
  faqs=[("Do you offer lighting with your retaining walls?", "<p>Yes. We can incorporate professional landscape lighting directly into your retaining wall design. From integrated wall lights and step lighting to accent fixtures that highlight stonework and surrounding features, our lighting solutions enhance visibility, safety, and overall curb appeal while complementing the structure of the wall.</p>"),
   ("Do you remove and replace failing retaining walls?", "<p>Yes. We remove and replace failing or improperly installed retaining walls with structurally sound solutions built for long-term performance. Our process includes evaluating the cause of failure, such as poor drainage, inadequate base preparation, or soil pressure, and rebuilding the wall with proper compaction, reinforcement, and drainage systems to prevent future issues.</p>"),
   ("What retaining wall block do you install?", "<p>We install segmental wall block from Allan Block, Keystone, Belgard and Techo-Bloc, along with natural stone. You can see each one in our <a href=\"../materials.html\">Material Library</a>.</p>"),
   ("Why do retaining walls fail?", "<p>Most failures come from what you can't see: a base that wasn't compacted, no drainage stone or pipe behind the wall so water pressure builds up, or a taller wall built without geogrid tying it into the hill. We build every wall with a compacted base, clean drainage stone and drain pipe, and geogrid where the height calls for it.</p>"),
   ("Do you build retaining walls for commercial properties?", "<p>Yes. We build retaining walls for homeowners and for commercial properties across Shelby & Fayette Counties.</p>"),
   ("Can you match the existing wall or home exterior?", "<p>Yes. We can match existing retaining walls or complement your home's exterior using a variety of materials, colors, textures, and design options. Whether you're looking to maintain a consistent look or upgrade the overall appearance, we offer solutions that blend seamlessly with your property while maintaining structural strength and durability.</p>")],
  cta="Schedule a retaining wall consultation"),
 dict(slug="hardscaping-and-masonry", ap_title="What's under a patio that lasts.", gal="Hardscaping", name="Hardscaping & Masonry", short="Hardscaping", cat="hardscape",
  card="35kzt6tut6kt7vf954ki96ffvfom", hero="qqltpvgamkal5aixxf1d98fkd25r",
  blurb="Paver patios, outdoor living areas, fire pits, steps, walkways and water features, set on a compacted base so they stay level for decades.",
  title="Hardscaping & Paver Patios in Germantown & Collierville, TN | Southern Scapes",
  desc="Paver patios, outdoor living areas, fire pits, steps, walkways and water features in Germantown, Collierville, East Memphis and Lakeland. Built on a compacted base.",
  h1="Hardscaping & paver patios across Shelby & Fayette Counties",
  sub="Hardscaping designed around your yard and built to hold up for decades.",
  intro="Most patio failures start underground.",
  problems=["Bare or worn areas that should be usable outdoor space", "Patios and walkways that have sunk or shifted", "Entries and walkways that need clean structure", "Steps between levels of the yard", "Seat walls, fire pits, outdoor bars and fireplaces", "Water features"],
  approach=("diagram", ("patio",)),
  feats=[("Longevity", ["Stone and pavers hold up to heat, freezes, and heavy use for decades. No rot, no warping, no constant upkeep. Just an outdoor space that looks as good in 20 years as it does today."]),
   ("Local Expertise in Tennessee", ["Serving Shelby and Fayette Counties with trusted knowledge of local climate and styles."])],
  faqs=[("Why do paver patios sink, and how do you prevent it?", "<p>A patio sinks when the ground under it moves or when water sits in the base and washes it out. We dig out the soft soil, lay geotextile fabric, and build an open-graded base of clean stone, compacted. On top goes a thin screeded layer of #8 stone, then the pavers, locked in with polymeric sand. Water drains straight down through the clean stone instead of collecting under the patio, so it stays level.</p>"),
   ("What pavers do you install?", "<p>We install Techo-Bloc and Belgard pavers as well as natural flagstone. See them in our <a href=\"../materials.html\">Material Library</a>.</p>"),
   ("Do you build outdoor living areas and water features?", "<p>Yes. Along with patios we build complete outdoor living areas, including fire pits, seat walls, steps, walkways and water features, and we plan the grading and drainage around them so the space stays level and dry.</p>"),
   ("Do you work on commercial properties?", "<p>Yes. We build hardscaping for homes and for commercial properties across Shelby & Fayette Counties.</p>")],
  cta="Plan your patio or hardscape project"),
 dict(slug="excavation", ap_title="Grade first. Build second.", gal="Grading & excavation", name="Grading & Excavation", short="Excavation", cat="excavation",
  card="u4xctcz4wh1ee6j56kuh0nf2z8h4", hero="5xu5em8vwe5g052yfvxlm4yfkvhn",
  blurb="Land clearing, grading, yard leveling, trenching and site preparation with the right equipment and careful elevation control.",
  title="Excavation, Grading & Land Clearing in Shelby & Fayette Counties, TN | Southern Scapes",
  desc="Excavation, grading, yard leveling, land clearing and site prep for homes and businesses in Collierville, Piperton, Rossville, Eads and across Shelby & Fayette Counties.",
  h1="Grading & excavation across Shelby & Fayette Counties",
  sub="Land clearing, grading, trenching and site prep that gives every project a stable, well-drained start.",
  intro="Every lasting project depends on correct grade.",
  problems=["Overgrown lots that need clearing", "Uneven ground that needs leveling", "Water that pools because of grade", "Slopes that are eroding", "Site prep for patios, walls, driveways and pads", "Trenching for drainage"],
  approach=("steps", [("Evaluate the site", "Soil conditions, existing grade and surrounding structures."),
                      ("Clear", "Underbrush, small trees and unwanted vegetation removed safely."),
                      ("Grade", "Slope and elevation shaped for drainage and stability."),
                      ("Prepare", "A clean, stable surface ready for hardscape, landscape or construction.")]),
  feats=[("Land Clearing", ["Our land clearing services prepare your property for new construction, landscape installation, or site development. We remove underbrush, small trees, and unwanted vegetation efficiently and safely, leaving a clean, workable surface ready for grading or building."]),
   ("Expert Grading and Site Preparation", ["Our expert grading services ensure your property has the proper slope, elevation, and foundation for long-term stability and performance. Every site is evaluated and adjusted with attention to soil conditions and surrounding structures, ensuring accurate elevation control and a finished surface that performs reliably over time."]),
   ("Reliable and Safe Operations", ["We operate with well-maintained equipment, clear planning, and disciplined jobsite practices to ensure each job is completed efficiently and responsibly. Our team prioritizes safe execution, organized work areas, and consistent communication."])],
  faqs=[("What types of excavation projects does Southern Scapes handle?", "<p>Southern Scapes handles a wide range of residential and commercial excavation projects. Our services include site preparation, grading and leveling, drainage correction, trenching, land clearing, foundation prep, driveway and pad preparation, and excavation for hardscape and retaining wall installations.</p>"),
   ("Do you do land clearing and erosion control?", "<p>Yes. We clear underbrush, small trees and unwanted vegetation, and we stabilize eroding slopes and correct the grade so runoff stops cutting into the ground.</p>"),
   ("Are your excavation services suitable for both small and large projects?", "<p>Yes. Southern Scapes handles excavation projects of all sizes, from minor drainage corrections and trenching to full site preparation, grading, and land clearing operations. Every project is approached with the same level of precision, planning, and attention to detail.</p>")],
  cta="Start your site work the right way"),
 dict(slug="drainage-solutions", ap_title="Find it. Route it. Fix it.", gal="Drainage", name="Drainage Solutions", short="Drainage", cat="drainage",
  card="l56so3f8p17myjbgf1kuqh7i03wq", hero="b1y2pbk2pqiplgafmepgyuy84rc8",
  blurb="French drains, catch basins, channel drains, dry wells and dry creek beds that move water away from your home for good.",
  title="French Drain & Yard Drainage Contractor in Shelby & Fayette Counties, TN | Southern Scapes",
  desc="Standing water in your yard? French drains, catch basins, dry wells, dry creek beds and erosion control in Collierville, Germantown, Lakeland and East Memphis, built with SDR 35 pipe.",
  h1="Drainage solutions across Shelby & Fayette Counties",
  sub="Professionally installed French drains, catch basins, channel drains, dry wells, and more, built to keep water away from your foundation and your yard dry year-round.",
  intro="Drainage is a system, not just a pipe.",
  problems=["Standing water after rain", "Soggy spots that never dry out", "Runoff toward your foundation", "Downspouts with nowhere to drain", "Erosion from concentrated runoff"],
  approach=("steps", [("Find the source", "Roof runoff, grade, low spots and where water collects."),
                      ("Choose the system", "French drain, catch basin, channel drain, dry well or dry creek bed, matched to the property."),
                      ("Use pipe that lasts", "Rigid SDR 35 PVC holds its slope and resists crushing where corrugated pipe sags."),
                      ("Send it somewhere safe", "Water is carried to a proper outlet or dispersed through a dry well.")]),
  feats=[("Built to last", ["Corrugated pipe sags, crushes, and clogs. SDR 35 is rigid, smooth-wall PVC that holds its slope, resists crushing, and keeps water flowing for decades."]),
   ("Dry wells", ["Dry wells are a great way to disperse water when there are no other options."]),
   ("Dry creek beds", ["Aesthetics and functionality: a river rock bed moves runoff away and looks great doing it."])],
  faqs=[("How do you fix standing water in a yard?", "<p>We start by finding where the water comes from: roof runoff, downspouts, the grade of the yard, or a low spot. Then we choose the system that fits, such as a French drain, catch basin, channel drain, dry well or dry creek bed, and carry the water to a proper outlet.</p>"),
   ("Why do you use SDR 35 pipe instead of corrugated pipe?", "<p>Corrugated pipe can sag, crush and clog over time. SDR 35 is rigid, smooth-wall PVC that holds its slope and resists crushing, so the drain keeps flowing for decades.</p>"),
   ("What is the difference between a French drain and a dry well?", "<p>A French drain collects water in a gravel-filled trench with perforated pipe and carries it to an outlet. A dry well is an underground chamber that holds runoff and lets it soak into the soil, which is useful when there is nowhere to send the water.</p>"),
   ("Do you handle erosion control?", "<p>Yes. We control erosion by correcting the grade, routing concentrated runoff into drains or dry creek beds, and stabilizing slopes, often together with a retaining wall.</p>")],
  cta="Fix the water problem at the source"),
 dict(slug="landscape-design-and-installation", ap_title="Planted with a plan.", gal="Landscape", name="Landscape Design & Installation", short="Landscape Design", cat="landscape",
  card="dj5eonokdsdz6rq6ccjaaygf9mxo", hero="r6qdqc4icgrvikl18itj4idptngq",
  blurb="Flower bed design, plants, sod, mulch, stone borders and raised planters, planned to work with your hardscape.",
  title="Landscape Installation & Design in Shelby & Fayette Counties, TN | Southern Scapes",
  desc="Flower bed design and installation, sod, plants, stone borders and raised planters in Germantown, Collierville, East Memphis and Lakeland, planned around your hardscape.",
  h1="Landscape design & installation across Shelby & Fayette Counties",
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
  faqs=[("Do you install sod?", "<p>Yes. We prepare and grade the soil, then lay new sod, often as part of a drainage, grading or wall project so the new lawn sits on correct grade.</p>"),
   ("Can you design the landscape around a new wall or patio?", "<p>Yes. Because we build walls, patios and drainage too, the planting plan and the structure underneath it are designed as one project.</p>")],
  cta="Plan your new landscape"),
 dict(slug="lawn-and-landscape", gal="Lawn care", ap_title="Done right, every visit.", name="Lawn & Landscape Maintenance", short="Lawn Maintenance", cat="lawn", minor=True,
  card="xrpcj2rlm9sq5nb8s3mokyfq4zu6", hero="nfyj2zvmvefqp050azzh8js1zel8",
  blurb="Mowing, edging, trimming, mulch and seasonal cleanups to keep the property sharp year-round.",
  title="Lawn Care & Landscape Maintenance in Shelby & Fayette Counties, TN | Southern Scapes",
  desc="Professional mowing, edging, shrub trimming, mulch and seasonal cleanups in Collierville, Germantown, Lakeland, East Memphis and Bartlett. Call (901) 860-8957.",
  h1="Lawn & landscape maintenance across Shelby & Fayette Counties",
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
  faqs=[("What areas do you serve for lawn and landscape services?", "<p>Southern Scapes LLC proudly serves Collierville, Germantown, East Memphis, Lakeland, Piperton, Rossville, Cordova, Bartlett, Arlington and the rest of Shelby & Fayette Counties, plus West Memphis, AR.</p>"),
   ("What types of landscaping services do you offer?", "<p>We provide complete outdoor solutions, from routine maintenance to large-scale landscape construction:</p><ul><li>Professional lawn mowing and routine maintenance</li><li>Seasonal leaf cleanups and property cleanups</li><li>Shrub trimming and landscape maintenance</li><li>Grading and drainage correction</li><li>Erosion control and water management solutions</li><li>Custom hardscaping, including patios and walkways</li><li>Retaining wall construction</li><li>Full flower bed design and installation</li><li>Mulch, sod, and plant installation</li></ul>")],
  cta="Keep your property sharp year-round"),
]

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'

def est(cls, label="Request a Consultation", loc=""):
    c = f' class="btn {cls}"' if cls else ''
    return f'<a{c} href="{EST}" target="_blank" rel="noopener" data-track="estimate_click" data-loc="{loc}">{label}</a>'
def tel(cls, label=TEL, loc=""):
    c = f' class="{cls}"' if cls else ''
    return f'<a{c} href="{TELH}" data-track="phone_click" data-loc="{loc}">{label}</a>'
def tool(cls, label="Design Your Yard Free", loc=""):
    c = f' class="{cls}"' if cls else ''
    return f'<a{c} href="{DES}" target="_blank" rel="noopener" data-track="design_tool_click" data-loc="{loc}">{label}</a>'

SERVICE_LIST = [("Retaining wall installation", "custom-retaining-walls"), ("Retaining wall repair and replacement", "custom-retaining-walls"),
 ("Paver patio installation", "hardscaping-and-masonry"), ("Outdoor living areas and fire pits", "hardscaping-and-masonry"),
 ("Water features", "hardscaping-and-masonry"), ("Stone masonry, steps and walkways", "hardscaping-and-masonry"),
 ("French drain installation", "drainage-solutions"), ("Yard drainage and erosion control", "drainage-solutions"),
 ("Excavation and grading", "excavation"), ("Land clearing and site preparation", "excavation"),
 ("Landscape design and installation", "landscape-design-and-installation"), ("Sod installation", "landscape-design-and-installation"),
 ("Lawn and landscape maintenance", "lawn-and-landscape")]
BUSINESS = {
 "@type": "HomeAndConstructionBusiness",
 "@id": SITE + "/#business", "name": "Southern Scapes LLC", "alternateName": "Southern Scapes",
 "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/img/logo.png"}, "image": SITE + "/img/hero.jpg", "telephone": "+1-901-860-8957",
 "description": "Southern Scapes LLC is a locally owned outdoor construction company based in Eads, Tennessee. It builds retaining walls, paver patios and outdoor living areas, and handles excavation, grading, land clearing, drainage and landscape installation for homes and businesses across Shelby and Fayette Counties, including Collierville, Germantown and Piperton.",
 "slogan": "Strong foundations. Lasting results.",
 "address": {"@type": "PostalAddress", "addressLocality": "Eads", "addressRegion": "TN", "addressCountry": "US"},
 "areaServed": area_schema(),
 "knowsAbout": ["Segmental retaining walls", "Geogrid reinforcement", "Open-graded paver base", "French drains", "SDR 35 drain pipe", "Grading", "Excavation", "Erosion control", "Allan Block", "Keystone", "Belgard", "Techo-Bloc", "Natural stone"],
 "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Outdoor construction services",
   "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "url": f"{SITE}/services/{u}.html"}} for n, u in SERVICE_LIST]},
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "07:00", "closes": "19:00"}],
 "contactPoint": {"@type": "ContactPoint", "telephone": "+1-901-860-8957", "contactType": "customer service", "areaServed": "US", "availableLanguage": "English"},
 "foundingDate": "2023", "sameAs": [FB, IG]}
if EMAIL: BUSINESS["email"] = EMAIL

def ld(obj):
    if isinstance(obj, dict) and "@graph" in obj and getattr(ld, "page", None):
        url, title, desc, img = ld.page
        if not any(isinstance(n, dict) and n.get("@type") in ("WebPage", "CollectionPage") for n in obj["@graph"]):
            obj = {"@graph": obj["@graph"] + [{"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
                    "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#business"}, "primaryImageOfPage": {"@type": "ImageObject", "url": img}, "inLanguage": "en-US"}]}
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", **obj}, ensure_ascii=False).replace("</", "<\\/") + '</script>'

def head(title, desc, path, p, schema, ogimg=SITE + "/img/hero.jpg", noindex=False, body="", preload=""):
    url = SITE + "/" + path
    if ogimg.startswith('/'): ogimg = SITE + ogimg
    ld.page = (SITE + "/" + path, title, desc, ogimg) if not noindex else None
    canon = '<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'
    ovh = ' class="ovh"' if (path in ('', 'index.html') or path.startswith(('services/', 'projects/'))) else ''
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
<link rel="icon" type="image/png" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<script>document.documentElement.className+=" js"</script>
<link rel="preload" href="{p}fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
{preload}<link rel="stylesheet" href="{p}css/site.css?v=29">
{ga_snippet()}
{ld(schema)}
</head>
<body{ovh}{body}>
<a class="skip" href="#main">Skip to content</a>
'''

def header(p):
    subs = ''.join(f'<li><a href="{p}services/{s["slug"]}.html">{e(s["name"])}</a></li>' for s in SERV)
    msubs = ''.join(f'<a href="{p}services/{s["slug"]}.html">{e(s["name"])}</a>' for s in SERV)
    return f'''<header class="site-header">
  <div class="wrap nav">
    <a class="brand" href="{p}index.html" aria-label="Southern Scapes LLC home"><img src="{LOGO}" alt="Southern Scapes LLC" width="120" height="54"><img class="logo-w" src="/img/logo-white.webp" alt="" width="120" height="54" aria-hidden="true"></a>
    <nav aria-label="Main">
      <ul class="menu">
        <li class="has-sub"><a href="{p}index.html#services">Services</a><ul class="sub">{subs}</ul></li>
        <li><a href="{p}work.html">Our Work</a></li>
        <li class="hide-md"><a href="{p}materials.html">Materials</a></li>
        <li><a href="{p}studio.html">Project Studio</a></li>
        <li class="hide-md">{tel("tel", TEL, "header")}</li>
        <li><button class="saved-btn" type="button" data-open-coll ><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg><span>Saved</span><b>0</b><span class="sr"> items, open My Project Collection</span></button></li>
        <li>{est("btn-forest", "Request a Consultation", "header")}</li>
      </ul>
    </nav>
    <button class="saved-btn mobile-only" type="button" data-open-coll ><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg><b>0</b><span class="sr"> saved items, open My Project Collection</span></button>
    <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button>
  </div>
</header>
<nav class="mnav" id="mnav" aria-label="Mobile">
  <a href="{p}index.html#services">Services</a><div class="small">{msubs}</div>
  <a href="{p}work.html">Our Work</a>
  <a href="{p}studio.html">Project Studio</a>
  <a href="{p}materials.html">Material Library</a>
  <a href="{p}index.html#anatomy">How We Build</a>
  <a href="{p}index.html#reviews">Reviews</a>
  {tool("", "Design Your Yard Free", "mobile_menu")}
  {tel("", TEL, "mobile_menu")}
  {est("btn-forest", "Request a Consultation", "mobile_menu")}
</nav>
'''

def footer(p, extra_js=""):
    links = ''.join(f'<a href="{p}services/{s["slug"]}.html">{e(s["name"])}</a>' for s in SERV)
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ''
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div><p class="big">Strong foundations.<br>Lasting results.</p><p>Locally owned outdoor construction serving Shelby & Fayette Counties since 2023.</p></div>
    <div><h3>Services</h3>{links}</div>
    <div><h3>Contact</h3>{tel("", TEL, "footer")}{mail}<h3 style="margin-top:22px">Hours</h3>Mon–Sat 7:00 AM – 7:00 PM<br>Sunday closed</div>
    <div><h3>Clients</h3><a href="{LOGIN}" target="_blank" rel="noopener" data-track="client_login_click">Client Login</a>{est("", "Request a Consultation", "footer")}{tool("", "Design Your Yard", "footer")}<a href="{p}work.html">Project Portfolio</a><h3 style="margin-top:22px">Follow</h3><a href="{FB}" target="_blank" rel="noopener">Facebook</a><a href="{IG}" target="_blank" rel="noopener">Instagram</a></div>
    <div class="fine"><span>© <span id="yr">2026</span> Southern Scapes LLC. All rights reserved. · <a href="{p}privacy.html" style="display:inline">Privacy</a></span><span>{" · ".join(AREAS)}</span></div>
  </div>
</footer>
<div class="scrim"></div>
<aside class="coll" aria-label="My Project Collection" inert>
  <div class="coll-head"><h2>My Project Collection</h2><button type="button" aria-label="Close">&times;</button></div>
  <div class="coll-body">
    <h3>Saved photos</h3><div class="coll-grid"></div>
    <h3>Materials</h3><ul class="coll-mats"></ul>
    <h3>Notes</h3><textarea aria-label="Project notes" placeholder="What do you like about these? Anything we should know?"></textarea>
    <p class="coll-empty" style="font-size:13px;margin-top:10px">Saved on this device only. No account needed.</p>
  </div>
  <div class="coll-foot"><a class="btn btn-forest" href="{p}studio.html#s1">Use in the Project Studio</a><button class="btn btn-line-dk" type="button" data-clear>Clear collection</button></div>
</aside>
<div class="mbar">{tel("btn btn-line", PHONE + " Call", "mobile_bar")}{est("btn-gold", "Request a Consultation", "mobile_bar")}</div>
<script src="{p}js/site.js?v=29" defer></script>{extra_js}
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
    lz = ' loading="lazy"' if lazy else ''
    if src.startswith('work:'):
        slug = src[5:]
        return f'<figure{c} class="{cls}"><img src="{p}{wpath(slug, 700)}" srcset="{wsrcset(slug, p)}" sizes="(max-width: 700px) calc(100vw - 40px), (max-width: 1200px) 46vw, 380px" alt="{e(cap)}"{wh(src)}{lz} decoding="async"><figcaption>{small}{e(cap)}</figcaption></figure>'
    if src in ('img/hero.jpg', 'img/wall-side.jpg'):
        n = src[4:-4]
        return f'<figure{c} class="{cls}"><img src="{p}img/{n}-700.webp" srcset="{p}img/{n}-700.webp 700w, {p}img/{n}-1100.webp 1100w, {p}img/{n}-1800.webp 1800w" sizes="(max-width: 700px) calc(100vw - 40px), (max-width: 1200px) 46vw, 380px" alt="{e(cap)}"{wh(src)}{lz} decoding="async"><figcaption>{small}{e(cap)}</figcaption></figure>'
    url = (p + src) if src.startswith('img/') else isrc(src, 1200)
    ss = '' if src.startswith('img/') else jsrcset(src)
    ssa = f' srcset="{ss}" sizes="(max-width: 700px) calc(100vw - 40px), (max-width: 1200px) 46vw, 380px"' if ss else ''
    return f'<figure{c} class="{cls}"><img src="{url}"{ssa} alt="{e(cap)}"{wh(src)}{lz} decoding="async"><figcaption>{small}{e(cap)}</figcaption></figure>'

_IMGTAG = re.compile(r'<img\b(?![^>]*\bwidth=)[^>]*>')
def _add_dims(m):
    tag = m.group(0)
    src = re.search(r'\bsrc="([^"]+)"', tag)
    if not src or src.group(1).startswith(('http', 'data:')): return tag
    rel = re.sub(r'^(\.\./)+|^/', '', src.group(1).split('?')[0])
    _m = re.match(r'img/p/(.+?)(-700|-1200)?\.webp$', rel)
    if _m and _m.group(1) in PNAME_REV: rel = f"img/j/{PNAME_REV[_m.group(1)]}{_m.group(2) or ''}.webp"
    d = _DIM.get(rel)
    if rel not in _DIM:
        try:
            from PIL import Image
            with Image.open(os.path.join(HERE, 'static', rel)) as i: d = i.size
        except Exception: d = None
        _DIM[rel] = d
    return tag.replace('<img', f'<img width="{d[0]}" height="{d[1]}"', 1) if d else tag
_FINAL = re.compile(r'<section class="final"[^>]*>\s*(<img\b[^>]*>).*?</section>\s*', re.S)
_FOOT = re.compile(r'<footer class="site-footer">.*?</footer>', re.S)
def _endcap(s):
    m = _FINAL.search(s)
    if not m or not _FOOT.search(s): return s
    sec = m.group(0); img = m.group(1)
    s = s[:m.start()] + s[m.end():]
    sec = sec.replace(img, '', 1)
    bg = img.replace('<img', '<img class="endcap-bg"', 1)
    return _FOOT.sub(lambda f: f'<div class="endcap">{bg}{sec}{f.group(0)}</div>', s, count=1)
def write(path, s):
    if path.endswith('.html') and not os.environ.get('SS_NODIMS'): s = _IMGTAG.sub(_add_dims, s)
    if path.endswith('.html'):
        s = _endcap(s)
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(s)

HOME_FAQ = [
 ("What areas do you serve?", "<p>We work throughout Shelby & Fayette Counties and into north Mississippi, including " + ", ".join(AREAS[:-1]) + " and Olive Branch, MS. Not sure if you're in range? Call (901) 860-8957.</p>"),
 ("How do I request a consultation?", "<p>Request one online through our consultation form or call (901) 860-8957, Monday through Saturday, 7:00 AM to 7:00 PM.</p>"),
 ("Can I see a design before you build?", "<p>Yes. Our free yard designer lets you upload a photo of your space and try new beds, walls, patios and stone on your actual yard. When you find a look you like, send it to us and we'll quote it.</p>"),
 ("Do you remove and replace failing retaining walls?", SERV[0]['faqs'][1][1]),
 ("What types of excavation projects do you handle?", SERV[2]['faqs'][0][1]),
 ("Do you offer lighting with your retaining walls?", SERV[0]['faqs'][0][1]),
]

def final_cta(title, p):
    return f'''<section class="final" aria-labelledby="final-h">
  <img src="{p}img/wall-side-1100.webp" srcset="{p}img/wall-side-700.webp 700w, {p}img/wall-side-1100.webp 1100w, {p}img/wall-side-1800.webp 1800w" sizes="100vw" alt="" loading="lazy" decoding="async">
  <div class="wrap">
    <span class="eyebrow">Start your project</span>
    <h2 class="h-l" id="final-h" style="margin-top:18px;max-width:900px">{e(title)}</h2>
    {tel("phone", TEL, "final_cta")}
    <div class="ctas">{est("btn-gold", "Request a Consultation", "final_cta")}{tool("btn btn-line", "Design Your Yard Free", "final_cta")}</div>
    <div class="cta-next">
      <div><b>Request</b>Send a consultation request or call. It takes a couple of minutes.</div>
      <div><b>Hours</b>Monday–Saturday, 7:00 AM – 7:00 PM.</div>
      <div><b>Already a client?</b><a href="{LOGIN}" target="_blank" rel="noopener" style="color:#fff">Log in to your client hub →</a></div>
    </div>
  </div>
</section>'''


# ================================================================ Phase II
CHEV_L = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>'
CHEV_R = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'

def sec_head(n, eyebrow, title, right='', hid=''):
    idattr = f' id="{hid}"' if hid else ''
    return f'<div class="sec-head" data-n="{n}"><div><span class="eyebrow">{eyebrow}</span><h2 class="h-l"{idattr} style="margin-top:18px">{title}</h2></div>{right}</div>'

DRIFT = [("-2%", "1%", "1.5%", "-1%"), ("1.5%", "-1%", "-1.5%", "1%"), ("0%", "2%", "0%", "-1.5%"),
         ("-1.5%", "-1%", "1.5%", "1%"), ("2%", "0%", "-2%", "0%"), ("0%", "-1.5%", "0%", "1.5%")]

def slide_srcset(x, p=''):
    if x.startswith('work:'): return wsrcset(x[5:], p)
    if x == 'img/hero.jpg': return f'{p}img/hero-700.webp 700w, {p}img/hero-1100.webp 1100w, {p}img/hero-1800.webp 1800w'
    if x.startswith('img/'): return ''
    return jsrcset(x)
def hero_slides(p):
    out = []
    for i, sl in enumerate(SLIDES['slides']):
        x0, y0, x1, y1 = DRIFT[i % len(DRIFT)]
        style = f'--x0:{x0};--y0:{y0};--x1:{x1};--y1:{y1}' + (f";--pos:{sl['pos']}" if sl.get('pos') else '') + (f";--pos-m:{sl['pos_m']}" if sl.get('pos_m') else '')
        if i == 0 and sl['src'] == 'img/hero.jpg':
            imgh = (f'<picture><source type="image/webp" srcset="{p}img/hero-700.webp 700w, {p}img/hero-1100.webp 1100w, {p}img/hero-1800.webp 1800w" sizes="100vw">'
                    f'<img src="{p}img/hero.jpg" alt="{e(sl["caption"])}" width="1800" height="1350" fetchpriority="high" style="{style}"></picture>')
        elif i == 0:
            src0 = (p + wpath(sl['src'][5:], 1800)) if sl['src'].startswith('work:') else ((p + sl['src']) if sl['src'].startswith('img/') else im(sl['src']))
            ss = slide_srcset(sl['src'], p)
            ssa = f' srcset="{ss}" sizes="100vw"' if ss else ''
            imgh = f'<img src="{src0}"{ssa} alt="{e(sl["caption"])}" fetchpriority="high" decoding="async" style="{style}">'
        else:
            src = (p + wpath(sl['src'][5:], 1800)) if sl['src'].startswith('work:') else ((p + sl['src']) if sl['src'].startswith('img/') else im(sl['src']))
            ss = slide_srcset(sl['src'], p)
            ssa = f' data-srcset="{ss}" sizes="100vw"' if ss else ''
            imgh = f'<img data-src="{src}"{ssa} alt="{e(sl["caption"])}" decoding="async" style="{style}">'
        out.append(f'<figure class="slide{" on" if i == 0 else ""}" data-cat="{e(sl["category"])}" data-cap="{e(sl["caption"])}" aria-hidden="{"false" if i == 0 else "true"}">{imgh}</figure>')
    return ''.join(out)

# ---------------- anatomy (layered SVG, conceptual)
ANAT_PARTS = {
 "ground": ("Existing ground", "We read the slope, soil and where water goes before anything is designed.", "Designing without reading the site puts walls in the wrong place and leaves water with nowhere to go."),
 "excavation": ("Excavation", "We dig past topsoil to firm ground and cut room for drainage behind the wall.", "Building on topsoil, or leaving no room behind the wall, invites settling and trapped water."),
 "foundation": ("Compacted foundation", "Native soil under the wall is compacted so the base can't sink.", "Uncompacted soil settles, and the wall settles with it."),
 "pad": ("Leveling pad", "Compacted gravel, set level, so every course above starts true.", "A soft or crooked base shows up later as wavy, leaning courses."),
 "blocks": ("Retaining wall blocks", "The first course is buried, and each course steps back slightly into the hill.", "Blocks stacked straight up on grade, with no setback or burial, are far easier to push over."),
 "pipe": ("Perforated drain pipe", "Collects water behind the wall and carries it out.", "Water with no exit builds pressure behind the wall, one of the most common reasons walls fail."),
 "aggregate": ("Drainage aggregate", "Clean stone behind the wall lets water drain freely instead of building pressure.", "Backfilling with dirt holds water against the back of the wall."),
 "fabric": ("Geotextile separation", "Fabric between the stone and the soil keeps fine soil from clogging the drainage zone.", "Without it, soil slowly works into the stone and the drainage stops doing its job."),
 "geogrid": ("Geogrid reinforcement", "Where the design requires it, layers of grid tie the wall into the soil mass behind it.", "Taller walls built without required reinforcement can bulge or overturn."),
 "backfill": ("Compacted backfill", "Soil behind the drainage zone is placed and compacted in layers.", "Loose, dumped fill settles and leaves dips and gaps behind the wall."),
 "cap": ("Capstones", "Adhered caps finish the wall and lock the top course.", "Loose caps shift, slide and get knocked off."),
 "grade": ("Finished grading", "The surface is shaped so water runs away from the wall, not over or behind it.", "Grade that slopes toward the wall sends every storm straight into it."),
}
ANAT_STEPS = [
 (1, "ground", "Existing ground", "Every project starts by reading the site: the slope, the soil and where water goes when it rains."),
 (2, "excavation", "Excavation", "We dig past topsoil to firm ground, and cut back far enough to make room for drainage behind the wall."),
 (3, "pad", "Foundation & leveling pad", "The subgrade is compacted, then topped with a compacted gravel pad set dead level."),
 (4, "blocks", "Wall blocks", "The first course goes in below grade. Each course above steps back into the hill."),
 (5, "pipe", "Perforated drain pipe", "A drain pipe at the base collects water behind the wall and carries it out."),
 (6, "aggregate", "Drainage aggregate & fabric", "Clean stone relieves water pressure. Geotextile fabric keeps soil from clogging it."),
 (7, "geogrid", "Geogrid & compacted backfill", "Where the design calls for it, geogrid ties the wall into soil that's compacted in layers."),
 (8, "cap", "Capstones", "Caps are adhered to finish the wall and lock the top course in place."),
 (9, "grade", "Finished grading", "The final grade sends surface water away from the wall. What's left to see is the part everyone notices."),
]

def anat_svg():
    courses = ''.join(f'<g class="course"><rect x="{300+6*i}" y="{418-52*i}" width="110" height="52" rx="3" fill="#8d8a84" stroke="#5f5c56" stroke-width="2"/><rect x="{300+6*i}" y="{418-52*i}" width="14" height="52" fill="#a19d95"/></g>' for i in range(6))
    return f'''<svg class="anat" viewBox="0 0 660 560" role="img" aria-label="Conceptual cross-section of a segmental retaining wall, built up layer by layer">
<defs>
<pattern id="a-soil" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="22" fill="#9a7a55"/><circle cx="5" cy="6" r="1.4" fill="#86683f"/><circle cx="16" cy="15" r="1.2" fill="#86683f"/></pattern>
<pattern id="a-native" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="22" fill="#7d6243"/><circle cx="7" cy="9" r="1.3" fill="#6a5236"/><circle cx="17" cy="18" r="1.1" fill="#6a5236"/></pattern>
<pattern id="a-stone" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="16" height="16" fill="#b9b6ad"/><circle cx="4" cy="4" r="3" fill="#d6d3cb" stroke="#8f8c84" stroke-width=".8"/><circle cx="12" cy="10" r="3.2" fill="#cfccc3" stroke="#8f8c84" stroke-width=".8"/><circle cx="4" cy="13" r="2.2" fill="#dcd9d1" stroke="#8f8c84" stroke-width=".8"/></pattern>
<pattern id="a-pad" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#a8a49a"/><circle cx="3" cy="3" r="1.6" fill="#c7c3b9"/><circle cx="8" cy="7" r="1.4" fill="#8e8a80"/></pattern>
<pattern id="a-comp" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#6a5236"/><path d="M0 0V8" stroke="#8c6f4c" stroke-width="2"/></pattern>
</defs>
<rect width="660" height="560" fill="#fbfaf6"/>
<g data-s="1" data-part="ground"><rect x="0" y="505" width="660" height="55" fill="url(#a-native)"/><polygon points="0,440 250,440 600,140 660,140 660,505 0,505" fill="url(#a-soil)"/></g>
<path data-s="1" data-e="1" d="M0 440 H250 L600 140 H660" fill="none" stroke="#3f7a3a" stroke-width="6"/>
<g data-s="2" data-part="excavation"><polygon points="250,440 285,440 285,505 480,505 600,140" fill="#fbfaf6" stroke="#a98552" stroke-width="2" stroke-dasharray="7 5"/><text data-s="2" data-e="3" x="455" y="300" font-family="Inter,Arial,sans-serif" font-size="15" font-weight="600" fill="#a98552">Excavated</text></g>
<g data-s="7" data-part="backfill"><polygon points="430,140 660,140 660,505 396,505" fill="url(#a-soil)"/></g>
<g data-s="3" data-part="foundation"><rect x="280" y="505" width="200" height="14" fill="url(#a-comp)"/></g>
<g data-s="3" data-part="pad"><rect x="288" y="470" width="182" height="35" fill="url(#a-pad)" stroke="#6f6b62"/></g>
<g data-s="6" data-part="aggregate"><polygon points="410,470 530,470 566,200 446,200" fill="url(#a-stone)"/></g>
<g data-s="6" data-part="fabric"><polyline points="446,200 566,200 530,470" fill="none" stroke="#1f4d2b" stroke-width="3.5" stroke-dasharray="9 5"/></g>
<g data-s="5" data-part="pipe"><circle cx="436" cy="452" r="13" fill="#2b2b2b"/><circle cx="436" cy="452" r="9" fill="#555"/><circle cx="436" cy="443" r="1.6" fill="#ddd"/><circle cx="445" cy="452" r="1.6" fill="#ddd"/><circle cx="427" cy="452" r="1.6" fill="#ddd"/></g>
<g data-s="4" data-part="blocks">{courses}</g>
<g data-s="7" data-part="geogrid" stroke="#c9a66b" stroke-width="4" stroke-dasharray="14 6"><path d="M330 366 H632"/><path d="M342 262 H632"/></g>
<g data-s="8" data-part="cap"><rect x="322" y="138" width="130" height="20" rx="3" fill="#c9a66b" stroke="#8c6f3e" stroke-width="2"/></g>
<g data-s="9" data-part="grade"><rect x="0" y="440" width="300" height="65" fill="url(#a-soil)"/><path d="M0 440 H300" stroke="#3f7a3a" stroke-width="6"/><path d="M452 140 H660" stroke="#3f7a3a" stroke-width="6"/><path d="M60 418 h-40 m8 -6 l-8 6 l8 6" stroke="#1f4d2b" stroke-width="2" fill="none"/>
<text x="20" y="400" font-family="Inter,Arial,sans-serif" font-size="14" font-weight="600" fill="#1b1f1c">Water away</text><text x="530" y="128" font-family="Inter,Arial,sans-serif" font-size="14" font-weight="600" fill="#1b1f1c">Retained soil</text></g>
</svg>'''

def anatomy_section(p):
    steps = ''
    for n, part, title, text in ANAT_STEPS:
        if n == 6:
            steps += f'<li data-part="{part}"><div><span class="k">Step 0{n}</span><h3>{e(title)}</h3><p>{e(text)}</p><img src="{p}{wpath("retaining-wall-build", 700)}" alt="Southern Scapes crew placing block with drainage stone and fabric behind it" loading="lazy" style="aspect-ratio:3/4;max-width:340px"><p class="anat-note">The real thing: drainage stone and fabric going in behind the block on one of our walls.</p></div></li>'
            continue
        extra = f'<img src="{p}img/hero-1100.webp" alt="The finished wall one year after install, Piperton, TN" loading="lazy" width="1100" height="825"><p class="anat-note">The real thing: a Southern Scapes wall in Piperton, TN, one year after it was built.</p>' if n == 9 else ''
        steps += f'<li data-part="{part}"><div><span class="k">Step 0{n}</span><h3>{e(title)}</h3><p>{e(text)}</p>{extra}</div></li>'
    parts_btns = ''.join(f'<button type="button" data-part="{k}" aria-pressed="false">{e(v[0])}</button>' for k, v in ANAT_PARTS.items())
    data = json.dumps({k: {"name": v[0], "why": v[1], "risk": v[2]} for k, v in ANAT_PARTS.items()})
    return f'''<section class="sec dark" id="anatomy" aria-labelledby="anat-h" data-anat>
  <div class="wrap">
    {sec_head("03", "Construction anatomy", "What you don't see matters most.", '<p class="lead">Scroll to build a retaining wall layer by layer. Tap any part to see what it does, and what happens when it gets skipped.</p>', "anat-h")}
    <div class="anat-wrap">
      <div class="anat-stage">
        <div class="anat-card">{open(os.path.join(HERE, 'content', 'wall-anat.svg')).read()}</div>
        <div class="anat-tools"><button type="button" data-explode aria-pressed="false">Exploded view</button></div>
        <div class="anat-info" aria-live="polite"></div>
        <div class="parts" aria-label="Wall components">{parts_btns}</div>
        <p class="anat-note">Conceptual illustration. Actual construction depends on site conditions, engineering requirements and manufacturer specifications.</p>
      </div>
      <ol class="anat-steps">{steps}</ol>
    </div>
  </div>
  <script type="application/json" id="anat-data">{data}</script>
</section>'''

def not_sure_section(p):
    btns = ''.join(f'<button type="button" data-id="{x["id"]}" aria-pressed="false">{e(x["label"])}</button>' for x in PROBS['problems'])
    names = {s['slug']: s['name'] for s in SERV}
    data = json.dumps({"problems": [dict(x, photos=[y if y.startswith("img/") else im(y) for y in x["photos"]]) for x in PROBS['problems']], "names": names, "cf": "", "est": EST}).replace("</", "<\\/")
    nojs = ''.join(f'<noscript><a href="services/{x["services"][0]}.html">{e(x["label"])}</a> </noscript>' for x in PROBS['problems'])
    return f'''<section class="sec lime" id="start" aria-labelledby="ns-h" data-ns>
  <div class="wrap">
    <div class="ns">
      <div><span class="eyebrow">Not sure where to start?</span><h2 class="h-l" id="ns-h" style="margin:18px 0 22px">Start with the problem.</h2><p class="lead">Pick what's going on at your property. We'll point you to what usually fixes it, real projects like it, and the fastest way to get it looked at.</p></div>
      <div><div class="ns-opts">{btns}</div>{nojs}</div>
    </div>
    <div class="ns-res" hidden aria-live="polite"></div>
  </div>
  <script type="application/json" id="ns-data">{data}</script>
</section>'''

def story_section(p):
    steps = [("01", "Dig", "We excavate along the patio down to firm ground and cut room for the base and drainage.", "work:build-step-1"),
             ("02", "Base", "Gravel base goes in and gets compacted, set to a string line so the wall starts level.", "work:build-step-2"),
             ("03", "First courses + drainage", "The first courses go down with drainage stone, fabric and drain pipe behind the block.", "work:build-step-3"),
             ("04", "Wall going up", "Course by course, the wall rises along the patio edge.", "work:build-step-4"),
             ("05", "Steps", "Natural stone steps are set right into the wall for access to the patio.", "work:build-step-5"),
             ("06", "Finished", "Caps on, beds planted and mulched, and new sod laid.", "work:build-step-6")]
    def src(x, w=1200):
        if x.startswith('work:'): return p + wpath(x[5:], w)
        if x == 'img/hero.jpg': return p + 'img/hero-1100.webp'
        return isrc(x, w)
    stack = ''.join(f'<img src="{src(s[3])}" alt="{e(s[2])}" loading="lazy" class="{"on" if i == 0 else ""}" data-i="{i}">' for i, s in enumerate(steps))
    items = ''.join(f'<li data-i="{i}"><img class="m-only" src="{src(s[3], 700)}" alt="" loading="lazy"><span class="k">{s[0]}</span><h3>{s[1]}</h3><p>{e(s[2])}</p></li>' for i, s in enumerate(steps))
    return f'''<section class="sec" id="story" aria-labelledby="story-h">
  <div class="wrap">
    {sec_head("04", "From raw ground to finished", "How a job comes together.", '<p class="lead">One Southern Scapes job, start to finish. Real photos from the first dig to the finished wall.</p>', "story-h")}
    <div class="story" data-story>
      <div class="story-stage" aria-hidden="true">{stack}<span class="story-n"><b>01</b> / 06</span></div>
      <ol class="story-steps">{items}</ol>
    </div>
  </div>
</section>'''

def reviews_html():
    out = ''
    for i, r in enumerate(REVIEWS['reviews']):
        txt = f'“{e(r["text"])}”' if r['text'] else 'Five-star rating.'
        out += f'<blockquote class="quote rv{" d" + str(i) if i else ""}"><span class="stars" aria-label="5 stars">★★★★★</span><p>{txt}</p><cite>{e(r["name"])} · Google review</cite></blockquote>'
    return out

def home():
    p = ''
    rows = ''
    for i, s in enumerate(SERV, 1):
        rows += (f'<a class="svc-row rv{" minor" if s.get("minor") else ""}" href="services/{s["slug"]}.html">'
                 f'<span class="num">0{i}</span><div><h3>{e(s["name"])}</h3><p>{e(s["blurb"])}</p></div>'
                 f'<span class="go" aria-hidden="true">→</span><div class="thumb"><img src="{isrc(s["card"])}" alt="" loading="lazy" decoding="async"></div></a>')
    feat_ids = ["img/hero.jpg", "qqltpvgamkal5aixxf1d98fkd25r", "o2hxcihh9asbk5en9mkvth66ytox", "bw9s64obcpdcehcicek9m3birywi", "work:paver-patio-seat-wall", "5xu5em8vwe5g052yfvxlm4yfkvhn"]
    pm = {s: (c, k) for s, c, k in PHOTOS}
    proj = ''.join(fig(i, pm[i][0], pm[i][1], p, 'rv-img') for i in feat_ids)
    proj = proj.replace('src="img/hero.jpg"', 'src="img/hero-1100.webp"', 1)
    n = len(SLIDES['slides'])
    schema = {"@graph": [BUSINESS, {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Southern Scapes LLC", "publisher": {"@id": SITE + "/#business"}}, faq_schema(HOME_FAQ)]}
    c0 = SLIDES['slides'][0]
    body = f'''<main id="main">
<section class="hero" data-slides="{SLIDES.get('seconds_per_slide', 8)}" aria-roledescription="carousel" aria-label="Southern Scapes projects">
  <div class="slides">{hero_slides(p)}</div>
  <div class="wrap">
    {tool("chip", "<b>Free</b> Design your yard online and see it before we build it →", "hero_chip")}
    <h1 class="h-xl">Expert landscaping, masonry &amp; drainage across Shelby & Fayette Counties</h1>
    <p class="lead">Retaining walls, hardscaping, grading and drainage built correctly from the ground up, for homeowners in Collierville, Germantown, East Memphis, Lakeland, Piperton, Rossville and across Shelby & Fayette Counties.</p>
    <div class="ctas">{est("btn-gold", "Request a Consultation", "hero")}<a class="btn btn-line" href="#work">Explore Our Work</a></div>
    <div class="hero-foot">
      <div class="hero-meta">
        <span><span class="stars" aria-hidden="true">★★★★★</span> <strong>{REVIEWS['rating']}</strong> on Google</span>
        <span>Call {tel("", "<strong>" + TEL + "</strong>", "hero_meta")}</span>
        <span>Locally owned · <strong>Shelby &amp; Fayette Counties</strong></span>
      </div>
      <div class="ctl">
        <span class="cap" aria-live="polite"><small>{e(c0['category'])}</small>{e(c0['caption'])}</span>
        <span class="num"><b>01</b> / {n:02d}</span>
        <span class="bar" aria-hidden="true"><i></i></span>
        <button type="button" class="prev" aria-label="Previous photo">{CHEV_L}</button>
        <button type="button" class="next" aria-label="Next photo">{CHEV_R}</button>
      </div>
    </div>
  </div>
</section>

<section class="sec intro-photo">
  <img class="bg" src="{wpath('build-step-3', 1200)}" srcset="{wsrcset('build-step-3')}" sizes="100vw" alt="" loading="lazy" decoding="async">
  <div class="wrap">
    <div class="intro">
      <h2 class="stmt rv">Exceptional work begins <em>below the surface.</em></h2>
      <div class="rv d1">
        <p>Southern Scapes is built on precision, hard work, and doing projects the right way from the ground up. As a locally owned and operated company serving Shelby & Fayette Counties, we specialize in structural hardscaping, expert grading, excavation, retaining walls, drainage solutions, and professional landscape installations.</p>
        <p>We focus on solid foundations, clean execution, and long-term durability, and we treat every property as if it were our own.</p>
        <a class="link-arrow" href="#anatomy">See how we build <span>→</span></a>
        <p class="lead" data-personal hidden style="font-size:16px;margin-top:22px"></p>
      </div>
    </div>
    <div class="facts">
      <div class="rv"><b>2023</b><span>Serving Shelby & Fayette Counties since</span></div>
      <div class="rv d1"><b data-count="{REVIEWS['rating']}">{REVIEWS['rating']}</b><span>Rating on Google</span></div>
      <div class="rv d2"><b data-count="{len(AREAS)}">{len(AREAS)}</b><span>Communities served across Shelby & Fayette Counties</span></div>
    </div>
  </div>
</section>

<section class="sec dark tool-big" id="design" aria-labelledby="tool-h">
  <div class="wrap">
    <div class="tb-grid">
      <div class="rv">
        <span class="eyebrow">Free yard designer</span>
        <h2 class="h-xl" id="tool-h" style="margin:18px 0 22px">Design your dream outdoor space. <em>Free.</em></h2>
        <p class="lead">Snap a photo of your yard and try new patios, walls, beds and stone on your actual space in minutes. Love a look? Send it to us and we'll quote it.</p>
        <div class="ctas" style="display:flex;flex-wrap:wrap;gap:12px;margin-top:30px">{tool("btn btn-gold tb-cta", "Design My Yard Free " + ARROW, "design_section")}<a class="btn btn-line" href="studio.html">Or plan it in the Project Studio</a></div>
        <ol class="tb-steps"><li><b>01</b>Snap a photo</li><li><b>02</b>Try new looks</li><li><b>03</b>We build it</li></ol>
      </div>
      <a class="tb-vis rv d1" href="{DES}" target="_blank" rel="noopener" data-track="design_tool_click" data-loc="design_visual" aria-label="Open the free yard designer">
        <img src="{im('qqltpvgamkal5aixxf1d98fkd25r')}" alt="Paver patio with fire pit and seat walls at night, built by Southern Scapes" loading="lazy">
        <span class="tb-tag">Your yard here <i>→</i></span>
      </a>
    </div>
  </div>
</section>

{not_sure_section(p)}

<section class="sec" id="services" aria-labelledby="svc-h">
  <div class="wrap">
    {sec_head("02", "What we build", "Outdoor construction, done right.", '<p class="lead">Structural work comes first: walls, hardscape, grading and drainage. Planting and maintenance finish the job.</p>', "svc-h")}
    <div class="svc-list">{rows}</div>
  </div>
</section>

{anatomy_section(p)}

{story_section(p)}

<section class="sec" id="work" aria-labelledby="work-h">
  <div class="wrap">
    {sec_head("05", "Featured work", "Craftsmanship you can see.", '<div><p class="lead" style="margin-bottom:20px">Real projects from around Shelby & Fayette Counties. Tap a photo to view it full screen, or bookmark it for your project.</p><a class="link-arrow" href="work.html">View the full portfolio <span>→</span></a></div>', "work-h")}
    <div class="proj" data-lightbox>{proj}</div>
  </div>
</section>



<section class="sec char" id="reviews" aria-labelledby="rev-h">
  <div class="wrap">
    {sec_head("06", "Client reviews", "Quality you can trust.", f'<div class="rating"><b>{REVIEWS["rating"]}</b><div><span class="stars" aria-label="5 out of 5 stars">★★★★★</span><br><span style="color:rgba(255,255,255,.7);font-size:15px">Rating on Google</span></div></div>', "rev-h")}
    <div class="quotes">{reviews_html()}</div>
  </div>
</section>

<section class="sec" id="process" aria-labelledby="proc-h">
  <div class="wrap">
    {sec_head("07", "Our process", "Clear from the first call.", '<p class="lead">You\'ll know exactly what\'s being built, how, and what it costs, and nothing starts until you approve it.</p>', "proc-h")}
    <ol class="process">
      <li class="rv"><h3>Request</h3><p>Send a request online or call {TEL}. Tell us about the project and the property.</p></li>
      <li class="rv d1"><h3>Site visit</h3><p>We walk the property, look at grade, drainage and soil, and talk through what you want.</p></li>
      <li class="rv d2"><h3>Itemized quote</h3><p>You get a thorough, itemized quote that spells out the scope and materials.</p></li>
      <li class="rv d3"><h3>Approval</h3><p>Nothing starts until you've reviewed the quote and approved it.</p></li>
      <li class="rv d4"><h3>Build</h3><p>We build it right from the ground up and walk the finished work with you.</p></li>
    </ol>
  </div>
</section>

{map_section(p)}

<section class="sec" aria-labelledby="faq-h">
  <div class="wrap faq-grid">
    <div><span class="eyebrow">FAQ</span><h2 class="h-l" id="faq-h" style="margin:18px 0 24px">Questions, answered.</h2><p class="lead">Still have one? Call {tel("", TEL, "faq")}.</p></div>
    <div class="faq">{faq_html(HOME_FAQ)}</div>
  </div>
</section>

{final_cta("Outdoor construction without compromise.", p)}
</main>
<aside class="dpop" role="dialog" aria-labelledby="dpop-h" aria-modal="false" hidden>
  <button type="button" class="dpop-x" aria-label="Close">&times;</button>
  <img src="{isrc('qqltpvgamkal5aixxf1d98fkd25r', 700)}" alt="" loading="lazy">
  <div class="dpop-b"><span class="eyebrow">New · Free</span><h2 id="dpop-h">See your yard redesigned before we build it.</h2><p>Upload a photo and try new patios, walls and beds in minutes.</p>
  {tool("btn btn-gold", "Design My Yard Free", "popup")}<button type="button" class="dpop-later">Maybe later</button></div>
</aside>
'''
    s0 = SLIDES['slides'][0]['src']
    if s0 == 'img/hero.jpg':
        pre = '<link rel="preload" as="image" type="image/webp" imagesrcset="img/hero-700.webp 700w, img/hero-1100.webp 1100w, img/hero-1800.webp 1800w" imagesizes="100vw" fetchpriority="high">\n'
    else:
        ss0 = slide_srcset(s0)
        pre = (f'<link rel="preload" as="image" imagesrcset="{ss0}" imagesizes="100vw" fetchpriority="high">\n' if ss0
               else f'<link rel="preload" as="image" href="{im(s0) if not s0.startswith("img/") else s0}" fetchpriority="high">\n')
    write("index.html", head("Retaining Walls, Patios & Drainage in Collierville & Germantown, TN | Southern Scapes",
        "Retaining walls, paver patios, grading, excavation and drainage in Collierville, Germantown, East Memphis, Lakeland, Piperton and Rossville. Locally owned. Call (901) 860-8957.",
        "", p, schema, preload=pre) + header(p) + body + footer(p))

# ---------------- materials
def materials():
    p = ''
    def ph_src(x, w=700):
        if x.startswith('work:'): return wpath(x[5:], w)
        if x == 'img/hero.jpg': return 'img/hero-700.webp'
        if x == 'img/wall-side.jpg': return 'img/wall-side-700.webp'
        return isrc(x, w)
    cards = ''
    for m in MATS['materials']:
        ph = m['photos']
        if ph:
            sw = f'<div class="sw"><img src="{ph_src(ph[0], 700)}"{(' srcset="' + slide_srcset(ph[0]) + '" sizes="(max-width: 700px) calc(100vw - 40px), (max-width: 1200px) 92vw, 380px"') if slide_srcset(ph[0]) else ''} alt="{e(m["name"])} in a Southern Scapes project" loading="lazy"><span class="tag">From our jobs</span></div>'
        else:
            sw = f'<div class="sw sw-empty"><span>{e(m["name"])}</span><small>Ask to see samples</small></div>'
        brands = f'<p class="brands">{" · ".join(e(x) for x in m["brands"])}</p>' if m.get('brands') else ''
        seen = (f'<div class="seen" role="group" aria-label="Project photos">' + ''.join(f'<img src="{ph_src(x)}" alt="" loading="lazy">' for x in ph[1:9]) + '</div>') if len(ph) > 1 else ''
        cards += f'''<article class="mat rv" data-mat="{m['id']}" data-name="{e(m['name'])}">
  {sw}
  <div class="bd"><h3>{e(m['name'])}</h3>{brands}
  <p class="use"><b>We use it for</b>{e(m['use'])}</p>
  {seen}
  <div class="acts"><button type="button" data-save-mat="{m['id']}" aria-pressed="false">Save</button></div></div>
</article>'''
    schema = {"@graph": [BUSINESS, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Material Library", "item": SITE + "/materials.html"}]}]}
    body = f'''<main id="main">
<section class="phero plain">
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a> / Material Library</nav>
    <h1 class="h-xl">Material Library</h1>
    <p class="lead">{e(MATS['note'])}</p>
  </div>
</section>
<section class="sec" style="padding-top:56px">
  <div class="wrap">
    <h2 class="sr">Materials</h2>
    <div class="mats">{cards}</div>
  </div>
</section>
{final_cta("Pick the material. We'll build the rest.", p)}
</main>
'''
    write("materials.html", head("Allan Block, Keystone, Belgard & Techo-Bloc Installer in Shelby & Fayette Counties | Southern Scapes",
          "Retaining wall block from Allan Block, Keystone, Belgard and Techo-Bloc, Belgard and Techo-Bloc pavers, flagstone, fieldstone, limestone and more, installed by Southern Scapes across Shelby & Fayette Counties.",
          "materials.html", p, schema) + header(p) + body + footer(p))

# ---------------- case studies
def case_pages():
    for c in CASES['cases']:
        p = '../'
        path = f"projects/{c['slug']}.html"
        h0 = c['photos'][0]['src']
        heroimg = p + ('img/hero-1800.webp' if h0 == 'img/hero.jpg' else h0) if h0.startswith('img/') else im(h0)
        stats = ''.join(f'<div class="stat rv"><b>{e(s["value"])}<small>{e(s.get("unit", ""))}</small></b><span>{e(s["label"])}</span></div>' for s in c.get('stats', []))
        fields = [("The problem", c.get('problem')), ("The objective", c.get('objective')), ("Site challenges", c.get('challenges')),
                  ("Our approach", c.get('approach')), ("Construction", c.get('process')),
                  ("Materials", '<ul>' + ''.join(f'<li>{e(m)}</li>' for m in c.get('materials', [])) + '</ul>' if c.get('materials') else ''),
                  ("The result", c.get('result'))]
        grid = ''.join(f'<h2>{t}</h2><div class="rv">{v if t == "Materials" else e(v)}</div>' for t, v in fields if v)
        photos = ''.join(f'<figure><img src="{(p + isrc(x["src"], 1100)) if x["src"].startswith("img/") else isrc(x["src"], 1200)}" alt="{e(x["caption"])}" loading="lazy"><figcaption>{e(x["caption"])}</figcaption></figure>' for x in c['photos'])
        svc = next((s for s in SERV if s['cat'] == c['category']), SERV[0])
        schema = {"@graph": [BUSINESS, {"@type": "Article", "headline": f"{c['title']}, {c['location']}", "about": c['summary'], "image": SITE + "/" + h0 if h0.startswith('img/') else im(h0), "author": {"@id": SITE + "/#business"}, "publisher": {"@id": SITE + "/#business"}},
                  {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Our Work", "item": SITE + "/work.html"}, {"@type": "ListItem", "position": 3, "name": c['title'], "item": SITE + "/" + path}]}]}
        body = f'''<main id="main">
<section class="cs-hero"><img src="{heroimg}"{(' srcset="' + p + 'img/hero-700.webp 700w, ' + p + 'img/hero-1100.webp 1100w, ' + p + 'img/hero-1800.webp 1800w" sizes="100vw"') if h0 == 'img/hero.jpg' else ''} alt="{e(c['title'])}, {e(c['location'])}" fetchpriority="high">
  <div class="wrap"><nav class="crumb" aria-label="Breadcrumb"><a href="../index.html">Home</a> / <a href="../work.html">Our Work</a> / Case study</nav>
  <p class="measure" style="color:var(--bronze-lt)"><span>{e(CATNAME[c['category']])}</span><i></i><span>{e(c['location'])}</span></p>
  <h1 class="h-xl" style="max-width:1000px">{e(c['title'])}</h1><p class="lead" style="color:rgba(255,255,255,.82);margin-top:22px">{e(c['summary'])}</p></div></section>
{f'<section class="sec" style="padding-bottom:0"><div class="wrap"><div class="stats">{stats}</div></div></section>' if stats else ''}
<section class="sec"><div class="wrap cs-grid">{grid}</div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="cs-photos" data-lightbox>{photos}</div></div></section>
<section class="sec lime"><div class="wrap"><span class="eyebrow">Similar project?</span><h2 class="h-l" style="margin:18px 0 26px">Start yours.</h2><div style="display:flex;flex-wrap:wrap;gap:12px">{est("btn-forest", "Request a Consultation", "case_study")}<a class="btn btn-line-dk" href="../studio.html?type={STUDIO_TYPE[c['category']]}#s1">Plan it in the Project Studio</a><a class="btn btn-line-dk" href="../services/{svc['slug']}.html">About {e(svc['name'].lower())}</a></div></div></section>
{final_cta("Outdoor construction without compromise.", p)}
</main>
'''
        write(path, head(c.get('seo_title') or f"{c['title']} in {c['location']} | Southern Scapes Case Study", c.get('seo_desc') or c['summary'][:155], path, p, schema, ogimg=(SITE + '/' + h0) if h0.startswith('img/') else im(h0)) + header(p) + body + footer(p))

def cases_grid(p, eager=False):
    out = ''
    lazy = ' fetchpriority="high"' if eager else ' loading="lazy"'
    for c in CASES['cases']:
        h0 = c['photos'][0]['src']
        src = (p + ('img/hero-1100.webp' if h0 == 'img/hero.jpg' else h0)) if h0.startswith('img/') else im(h0)
        ss = slide_srcset(h0, p)
        ssa = f' srcset="{ss}" sizes="(max-width: 700px) calc(100vw - 40px), 1160px"' if ss else ''
        out += f'<a class="case" href="{p}projects/{c["slug"]}.html"><img src="{src}"{ssa} alt=""{lazy}><div><small>Case study · {e(c["location"])}</small><h3>{e(c["title"])}</h3></div></a>'
    return out

# ---------------- studio
STUDIO = {
 "walls": {"label": "Retaining wall", "img": "img/hero-700.webp", "matTitle": "Wall material", "matShort": "Material",
   "mats": [{"id": "segmental-block", "label": "Segmental block", "img": "img/hero-700.webp"}, {"id": "stacked-stone", "label": "Natural stone", "img": "img/work/stacked-stone-wall-700.webp"}, {"id": "timber", "label": "Timber", "img": "img/work/timber-retaining-wall-700.webp"}, {"id": "unsure", "label": "Not sure yet", "note": "We'll recommend one"}],
   "dims": [{"kind": "range", "name": "len", "label": "Wall length", "min": 10, "max": 300, "step": 5, "value": 40, "unit": "ft"},
            {"kind": "range", "name": "ht", "label": "Height above grade", "min": 1, "max": 10, "step": 0.5, "value": 3, "unit": "ft"},
            {"kind": "chips", "name": "acc", "label": "Site access", "short": "Access", "opts": [{"id": "easy", "label": "Easy, equipment can get in"}, {"id": "limited", "label": "Limited, narrow gate or slope"}, {"id": "difficult", "label": "Difficult, hand-carry only"}]}]},
 "patio": {"label": "Paver patio", "img": "img/work/gray-paver-patio-charcoal-border-700.webp", "matTitle": "Patio surface", "matShort": "Surface",
   "mats": [{"id": "concrete-pavers", "label": "Concrete pavers", "img": "img/work/gray-paver-patio-charcoal-border-700.webp"}, {"id": "natural-stone", "label": "Flagstone or natural stone", "img": "img/work/flagstone-stepping-stones-700.webp"}, {"id": "unsure", "label": "Not sure yet", "note": "We'll recommend one"}],
   "dims": [{"kind": "range", "name": "area", "label": "Patio size", "min": 50, "max": 2000, "step": 10, "value": 300, "unit": "sq ft"},
            {"kind": "chips", "name": "prep", "label": "Site preparation", "short": "Site prep", "opts": [{"id": "minimal", "label": "Mostly level"}, {"id": "moderate", "label": "Some grading needed"}, {"id": "major", "label": "Slope, or old patio to remove"}]},
            {"kind": "chips", "name": "opts", "multi": True, "label": "Add-ons", "short": "Add-ons", "opts": [{"id": "seat-wall", "label": "Seat wall"}, {"id": "steps", "label": "Steps"}, {"id": "fire", "label": "Fire feature"}, {"id": "bar", "label": "Outdoor bar"}, {"id": "lighting", "label": "Lighting"}]}]},
 "drainage": {"label": "Drainage", "img": "img/work/dry-creek-bed-new-sod-700.webp", "matTitle": "Drainage system", "matShort": "System",
   "mats": [{"id": "french-drain", "label": "French drain", "img": "pqjbpip5tn2dns1tip9mjgazy9ag"}, {"id": "catch-basins", "label": "Catch basins"}, {"id": "channel-drain", "label": "Channel drain"}, {"id": "dry-well", "label": "Dry well", "img": "47t8idair957fxtk2gvvrj3id93y"}, {"id": "dry-creek", "label": "Dry creek bed", "img": "img/work/dry-creek-bed-new-sod-700.webp"}, {"id": "unsure", "label": "Not sure yet", "note": "We'll find the right fix"}],
   "dims": [{"kind": "range", "name": "len", "label": "Approximate run length", "min": 10, "max": 500, "step": 5, "value": 60, "unit": "ft"},
            {"kind": "chips", "name": "dcond", "multi": True, "label": "What's happening", "short": "Water issue", "opts": [{"id": "standing", "label": "Standing water"}, {"id": "downspouts", "label": "Downspouts"}, {"id": "toward-house", "label": "Runoff toward the house"}, {"id": "soggy", "label": "Soggy lawn"}, {"id": "erosion", "label": "Erosion"}]}]},
 "excavation": {"label": "Grading & excavation", "img": "ca1pdafl12upp7e1v70dix9kjann", "matTitle": "Type of work", "matShort": "Work",
   "mats": [{"id": "clearing", "label": "Land clearing", "img": "u4xctcz4wh1ee6j56kuh0nf2z8h4"}, {"id": "grading", "label": "Grading", "img": "ca1pdafl12upp7e1v70dix9kjann"}, {"id": "pad", "label": "Pad or driveway prep"}, {"id": "trenching", "label": "Trenching"}],
   "dims": [{"kind": "range", "name": "area", "label": "Approximate area", "min": 500, "max": 43560, "step": 100, "value": 5000, "unit": "sq ft"}]},
 "landscape": {"label": "Landscape install", "img": "r6qdqc4icgrvikl18itj4idptngq", "matTitle": "Main focus", "matShort": "Focus",
   "mats": [{"id": "beds", "label": "Beds & plants", "img": "img/work/flower-bed-stone-border-700.webp"}, {"id": "sod", "label": "Sod", "img": "img/work/paver-walkway-new-sod-700.webp"}, {"id": "stone-borders", "label": "Stone borders & planters", "img": "dj5eonokdsdz6rq6ccjaaygf9mxo"}, {"id": "lighting", "label": "Landscape lighting", "img": "r6qdqc4icgrvikl18itj4idptngq"}],
   "dims": [{"kind": "range", "name": "area", "label": "Approximate area", "min": 50, "max": 5000, "step": 10, "value": 400, "unit": "sq ft"}]},
 "other": {"label": "Something else", "img": "", "matTitle": "Details", "matShort": "Details", "mats": [{"id": "unsure", "label": "I'll describe it", "note": "Use the notes in step 5"}], "dims": []},
}
COMMON = {
 "cond": [("slope", "Sloped ground"), ("wet", "Wet or soggy areas"), ("access", "Tight access"), ("remove", "Something to remove first"), ("trees", "Trees or roots"), ("unsure", "Not sure")],
 "style": [("clean", "Clean & modern"), ("natural", "Natural & rustic"), ("match", "Match the house"), ("lighting", "Built-in lighting"), ("seating", "Seating"), ("low", "Low maintenance")],
 "budget": [("u5", "Under $5k"), ("5-10", "$5k – $10k"), ("10-25", "$10k – $25k"), ("25-50", "$25k – $50k"), ("50+", "$50k+"), ("unsure", "Not sure yet")],
 "time": [("asap", "As soon as possible"), ("1-3", "1–3 months"), ("3-6", "3–6 months"), ("planning", "Just planning")],
}

def studio():
    p = ''
    def imgsrc(x): return '' if not x else isrc(x, 700)
    def tcard(k, v):
        imh = f'<span class="im"><img src="{imgsrc(v["img"])}" alt="" loading="lazy"></span>' if v['img'] else ''
        return f'<label class="opt"><input type="radio" name="type" value="{k}" data-label="{e(v["label"])}">{imh}<span class="t">{e(v["label"])}</span></label>'
    types = ''.join(tcard(k, v) for k, v in STUDIO.items())
    def chips(name, items, kind='checkbox'):
        return '<div class="chips">' + ''.join(f'<label class="chip-opt"><input type="{kind}" name="{name}" value="{a}" data-label="{e(b)}"><span>{e(b)}</span></label>' for a, b in items) + '</div>'
    cfg = {"types": {k: dict(v, mats=[dict(m, img=im(m["img"])) if m.get("img") else m for m in v["mats"]]) for k, v in STUDIO.items()}, "cf": "", "est": EST, "sms": "+19018608957"}
    steps_nav = ''.join(f'<a href="#s{i}">Step {i}</a>' for i in range(1, 10))
    body = f'''<main id="main">
<section class="phero plain">
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a> / Project Studio</nav>
    <h1 class="h-xl">The Project Studio</h1>
    <p class="lead">Configure your project the way you'd spec a new truck: type, materials, size, site, style, budget and timing. Your brief builds as you go, and you choose how to send it.</p>
  </div>
</section>
<section class="sec" style="padding-top:0">
  <div class="wrap">
    <nav class="st-prog" aria-label="Studio steps">{steps_nav}</nav>
    <div class="studio">
      <form id="studio" novalidate>
        <fieldset class="st-step" id="s1" style="border:0;margin:0;padding-left:0;padding-right:0"><legend class="sr">Project type</legend><span class="st-k">01 · Project</span><h2>What are we building?</h2><p class="hint">Pick the closest match. You can add the rest in your notes.</p><div class="cards">{types}</div></fieldset>
        <div class="st-step" id="s2"><span class="st-k">02 · Materials</span><h2 id="mat-title">Materials</h2><p class="hint">Photos are from our own projects.</p><div id="mat-opts"></div></div>
        <div class="st-step" id="s3"><span class="st-k">03 · Size</span><h2>Approximate dimensions</h2><p class="hint">Ballpark is fine. We measure on site.</p><div id="dims"></div></div>
        <div class="st-step" id="s4"><span class="st-k">04 · Site</span><h2>Property conditions</h2><p class="hint">Choose any that apply.</p>{chips("cond", COMMON["cond"])}</div>
        <div class="st-step" id="s5"><span class="st-k">05 · Style</span><h2>Design preferences</h2><p class="hint">Choose any that apply, and tell us anything else.</p>{chips("style", COMMON["style"])}<div class="fld" style="margin-top:18px"><label for="notes">Notes</label><textarea id="notes" name="notes" placeholder="What do you want this space to do? Anything we should know?"></textarea></div></div>
        <div class="st-step" id="s6"><span class="st-k">06 · Budget</span><h2>Budget range</h2><p class="hint">Helps us suggest the right materials and scope. It's not a commitment.</p>{chips("budget", COMMON["budget"], "radio")}</div>
        <div class="st-step" id="s7"><span class="st-k">07 · Timing</span><h2>When would you like it done?</h2>{chips("time", COMMON["time"], "radio")}</div>
        <div class="st-step" id="s8"><span class="st-k">08 · Photos</span><h2>Photos of your property</h2><p class="hint">Optional. Your photos stay on your device and are not uploaded. Attach them when you send the brief by text.</p><label class="drop"><input type="file" id="photos" accept="image/*" multiple><b>Choose photos</b><br><span style="color:var(--muted);font-size:14px">Up to 8 images</span></label><div class="thumbs"></div></div>
        <div class="st-step st-send" id="s9"><span class="st-k" style="color:var(--bronze-lt)">09 · Send</span><h2>Send your brief to Southern Scapes</h2>
          <p>Add your name and number so we can reach you. Choose how to send it. Nothing is sent until you press send in your messaging app or submit the consultation form.</p>
          <div class="fld"><label for="nm">Name</label><input id="nm" name="name" autocomplete="name"></div>
          <div class="fld"><label for="ph">Phone</label><input id="ph" name="phone" type="tel" autocomplete="tel"></div>
          <div class="fld"><label for="ct">City</label><input id="ct" name="city" autocomplete="address-level2" placeholder="e.g. Collierville"></div>
          <div class="acts"><a class="btn btn-gold" href="sms:+19018608957" data-send="sms">Text brief to Southern Scapes</a><button class="btn btn-line" type="button" data-send="form">Copy brief &amp; open consultation form</button><button class="btn btn-line" type="button" data-send="download">Download brief</button></div>
          <p class="status" role="status" hidden></p>
        </div>
      </form>
      <aside class="brief" aria-label="Your project brief">
        <h2>Your project brief</h2><p class="sub">Updates as you choose.</p>
        <dl></dl>
        <div class="scope" hidden></div>
        <p class="fine"></p>
        <div class="acts"><button class="btn btn-line" type="button" data-share>Copy share link</button>{est("btn-gold", "Request a site evaluation", "studio_brief")}</div>
      </aside>
    </div>
  </div>
</section>
<script type="application/json" id="studio-data">{json.dumps(cfg).replace("</", "<\\/")}</script>
</main>
'''
    schema = {"@graph": [BUSINESS, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Project Studio", "item": SITE + "/studio.html"}]}]}
    write("studio.html", head("Plan Your Retaining Wall, Patio or Drainage Project | Southern Scapes",
          "Configure your retaining wall, paver patio, drainage or grading project and send the brief to Southern Scapes in Shelby & Fayette Counties.",
          "studio.html", p, schema) + header(p) + body + footer(p, '<script src="js/studio.js?v=8" defer></script>'))

# ---------------- project map (town-level, stylized SVG; no third-party tiles)
PLACES = _c('places.json')
SITECFG = _c('site.json')

def map_section(p, n="07"):
    W, H = 1000, 660
    lon0, lon1, lat0, lat1 = -90.42, -89.48, 34.97, 35.36
    def xy(lat, lon):
        return round((lon - lon0) / (lon1 - lon0) * W), round((lat1 - lat) / (lat1 - lat0) * H)
    # 10-mile scale bar: 1 deg lon ~ 56.7 mi at 35N
    mi10 = round(10 / 56.7 / (lon1 - lon0) * W)
    towns = ''
    for pl in sorted(PLACES['places'], key=lambda x: x.get('main', False)):
        x, y = xy(pl['lat'], pl['lon'])
        main = pl.get('main', False)
        name = pl['town'] + (', ' + pl['state'] if pl.get('state') else '')
        anchor = 'end' if pl.get('label') == 'left' else 'start'
        tx = x - 16 if anchor == 'end' else x + 16
        towns += (f'<g class="town{" main" if main else ""}" data-town="{e(pl["town"])}" tabindex="0" role="button" aria-pressed="false" aria-label="{e(name)}">'
                  f'<circle class="ring" cx="{x}" cy="{y}" r="{18 if main else 0}"/><circle class="dot" cx="{x}" cy="{y}" r="{10 if main else 6}"/>'
                  f'<text x="{tx}" y="{y + 5}" text-anchor="{anchor}">{e(name)}</text></g>')
    contours = ''
    import math
    for k in range(1, 9):
        pts = []
        for i in range(0, 61):
            a = i / 60 * 2 * math.pi
            r = k * 46 * (1 + .14 * math.sin(3 * a + k * .4) + .07 * math.sin(5 * a + 1.3))
            pts.append(f'{620 + r * math.cos(a) * 1.4:.0f} {360 + r * math.sin(a):.0f}')
        contours += f'<path d="M{" L".join(pts)}Z"/>'
    cfgpl = {"places": [dict(x, photos=[y if y.startswith("img/") else im(y) for y in x["photos"]]) for x in PLACES['places']], "cf": "", "cases": {c['slug']: c['title'] for c in CASES['cases']}, "p": p}
    svg = f'''<svg viewBox="0 0 {W} {H}" role="group" aria-label="Map of Southern Scapes project areas around Memphis">
<g fill="none" stroke="#aabd84" stroke-opacity=".16">{contours}</g>
<g stroke="rgba(255,255,255,.06)">{''.join(f'<path d="M{x} 0V{H}"/>' for x in range(0, W, 100))}{''.join(f'<path d="M0 {y}H{W}"/>' for y in range(0, H, 100))}</g>
<g font-family="Inter,Arial,sans-serif" font-size="11" letter-spacing="2" fill="rgba(255,255,255,.4)"><text x="24" y="{H-28}">0</text><path d="M24 {H-20}h{mi10}" stroke="rgba(255,255,255,.5)"/><path d="M24 {H-26}v12M{24+mi10} {H-26}v12" stroke="rgba(255,255,255,.5)"/><text x="{24+mi10}" y="{H-28}" text-anchor="end">10 MI</text><text x="{W-24}" y="34" text-anchor="end">N ↑</text></g>
{towns}
</svg>'''
    return f'''<section class="sec" id="map" aria-labelledby="map-h">
  <div class="wrap">
    {sec_head(n, "Project map", "Where we build.", '<p class="lead">Most of our work is in Collierville and Piperton. Tap a town to see projects there. Locations are shown by town only, never by address.</p>', "map-h")}
    <div class="map-wrap" data-map>
      <div><div class="pmap">{svg}</div><div class="legend-map"><span class="m">Most of our projects</span><span>Service area</span></div></div>
      <div class="place" aria-live="polite"></div>
    </div>
  </div>
  <script type="application/json" id="map-data">{json.dumps(cfgpl).replace("</", "<\\/")}</script>
</section>'''

def ga_snippet():
    gc = SITECFG.get('goatcounter_code', '').strip()
    out = f'<script data-goatcounter="https://{gc}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>\n' if gc else ''
    gid = SITECFG.get('ga_measurement_id', '').strip()
    if not gid: return out
    return out + (f'<script async src="https://www.googletagmanager.com/gtag/js?id={gid}"></script>\n'
            f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{gid}");</script>\n')

def privacy():
    p = ''
    gid = SITECFG.get('ga_measurement_id', '').strip()
    ga = ('<h2>Analytics</h2><p>We use Google Analytics to understand how visitors use this site: which pages are viewed, roughly where visits come from, and which buttons are used (for example, tapping our phone number or the consultation button). Google Analytics uses cookies and collects information such as your browser, device and an approximate location. We do not send your name, phone number, project details or photos to Google Analytics. You can learn how Google uses this data at <a href="https://policies.google.com/technologies/partner-sites" rel="noopener" target="_blank">policies.google.com/technologies/partner-sites</a>, and you can opt out with the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener" target="_blank">Google Analytics opt-out browser add-on</a>.</p>'
          if gid else ('<h2>Analytics</h2><p>We use GoatCounter, a privacy-friendly visitor counter, to see how many people visit this site, which pages they view, roughly where visits come from (for example Google or Facebook), and which buttons are used, such as tapping our phone number or the consultation button. GoatCounter does not use cookies, does not track you across other websites, and does not collect your name, phone number, project details or photos. Learn more at <a href="https://www.goatcounter.com/help/privacy" rel="noopener" target="_blank">goatcounter.com/help/privacy</a>.</p>' if SITECFG.get('goatcounter_code') else '<h2>Analytics</h2><p>This site does not currently use analytics or advertising trackers.</p>'))
    body = f'''<main id="main"><section class="phero plain"><div class="wrap"><nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a> / Privacy</nav><h1 class="h-xl">Privacy policy</h1><p class="lead">Last updated {datetime.date.today().strftime("%B %-d, %Y")}.</p></div></section>
<section class="sec"><div class="wrap faq" style="max-width:820px;font-size:17px">
<h2>Who we are</h2><p>Southern Scapes LLC is a locally owned outdoor construction company serving Shelby & Fayette Counties. Questions about this policy: call {TEL}.</p>
<h2>What this site collects</h2><p>This site has no accounts or logins, and it does not store contact information on our servers.</p>
<ul><li><b>Consultation requests</b> are submitted through our Jobber request form, which is hosted by Jobber. Jobber's privacy policy applies to what you enter there.</li>
<li><b>The Project Studio</b> builds a project brief in your browser. It is only sent to us if you choose to text it, paste it into our consultation form, or share it yourself. Photos you add in the Studio stay on your device and are not uploaded.</li>
<li><b>My Project Collection</b> (saved photos, materials and notes) is stored only in your own browser on your device. Clearing your browser data removes it.</li>
<li><b>The free yard designer</b> is provided by a partner (aquihere). Its own privacy terms apply when you use it.</li></ul>
{ga}
<h2>Sharing</h2><p>We don't sell your information. We use what you send us to respond to you and to quote and complete your project.</p>
<h2>Changes</h2><p>If this policy changes, we'll update the date at the top of this page.</p>
</div></section></main>'''
    write("privacy.html", head("Privacy Policy | Southern Scapes", "How the Southern Scapes website handles your information.", "privacy.html", p, BUSINESS) + header(p) + body + footer(p))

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
    rel = ''.join(f'<a href="{o["slug"]}.html"><img src="{isrc(o["card"])}" alt="" loading="lazy"><span>{e(o["name"])}</span></a>' for o in SERV if o is not s)
    faqs = s['faqs']
    faqsec = f'''<section class="sec" aria-labelledby="faq-h"><div class="wrap faq-grid"><div><span class="eyebrow">FAQ</span><h2 class="h-m" id="faq-h" style="margin-top:18px">{e(s["name"])} questions</h2></div><div class="faq">{faq_html(faqs)}</div></div></section>''' if faqs else ''
    graph = [BUSINESS,
             {"@type": "Service", "@id": SITE + "/" + path + "#service", "name": s['name'], "serviceType": s['name'], "description": s['blurb'], "url": SITE + "/" + path, "image": (SITE + "/" + s['hero']) if s['hero'].startswith('img/') else im(s['hero']),
              "provider": {"@id": SITE + "/#business"}, "areaServed": area_schema()},
             {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                                                             {"@type": "ListItem", "position": 2, "name": s['name'], "item": SITE + "/" + path}]}]
    if faqs: graph.append(faq_schema(faqs))
    local = s['hero'].startswith('img/')
    heroimg = (p + s['hero'].replace('hero.jpg', 'hero-1800.webp')) if local else im(s['hero'])
    ogimg = (SITE + '/' + s['hero']) if local else im(s['hero'])
    dark_head = "How we build it" if kind == 'diagram' else "Our approach"
    body = f'''<main id="main">
<section class="phero">
  <img src="{heroimg}"{(' srcset="' + p + 'img/hero-700.webp 700w, ' + p + 'img/hero-1100.webp 1100w, ' + p + 'img/hero-1800.webp 1800w" sizes="100vw"') if local else ((' srcset="' + jsrcset(s['hero']) + '" sizes="100vw"') if jsrcset(s['hero']) else '')} alt="{e(PCAP.get(s['hero'], s['name'] + ' by Southern Scapes'))}" fetchpriority="high">
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb"><a href="../index.html">Home</a> / <a href="../index.html#services">Services</a> / {e(s['name'])}</nav>
    <h1 class="h-xl" style="max-width:900px">{e(s['h1'])}</h1>
    <p class="lead">{e(s['sub'])}</p>
    <div class="ctas">{est("btn-gold", "Request a Consultation", "service_hero")}<a class="btn btn-line" href="../studio.html?type={STUDIO_TYPE[s['cat']]}#s1">Plan it in the Project Studio</a></div>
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
    <div class="rv"><span class="eyebrow">{dark_head}</span><h2 class="h-l" id="ap-h" style="margin-top:18px">{e(s.get("ap_title", "Built correctly from the ground up."))}</h2><p class="lead" style="margin-top:22px">{e(s['blurb'])}</p></div>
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
    <div class="sec-head"><div><span class="eyebrow">Our work</span><h2 class="h-l" id="gal-h" style="margin-top:18px">{e(s.get("gal", s["short"]))} projects.</h2></div><div style="display:flex;flex-direction:column;gap:12px;align-items:flex-start">{''.join(f'<a class="link-arrow" href="../projects/{c["slug"]}.html">Case study: {e(c["title"].lower())} in {e(c["location"])} <span>→</span></a>' for c in CASES['cases'] if c['category'] == s['cat'])}<a class="link-arrow" href="../work.html">See all projects <span>→</span></a></div></div>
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
    battrs = f' data-service="{s["slug"]}" data-service-name="{e(s["short"])}" data-studio="{STUDIO_TYPE[s["cat"]]}"'
    write(path, head(s['title'], s['desc'], path, p, {"@graph": graph}, ogimg, body=battrs) + header(p) + body + footer(p))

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
    <p class="lead">Retaining walls, patios, stonework, grading and drainage from around Shelby & Fayette Counties. Every photo is a Southern Scapes project.</p>
  </div>
</section>
<section class="sec" style="padding-top:56px;padding-bottom:0">
  <div class="wrap"><h2 class="sr">Case studies</h2><p class="measure"><span>Case studies</span><i></i><span>{len(CASES['cases'])}</span></p><div class="cases">{cases_grid(p, True)}</div></div>
</section>
<section class="sec" style="padding-top:56px">
  <div class="wrap">
    <h2 class="sr">Project photos</h2>
    <p class="measure"><span>Project photos</span><i></i><span>{len(PHOTOS)}</span></p>
    <div class="filters" role="group" aria-label="Filter projects">{btns}</div>
    <p class="count" aria-live="polite">{len(PHOTOS)} project photos</p>
    <div class="pgrid" data-lightbox>{grid}</div>
  </div>
</section>
{map_section(p, "")}
{final_cta("Ready to start yours?", p)}
</main>
'''
    write("work.html", head("Our Work: Retaining Wall, Patio & Drainage Projects | Southern Scapes",
          "Photos of retaining walls, paver patios, stonework, grading and drainage projects built by Southern Scapes across Shelby & Fayette Counties.",
          "work.html", p, schema) + header(p) + body + footer(p))

def notfound():
    p = '/'
    rel = ''.join(f'<a href="/services/{o["slug"]}.html"><img src="{isrc(o["card"])}" alt="" loading="lazy"><span>{e(o["name"])}</span></a>' for o in SERV)
    body = f'''<main id="main"><section class="sec nf"><div class="wrap"><span class="eyebrow">Page not found</span><h1 class="h-l" style="margin:18px 0 24px">That page moved or doesn't exist.</h1><p class="lead" style="margin-bottom:30px">Try one of these instead, or call {TEL}.</p><h2 class="sr">Our services</h2><div class="related">{rel}</div><p style="margin-top:34px"><a class="link-arrow" href="/">Back to the homepage <span>→</span></a></p></div></section></main>'''
    write("404.html", head("Page not found | Southern Scapes", "This page could not be found.", "404.html", p, BUSINESS, noindex=True) + header(p) + body + footer(p))

def seo_files():
    import hashlib
    urls = [("", "index.html"), ("work.html", "work.html"), ("studio.html", "studio.html"), ("materials.html", "materials.html"), ("privacy.html", "privacy.html")] + \
           [(f"services/{s['slug']}.html",) * 2 for s in SERV] + [(f"projects/{c['slug']}.html",) * 2 for c in CASES['cases']]
    lmf = os.path.join(HERE, 'content', 'lastmod.json')
    lm = json.load(open(lmf)) if os.path.exists(lmf) else {}
    rows = []
    for u, f in urls:
        html_ = open(os.path.join(OUT, f)).read()
        main = re.search(r'<main.*?</main>', html_, re.S)
        core = re.sub(r'\?v=\d+', '', (re.search(r'<title>.*?</title>', html_).group(0)) + (main.group(0) if main else html_))
        h = hashlib.sha1(core.encode()).hexdigest()[:16]
        if lm.get(u, {}).get('h') != h: lm[u] = {'h': h, 'd': TODAY}
        imgs, seen = [], set()
        for tag in re.findall(r'<img\b[^>]*>', main.group(0) if main else ''):
            ss = re.search(r'\bsrcset="([^"]+)"', tag); sr = re.search(r'\b(?:data-)?src="([^"]+)"', tag)
            src = ss.group(1).split(', ')[-1].split(' ')[0] if ss else (sr.group(1) if sr else '')
            if not src or src.endswith('.svg') or 'logo' in src: continue
            src = re.sub(r'^(\.\./)+|^/', '', src)
            if src not in seen: seen.add(src); imgs.append(src)
        rows.append(f'  <url><loc>{SITE}/{u}</loc><lastmod>{lm[u]["d"]}</lastmod>' + ''.join(f'<image:image><image:loc>{SITE}/{x}</image:loc></image:image>' for x in imgs[:1000]) + '</url>\n')
    json.dump(lm, open(lmf, 'w'), indent=1)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + ''.join(rows) + '</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    # /services/ had no page (404): send visitors to the services section; not indexed
    write("services/index.html", f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Services | Southern Scapes</title><meta name="robots" content="noindex, follow"><link rel="canonical" href="{SITE}/"><meta http-equiv="refresh" content="0; url=/#services"></head><body><p><a href="/#services">Southern Scapes services</a></p></body></html>')
    write("CNAME", "southernscapes901.com\n")
    write(".nojekyll", "")

if __name__ == '__main__':
    if os.path.exists(OUT):
        for n in os.listdir(OUT):
            if n in ('.git', 'README.md'): continue
            fp = os.path.join(OUT, n)
            shutil.rmtree(fp) if os.path.isdir(fp) else os.remove(fp)
    shutil.copytree(os.path.join(HERE, 'static'), OUT, dirs_exist_ok=True)
    os.makedirs(os.path.join(OUT, 'img', 'p'), exist_ok=True)
    for _pid, _n in PNAME.items():
        for _suf in ('', '-700', '-1200'):
            _f = os.path.join(HERE, 'static', 'img', 'j', _pid + _suf + '.webp')
            if os.path.exists(_f): shutil.copyfile(_f, os.path.join(OUT, 'img', 'p', _n + _suf + '.webp'))
    for a, parts in (("css/site.css", ["css/site.css", "css/p2.css"]), ("js/site.js", ["js/site.js", "js/p2.js"])):
        txt = "\n".join(open(os.path.join(HERE, "static", x)).read() for x in parts)
        open(os.path.join(OUT, a), "w").write(txt)
    for x in ("css/p2.css", "js/p2.js"): os.remove(os.path.join(OUT, x))
    home(); work(); notfound(); materials(); studio(); case_pages(); privacy()
    for s in SERV: service(s)
    seo_files()
    print("built", OUT)

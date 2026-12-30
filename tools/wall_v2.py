"""Detailed retaining wall cross-section (example v2). Writes static/img/wall-section-v2.svg"""
import random, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "static"     # "static" (numbered) or "anat" (layered for the homepage animation)
P = "aw-" if MODE == "anat" else ""
random.seed(7)
W, H = 900, 640
o = []
A = o.append
def G(s, part=None, e=None):
    if MODE != "anat": return
    A(f'<g data-s="{s}"' + (f' data-part="{part}"' if part else '') + (f' data-e="{e}"' if e else '') + '>')
def GE():
    if MODE == "anat": A('</g>')

def stones(cls_id, w, h, bg, fills, n, smin, smax, stroke="#7f7b73"):
    s = [f'<pattern id="{cls_id}" width="{w}" height="{h}" patternUnits="userSpaceOnUse"><rect width="{w}" height="{h}" fill="{bg}"/>']
    for _ in range(n):
        cx, cy = random.uniform(0, w), random.uniform(0, h)
        r = random.uniform(smin, smax)
        pts = []
        k = random.randint(5, 7)
        for j in range(k):
            import math
            a = 2 * math.pi * j / k + random.uniform(-.3, .3)
            rr = r * random.uniform(.7, 1.15)
            pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
        s.append(f'<polygon points="{" ".join(pts)}" fill="{random.choice(fills)}" stroke="{stroke}" stroke-width=".5"/>')
    s.append('</pattern>')
    return ''.join(s)

def speck(cls_id, w, h, bg, cols, n, rmin, rmax):
    s = [f'<pattern id="{cls_id}" width="{w}" height="{h}" patternUnits="userSpaceOnUse"><rect width="{w}" height="{h}" fill="{bg}"/>']
    for _ in range(n):
        s.append(f'<circle cx="{random.uniform(0,w):.1f}" cy="{random.uniform(0,h):.1f}" r="{random.uniform(rmin,rmax):.2f}" fill="{random.choice(cols)}"/>')
    s.append('</pattern>')
    return ''.join(s)

A(f'<svg xmlns="http://www.w3.org/2000/svg"' + (' class="anat"' if MODE == "anat" else '') + f' viewBox="0 150 {W} {H-150}" role="img" aria-label="Detailed cross-section of a segmental block retaining wall: capstone set in adhesive, stepped wall courses with stone-filled cores, geogrid layers in a compacted reinforced backfill zone, clean drainage stone wrapped in filter fabric, a perforated drain pipe at the base, a buried first course on a compacted gravel leveling pad, and native and retained soil">')
A('<defs>')
A(speck(P + 'native', 40, 40, '#6e5236', ['#5e4429', '#7c5f40', '#856749', '#5a4026'], 26, .6, 2.2))
A(speck(P + 'retained', 40, 40, '#8a6a47', ['#76583a', '#9a7a55', '#a1825d', '#6f5134'], 24, .5, 1.8))
A(speck(P + 'backfill', 30, 30, '#a88c68', ['#947855', '#b69a75', '#c0a582', '#8b704d'], 22, .4, 1.4))
A(speck(P + 'topsoil', 24, 24, '#4a3523', ['#3a2919', '#5a4230', '#2f2114'], 20, .4, 1.3))
A(stones(P + 'drain', 34, 34, '#5d5a54', ['#cfcbc2', '#bdb9b0', '#d9d5cc', '#c5c1b7', '#b1ada4'], 16, 3.2, 5.6))
A(stones(P + 'core', 22, 22, '#5d5a54', ['#cfcbc2', '#bdb9b0', '#d9d5cc'], 10, 2.2, 3.6))
A(speck(P + 'pad', 16, 16, '#9c988f', ['#b9b5ac', '#86827a', '#cac6bd', '#7a766e', '#aeaaa1'], 30, .4, 1.5))
A(f'<linearGradient id="{P}blk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a7a39b"/><stop offset="1" stop-color="#8b8780"/></linearGradient>')
A(f'<linearGradient id="{P}cap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bdb9b1"/><stop offset="1" stop-color="#9a968e"/></linearGradient>')
A(f'<linearGradient id="{P}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1ec"/><stop offset="1" stop-color="#fbfaf6"/></linearGradient>')
A(f'<marker id="{P}wa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#2f74b5"/></marker>')
A(f'<marker id="{P}da" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#33372f"/></marker>')
A('</defs>')
A(f'<rect y="150" width="{W}" height="{H-150}" fill="url(#{P}sky)"/>')

# geometry
N = 7; BH = 40; BD = 118; SB = 8
PAD_T, PAD_B = 520, 556
X0 = 262
def fx(i): return X0 + SB * i                      # front face x of course i
def yb(i): return PAD_T - BH * i                   # bottom y of course i
TOPY = yb(N)                                       # top of last course (240)
CAP_T = TOPY - 18
GRADE_FRONT = 482                                  # finish grade in front (first course buried)
SOIL_TOP = 262                                     # top of backfill under topsoil
CUT_TOP_X = 800                                    # excavation back-cut

G(1, "ground")
# native subgrade (full width)
A(f'<rect x="0" y="{PAD_B}" width="{W}" height="{H-PAD_B}" fill="url(#{P}native)"/>')
for y in (582, 606, 628):
    A(f'<path d="M0 {y} C200 {y-4} 420 {y+5} 640 {y-2} S860 {y+3} 900 {y}" stroke="#5a4026" stroke-width="1" fill="none" opacity=".6"/>')

# front: native soil up to grade, topsoil + sod
A(f'<polygon points="0,{GRADE_FRONT+16} {fx(0)},{GRADE_FRONT+16} {fx(0)},{PAD_B} 0,{PAD_B}" fill="url(#{P}native)"/>')

# retained (undisturbed) soil beyond the back-cut
CUT_BOT_X = 700
cut = f"{CUT_BOT_X},{PAD_B} {CUT_TOP_X},{SOIL_TOP}"
A(f'<polygon points="{cut} {W},{SOIL_TOP} {W},{PAD_B}" fill="url(#{P}retained)"/>')
for k, y in enumerate((300, 350, 400, 450, 500)):
    A(f'<path d="M{CUT_BOT_X + (PAD_B-y)*(CUT_TOP_X-CUT_BOT_X)/(PAD_B-SOIL_TOP) + 8:.0f} {y} C840 {y-5} 860 {y+4} 900 {y-2}" stroke="#6f5134" stroke-width="1" fill="none" opacity=".5"/>')

GE()
# before excavation (animation step 1 only): the natural slope where the wall will go
if MODE == "anat":
    G(1, None, 1)
    A(f'<polygon points="0,{GRADE_FRONT+16} {fx(0)},{GRADE_FRONT+16} {CUT_TOP_X},{SOIL_TOP-6} {W},{SOIL_TOP-28} {W},{SOIL_TOP} {CUT_TOP_X},{SOIL_TOP} {CUT_BOT_X},{PAD_B} 0,{PAD_B}" fill="url(#{P}retained)"/>')
    A(f'<path d="M0 {GRADE_FRONT+16} L{fx(0)} {GRADE_FRONT+16} L{CUT_TOP_X} {SOIL_TOP-6} L{W} {SOIL_TOP-28}" stroke="#3d7a35" stroke-width="5" fill="none"/>')
    GE()
G(7, "backfill")
# reinforced backfill zone (between drainage stone and back-cut), with compaction lifts
back_pts = []
A(f'<polygon points="{fx(0)+BD+66},{PAD_B} {cut} {fx(N-1)+BD+66},{SOIL_TOP}" fill="url(#{P}backfill)"/>')
for y in range(PAD_B - 22, SOIL_TOP, -22):
    xl = fx(max(0, min(N-1, (PAD_T - y)//BH))) + BD + 66
    xr = CUT_BOT_X + (PAD_B - y) * (CUT_TOP_X - CUT_BOT_X) / (PAD_B - SOIL_TOP)
    A(f'<path d="M{xl:.0f} {y} L{xr:.0f} {y}" stroke="#8b704d" stroke-width=".8" stroke-dasharray="3 4" opacity=".8"/>')

GE()
G(2, "excavation")
# excavation back-cut line
A(f'<path d="M{CUT_BOT_X} {PAD_B} L{CUT_TOP_X} {SOIL_TOP}" stroke="#4b3622" stroke-width="1.6" stroke-dasharray="8 5"/>')

if MODE == "anat":
    A(f'<text data-s="2" data-e="3" x="{CUT_TOP_X-150}" y="{SOIL_TOP+70}" font-family="Inter,Arial,sans-serif" font-size="15" font-weight="600" fill="#a98552">Excavated</text>')
GE()
G(3, "foundation")
A(f'<path d="M{fx(0)-30} {PAD_B+3} H{fx(0)+BD+90}" stroke="#4b3622" stroke-width="5" stroke-dasharray="2 5" opacity=".7"/>')
GE()
G(3, "pad")
# leveling pad (compacted dense-graded gravel), wider than the block
A(f'<rect x="{fx(0)-14}" y="{PAD_T}" width="{BD+14+70}" height="{PAD_B-PAD_T}" fill="url(#{P}pad)" stroke="#6f6b62" stroke-width="1"/>')
for x in range(fx(0)-8, fx(0)+BD+66, 14):
    A(f'<path d="M{x} {PAD_T+6} l6 0" stroke="#6f6b62" stroke-width=".7" opacity=".6"/>')

GE()
G(6, "aggregate")
# drainage stone zone behind the blocks (stepped with the courses), up to just below topsoil
dpts = [f"{fx(0)+BD},{PAD_T}", f"{fx(0)+BD+66},{PAD_T}"]
for i in range(N):
    dpts += [f"{fx(i)+BD+66},{yb(i)}", f"{fx(i)+BD+66},{yb(i+1)}"]
dpts += [f"{fx(N-1)+BD+66},{SOIL_TOP}", f"{fx(N-1)+BD},{SOIL_TOP}"]
for i in range(N-1, -1, -1):
    dpts += [f"{fx(i)+BD},{yb(i+1)}", f"{fx(i)+BD},{yb(i)}"]
A(f'<polygon points="{" ".join(dpts)}" fill="url(#{P}drain)"/>')

GE()
G(6, "fabric")
# filter fabric: back and top of the drainage stone
fpts = [f"{fx(0)+BD+66},{PAD_T}"]
for i in range(N):
    fpts += [f"{fx(i)+BD+66},{yb(i)}", f"{fx(i)+BD+66},{yb(i+1)}"]
fpts += [f"{fx(N-1)+BD+66},{SOIL_TOP}", f"{fx(N-1)+BD+4},{SOIL_TOP}"]
A(f'<polyline points="{" ".join(fpts)}" fill="none" stroke="#e8e4d6" stroke-width="4"/>')
A(f'<polyline points="{" ".join(fpts)}" fill="none" stroke="#2c5e36" stroke-width="1.6" stroke-dasharray="5 3"/>')
# label: filter fabric separates the clean stone from the soil
_fx = fx(1) + BD + 66
A(f'<path d="M{_fx+40} {yb(2)+14} L{_fx+6} {yb(2)+14}" stroke="#1c3a27" stroke-width="1.4" marker-end="url(#{P}da)"/>')
A(f'<rect x="{_fx+42}" y="{yb(2)-1}" width="150" height="31" rx="3" fill="#fbfaf6" opacity=".92"/>')
A(f'<text x="{_fx+48}" y="{yb(2)+12}" font-family="Inter,system-ui,sans-serif" font-size="11" font-weight="700" fill="#1c3a27">Filter fabric</text>')
A(f'<text x="{_fx+48}" y="{yb(2)+25}" font-family="Inter,system-ui,sans-serif" font-size="9.5" font-weight="500" fill="#2a2d29">separates clean stone from soil</text>')

GE()
G(5, "pipe")
# perforated drain pipe in a fabric sock at the base, behind the first course
px, py, pr = fx(0) + BD + 30, PAD_T - 16, 13
A(f'<circle cx="{px}" cy="{py}" r="{pr+3}" fill="none" stroke="#e8e4d6" stroke-width="2.4" stroke-dasharray="2 2"/>')
A(f'<circle cx="{px}" cy="{py}" r="{pr}" fill="#2b2b2b"/><circle cx="{px}" cy="{py}" r="{pr-4}" fill="#4d4d4d"/><circle cx="{px}" cy="{py}" r="{pr-6}" fill="#1d1d1d"/>')
for a in (200, 240, 300, 340):
    import math
    A(f'<circle cx="{px + (pr-2)*math.cos(math.radians(a)):.1f}" cy="{py + (pr-2)*math.sin(math.radians(a)):.1f}" r="1.5" fill="#e5e5e5"/>')

GE()
G(7, "geogrid")
# geogrid layers between courses, extending into the reinforced zone
for i in (2, 4, 6):
    y = yb(i)
    x1, x2 = fx(i) + 22, 680
    A(f'<path d="M{x1} {y} L{x2:.0f} {y}" stroke="#2d2a24" stroke-width="3.6" opacity=".85"/>')
    A(f'<path d="M{x1} {y} L{x2:.0f} {y}" stroke="#d48a2a" stroke-width="2"/>')
    for x in range(int(x1)+6, int(x2), 9):
        A(f'<path d="M{x} {y-3} v6" stroke="#d48a2a" stroke-width="1.2"/>')

GE()
G(4, "blocks")
# wall courses: split-face front, stone-filled core, rear lip
for i in range(N):
    x, y = fx(i), yb(i) - BH
    A(f'<g class="course"><rect x="{x}" y="{y}" width="{BD}" height="{BH}" rx="2" fill="url(#{P}blk)" stroke="#5f5c56" stroke-width="1.6"/>')
    # split face texture on the front 10px
    A(f'<path d="M{x} {y+2} q3 6 -1 12 q4 7 0 13 q3 6 1 11" stroke="#6f6b64" stroke-width="1.2" fill="none"/>')
    A(f'<rect x="{x}" y="{y}" width="7" height="{BH}" fill="#7d7973" opacity=".35"/>')
    # hollow core filled with drainage stone
    A(f'<rect x="{x+30}" y="{y+7}" width="{BD-62}" height="{BH-14}" rx="3" fill="url(#{P}core)" stroke="#5f5c56" stroke-width="1"/>')
    # rear lip that sets the setback
    A(f'<rect x="{x+BD-14}" y="{y+BH}" width="10" height="4" fill="#77736c"/></g>')
GE()
G(8, "cap")
# capstone + adhesive bead
cx0 = fx(N-1) - 8
A(f'<rect x="{cx0}" y="{CAP_T}" width="{BD+14}" height="18" rx="2" fill="url(#{P}cap)" stroke="#5f5c56" stroke-width="1.6"/>')
A(f'<path d="M{cx0+12} {CAP_T+18.5} H{cx0+BD}" stroke="#3a3a3a" stroke-width="2" stroke-dasharray="10 6"/>')

GE()
G(9, "grade")
A(f'<rect x="0" y="{GRADE_FRONT}" width="{fx(0)}" height="16" fill="url(#{P}topsoil)"/>')
# topsoil + sod on top, sloped slightly away into a swale behind the cap
sx = fx(N-1) + BD + 6
A(f'<polygon points="{sx},{SOIL_TOP-20} {W},{SOIL_TOP-28} {W},{SOIL_TOP} {sx},{SOIL_TOP}" fill="url(#{P}topsoil)"/>')
A(f'<path d="M{sx} {SOIL_TOP-20} Q{sx+60} {SOIL_TOP-14} {sx+120} {SOIL_TOP-22} T{W} {SOIL_TOP-28}" stroke="#3d7a35" stroke-width="5" fill="none"/>')
A(f'<path d="M0 {GRADE_FRONT} H{fx(0)}" stroke="#3d7a35" stroke-width="5"/>')
for x in list(range(4, fx(0)-2, 7)) + list(range(sx+4, W, 7)):
    y0 = GRADE_FRONT - 2 if x < fx(0) else SOIL_TOP - 22 - (x - sx) * 8 / (W - sx)
    h = random.uniform(5, 10)
    A(f'<path d="M{x} {y0:.1f} l{random.uniform(-2,2):.1f} -{h:.1f}" stroke="#4c8a3f" stroke-width="1.3"/>')

# water arrows: surface runoff into swale, seepage through drainage stone to the pipe, out to daylight
A(f'<path d="M{W-40} {SOIL_TOP-48} C{W-140} {SOIL_TOP-56} {sx+90} {SOIL_TOP-46} {sx+70} {SOIL_TOP-36}" stroke="#2f74b5" stroke-width="2" fill="none" marker-end="url(#{P}wa)"/>')
A(f'<path d="M{fx(4)+BD+52} {yb(5)} C{fx(3)+BD+40} {yb(3)} {fx(1)+BD+56} {yb(2)} {px+6} {py-pr-6}" stroke="#2f74b5" stroke-width="2" stroke-dasharray="6 4" fill="none" marker-end="url(#{P}wa)"/>')
A(f'<path d="M{W-30} {yb(3)} C{W-80} {yb(3)+10} {CUT_TOP_X-40} {yb(2)} {fx(2)+BD+70} {yb(1)+6}" stroke="#2f74b5" stroke-width="1.6" stroke-dasharray="6 4" fill="none" marker-end="url(#{P}wa)" opacity=".8"/>')

# setback / batter line and dimension brackets
A(f'<path d="M{fx(0)} {PAD_T} L{fx(N-1)} {TOPY}" stroke="#33372f" stroke-width="1" stroke-dasharray="4 4"/>')
A(f'<path d="M{fx(0)-40} {GRADE_FRONT} V{TOPY-18}" stroke="#33372f" stroke-width="1.2" marker-start="url(#{P}da)" marker-end="url(#{P}da)"/>')
A(f'<text x="{fx(0)-48}" y="{(GRADE_FRONT+TOPY)//2}" transform="rotate(-90 {fx(0)-48} {(GRADE_FRONT+TOPY)//2})" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="12" fill="#33372f">Exposed wall height</text>')
A(f'<path d="M{fx(0)-22} {GRADE_FRONT} V{PAD_T}" stroke="#33372f" stroke-width="1.2" marker-start="url(#{P}da)" marker-end="url(#{P}da)"/>')

# small text labels (not numbered)
def lab(x, y, t, anchor="start", size=12, col="#2a2d29", w="500"):
    A(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Inter,system-ui,sans-serif" font-size="{size}" font-weight="{w}" fill="{col}">{t}</text>')
lab(20, GRADE_FRONT - 18, "Finish grade")
lab(20, 600, "Native soil", col="#f3ead9")
lab(W - 16, 470, "Undisturbed soil", "end", col="#f3ead9")
lab(CUT_TOP_X - 26, 300, "Excavation cut", "end", 11, "#3b2a1a", "600")
lab(500, 505, "Compacted in lifts", "start", 10.5, "#3b2a1a", "600")
lab(W - 16, SOIL_TOP - 58, "Runoff", "end", 11, "#2f74b5", "600")
lab(W - 16, SOIL_TOP - 8, "Topsoil + sod", "end", 10.5, "#f3ead9", "600")
lab(px - 10, PAD_B + 22, "Drain pipe runs to a daylight outlet", "start", 10.5, "#f3ead9", "600")
lab(fx(N-1) - 40, TOPY + 120, "Setback", "end", 11, "#33372f", "600")

GE()
# numbered callouts (match the legend order)
def call(n, x, y, tx, ty):
    A(f'<path d="M{x} {y} L{tx} {ty}" stroke="#1c3a27" stroke-width="1.4"/><circle cx="{x}" cy="{y}" r="3" fill="#1c3a27"/>')
    A(f'<circle cx="{tx}" cy="{ty}" r="13" fill="#1c3a27" stroke="#fff" stroke-width="2"/><text x="{tx}" y="{ty+4.5}" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="13" font-weight="700" fill="#fff">{n}</text>')
if MODE == "static":
  call(1, cx0 + 30, CAP_T + 6, cx0 - 10, CAP_T - 40)
  call(2, fx(5) + 14, yb(5) - 20, fx(5) - 70, yb(5) - 30)
  call(3, 600, yb(6), 620, yb(6) - 40)
  call(4, fx(3) + BD + 34, yb(3) - 20, fx(3) + BD + 30, yb(4) - 60)
  call(5, fx(4) + BD + 66, yb(4) - 20, fx(4) + BD + 110, yb(4) - 52)
  call(6, 600, 410, 640, 372)
  call(7, px, py, px + 70, py - 40)
  call(8, fx(0) + 20, PAD_T - 20, fx(0) - 70, PAD_T + 8)
  call(9, fx(0) + 60, PAD_T + 26, fx(0) + 30, PAD_B + 36)

A('</svg>')
open("/home/claude/ss2/static/img/wall-section.svg" if MODE == "static" else "/home/claude/ss2/content/wall-anat.svg", "w").write('\n'.join(o))
print('ok', sum(len(x) for x in o))

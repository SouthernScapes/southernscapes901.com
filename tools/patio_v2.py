"""Detailed paver patio cross-section. Writes static/img/patio-section.svg"""
import random, math
random.seed(11)
W, H = 900, 470
o = []; A = o.append

def stones(pid, w, h, bg, fills, n, smin, smax, stroke="#7f7b73"):
    s = [f'<pattern id="{pid}" width="{w}" height="{h}" patternUnits="userSpaceOnUse"><rect width="{w}" height="{h}" fill="{bg}"/>']
    for _ in range(n):
        cx, cy, r = random.uniform(0, w), random.uniform(0, h), random.uniform(smin, smax)
        k = random.randint(5, 7); pts = []
        for j in range(k):
            a = 2 * math.pi * j / k + random.uniform(-.3, .3); rr = r * random.uniform(.7, 1.15)
            pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
        s.append(f'<polygon points="{" ".join(pts)}" fill="{random.choice(fills)}" stroke="{stroke}" stroke-width=".5"/>')
    return ''.join(s) + '</pattern>'

def speck(pid, w, h, bg, cols, n, rmin, rmax):
    s = [f'<pattern id="{pid}" width="{w}" height="{h}" patternUnits="userSpaceOnUse"><rect width="{w}" height="{h}" fill="{bg}"/>']
    for _ in range(n):
        s.append(f'<circle cx="{random.uniform(0,w):.1f}" cy="{random.uniform(0,h):.1f}" r="{random.uniform(rmin,rmax):.2f}" fill="{random.choice(cols)}"/>')
    return ''.join(s) + '</pattern>'

A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 70 {W} {H-70}" role="img" aria-label="Detailed cross-section of a paver patio: pavers with a contrasting border course and polymeric sand joints, a #8 stone bedding layer, an open-graded clean stone base, geotextile fabric over compacted subgrade, a sloped mortar edge restraint, and a built-in slope away from the house">')
A('<defs>')
A(speck('native', 40, 40, '#6e5236', ['#5e4429', '#7c5f40', '#856749', '#5a4026'], 26, .6, 2.2))
A(speck('sub', 30, 30, '#7d5f3f', ['#6c5034', '#8c6d4b', '#957655'], 20, .5, 1.6))
A(speck('topsoil', 24, 24, '#4a3523', ['#3a2919', '#5a4230', '#2f2114'], 20, .4, 1.3))
A(stones('base', 30, 30, '#4f4c46', ['#cfcbc2', '#bdb9b0', '#d9d5cc', '#c5c1b7', '#b1ada4'], 14, 3.4, 5.4))
A(stones('chip', 12, 9, '#55524c', ['#cfcbc1', '#bfbbb1', '#d6d2c9', '#c8c4ba'], 6, 1.4, 2.2, "#77736b"))
A(speck('mortar', 10, 10, '#bdb9b0', ['#a29e95', '#d2cec6', '#b0aca3'], 8, .4, .9))
A(speck('conc', 14, 14, '#b4b0a8', ['#a19d95', '#c6c2ba', '#9a968e'], 10, .4, 1.1))
A('<linearGradient id="pav" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b3a999"/><stop offset="1" stop-color="#958b7c"/></linearGradient>')
A('<linearGradient id="bord" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b5955"/><stop offset="1" stop-color="#43413e"/></linearGradient>')
A('<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1ec"/><stop offset="1" stop-color="#fbfaf6"/></linearGradient>')
A('<marker id="wa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#2f74b5"/></marker>')
A('<marker id="ga" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0L10 5L0 10z" fill="#1c3a27"/></marker>')
A('</defs>')
A(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')

# geometry: patio surface falls away from the house
HX = 118                      # house face
PX0, PX1 = HX + 4, 720        # paver run
FALL = 18
def top(x): return 214 + (x - PX0) * FALL / (PX1 - PX0)
PT = 24                       # paver thickness
BED = 16                      # #8 bedding
BASE = 82                     # open-graded base
EDGE_X = PX1 + 52             # base extends past the edge under the mortar haunch
def layer(y_off, x0, x1, extra=0):
    return f"{x0},{top(x0)+y_off:.1f} {x1},{top(x1)+y_off+extra:.1f}"

# native soil everywhere below grade
A(f'<rect x="0" y="230" width="{W}" height="{H-230}" fill="url(#native)"/>')
for y in (400, 430, 456):
    A(f'<path d="M0 {y} C220 {y-4} 460 {y+5} 680 {y-2} S860 {y+3} 900 {y}" stroke="#5a4026" stroke-width="1" fill="none" opacity=".55"/>')

# compacted subgrade band (top of the excavation), with roller marks
sb_top = PT + BED + BASE
A(f'<polygon points="{HX},{top(HX)+sb_top:.1f} {EDGE_X+14},{top(EDGE_X+14)+sb_top:.1f} {EDGE_X+14},{top(EDGE_X+14)+sb_top+22:.1f} {HX},{top(HX)+sb_top+22:.1f}" fill="url(#sub)"/>')
for x in range(HX + 10, EDGE_X + 20, 26):
    A(f'<path d="M{x} {top(x)+sb_top+6:.1f} q6 -3 12 0" stroke="#5b4229" stroke-width="1" fill="none" opacity=".7"/>')

# house: foundation (concrete) below grade, brick veneer above
A(f'<rect x="0" y="120" width="{HX}" height="{H-120}" fill="url(#conc)" stroke="#8a867e"/>')
A(f'<rect x="{HX-16}" y="{H-60}" width="34" height="60" fill="url(#conc)" stroke="#8a867e"/>')
for row, y in enumerate(range(0, 206, 14)):
    for x in range(-(row % 2) * 16, HX, 32):
        A(f'<rect x="{max(0,x)}" y="{y}" width="{min(30, HX-max(0,x)) if x>=0 else 30+x}" height="12" fill="#a14f37" stroke="#d9c9b6" stroke-width="1.2"/>')
A(f'<rect x="0" y="204" width="{HX}" height="6" fill="#7b7770"/>')   # brick ledge
A(f'<text x="14" y="100" font-family="Inter,system-ui,sans-serif" font-size="13" font-weight="700" fill="#fff">House</text>')
A(f'<text x="14" y="300" font-family="Inter,system-ui,sans-serif" font-size="11" font-weight="600" fill="#3b3a36">Foundation</text>')

# open-graded clean stone base (extends past the patio edge)
A(f'<polygon points="{layer(PT+BED, HX, EDGE_X)} {EDGE_X},{top(EDGE_X)+PT+BED+BASE:.1f} {HX},{top(HX)+PT+BED+BASE:.1f}" fill="url(#base)"/>')
# geotextile fabric under the base and up the edge
fab = f"{HX},{top(HX)+sb_top:.1f} {EDGE_X},{top(EDGE_X)+sb_top:.1f} {EDGE_X+6},{top(EDGE_X)+PT+BED-6:.1f}"
A(f'<polyline points="{fab}" fill="none" stroke="#e8e4d6" stroke-width="4"/>')
A(f'<polyline points="{fab}" fill="none" stroke="#2c5e36" stroke-width="1.6" stroke-dasharray="6 3"/>')
# #8 bedding layer under the pavers
A(f'<polygon points="{layer(PT, HX, PX1)} {PX1},{top(PX1)+PT+BED:.1f} {HX},{top(HX)+PT+BED:.1f}" fill="url(#chip)"/>')

# mortar edge restraint: sloped haunch from the top of the border paver down onto the base
mx = PX1
A(f'<polygon points="{mx},{top(mx)+5:.1f} {mx+6},{top(mx)+5:.1f} {EDGE_X+4},{top(EDGE_X)+PT+BED:.1f} {mx},{top(mx)+PT+BED:.1f}" fill="url(#mortar)" stroke="#8d8a82" stroke-width="1.1"/>')

# lawn beyond: topsoil + sod, a touch below the paver surface
gx = EDGE_X - 14
A(f'<polygon points="{gx},{top(PX1)+8:.1f} {W},{top(PX1)+14:.1f} {W},{top(PX1)+34:.1f} {EDGE_X+10},{top(PX1)+34:.1f}" fill="url(#topsoil)"/>')
A(f'<path d="M{gx} {top(PX1)+8:.1f} L{W} {top(PX1)+14:.1f}" stroke="#3d7a35" stroke-width="5"/>')
for x in range(gx + 4, W, 7):
    y0 = top(PX1) + 8 + (x - gx) * 6 / (W - gx)
    A(f'<path d="M{x} {y0:.1f} l{random.uniform(-2,2):.1f} -{random.uniform(5,10):.1f}" stroke="#4c8a3f" stroke-width="1.3"/>')

# pavers: units with chamfered top edges, sand joints, darker soldier border at the edge
UW = 58; J = 3
x = PX0
units = []
while x + UW <= PX1 - 30:
    units.append((x, UW, False)); x += UW + J
units.append((x, PX1 - x, True))   # border course
for (x0, w, border) in units:
    t0, t1 = top(x0), top(x0 + w)
    c = 3
    pts = f"{x0},{t0+c:.1f} {x0+c},{t0:.1f} {x0+w-c},{t1:.1f} {x0+w},{t1+c:.1f} {x0+w},{t1+PT:.1f} {x0},{t0+PT:.1f}"
    A(f'<polygon points="{pts}" fill="url(#{"bord" if border else "pav"})" stroke="{"#2e2d2b" if border else "#6e665a"}" stroke-width="1.1"/>')
    # surface texture
    A(f'<path d="M{x0+6} {t0+5:.1f} L{x0+w-6} {t1+5:.1f}" stroke="{"#6c6a65" if border else "#c4bbac"}" stroke-width="1" opacity=".7"/>')
    if x0 + w < PX1:
        jx = x0 + w
        A(f'<polygon points="{jx},{top(jx)+2:.1f} {jx+J},{top(jx+J)+2:.1f} {jx+J},{top(jx+J)+PT:.1f} {jx},{top(jx)+PT:.1f}" fill="#e0c98f"/>')

# water: rain on the surface runs off away from the house; a little soaks down and drains through the base
for rx in (200, 330, 460):
    A(f'<path d="M{rx+40} 84 l-10 26" stroke="#2f74b5" stroke-width="1.6" stroke-linecap="round" opacity=".7"/>')
    A(f'<path d="M{rx+64} 100 l-10 26" stroke="#2f74b5" stroke-width="1.6" stroke-linecap="round" opacity=".5"/>')
A(f'<path d="M{PX0+130} {top(PX0+130)-10:.1f} L{PX1+70} {top(PX1+70)-6:.1f}" stroke="#2f74b5" stroke-width="2.2" fill="none" marker-end="url(#wa)"/>')
A(f'<path d="M560 {top(560)+PT+BED+12:.1f} C590 {top(590)+PT+BED+40:.1f} 640 {top(640)+PT+BED+60:.1f} 700 {top(700)+PT+BED+70:.1f}" stroke="#2f74b5" stroke-width="1.8" stroke-dasharray="6 4" fill="none" marker-end="url(#wa)"/>')

# slope arrow above the surface (callout 8)
A(f'<path d="M{PX0+40} {top(PX0+40)-48:.1f} L{PX1-60} {top(PX1-60)-48:.1f}" stroke="#1c3a27" stroke-width="2.4" marker-end="url(#ga)"/>')

def lab(x, y, t, anchor="start", size=11, col="#2a2d29", w="600"):
    A(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Inter,system-ui,sans-serif" font-size="{size}" font-weight="{w}" fill="{col}">{t}</text>')
lab(PX0 + 40, top(PX0+40) - 58, "Built-in fall away from the house", size=12)
lab(W - 14, top(PX1) - 10, "Lawn", "end", 12, "#2a2d29")
lab(W - 14, 446, "Native soil", "end", 12, "#f3ead9")
lab(PX1 - 26, top(PX1) - 16, "Border course", "end", 10.5, "#2a2d29")
lab(PX1 + 70, top(PX1+70) - 14, "Runoff", "start", 11, "#2f74b5")
lab(552, top(552)+sb_top+50, "Water drains down through the base", "start", 10.5, "#f3ead9")

def call(n, x, y, tx, ty):
    A(f'<path d="M{x} {y:.1f} L{tx} {ty:.1f}" stroke="#1c3a27" stroke-width="1.4"/><circle cx="{x}" cy="{y:.1f}" r="3" fill="#1c3a27"/>')
    A(f'<circle cx="{tx}" cy="{ty:.1f}" r="13" fill="#1c3a27" stroke="#fff" stroke-width="2"/><text x="{tx}" y="{ty+4.5:.1f}" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="13" font-weight="700" fill="#fff">{n}</text>')
call(1, 260, top(260) + 10, 250, top(250) - 22)
jx = PX0 + 2*UW + J*2 - J      # a joint
call(2, PX0 + UW*3 + J*2 + 1.5, top(PX0 + UW*3 + J*2) + 12, 400, top(400) - 22)
call(3, 300, top(300) + PT + 8, 268, top(268) + PT + BED + 30)
call(4, 420, top(420) + PT + BED + 46, 400, top(400) + PT + BED + 46)
call(5, 520, top(520) + sb_top, 520, top(520) + sb_top + 46)
call(6, 330, top(330) + sb_top + 12, 330, top(330) + sb_top + 46)
call(7, PX1 + 18, top(PX1) + 16, PX1 + 46, top(PX1) - 30)
call(8, PX0 + 40, top(PX0+40) - 48, PX0 + 14, top(PX0) - 70)

A('</svg>')
open('/home/claude/ss2/static/img/patio-section.svg', 'w').write('\n'.join(o))
print('ok')

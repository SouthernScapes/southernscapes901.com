#!/usr/bin/env python3
"""Make a small preview of a material's current photos. Usage: mat_preview.py <index 1-based>"""
import sys, json, os
from PIL import Image, ImageDraw, ImageFont, ImageOps
HERE='/home/claude/ss2'; M=json.load(open(f'{HERE}/content/materials.json'))['materials']
i=int(sys.argv[1]); m=M[i-1]
A={a['slug']:a for a in json.load(open(f'{HERE}/content/approved-photos.json'))}
def path(p):
    if p.startswith('work:'):
        s=p[5:]; w=min(A[s]['sizes'],key=lambda x:abs(x-700)); return f'{HERE}/static/img/work/{s}-{w}.webp'
    if p.startswith('img/'): return f'{HERE}/static/'+p
    return f'{HERE}/static/img/j/{p}.webp'
F=ImageFont.truetype('/tmp/fonts/archivo.ttf',40); F.set_variation_by_axes([800,110]); f2=ImageFont.truetype('/tmp/fonts/inter500.ttf',24)
W=1200; card=Image.new('RGB',(W,560),(245,242,235)); d=ImageDraw.Draw(card)
d.text((30,24),f"{i} of {len(M)}: {m['name']}",font=F,fill=(26,28,26))
d.text((30,80),"Current photos on the site (main photo first)" if m['photos'] else "No photo yet",font=f2,fill=(91,97,92))
x=30
for k,p in enumerate(m['photos'][:4]):
    tw=520 if k==0 else 200; th=400 if k==0 else 150
    im=ImageOps.fit(Image.open(path(p)).convert('RGB'),(tw,th)); card.paste(im,(x,130)); 
    if k==0: d.rectangle([x,130,x+110,166],fill=(28,58,39)); d.text((x+10,136),'MAIN',font=f2,fill='white')
    x+=tw+16
if not m['photos']:
    d.rectangle([30,130,550,530],fill=(28,58,39)); d.text((290,330),'Ask to see samples',font=f2,fill=(198,164,110),anchor='mm')
out=f'/home/claude/material-{i}-preview.jpg'; card.save(out,quality=85); print(out)

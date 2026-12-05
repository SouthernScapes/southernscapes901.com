#!/usr/bin/env python3
"""Set a material's main photo from an uploaded image.
Usage: material_photo.py <material-id> <image-path> [--add]   (--add keeps existing photos after it)"""
import sys, json, os, re
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
mid, src = sys.argv[1], sys.argv[2]
M = json.load(open(f'{HERE}/content/materials.json'))
mat = next(m for m in M['materials'] if m['id'] == mid)
_used = {a['slug'] for a in json.load(open(f'{HERE}/content/approved-photos.json'))}
n = 1
while f'mat-{mid}-{n}' in _used: n += 1
slug = f'mat-{mid}-{n}'
im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')          # re-encode = location/metadata stripped
W, H = im.size; sizes = []
for w in (700, 1200, 1800):
    ww = min(w, W); im.resize((ww, round(H * ww / W)), Image.LANCZOS).save(f'{HERE}/static/img/work/{slug}-{ww}.webp', 'WEBP', quality=78, method=6); sizes.append(ww)
    if ww == W: break
A = json.load(open(f'{HERE}/content/approved-photos.json'))
A = [a for a in A if a['slug'] != slug] + [dict(n=0, slug=slug, caption=mat['name'], category='material', w=W, h=H, sizes=sorted(set(sizes)))]
json.dump(A, open(f'{HERE}/content/approved-photos.json', 'w'), indent=1)
mat['photos'] = ['work:' + slug] + (mat['photos'] if '--add' in sys.argv else [p for p in mat['photos'] if not p.startswith('work:mat-')] )
json.dump(M, open(f'{HERE}/content/materials.json', 'w'), indent=2)
print('ok', mid, slug, W, H)

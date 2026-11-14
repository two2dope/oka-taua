"""Vetoriza o monograma TF em UMA cor (traçado fiel, sem redesenho) para laser, ferro de marcar e carimbo.
Uso: python tools/vectorize_monograma.py <monograma_original.png> <out_dir>
Só a caligrafia branca vira forma. A sombra teal e o fundo ficam de fora.
Requer: potracer, numpy, pillow.
"""
import os, sys
import numpy as np
import potrace
from PIL import Image

SRC, OUT = sys.argv[1], sys.argv[2]
SIZE = 1800        # resolução do traçado
THRESH = 150       # luminância mínima para contar como traço branco
os.makedirs(OUT, exist_ok=True)

im = Image.open(SRC).convert('RGB')
w, h = im.size
k = w / 1200.0     # mesma região recortada das peças: 24 px de cada lado e 48 px da base, em 1200
im = im.crop((int(24 * k), 0, w - int(24 * k), h - int(48 * k)))
im = im.resize((SIZE, SIZE), Image.LANCZOS)
lum = np.asarray(im.convert('L'))
mask = lum > THRESH

bm = potrace.Bitmap(~mask)   # potracer trata False como tinta
plist = bm.trace(turdsize=25, turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY, alphamax=1.0, opttolerance=0.3)

def path_d(plist):
    parts = []
    for curve in plist:
        s = curve.start_point
        parts.append('M%.1f %.1f' % (s.x, s.y))
        for seg in curve.segments:
            if seg.is_corner:
                parts.append('L%.1f %.1f L%.1f %.1f' % (seg.c.x, seg.c.y, seg.end_point.x, seg.end_point.y))
            else:
                parts.append('C%.1f %.1f %.1f %.1f %.1f %.1f' % (seg.c1.x, seg.c1.y, seg.c2.x, seg.c2.y, seg.end_point.x, seg.end_point.y))
        parts.append('Z')
    return ''.join(parts)

d = path_d(plist)
for nome, cor in (('preto', '#000000'), ('branco', '#FFFFFF')):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-labelledby="t">'
           '<title id="t">Monograma TF, uma cor</title><path fill="%s" fill-rule="evenodd" d="%s"/></svg>') % (SIZE, SIZE, SIZE, SIZE, cor, d)
    open(os.path.join(OUT, 'monograma-tf-1cor-%s.svg' % nome), 'w', encoding='utf-8').write(svg)
print('curvas', len(plist), 'bytes', len(d))

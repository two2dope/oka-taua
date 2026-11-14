"""Overlays de texto (transparentes) para as peças com imagem do Gemini. Texto em curvas."""
import os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
C = dict(aro='#734959', palha='#D9BD8B', arg='#F2F2F2')

def load(n, axes):
    return instancer.instantiateVariableFont(TTFont(os.path.join(FONTS, n)), axes, inplace=False)

def fmt(v):
    s = ('%.2f' % v).rstrip('0').rstrip('.')
    return s if s not in ('-0', '') else '0'

class Face:
    def __init__(self, f):
        self.gs = f.getGlyphSet(); self.cmap = f.getBestCmap(); self.upm = f['head'].unitsPerEm
        self.h = f['hmtx']; self.asc = f['hhea'].ascent; self.desc = -f['hhea'].descent
    def adv(self, ch): return self.h[self.cmap[ord(ch)]][0]
    def width(self, t, size, ls=0.0): return sum(self.adv(c) * size / self.upm + ls for c in t)
    def path(self, t, x, y, size, ls=0.0):
        k = size / self.upm; d = []; cur = x; info = []
        for ch in t:
            pen = SVGPathPen(self.gs, ntos=fmt)
            self.gs[self.cmap[ord(ch)]].draw(TransformPen(pen, (k, 0, 0, -k, cur, y)))
            c = pen.getCommands()
            if c: d.append(c)
            a = self.adv(ch) * k; info.append((ch, cur, a)); cur += a + ls
        return ''.join(d), info

FR = Face(load('Fraunces-roman.ttf', {'wght': 500, 'opsz': 144, 'SOFT': 100, 'WONK': 0}))
DM = Face(load('DMSans-roman.ttf', {'wght': 500, 'opsz': 14}))
DM4 = Face(load('DMSans-roman.ttf', {'wght': 400, 'opsz': 14}))

def txt(face, t, x, y, size, fill, ls=0.0, anchor='start'):
    w = face.width(t, size, ls) - (ls if t else 0)
    if anchor == 'middle': x -= w / 2
    d, info = face.path(t, x, y, size, ls)
    return '<path fill="%s" d="%s"/>' % (fill, d), info, w

def drop_on_last(face, info, y, size, fill, k=0.075):
    ch, cx0, a = info[-1]
    top = y - face.asc * size / face.upm
    cy = top + 0.22 * (face.asc + face.desc) * size / face.upm
    return '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (fmt(cx0 + a * 0.52), fmt(cy), fmt(size * k), fill)

def band(W, y, h, fill, op=None):
    o = ' fill-opacity="%s"' % op if op else ''
    return '<rect x="0" y="%s" width="%s" height="%s" fill="%s"%s/>' % (fmt(y), W, fmt(h), fill, o)

def svg(W, H, body):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">%s</svg>' % (W, H, W, H, body)

def cover(word, label, dropit=False):
    W, H = 1080, 1920
    size = min(260, 760 / FR.width(word, 1)); cy = 1000
    s, info, w = txt(FR, word, W / 2, cy, size, C['arg'], 0, 'middle')
    if dropit: s += drop_on_last(FR, info, cy, size, C['palha'])
    l, _, _ = txt(DM, label, W / 2, cy + 90, 36, C['palha'], 12, 'middle')
    ln = band(W, cy + 160, 5, C['palha']) + band(W, cy + 176, 5, C['palha'], 0.6) + band(W, cy + 192, 5, C['palha'], 0.3)
    pan = '<rect x="0" y="740" width="1080" height="520" fill="%s" fill-opacity="0.94"/>' % C['aro']
    return svg(W, H, pan + s + l + ln)

def panel(word, label, origin):
    W, H = 1080, 1350
    body = '<rect x="0" y="800" width="1080" height="550" fill="%s"/>' % C['aro']
    t, _, _ = txt(FR, word, 80, 960, 140, C['arg']); body += t
    t, _, _ = txt(DM, label, 86, 1018, 28, C['palha'], 8); body += t
    t, _, _ = txt(DM4, origin, 86, 1110, 40, C['arg']); body += t
    body += band(W, 1230, 14, C['palha']) + band(W, 1262, 14, C['palha'], 0.6) + band(W, 1294, 14, C['palha'], 0.3)
    return svg(W, H, body)

files = {
    'ov-destaque-mutirao': cover('mutirão', 'CULTURA E PARCERIA'),
    'ov-destaque-taua': cover('taua', 'IMAGEM E MARCA', dropit=True),
    'ov-post-mutirao': panel('mutirão', 'CULTURA E PARCERIA', 'Do tupi: trabalho feito junto.'),
    'ov-post-taua': panel('tauá', 'IMAGEM E MARCA', 'Do tupi: argila, pigmento.'),
}
for k, v in files.items():
    open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8').write(v)
print('overlays', len(files))

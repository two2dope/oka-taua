"""Arte do kit Google/Instagram do Oka Tauá, com texto em curvas (Fraunces e DM Sans, OFL)."""
import os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
C = dict(aro='#734959', rio='#7BA1A6', palha='#D9BD8B', ocre='#BF8E63', barro='#A66151', arg='#F2F2F2', mata='#838973')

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
FI = Face(load('Fraunces-italic.ttf', {'wght': 500, 'opsz': 144, 'SOFT': 100, 'WONK': 0}))
DM = Face(load('DMSans-roman.ttf', {'wght': 500, 'opsz': 14}))
DM4 = Face(load('DMSans-roman.ttf', {'wght': 400, 'opsz': 14}))

def txt(face, t, x, y, size, fill, ls=0.0, anchor='start', op=None):
    w = face.width(t, size, ls) - (ls if t else 0)
    if anchor == 'middle': x = x - w / 2
    elif anchor == 'end': x = x - w
    d, info = face.path(t, x, y, size, ls)
    o = ' fill-opacity="%s"' % op if op else ''
    return '<path fill="%s"%s d="%s"/>' % (fill, o, d), info, w

def drop_on_last(face, info, y, size, fill, k=0.075):
    ch, cx0, a = info[-1]
    top = y - face.asc * size / face.upm
    cy = top + 0.22 * (face.asc + face.desc) * size / face.upm
    return '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (fmt(cx0 + a * 0.52), fmt(cy), fmt(size * k), fill)

from fontTools.pens.boundsPen import BoundsPen

def semente_on_last(face, info, y, size, fill):
    """Semente (gota inclinada) sobre o último 'a' de quatia, no lugar do acento. Mesma geometria do logo."""
    ch, cx0, a = info[-1]
    bp = BoundsPen(face.gs); face.gs[face.cmap[ord('a')]].draw(bp)
    xh = bp.bounds[3] * size / face.upm
    cx = cx0 + a * 0.68; by = y - xh - 0.103 * size; h = 0.22 * size  # valores aprovados em 16/11/2026 (logo Quatiá v1.1)
    d = ('M%s %sC%s %s %s %s %s %sC%s %s %s %s %s %sZ' % (fmt(cx + 0.30 * h), fmt(by - 1.02 * h),
         fmt(cx - 0.18 * h), fmt(by - 0.78 * h), fmt(cx - 0.34 * h), fmt(by - 0.34 * h), fmt(cx - 0.05 * h), fmt(by - 0.02 * h),
         fmt(cx + 0.20 * h), fmt(by + 0.14 * h), fmt(cx + 0.62 * h), fmt(by - 0.44 * h), fmt(cx + 0.30 * h), fmt(by - 1.02 * h)))
    return '<path fill="%s" d="%s" transform="rotate(9 %s %s)"/>' % (fill, d, fmt(cx), fmt(by))

def wordmark(x, y, size, fill, drop, k=0.075, anchor='start', t='oka taua'):
    s, info, w = txt(FR, t, x, y, size, fill, 0, anchor)
    return s + drop_on_last(FR, info, y, size, drop, k), w

def bar(x, y, w, h, fill, op=None):
    o = ' fill-opacity="%s"' % op if op else ''
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"%s/>' % (fmt(x), fmt(y), fmt(w), fmt(h), fmt(h / 2), fill, o)

def band(W, y, h, fill, op=None):
    o = ' fill-opacity="%s"' % op if op else ''
    return '<rect x="0" y="%s" width="%s" height="%s" fill="%s"%s/>' % (fmt(y), W, fmt(h), fill, o)

def svg(W, H, bg, body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"><rect width="%d" height="%d" fill="%s"/>%s</svg>'
            % (W, H, W, H, W, H, bg, body))

files = {}

# --- avatar quadrado (Instagram e Google cortam em círculo)
def avatar(S):
    s = S / 100.0; size = 52 * s; y = 66 * s
    w = FR.width('oka', size)
    sh, info, _ = txt(FR, 'oka', S / 2 - w / 2, y, size, C['arg'])
    return svg(S, S, C['aro'], sh + drop_on_last(FR, info, y, size, C['palha'], 0.085))
files['ig-avatar'] = avatar(1080)
files['google-logo'] = avatar(720)

# --- capa do Google 1080x608
W, H = 1080, 608
w1, wid = wordmark(90, 290, 170, C['arg'], C['palha'])
d1, _, _ = txt(DM, 'ESTÚDIO CRIATIVO', 96, 352, 28, C['palha'], 9)
body = w1 + d1 + band(W, 500, 7, C['palha']) + band(W, 520, 7, C['palha'], 0.6) + band(W, 540, 7, C['palha'], 0.3)
files['google-capa'] = svg(W, H, C['aro'], body)

# --- capas de destaque 1080x1920
def cover(word, label, italic=False, dropit=False, seed=False):
    W, H = 1080, 1920
    face = FI if italic else FR
    size = min(260, 760 / (face.width(word, 1)))
    cy = 1000
    if dropit:
        s, info, w = txt(face, word, W / 2, cy, size, C['arg'], 0, 'middle')
        s += drop_on_last(face, info, cy, size, C['palha'], 0.075)
    else:
        s, info, w = txt(face, word, W / 2, cy, size, C['arg'], 0, 'middle')
    off = 0
    if seed:
        s += semente_on_last(face, info, cy, size, C['palha'])
        off = 70  # o rabo do "q" desce mais que o resto: descer rótulo e linhas para não cruzar
    l, _, _ = txt(DM, label, W / 2, cy + 90 + off, 36, C['palha'], 12, 'middle')
    ln = band(W, cy + 160 + off, 5, C['palha']) + band(W, cy + 176 + off, 5, C['palha'], 0.6) + band(W, cy + 192 + off, 5, C['palha'], 0.3)
    return svg(W, H, C['aro'], s + l + ln)
files['ig-destaque-oka'] = cover('oka', 'EDUCAÇÃO')
files['ig-destaque-taua'] = cover('taua', 'IMAGEM E MARCA', dropit=True)
files['ig-destaque-mutirao'] = cover('mutirão', 'CULTURA E PARCERIA')
files['ig-destaque-quatia'] = cover('quatia', 'INFÂNCIA E ENSINO', italic=True, seed=True)
files['ig-destaque-contato'] = cover('contato', 'PEÇA UM ORÇAMENTO')

# --- posts 1080x1350
W, H = 1080, 1350
# 01 apresentação
w1, wid = wordmark(80, 560, 205, C['arg'], C['palha'])
d1, _, _ = txt(DM, 'ESTÚDIO CRIATIVO', 86, 640, 34, C['palha'], 11)
p1, _, _ = txt(DM4, 'Educação, imagem e cultura,', 86, 820, 46, C['arg'])
p2, _, _ = txt(DM4, 'sob medida, com IA e direção humana.', 86, 880, 46, C['arg'])
sig, _, _ = txt(DM, 'MOGI GUAÇU · SP', 86, 1110, 26, C['palha'], 8)
files['ig-post-01'] = svg(W, H, C['aro'], w1 + d1 + p1 + p2 + sig + band(W, 1190, 14, C['palha']) + band(W, 1222, 14, C['palha'], 0.6) + band(W, 1254, 14, C['palha'], 0.3))

# 02 três caminhos
body = ''
t, _, _ = txt(DM, 'TRÊS CAMINHOS', 80, 130, 30, C['aro'], 10); body += t
rows = [('oka', 'educação', 'Material pedagógico, oficinas, jogos e sistemas escolares.', C['mata'], None),
        ('tauá', 'imagem e marca', 'Identidade com propriedade intelectual, design, vídeo.', C['barro'], 0.7),
        ('mutirão', 'cultura e parceria', 'Vídeos para eventos, projetos coletivos, editais.', C['rio'], 0.55)]
y0 = 240
for i, (w, sub, desc, col, op) in enumerate(rows):
    y = y0 + i * 330
    body += bar(80, y, 220, 14, col, op)
    t, _, _ = txt(FR, w, 80, y + 150, 130, C['aro']); body += t
    t, _, _ = txt(DM, sub.upper(), 80, y + 205, 28, C['aro'], 8); body += t
    t, _, _ = txt(DM4, desc, 80, y + 252, 34, C['aro']); body += t
wl, _ = wordmark(80, 1292, 62, C['aro'], C['ocre'])
body += wl
files['ig-post-02'] = svg(W, H, C['arg'], body)

# 03 Quatiá (semente no lugar do acento)
t, info3, _ = txt(FI, 'quatia', 80, 520, 250, C['barro'])
t += semente_on_last(FI, info3, 520, 250, C['mata'])
d1, _, _ = txt(DM, 'MATERIAL PEDAGÓGICO', 86, 676, 34, C['aro'], 11)
b = bar(86, 716, 130, 16, C['barro']) + bar(226, 716, 200, 16, C['barro'], 0.6) + bar(436, 716, 56, 16, C['barro'], 0.3)
l1, _, _ = txt(DM4, 'Apostilas, jogos e oficinas', 86, 900, 50, C['aro'])
l2, _, _ = txt(DM4, 'feitos sob medida para', 86, 966, 50, C['aro'])
l3, _, _ = txt(DM4, 'escolas e famílias.', 86, 1032, 50, C['aro'])
sg, _, _ = txt(DM, 'por oka tauá', 86, 1250, 34, C['aro'], 2)
files['ig-post-03'] = svg(W, H, C['arg'], t + d1 + b + l1 + l2 + l3 + sg)

# 04 IA com direção humana
size = 104
lines = ['A IA acelera.', 'A direção é humana.', 'A autoria é sua.']
widths = [FR.width(l, size) for l in lines]
body = ''
ys = [470, 640, 810]
cols = [C['arg'], C['arg'], C['palha']]
for l, y, c in zip(lines, ys, cols):
    t, _, _ = txt(FR, l, 80, y, size, c); body += t
sg, _, _ = txt(DM, 'OKA TAUÁ · ESTÚDIO CRIATIVO', 86, 1210, 26, C['palha'], 8)
files['ig-post-04'] = svg(W, H, C['aro'], body + sg + band(W, 1250, 14, C['palha']) + band(W, 1282, 14, C['palha'], 0.6) + band(W, 1314, 14, C['palha'], 0.3))

for k, v in files.items():
    open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8').write(v)
print({'post04_line_widths': [round(w) for w in widths], 'n': len(files)})

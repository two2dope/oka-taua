"""Aplicações impressas do Oka Tauá (mm, com sangria de 3 mm), texto em curvas.
Uso: python tools/build_apps.py <fonts_dir> <out_dir>
Saída: SVG + PNG (200 dpi) + PDF (RGB) de cartão, papel timbrado, capa de proposta e capa Garatuja.
Contatos reais em CONTATO (site ainda é placeholder até registrar o domínio).
"""
import os, re, sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import pymupdf

FONTS, OUT = sys.argv[1], sys.argv[2]
PRJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(OUT, exist_ok=True)
C = dict(aro='#734959', rio='#7BA1A6', palha='#D9BD8B', ocre='#BF8E63', barro='#A66151', arg='#F2F2F2', mata='#838973')
CONTATO = dict(nome='Thomáz Firmo', cargo='Direção criativa', zap='(19) 99607-0150',
               mail='okatauaestudio@gmail.com', site='okataua.com.br', cidade='Mogi Guaçu, SP')
BL = 3  # sangria mm

def load(n, axes):
    return instancer.instantiateVariableFont(TTFont(os.path.join(FONTS, n)), axes, inplace=False)
def fmt(v):
    s = ('%.3f' % v).rstrip('0').rstrip('.')
    return s if s not in ('-0', '') else '0'

class Face:
    def __init__(self, f):
        self.gs = f.getGlyphSet(); self.cmap = f.getBestCmap(); self.upm = f['head'].unitsPerEm
        self.h = f['hmtx']; self.asc = f['hhea'].ascent; self.desc = -f['hhea'].descent
    def adv(self, ch): return self.h[self.cmap[ord(ch)]][0]
    def width(self, t, size, ls=0.0): return sum(self.adv(c) * size / self.upm + ls for c in t) - (ls if t else 0)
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
DM4 = Face(load('DMSans-roman.ttf', {'wght': 400, 'opsz': 14}))
DM5 = Face(load('DMSans-roman.ttf', {'wght': 500, 'opsz': 14}))

def T(face, t, x, y, size, fill, ls=0.0, anchor='start'):
    w = face.width(t, size, ls)
    if anchor == 'end': x -= w
    d, _ = face.path(t, x, y, size, ls)
    return '<path fill="%s" d="%s"/>' % (fill, d)
def R(x, y, w, h, fill, op=None, rx=0):
    o = ' fill-opacity="%s"' % op if op else ''
    r = ' rx="%s"' % fmt(rx) if rx else ''
    return '<rect x="%s" y="%s" width="%s" height="%s"%s fill="%s"%s/>' % (fmt(x), fmt(y), fmt(w), fmt(h), r, fill, o)

# Logo (caixa de 360 unid.) escalado: x,y topo-esq em mm, w largura em mm do box de 360
def logo(x, y, w, neg=False, lines=True):
    s = w / 360.0
    a, g, dr = (C['arg'], C['palha'], C['palha']) if neg else (C['aro'], C['aro'], C['ocre'])
    size = 72; base = 88 if not lines else 84
    d, info = FR.path('oka taua', 30, base, size)
    ch, cx0, adv = info[-1]
    cy = base - FR.asc * size / FR.upm + 0.22 * (FR.asc + FR.desc) * size / FR.upm
    b = '<path fill="%s" d="%s"/>' % (a, d)
    b += '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (fmt(cx0 + adv * 0.52), fmt(cy), fmt(size * 0.075), dr)
    dd, _ = DM5.path('ESTÚDIO CRIATIVO', 34, base + 26, 12, 4)
    b += '<path fill="%s" d="%s"/>' % (g, dd)
    if lines:
        b += R(0, 138, 360, 2.5, C['palha'] if neg else C['mata']) + R(0, 147, 360, 2.5, C['palha'] if neg else C['ocre'], 0.6 if neg else None) + R(0, 156, 360, 2.5, C['palha'], 0.3 if neg else None)
    else:
        bars = [C['mata'], C['barro'], C['rio']]
        b += R(34, 128, 40, 6, g if neg else bars[0], None, 3) + R(78, 128, 70, 6, g if neg else bars[1], 0.6 if neg else 0.7, 3) + R(152, 128, 24, 6, g if neg else bars[2], 0.3 if neg else 0.55, 3)
    return '<g transform="translate(%s %s) scale(%s)">%s</g>' % (fmt(x - 30 * s), fmt(y), fmt(s), b)

def garatuja(x, y, w):
    src = open(os.path.join(PRJ, 'logo', 'garatuja-positivo.svg'), encoding='utf-8').read()
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', src.strip())
    inner = re.sub(r'<title.*?</title>|<desc.*?</desc>', '', inner)
    return '<g transform="translate(%s %s) scale(%s)">%s</g>' % (fmt(x - 26 * w / 360.0), fmt(y), fmt(w / 360.0), inner)

def page(W, H, body):  # W,H = tamanho final; sangria adicionada
    tw, th = W + 2 * BL, H + 2 * BL
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" width="%smm" height="%smm">'
            '<g transform="translate(%s %s)">%s</g></svg>') % (tw, th, tw, th, BL, BL, body)
def bg(W, H, fill):  # cobre a sangria
    return R(-BL, -BL, W + 2 * BL, H + 2 * BL, fill)

out = {}
# 1. Cartão 90x50. Frente: aroeira com logo negativo, linhas de borda a borda (cobrem a sangria)
W, H = 90, 50
f = bg(W, H, C['aro']) + logo(8, 6, 74, neg=True, lines=False)
out['cartao-frente'] = page(W, H, f)
# Verso: argila clara
c = CONTATO
v = bg(W, H, C['arg'])
v += T(FR, c['nome'], 8, 14, 5.2, C['aro'])
v += T(DM4, c['cargo'].upper(), 8, 19.2, 2.1, C['aro'], 0.5)
y0 = 28.5
for i, s in enumerate([c['zap'] + '  WhatsApp', c['mail'], c['site'], c['cidade']]):
    v += T(DM4, s, 8, y0 + i * 4.1, 2.9, C['aro'])
v += R(-BL, 44.5, W + 2 * BL, 0.7, C['mata']) + R(-BL, 46.2, W + 2 * BL, 0.7, C['ocre'], 0.8) + R(-BL, 47.9, W + 2 * BL, 0.7, C['palha'])
out['cartao-verso'] = page(W, H, v)

# 2. Papel timbrado A4
W, H = 210, 297
p = bg(W, H, '#FFFFFF') + logo(18, 14, 70, neg=False, lines=False)
p += R(-BL, 288.6, W + 2 * BL, 0.8, C['mata']) + R(-BL, 290.4, W + 2 * BL, 0.8, C['ocre'], 0.8) + R(-BL, 292.2, W + 2 * BL, 0.8, C['palha'])
p += T(DM4, '%s  ·  %s  ·  %s' % (c['mail'], c['zap'], c['cidade']), 18, 283, 3.2, C['aro'])
# Guia discreta do bloco de texto (não imprime): omitida
out['papel-timbrado'] = page(W, H, p)

# 3. Capa de proposta A4
s = bg(W, H, C['aro']) + logo(18, 18, 84, neg=True, lines=False)
s += T(DM5, 'PROPOSTA', 18, 150, 3.6, C['palha'], 1.6)
s += T(FR, 'Título do projeto', 18, 172, 14, C['arg'])
s += T(DM4, 'Para: Nome do cliente', 18, 186, 4.4, C['arg'])
s += T(DM4, 'Mogi Guaçu, mês de 2027', 18, 193, 4.4, C['arg'])
s += R(-BL, 262, W + 2 * BL, 1.2, C['palha']) + R(-BL, 265, W + 2 * BL, 1.2, C['palha'], 0.6) + R(-BL, 268, W + 2 * BL, 1.2, C['palha'], 0.3)
s += T(DM4, '%s  ·  %s' % (c['site'], c['cidade']), 18, 282, 3.2, C['palha'])
out['capa-proposta'] = page(W, H, s)

# 4. Capa apostila Garatuja A4 (positivo sobre argila clara; uma cor terrosa por peça: barro nas faixas via logo)
g = bg(W, H, C['arg']) + garatuja(18, 22, 110)
g += T(DM5, 'APOSTILA', 18, 140, 3.6, C['aro'], 1.6)
g += T(FR, 'Título da apostila', 18, 162, 14, C['aro'])
g += T(DM4, 'Série · volume · ano', 18, 176, 4.4, C['aro'])
g += R(-BL, 262, W + 2 * BL, 1.2, C['mata']) + R(-BL, 265, W + 2 * BL, 1.2, C['barro'], 0.7) + R(-BL, 268, W + 2 * BL, 1.2, C['rio'], 0.55)
g += T(DM4, 'Garatuja, por Oka Tauá  ·  %s' % c['site'], 18, 282, 3.2, C['aro'])
out['capa-garatuja'] = page(W, H, g)

for k, v in out.items():
    sp = os.path.join(OUT, k + '.svg'); open(sp, 'w', encoding='utf-8').write(v)
    doc = pymupdf.open(sp)
    pdf = pymupdf.open('pdf', doc.convert_to_pdf())
    pdf.save(os.path.join(OUT, k + '.pdf'))
    pdf[0].get_pixmap(matrix=pymupdf.Matrix(200 / 72, 200 / 72)).save(os.path.join(OUT, k + '.png'))
print('apps', len(out))

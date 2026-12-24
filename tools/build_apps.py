"""Papelaria do Oka Tauá em mm, com o símbolo construído e texto em curvas.
Gráfica (sangria de 3 mm):  python tools/build_apps.py <fonts_dir> <out_dir>
Proposta (sem sangria):     python tools/build_apps.py <fonts_dir> <out_dir> "Título" "Cliente" "janeiro de 2027"
Saída: SVG, PDF (RGB) e PNG (200 dpi). O modo proposta gera só a capa preenchida e o timbrado.
CONTATO['site'] fica vazio até o domínio ser registrado.
"""
import json, os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import pymupdf

FONTS, OUT = sys.argv[1], sys.argv[2]
PROPOSTA = sys.argv[3:6] if len(sys.argv) == 6 else None
if len(sys.argv) not in (3, 6): sys.exit(__doc__)
PRJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(OUT, exist_ok=True)
C = dict(preto='#1E1F22', aro='#734959', rio='#7BA1A6', palha='#D9BD8B', ocre='#BF8E63', barro='#A66151', arg='#F2F2F2', mata='#838973')
CONTATO = dict(nome='Thomáz Firmo', cargo='Direção criativa', zap='(19) 99607-0150',
               mail='okatauaestudio@gmail.com', site='', cidade='Mogi Guaçu, SP')
BL = 0 if PROPOSTA else 3  # sangria mm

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

MONO = json.load(open(os.path.join(PRJ, 'tools', 'simbolo', 'formas_mono.json')))
K1 = dict(esq=C['palha'], k=C['arg'], cel=C['rio'], gota=C['barro'])    # sobre preto
K9 = dict(esq=C['barro'], k=C['preto'], cel=C['rio'], gota=C['palha'])  # no papel
def simbolo(cx, cy, diam, cor, partes=('esq', 'k', 'cel', 'gota')):
    g = ''.join('<path fill="%s" d="%s"/>' % (cor[n], ''.join(MONO[n])) for n in partes)
    return '<g fill-rule="evenodd" transform="translate(%s %s) scale(%.6f) translate(-500.5 -500)">%s</g>' % (fmt(cx), fmt(cy), diam / 755.0, g)

def nome(x, base, size, cor, gota):
    """Logo escrito, com a gota sobre o "a"."""
    d, info = FR.path('oka taua', x, base, size)
    ch, cx0, adv = info[-1]
    cy = base - FR.asc * size / FR.upm + 0.22 * (FR.asc + FR.desc) * size / FR.upm
    return '<path fill="%s" d="%s"/><circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (cor, d, fmt(cx0 + adv * 0.52), fmt(cy), fmt(size * 0.075), gota)

def quebra(face, t, size, larg):
    linhas = ['']
    for p in t.split():
        n = (linhas[-1] + ' ' + p).strip()
        if linhas[-1] and face.width(n, size) > larg: linhas.append(p)
        else: linhas[-1] = n
    return linhas

def page(W, H, body):  # W,H = tamanho final; sangria adicionada
    tw, th = W + 2 * BL, H + 2 * BL
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" width="%smm" height="%smm">'
            '<g transform="translate(%s %s)">%s</g></svg>') % (tw, th, tw, th, BL, BL, body)
def bg(W, H, fill):  # cobre a sangria
    return R(-BL, -BL, W + 2 * BL, H + 2 * BL, fill)

out = {}
c = CONTATO
if not PROPOSTA:
    # 1. Cartão 90x50. Frente: símbolo e nome sobre preto
    W, H = 90, 50
    f = bg(W, H, C['preto']) + simbolo(23, 25, 30, K1) + nome(44.5, 27, 10.4, C['arg'], C['palha'])
    f += T(DM5, 'ESTÚDIO CRIATIVO', 45, 32.2, 1.95, C['palha'], 0.62)
    out['cartao-frente'] = page(W, H, f)
    # Verso: papel sem tinta de fundo, metade em rasgo entrando pela borda direita
    v = bg(W, H, '#FFFFFF') + simbolo(94, 25, 57, K9, ('esq',))
    v += T(FR, c['nome'], 8, 14, 5.4, C['preto'])
    v += T(DM5, c['cargo'].upper(), 8.1, 19.2, 2, C['preto'], 0.5)
    itens = [i for i in (c['zap'], c['mail'], c['site'], c['cidade']) if i]
    for i, t in enumerate(itens):
        v += T(DM4, t, 8.1, 42 - (len(itens) - 1 - i) * 4.4, 2.9, C['preto'])
    out['cartao-verso'] = page(W, H, v)

# 2. Papel timbrado A4
W, H = 210, 297
p = bg(W, H, '#FFFFFF') + simbolo(26, 25, 16, K9) + nome(38, 26.4, 8.4, C['preto'], C['barro'])
p += T(DM5, 'ESTÚDIO CRIATIVO', 38.3, 30.9, 1.9, C['preto'], 0.6)
p += T(DM4, '  ·  '.join(i for i in (c['mail'], c['zap'], c['site'], c['cidade']) if i), 18, 282, 3.1, C['preto'])
for y, cor in ((288.6, C['barro']), (290.4, C['rio']), (292.2, C['palha'])): p += R(-BL, y, W + 2 * BL, 0.8, cor)
out['papel-timbrado'] = page(W, H, p)

# 3. Capa de proposta A4
titulo, cliente, data = PROPOSTA or ('Título do projeto', 'Nome do cliente', 'mês de 2027')
linhas = quebra(FR, titulo, 14, 174)
if len(linhas) > 3 or any(FR.width(l, 14) > 174 for l in linhas): sys.exit('Título longo demais: encurtar para até 3 linhas.')
s = bg(W, H, C['preto']) + simbolo(18 + 62, 80, 124, K1)
s += T(DM5, 'PROPOSTA', 18.4, 172, 3.4, C['palha'], 1.5)
y = 190
for l in linhas: s += T(FR, l, 18, y, 14, C['arg']); y += 15.5
s += T(DM4, 'Para ' + cliente, 18.4, y - 2, 4.8, C['arg']) + T(DM4, 'Mogi Guaçu, ' + data, 18.4, y + 5.5, 4.8, C['arg'])
s += nome(18, 274, 11, C['arg'], C['palha']) + T(DM4, c['zap'] + '  ·  ' + c['mail'], 18.4, 282, 3.1, C['palha'])
out['capa-proposta'] = page(W, H, s)

for k, v in out.items():
    sp = os.path.join(OUT, k + '.svg'); open(sp, 'w', encoding='utf-8').write(v)
    doc = pymupdf.open(sp)
    pdf = pymupdf.open('pdf', doc.convert_to_pdf())
    pdf.save(os.path.join(OUT, k + '.pdf'))
    pdf[0].get_pixmap(matrix=pymupdf.Matrix(200 / 72, 200 / 72)).save(os.path.join(OUT, k + '.png'))
print('apps', len(out))

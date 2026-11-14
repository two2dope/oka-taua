"""Peças da Artesania (sistema brutalista do ../monograma/design.md), mm, sangria 3 mm.
Uso: python tools/build_artesania.py <fonts_art_dir> <out_dir>
Fontes: ArchivoBlack-Regular.ttf e SpaceGrotesk-wght.ttf (OFL). Texto em curvas.
O monograma TF é usado como arquivo, sem redesenho (artesania/monograma-tf-1200.png).
"""
import base64, io, os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image, ImageDraw
import pymupdf

FONTS, OUT = sys.argv[1], sys.argv[2]
PRJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(OUT, exist_ok=True)

BLACK, WHITE, TEAL, PAPER, SMOKE = '#000000', '#FFFFFF', '#005B7F', '#EFE7DA', '#5B5D60'
TAGLINE = ['CORTADO.', 'LIXADO.', 'MONTADO.', 'SEM ATALHO.']   # B3, aprovada em 14/11/2026
CONTATO = dict(zap='(19) 99607-0150', mail='okatauaestudio@gmail.com', cidade='Mogi Guaçu, SP')
BL = 3

mono = Image.open(os.path.join(PRJ, 'artesania', 'monograma-tf-1200.png')).convert('RGB')
# O PNG tem uma faixa de preto puro na base (48 px) e grão cinza escuro no resto: corta a faixa (e 24 px de cada lado, para manter quadrado)
mono = mono.crop((24, 0, mono.width - 24, mono.height - 48))
CORNER = '#090909'   # média do fundo com grão
buf = io.BytesIO(); mono.resize((900, 900), Image.LANCZOS).save(buf, 'PNG', optimize=True)
MONO_URI = 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()

import re
_vec = os.path.join(PRJ, 'artesania', 'monograma-tf-1cor-preto.svg')   # gerado por vectorize_monograma.py
MONO_D = re.search(r' d="([^"]+)"', open(_vec, encoding='utf-8').read()).group(1)

def fmt(v):
    s = ('%.3f' % v).rstrip('0').rstrip('.')
    return s if s not in ('-0', '') else '0'

class Face:
    def __init__(self, f):
        self.gs = f.getGlyphSet(); self.cmap = f.getBestCmap(); self.upm = f['head'].unitsPerEm
        self.h = f['hmtx']
    def adv(self, ch): return self.h[self.cmap.get(ord(ch), self.cmap[ord('?')])][0]
    def width(self, t, size, ls=0.0): return sum(self.adv(c) * size / self.upm + ls for c in t) - (ls if t else 0)
    def path(self, t, x, y, size, ls=0.0):
        k = size / self.upm; d = []; cur = x
        for ch in t:
            pen = SVGPathPen(self.gs, ntos=fmt)
            self.gs[self.cmap.get(ord(ch), self.cmap[ord('?')])].draw(TransformPen(pen, (k, 0, 0, -k, cur, y)))
            c = pen.getCommands()
            if c: d.append(c)
            cur += self.adv(ch) * k + ls
        return ''.join(d)

def sg(w):
    return Face(instancer.instantiateVariableFont(TTFont(os.path.join(FONTS, 'SpaceGrotesk-wght.ttf')), {'wght': w}, inplace=False))
AB = Face(TTFont(os.path.join(FONTS, 'ArchivoBlack-Regular.ttf')))
SG4, SG6 = sg(400), sg(600)

def T(face, t, x, y, size, fill, ls=0.0, anchor='start'):
    if anchor == 'middle': x -= face.width(t, size, ls) / 2
    elif anchor == 'end': x -= face.width(t, size, ls)
    return '<path fill="%s" d="%s"/>' % (fill, face.path(t, x, y, size, ls))
def R(x, y, w, h, fill, extra=''):
    return '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"%s/>' % (fmt(x), fmt(y), fmt(w), fmt(h), fill, extra)
def IMG(x, y, s):
    return '<image x="%s" y="%s" width="%s" height="%s" href="%s"/>' % (fmt(x), fmt(y), fmt(s), fmt(s), MONO_URI)
def page(W, H, body):
    tw, th = W + 2 * BL, H + 2 * BL
    return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 %s %s" width="%smm" height="%smm">'
            '<g transform="translate(%s %s)">%s</g></svg>') % (tw, th, tw, th, BL, BL, body)
def bg(W, H, fill): return R(-BL, -BL, W + 2 * BL, H + 2 * BL, fill)

out = {}
# Cartão 90x50. Frente: preto, monograma sem redesenho, nome da linha em caixa alta espaçada
W, H = 90, 50
f = bg(W, H, CORNER) + IMG(5, 3, 44)
f += T(SG6, 'ARTESANIA', 54, 23, 3.6, WHITE, 0.9)
f += T(SG4, 'por Thomáz Firmo', 54, 28.4, 2.9, WHITE)
f += R(54, 32, 14, 0.8, '#4A8AA3')
out['art-cartao-frente'] = page(W, H, f)
# Verso: branco, regra grossa, tagline em Archivo Black, uma única cor de acento (teal)
v = bg(W, H, WHITE) + R(-BL, 6, W + 2 * BL, 0.9, BLACK)
for i, w in enumerate(TAGLINE):
    v += T(AB, w, 8, 16.6 + i * 6.1, 6.2, TEAL if i == len(TAGLINE) - 1 else BLACK, -0.12)
v += T(SG4, '%s   ·   %s   ·   %s' % (CONTATO['zap'], CONTATO['mail'], CONTATO['cidade']), 8, 45.2, 2.35, BLACK)
out['art-cartao-verso'] = page(W, H, v)

# Etiqueta de peça 40x60 (papel kraft/off-white), campos para preencher à mão
W, H = 40, 60
e = bg(W, H, PAPER)
e += R(0.9, 0.9, W - 1.8, H - 1.8, 'none', ' stroke="%s" stroke-width="0.5"' % BLACK)
e += '<circle cx="20" cy="5.5" r="1.7" fill="none" stroke="%s" stroke-width="0.4"/>' % BLACK
# monograma vetorial em preto direto no papel (sem quadrado preto), 26 mm
e += '<g transform="translate(7 8) scale(%s)"><path fill="%s" fill-rule="evenodd" d="%s"/></g>' % (fmt(26 / 1800.0), BLACK, MONO_D)
e += T(SG6, 'ARTESANIA', 20, 36.2, 2.9, BLACK, 0.7, 'middle')
e += T(SG4, 'por Thomáz Firmo', 20, 39.6, 2.2, BLACK, 0, 'middle')
XL, XR = 6.0, 34.0   # margem interna: 5 mm da moldura
for i, lab in enumerate(['PEÇA', 'MADEIRA']):
    y = 45.8 + i * 4.8
    e += T(SG6, lab, XL, y, 1.8, SMOKE, 0.35)
    x0 = XL + SG6.width(lab, 1.8, 0.35) + 1.2
    e += R(x0, y + 0.5, XR - x0, 0.3, BLACK)
y = 45.8 + 2 * 4.8
e += T(SG6, 'Nº', XL, y, 1.8, SMOKE, 0.35)
x0 = XL + SG6.width('Nº', 1.8, 0.35) + 1.2
e += R(x0, y + 0.5, 11, 0.3, BLACK)
e += T(SG6, 'MMXXVI', XR, y, 1.8, BLACK, 0.35, 'end')
out['art-etiqueta'] = page(W, H, e)

for k, v in out.items():
    sp = os.path.join(OUT, k + '.svg'); open(sp, 'w', encoding='utf-8').write(v)
    pdf = pymupdf.open('pdf', pymupdf.open(sp).convert_to_pdf())
    pdf.save(os.path.join(OUT, k + '.pdf'))
    pdf[0].get_pixmap(matrix=pymupdf.Matrix(300 / 72, 300 / 72)).save(os.path.join(OUT, k + '.png'))

# Avatar circular 1080 px (preto, monograma)
S = 1080
av = Image.new('RGB', (S, S), CORNER)
av.paste(mono.resize((int(S * 0.88),) * 2, Image.LANCZOS), (int(S * 0.06), int(S * 0.06)))
m = Image.new('L', (S, S), 0); ImageDraw.Draw(m).ellipse((0, 0, S - 1, S - 1), fill=255)
av2 = Image.new('RGBA', (S, S), (0, 0, 0, 0)); av2.paste(av, mask=m)
av2.save(os.path.join(OUT, 'art-avatar.png'), optimize=True)

# ---- Instagram da Artesania e selo para fotos (px, sem sangria) ----
def pxsvg(W, H, body):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">%s</svg>' % (W, H, W, H, body)
def mono_px(x, y, size, fill):
    return '<g transform="translate(%s %s) scale(%s)"><path fill="%s" fill-rule="evenodd" d="%s"/></g>' % (fmt(x), fmt(y), fmt(size / 1800.0), fill, MONO_D)
def rect(x, y, w, h, fill): return R(x, y, w, h, fill)

px = {}
# Selo para fotos: transparente, para cantos de foto (branco e preto)
for nome, cor in (('branco', WHITE), ('preto', BLACK)):
    b = mono_px(0, 0, 200, cor)
    b += T(SG6, 'ARTESANIA', 215, 98, 38, cor, 9)
    b += T(SG4, 'por Thomáz Firmo', 215, 148, 30, cor)
    px['art-selo-' + nome] = pxsvg(640, 200, b)

# Post 1: apresentação com a tagline
b = rect(0, 0, 1080, 1350, WHITE) + rect(0, 90, 1080, 9, BLACK)
for i, w in enumerate(TAGLINE):
    b += T(AB, w, 90, 330 + i * 118, 112, TEAL if i == len(TAGLINE) - 1 else BLACK, -2)
b += mono_px(730, 920, 290, BLACK)
b += T(SG6, 'ARTESANIA', 90, 1215, 44, BLACK, 11)
b += T(SG4, 'por Thomáz Firmo', 90, 1268, 34, BLACK)
px['art-ig-post-01'] = pxsvg(1080, 1350, b)

# Capas de destaque 1080x1920
for n, (rot) in enumerate(['BRINQUEDOS', 'DECORAÇÃO', 'PEÇAS', 'PROCESSO', 'CONTATO'], 1):
    b = rect(0, 0, 1080, 1920, CORNER) + mono_px(340, 600, 400, WHITE)
    b += T(AB, rot, 540, 1110, 76, WHITE, -1, 'middle')
    b += rect(480, 1160, 120, 9, '#4A8AA3')
    b += T(SG6, '%02d' % n, 540, 1240, 34, WHITE, 8, 'middle')
    px['art-ig-destaque-%d-%s' % (n, rot.lower().replace('ç', 'c').replace('ã', 'a'))] = pxsvg(1080, 1920, b)

for k, v in px.items():
    sp = os.path.join(OUT, k + '.svg'); open(sp, 'w', encoding='utf-8').write(v)
    pymupdf.open(sp)[0].get_pixmap(matrix=pymupdf.Matrix(1, 1), alpha=True).save(os.path.join(OUT, k + '.png'))
print('artesania', len(out) + 1 + len(px))

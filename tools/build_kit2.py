"""Overlays de texto (transparentes) para as peças com imagem do Gemini. Texto em curvas."""
import json, os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
C = dict(preto='#1E1F22', palha='#D9BD8B', arg='#F2F2F2')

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

def svg(W, H, body):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">%s</svg>' % (W, H, W, H, body)

MONO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simbolo', 'formas_mono.json')))
PAPEL = (('esq', C['palha']), ('k', C['arg']), ('cel', '#7BA1A6'), ('gota', '#A66151'))

def panel(word, label, origin, acesas, size=140):
    W, H = 1080, 1350
    body = '<rect x="0" y="800" width="1080" height="550" fill="%s"/>' % C['preto']
    t, _, _ = txt(FR, word, 80, 960, size, C['arg']); body += t
    t, _, _ = txt(DM, label, 86, 1018, 28, C['palha'], 8); body += t
    t, _, _ = txt(DM4, origin, 86, 1110, 40, C['arg']); body += t
    s = 200 / 755.0
    body += '<g fill-rule="evenodd" transform="translate(896 1170) scale(%.5f) translate(-500.5 -500)">%s</g>' % (s, ''.join(
        '<path d="%s" fill="%s"/>' % (''.join(MONO[n]), cor if n in acesas else '#33363B') for n, cor in PAPEL))
    return svg(W, H, body)

def quadro(linhas):
    """Quadro de vídeo 1920x1080: painel preto à esquerda, foto à direita."""
    s = 330 / 755.0
    body = '<rect x="0" y="0" width="820" height="1080" fill="%s"/>' % C['preto']
    body += '<g fill-rule="evenodd" transform="translate(285 325) scale(%.5f) translate(-500.5 -500)">%s</g>' % (s, ''.join(
        '<path d="%s" fill="%s"/>' % (''.join(MONO[n]), cor) for n, cor in PAPEL))
    for i, l in enumerate(linhas): body += txt(FR, l, 118, 650 + i * 84, 68, C['arg'])[0]
    body += txt(DM, 'OKA TAUÁ · ESTÚDIO CRIATIVO', 121, 930, 24, C['palha'], 6)[0]
    return svg(1920, 1080, body)

files = {
    'ov-post-oka': panel('oka', 'O QUE SE CONSTRÓI', 'Do tupi: casa.', ('esq',)),
    'ov-post-bancada': panel('Primeiro a medida.', 'NA BANCADA', 'O corte vem depois.', ('esq', 'k'), 100),
    'ov-post-laboratorio': panel('O desenho vira caminho.', 'NO LABORATÓRIO', 'Camada 12, Okabox Kora.', ('esq', 'cel'), 86),
    'ov-quadro-bancada': quadro(['Uma ideia,', 'várias linguagens,', 'um projeto só seu.']),
    'ov-post-mutirao': panel('mutirão', 'COMO TRABALHAMOS', 'Do tupi: trabalho feito junto.', ('esq', 'k', 'cel', 'gota')),
    'ov-post-taua': panel('tauá', 'O QUE SE VÊ', 'Do tupi: argila, pigmento.', ('cel',)),
}
for k, v in files.items():
    open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8').write(v)
print('overlays', len(files))

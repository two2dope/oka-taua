"""Vetoriza o logo Oka Tauá a partir das fontes Fraunces e DM Sans (OFL).
Entrada: fontes em fonts_dl (pasta própria, não executada). Saída: SVGs em logo/ no projeto.
"""
import os, sys, json
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONTS = sys.argv[1]
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)

C = dict(aro='#734959', rio='#7BA1A6', palha='#D9BD8B', ocre='#BF8E63',
         barro='#A66151', arg='#F2F2F2', mata='#838973', branco='#FFFFFF')

def load(name, axes):
    f = TTFont(os.path.join(FONTS, name))
    return instancer.instantiateVariableFont(f, axes, inplace=False)

FR = load('Fraunces-roman.ttf', {'wght': 500, 'opsz': 144, 'SOFT': 100, 'WONK': 0})
DM = load('DMSans-roman.ttf', {'wght': 500, 'opsz': 14})

def fmt(v):
    s = ('%.2f' % v).rstrip('0').rstrip('.')
    return s if s not in ('-0', '') else '0'

class Face:
    def __init__(self, font):
        self.font = font
        self.gs = font.getGlyphSet()
        self.cmap = font.getBestCmap()
        self.upm = font['head'].unitsPerEm
        self.hmtx = font['hmtx']
        self.asc = font['hhea'].ascent
        self.desc = -font['hhea'].descent

    def gname(self, ch):
        return self.cmap[ord(ch)]

    def adv(self, ch):
        return self.hmtx[self.gname(ch)][0]

    def width(self, text, size, ls=0.0):
        return sum(self.adv(c) * size / self.upm + ls for c in text)

    def path(self, text, x, y, size, ls=0.0):
        """Retorna (d, info por caractere)."""
        k = size / self.upm
        d = []
        cur = x
        info = []
        for ch in text:
            g = self.gname(ch)
            pen = SVGPathPen(self.gs, ntos=fmt)
            tp = TransformPen(pen, (k, 0, 0, -k, cur, y))
            self.gs[g].draw(tp)
            cmd = pen.getCommands()
            if cmd:
                d.append(cmd)
            adv = self.adv(ch) * k
            info.append((ch, cur, adv))
            cur += adv + ls
        return ''.join(d), info

    def xheight_top(self, ch, size):
        bp = BoundsPen(self.gs)
        self.gs[self.gname(ch)].draw(bp)
        return bp.bounds[3] * size / self.upm

FRf, DMf = Face(FR), Face(DM)

def wordmark(x, y, size, fill, drop, k=0.075, text='oka taua'):
    d, info = FRf.path(text, x, y, size)
    ch, cx0, adv = info[-1]
    cx = cx0 + adv * 0.52
    top = y - FRf.asc * size / FRf.upm
    cy = top + 0.22 * (FRf.asc + FRf.desc) * size / FRf.upm
    r = size * k
    s = '<path fill="%s" d="%s"/>' % (fill, d)
    s += '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (fmt(cx), fmt(cy), fmt(r), drop)
    return s, FRf.width(text, size)

def desc(x, y, txt, fill, size=12, ls=4.0, face=DMf):
    d, _ = face.path(txt, x, y, size, ls)
    return '<path fill="%s" d="%s"/>' % (fill, d)

def bar(x, y, w, h, fill, op=None):
    o = ' fill-opacity="%s"' % op if op else ''
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"%s/>' % (fmt(x), fmt(y), fmt(w), fmt(h), fmt(h/2), fill, o)

def line(y, h, fill, op=None, w=360):
    o = ' fill-opacity="%s"' % op if op else ''
    return '<rect x="0" y="%s" width="%s" height="%s" fill="%s"%s/>' % (fmt(y), w, fmt(h), fill, o)

def svg(vb_w, vb_h, body, title, desc_txt, bg=None):
    b = '<rect width="%s" height="%s" rx="10" fill="%s"/>' % (vb_w, vb_h, bg) if bg else ''
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" width="%s" height="%s" role="img" aria-labelledby="t d">'
            '<title id="t">%s</title><desc id="d">%s</desc>%s%s</svg>') % (vb_w, vb_h, vb_w, vb_h, title, desc_txt, b, body)

files = {}

# --- principal: positivo (lote 4, card 2)
w, _ = wordmark(30, 88, 72, C['aro'], C['ocre'])
body = (w + desc(34, 114, 'ESTÚDIO CRIATIVO', C['aro'], 12) +
        bar(34, 128, 40, 6, C['mata']) + bar(78, 128, 70, 6, C['barro'], 0.7) + bar(152, 128, 24, 6, C['rio'], 0.55))
files['oka-taua-positivo.svg'] = svg(360, 170, body, 'Oka Tauá, estúdio criativo', 'Logotipo principal, versão positiva')

# --- negativo com linhas de borda a borda (card 5)
w, _ = wordmark(30, 84, 72, C['arg'], C['palha'])
body = (w + desc(34, 110, 'ESTÚDIO CRIATIVO', C['palha'], 12) +
        line(138, 2.5, C['palha']) + line(147, 2.5, C['palha'], 0.6) + line(156, 2.5, C['palha'], 0.3))
files['oka-taua-negativo-linhas.svg'] = svg(360, 170, body, 'Oka Tauá, estúdio criativo', 'Versão negativa sobre aroeira, com linhas de borda a borda', bg=C['aro'])

# --- positivo com linhas (card 6)
w, _ = wordmark(30, 84, 72, C['aro'], C['ocre'])
body = (w + desc(34, 110, 'ESTÚDIO CRIATIVO', C['aro'], 12) +
        line(138, 2.5, C['mata']) + line(147, 2.5, C['ocre']) + line(156, 2.5, C['palha']))
files['oka-taua-positivo-linhas.svg'] = svg(360, 170, body, 'Oka Tauá, estúdio criativo', 'Versão positiva com linhas de borda a borda')

# --- negativo compacto com barras (card 4)
w, _ = wordmark(30, 88, 72, C['arg'], C['palha'])
body = (w + desc(34, 114, 'ESTÚDIO CRIATIVO', C['palha'], 12) +
        bar(34, 128, 40, 6, C['palha']) + bar(78, 128, 70, 6, C['palha'], 0.6) + bar(152, 128, 24, 6, C['palha'], 0.3))
files['oka-taua-negativo-barras.svg'] = svg(360, 170, body, 'Oka Tauá, estúdio criativo', 'Versão negativa compacta, com barras', bg=C['aro'])

# --- monocromáticos
w, _ = wordmark(30, 88, 72, C['aro'], C['aro'])
body = (w + desc(34, 114, 'ESTÚDIO CRIATIVO', C['aro'], 12) +
        bar(34, 128, 40, 6, C['aro']) + bar(78, 128, 70, 6, C['aro'], 0.6) + bar(152, 128, 24, 6, C['aro'], 0.3))
files['oka-taua-mono-aroeira.svg'] = svg(360, 170, body, 'Oka Tauá, estúdio criativo', 'Versão monocromática em aroeira')
w, _ = wordmark(30, 88, 72, C['branco'], C['branco'])
body = (w + desc(34, 114, 'ESTÚDIO CRIATIVO', C['branco'], 12) +
        bar(34, 128, 40, 6, C['branco']) + bar(78, 128, 70, 6, C['branco'], 0.6) + bar(152, 128, 24, 6, C['branco'], 0.3))
files['oka-taua-mono-branco.svg'] = svg(360, 170, body, 'Oka Tauá, estúdio criativo', 'Versão monocromática branca, para fundos escuros ou fotos')

for name, content in files.items():
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(content)

report = {
    'wordmark_width_72px': round(FRf.width('oka taua', 72), 1),
    'files': {k: len(v) for k, v in files.items()},
}
print(json.dumps(report, indent=1))

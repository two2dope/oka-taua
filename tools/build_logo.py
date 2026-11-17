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
FI = load('Fraunces-italic.ttf', {'wght': 500, 'opsz': 144, 'SOFT': 100, 'WONK': 0})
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

FRf, FIf, DMf = Face(FR), Face(FI), Face(DM)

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

# --- avatar "oka" com gota
size = 52
wd = FRf.width('oka', size)
x0 = 50 - wd / 2
d, info = FRf.path('oka', x0, 66, size)
ch, cx0, adv = info[-1]
top = 66 - FRf.asc * size / FRf.upm
cy = top + 0.22 * (FRf.asc + FRf.desc) * size / FRf.upm
body = ('<circle cx="50" cy="50" r="50" fill="%s"/><path fill="%s" d="%s"/><circle cx="%s" cy="%s" r="%s" fill="%s"/>'
        % (C['aro'], C['arg'], d, fmt(cx0 + adv * 0.52), fmt(cy), fmt(size * 0.085), C['palha']))
files['oka-taua-avatar.svg'] = svg(100, 100, body, 'Oka Tauá, avatar', 'Avatar circular com "oka" e a gota de pigmento')

# --- Garatuja positiva (lote 4, card 12)
d, _ = FIf.path('garatuja', 30, 84, 68)
body = ('<path fill="%s" d="%s"/>' % (C['barro'], d) + desc(34, 118, 'MATERIAL PEDAGÓGICO', C['aro'], 11) +
        bar(34, 130, 40, 6, C['barro']) + bar(78, 130, 56, 6, C['barro'], 0.6) + bar(138, 130, 16, 6, C['barro'], 0.3) +
        '<path fill="%s" d="%s"/>' % (C['aro'], DMf.path('por oka tauá', 34, 158, 12)[0]))
files['garatuja-positivo.svg'] = svg(360, 170, body, 'Garatuja, por Oka Tauá', 'Linha de educação e infância, versão positiva')

# --- Garatuja negativa, com mais ar entre texto e faixas
d, _ = FIf.path('garatuja', 30, 66, 68)
body = ('<path fill="%s" d="%s"/>' % (C['arg'], d) + desc(34, 98, 'MATERIAL PEDAGÓGICO', C['palha'], 11) +
        '<path fill="%s" d="%s"/>' % (C['palha'], DMf.path('por oka tauá', 34, 120, 12)[0]) +
        line(144, 2.5, C['palha']) + line(153, 2.5, C['palha'], 0.6) + line(162, 2.5, C['palha'], 0.3))
files['garatuja-negativo.svg'] = svg(360, 170, body, 'Garatuja, por Oka Tauá', 'Linha de educação e infância, versão negativa, com folga para as faixas', bg=C['aro'])

# --- Quatiá v1.1 (16/11/2026): troca de nome por anterioridade no INPI; semente no lugar do acento (escolha do Thomáz)
def semente(cx, by, h, fill):
    """Semente: gota inclinada, no ritmo da gota do logo Oka Tauá. Base em (cx, by), altura h."""
    r = 0.30 * h
    d = ('M%s %sC%s %s %s %s %s %sC%s %s %s %s %s %sZ' % (fmt(cx + 0.30 * h), fmt(by - 1.02 * h),
         fmt(cx - 0.18 * h), fmt(by - 0.78 * h), fmt(cx - 0.34 * h), fmt(by - 0.34 * h), fmt(cx - 0.05 * h), fmt(by - 0.02 * h),
         fmt(cx + 0.20 * h), fmt(by + 0.14 * h), fmt(cx + 0.62 * h), fmt(by - 0.44 * h), fmt(cx + 0.30 * h), fmt(by - 1.02 * h)))
    # 16/11/2026: Thomáz pediu a semente menor e um pouco mais inclinada à direita (giro de 9 graus no sentido horário, em torno da base)
    return '<path fill="%s" d="%s" transform="rotate(9 %s %s)"/>' % (fill, d, fmt(cx), fmt(by))

def quatia(variant, negative):
    size = 68
    y = 66 if negative else 84
    d, info = FIf.path('quatia', 30, y, size)
    ch, cx0, adv = info[-1]
    xh = FIf.xheight_top('a', size)
    cx = cx0 + adv * 0.68  # 16/11/2026: semente um pouco mais à direita do "a" (antes 0.60)
    by = y - xh - 7
    h = 0.22 * size
    mk = semente
    if negative:
        body = ('<path fill="%s" d="%s"/>' % (C['arg'], d) + mk(cx, by, h, C['palha']) + desc(34, 98, 'MATERIAL PEDAGÓGICO', C['palha'], 11) +
                '<path fill="%s" d="%s"/>' % (C['palha'], DMf.path('por oka tauá', 34, 120, 12)[0]) +
                line(144, 2.5, C['palha']) + line(153, 2.5, C['palha'], 0.6) + line(162, 2.5, C['palha'], 0.3))
        return svg(360, 170, body, 'Quatiá, por Oka Tauá', 'Linha de educação e infância, versão negativa, com %s no lugar do acento' % variant, bg=C['aro'])
    body = ('<path fill="%s" d="%s"/>' % (C['barro'], d) + mk(cx, by, h, C['mata']) + desc(34, 118, 'MATERIAL PEDAGÓGICO', C['aro'], 11) +
            bar(34, 130, 40, 6, C['barro']) + bar(78, 130, 56, 6, C['barro'], 0.6) + bar(138, 130, 16, 6, C['barro'], 0.3) +
            '<path fill="%s" d="%s"/>' % (C['aro'], DMf.path('por oka tauá', 34, 158, 12)[0]))
    return svg(360, 170, body, 'Quatiá, por Oka Tauá', 'Linha de educação e infância, versão positiva, com %s no lugar do acento' % variant)

files['quatia-positivo.svg'] = quatia('semente', False)
files['quatia-negativo.svg'] = quatia('semente', True)

def quatia_mono(c):
    """Quatiá em uma cor só (carimbo, gravação, impressão em preto, fundo de foto). Mesma geometria do positivo."""
    size = 68
    y = 84
    d, info = FIf.path('quatia', 30, y, size)
    ch, cx0, adv = info[-1]
    xh = FIf.xheight_top('a', size)
    cx = cx0 + adv * 0.68
    by = y - xh - 7
    return ('<path fill="%s" d="%s"/>' % (c, d) + semente(cx, by, 0.22 * size, c) + desc(34, 118, 'MATERIAL PEDAGÓGICO', c, 11) +
            bar(34, 130, 40, 6, c) + bar(78, 130, 56, 6, c, 0.6) + bar(138, 130, 16, 6, c, 0.3) +
            '<path fill="%s" d="%s"/>' % (c, DMf.path('por oka tauá', 34, 158, 12)[0]))

files['quatia-mono-aroeira.svg'] = svg(360, 170, quatia_mono(C['aro']), 'Quatiá, por Oka Tauá', 'Linha de educação e infância, versão monocromática em aroeira')
files['quatia-mono-branco.svg'] = svg(360, 170, quatia_mono(C['branco']), 'Quatiá, por Oka Tauá', 'Linha de educação e infância, versão monocromática branca, para fundos escuros ou fotos')

for name, content in files.items():
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(content)

report = {
    'wordmark_width_72px': round(FRf.width('oka taua', 72), 1),
    'files': {k: len(v) for k, v in files.items()},
}
print(json.dumps(report, indent=1))

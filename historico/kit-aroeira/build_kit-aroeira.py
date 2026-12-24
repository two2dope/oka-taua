"""Arte do kit Google/Instagram do Oka Tauá, com texto em curvas (Fraunces e DM Sans, OFL)."""
import os, sys
import pymupdf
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
def cover(word, label, dropit=False):
    W, H = 1080, 1920
    face = FR
    size = min(260, 760 / (face.width(word, 1)))
    cy = 1000
    if dropit:
        s, info, w = txt(face, word, W / 2, cy, size, C['arg'], 0, 'middle')
        s += drop_on_last(face, info, cy, size, C['palha'], 0.075)
    else:
        s, info, w = txt(face, word, W / 2, cy, size, C['arg'], 0, 'middle')
    off = 64 if set(word) & set('gjpqy') else 0  # letra que desce: baixar rótulo e linhas
    l, _, _ = txt(DM, label, W / 2, cy + 90 + off, 36, C['palha'], 12, 'middle')
    ln = band(W, cy + 160 + off, 5, C['palha']) + band(W, cy + 176 + off, 5, C['palha'], 0.6) + band(W, cy + 192 + off, 5, C['palha'], 0.3)
    return svg(W, H, C['aro'], s + l + ln)
files['ig-destaque-oka'] = cover('oka', 'O QUE SE CONSTRÓI')
files['ig-destaque-taua'] = cover('taua', 'O QUE SE VÊ', dropit=True)
files['ig-destaque-mutirao'] = cover('mutirão', 'COMO TRABALHAMOS')
files['ig-destaque-projetos'] = cover('projetos', 'TRABALHOS PRONTOS')
files['ig-destaque-contato'] = cover('contato', 'PEÇA UMA PROPOSTA')

# --- posts 1080x1350
W, H = 1080, 1350
# 01 apresentação
w1, wid = wordmark(80, 560, 205, C['arg'], C['palha'])
d1, _, _ = txt(DM, 'ESTÚDIO CRIATIVO', 86, 640, 34, C['palha'], 11)
p1, _, _ = txt(DM4, 'Uma ideia, várias linguagens,', 86, 820, 58, C['arg'])
p2, _, _ = txt(DM4, 'um projeto só seu.', 86, 896, 58, C['arg'])
sig, _, _ = txt(DM, 'POR THOMÁZ FIRMO · MOGI GUAÇU', 86, 1110, 26, C['palha'], 8)
files['ig-post-01'] = svg(W, H, C['aro'], w1 + d1 + p1 + p2 + sig + band(W, 1190, 14, C['palha']) + band(W, 1222, 14, C['palha'], 0.6) + band(W, 1254, 14, C['palha'], 0.3))

# 02 os três nomes
body = ''
t, _, _ = txt(DM, 'TRÊS NOMES, UM ESTÚDIO', 80, 130, 30, C['aro'], 10); body += t
rows = [('oka', 'o que se constrói', 'Madeira, impressão 3D, objeto, display.', C['mata'], None),
        ('tauá', 'o que se vê', 'Marca, artes visuais, foto, vídeo, campanha.', C['barro'], 0.7),
        ('mutirão', 'como trabalhamos', 'Junto com você, da conversa à entrega.', C['rio'], 0.55)]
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

# extra: IA com direção humana (reserva, fora do calendário de lançamento)
size = 104
lines = ['A IA acelera.', 'A direção é humana.', 'A autoria é sua.']
widths = [FR.width(l, size) for l in lines]
body = ''
ys = [470, 640, 810]
cols = [C['arg'], C['arg'], C['palha']]
for l, y, c in zip(lines, ys, cols):
    t, _, _ = txt(FR, l, 80, y, size, c); body += t
sg, _, _ = txt(DM, 'OKA TAUÁ · ESTÚDIO CRIATIVO', 86, 1210, 26, C['palha'], 8)
files['ig-post-extra-ia'] = svg(W, H, C['aro'], body + sg + band(W, 1250, 14, C['palha']) + band(W, 1282, 14, C['palha'], 0.6) + band(W, 1314, 14, C['palha'], 0.3))

# 07 como funciona (carrossel de 4 telas)
passos = [('1', ['Uma conversa'], ['30 minutos, sem custo.', 'Você conta o que precisa.']),
          ('2', ['Tudo fechado', 'antes de começar'], ['Escopo, prazo e preço', 'por escrito.']),
          ('3', ['Você aprova', 'o protótipo'], ['Ou a prévia, quando o projeto', 'é de imagem.']),
          ('4', ['A gente entrega'], ['Para começar o seu,', 'link na bio.'])]
for n, tit, desc in passos:
    esc = n in '14'  # primeira e última em aroeira, meio em argila
    cb, ct, cd = (C['aro'], C['arg'], C['palha']) if esc else (C['arg'], C['aro'], C['aro'])
    body, _, _ = txt(DM, 'COMO FUNCIONA', 86, 130, 30, cd, 10)
    t, _, _ = txt(FR, n, 80, 560, 300, C['palha'] if esc else C['barro']); body += t
    y = 720
    for l in tit:
        t, _, _ = txt(FR, l, 80, y, 100, ct); body += t; y += 112
    y += 10
    for l in desc:
        t, _, _ = txt(DM4, l, 86, y, 46, ct); body += t; y += 62
    for i in range(4):  # andamento: a barra da tela atual fica cheia
        body += bar(86 + i * 104, 1200, 88, 14, cd, None if i == int(n) - 1 else 0.25)
    if n == '4':
        wl, _ = wordmark(80, 1120, 62, ct, C['palha']); body += wl
    files['ig-post-07-' + n] = svg(W, H, cb, body)

# 09 pergunta ao comércio
body = ''
for i, l in enumerate(['O que falta', 'no balcão do', 'seu comércio?']):
    t, _, _ = txt(FR, l, 80, 480 + i * 160, 140, C['aro']); body += t
t, _, _ = txt(DM4, 'Conta nos comentários.', 86, 930, 46, C['aro']); body += t
wl, _ = wordmark(80, 1110, 62, C['aro'], C['ocre'])
body += wl + band(W, 1190, 14, C['mata']) + band(W, 1222, 14, C['barro'], 0.7) + band(W, 1254, 14, C['rio'], 0.55)
files['ig-post-09'] = svg(W, H, C['arg'], body)

for k, v in files.items():
    open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8').write(v)
    # destaques Tauá e Mutirão com foto: o PNG final é do compose.py; aqui sai a versão lisa
    png = k + '-liso' if k in ('ig-destaque-taua', 'ig-destaque-mutirao') else k
    pymupdf.open(stream=v.encode('utf-8'), filetype='svg')[0].get_pixmap().save(os.path.join(OUT, png + '.png'))
print({'post04_line_widths': [round(w) for w in widths], 'n': len(files)})

"""Arte do kit Google/Instagram do Oka Tauá, com texto em curvas (Fraunces e DM Sans, OFL)."""
import json, os, sys
import pymupdf
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
C = dict(preto='#1E1F22', aro='#734959', rio='#7BA1A6', palha='#D9BD8B', ocre='#BF8E63', barro='#A66151', arg='#F2F2F2', mata='#838973')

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

def svg(W, H, bg, body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"><rect width="%d" height="%d" fill="%s"/>%s</svg>'
            % (W, H, W, H, W, H, bg, body))

# --- símbolo construído (formas em tools/simbolo/, aprovado em 24/12/2026)
SB = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simbolo')
MONO = json.load(open(os.path.join(SB, 'formas_mono.json')))
NOME = json.load(open(os.path.join(SB, 'formas_nome.json')))
# papéis: rasgo, cheio, célula, ponto
K1 = dict(fundo=C['preto'], esq=C['palha'], k=C['arg'], cel=C['rio'], gota=C['barro'], apagado='#33363B')
K9 = dict(fundo=C['arg'], esq=C['barro'], k=C['preto'], cel=C['rio'], gota=C['palha'], apagado='#DEDBD6')
PARTES = ('esq', 'k', 'cel', 'gota')

def simbolo(cx, cy, diam, cor=K1, acesas=PARTES, vazada=None):
    """Símbolo centrado em cx, cy. Partes fora de `acesas` ficam apagadas; `vazada` vira só contorno."""
    s = diam / 755.0; g = ''
    for n in PARTES:
        d = ''.join(MONO[n])
        if n == vazada:
            g += '<path d="%s" fill="none" stroke="%s" stroke-width="7"/>' % (d, cor['k'])
        else:
            g += '<path d="%s" fill="%s"/>' % (d, cor[n] if n in acesas else cor['apagado'])
    return '<g fill-rule="evenodd" transform="translate(%s %s) scale(%.5f) translate(-500.5 -500)">%s</g>' % (fmt(cx), fmt(cy), s, g)

def nome(x, base, larg, cor=K1):
    """Nome construído "oka tauá": "o" em rasgo, último "a" em célula. x é a borda esquerda; base, a linha de base."""
    s = larg / 2183.9
    g = ''.join('<path d="%s" fill="%s"/>' % (''.join(NOME[n]), cor[p]) for n, p in
                (('o_lou', 'esq'), ('k_sol', 'k'), ('a_sol', 'k'), ('t_sol', 'k'), ('a1_sol', 'k'), ('u_sol', 'k'), ('a_vor', 'cel'), ('gota', 'gota')))
    return '<g fill-rule="evenodd" transform="translate(%s %s) scale(%.5f) translate(-45.6 -640)">%s</g>' % (fmt(x), fmt(base), s, g)

def assina(x, y, size, cor=K1, anchor='start'):
    return wordmark(x, y, size, cor['k'], C['palha'] if cor is K1 else C['barro'], anchor=anchor)[0]

files = {}

# --- avatar quadrado (Instagram e Google cortam em círculo)
def avatar(S): return svg(S, S, K1['fundo'], simbolo(S / 2, S / 2, S * 0.74))
files['ig-avatar'] = avatar(1080)
files['google-logo'] = avatar(720)

# --- capa do Google 1080x608
W, H = 1080, 608
d1, _, _ = txt(DM, 'ESTÚDIO CRIATIVO', 84, 378, 24, C['palha'], 8)
files['google-capa'] = svg(W, H, K1['fundo'], assina(80, 322, 128) + d1 + simbolo(800, 304, 400))

# --- capas de destaque 1080x1920: a parte acesa do símbolo diz o assunto
def cover(word, label, acesas):
    W, H = 1080, 1920
    size = min(150, 640 / FR.width(word, 1))
    s, _, _ = txt(FR, word, W / 2, 1312, size, C['arg'], 0, 'middle')
    l, _, _ = txt(DM, label, W / 2, 1390, 28, C['palha'], 9, 'middle')
    return svg(W, H, K1['fundo'], simbolo(W / 2, 850, 630, K1, acesas) + s + l)
files['ig-destaque-oka'] = cover('oka', 'O QUE SE CONSTRÓI', ('esq',))
files['ig-destaque-taua'] = cover('tauá', 'O QUE SE VÊ', ('cel',))
files['ig-destaque-mutirao'] = cover('mutirão', 'COMO TRABALHAMOS', PARTES)
files['ig-destaque-projetos'] = cover('projetos', 'TRABALHOS PRONTOS', ('k',))
files['ig-destaque-contato'] = cover('contato', 'PEÇA UMA PROPOSTA', ('gota',))

# --- posts 1080x1350
W, H = 1080, 1350
# 01 apresentação
p1, _, _ = txt(DM4, 'Uma ideia, várias linguagens,', 82, 706, 68, C['arg'])
p2, _, _ = txt(DM4, 'um projeto só seu.', 82, 796, 68, C['arg'])
sig, _, _ = txt(DM, 'POR THOMÁZ FIRMO · MOGI GUAÇU', 84, 1254, 26, C['palha'], 7)
est, _, _ = txt(DM, 'ESTÚDIO CRIATIVO', 84, 1206, 26, C['palha'], 7)
files['ig-post-01'] = svg(W, H, K1['fundo'], nome(80, 540, 920) + p1 + p2 + est + sig)

# 02 os três nomes
body, _, _ = txt(DM, 'TRÊS NOMES, UM ESTÚDIO', 84, 130, 28, C['preto'], 9)
rows = [('oka', 'o que se constrói', ['Madeira, impressão 3D,', 'objeto, display.'], ('esq',)),
        ('tauá', 'o que se vê', ['Marca, artes visuais, foto,', 'vídeo, campanha.'], ('cel',)),
        ('mutirão', 'como trabalhamos', ['Junto com você, da conversa', 'à entrega.'], PARTES)]
for i, (w, sub, desc, ac) in enumerate(rows):
    y = 200 + i * 350
    body += simbolo(860, y + 150, 270, K9, ac)
    t, _, _ = txt(FR, w, 80, y + 118, 132, C['preto']); body += t
    t, _, _ = txt(DM, sub.upper(), 84, y + 176, 26, '#8A4A3B', 7); body += t
    for j, l in enumerate(desc):
        t, _, _ = txt(DM4, l, 84, y + 232 + j * 46, 36, C['preto']); body += t
body += assina(80, 1290, 62, K9)
files['ig-post-02'] = svg(W, H, K9['fundo'], body)

# extra: IA com direção humana (reserva, fora do calendário de lançamento)
size = 104
lines = ['A IA acelera.', 'A direção é humana.', 'A autoria é sua.']
widths = [FR.width(l, size) for l in lines]
body = ''
for l, y, c in zip(lines, [400, 570, 740], [C['arg'], C['arg'], C['palha']]):
    t, _, _ = txt(FR, l, 80, y, size, c); body += t
files['ig-post-extra-ia'] = svg(W, H, K1['fundo'], body + assina(80, 1254, 72) + simbolo(900, 1160, 210))

# 07 como funciona (carrossel de 4 telas): o símbolo se completa a cada passo
passos = [('1', ['Uma conversa'], ['30 minutos, sem custo.', 'Você conta o que precisa.']),
          ('2', ['Tudo fechado', 'antes de começar'], ['Escopo, prazo e preço', 'por escrito.']),
          ('3', ['Você aprova', 'o protótipo'], ['Ou a prévia, quando o projeto', 'é de imagem.']),
          ('4', ['A gente entrega'], ['Para começar o seu,', 'link na bio.'])]
for n, tit, desc in passos:
    body, _, _ = txt(DM, 'COMO FUNCIONA', 84, 130, 28, C['palha'], 9)
    t, _, _ = txt(DM, n + ' DE 4', 996, 130, 28, C['palha'], 6, 'end'); body += t
    body += simbolo(84 + 230, 440, 460, K1, PARTES[:int(n)])
    y = 850
    for l in tit:
        t, _, _ = txt(FR, l, 80, y, 104, C['arg']); body += t; y += 114
    y += 4
    for l in desc:
        t, _, _ = txt(DM4, l, 84, y, 46, C['arg']); body += t; y += 62
    if n == '4': body += assina(80, 1254, 72)
    files['ig-post-07-' + n] = svg(W, H, K1['fundo'], body)

# 09 pergunta ao comércio: falta uma parte do símbolo
body = simbolo(84 + 230, 340, 460, K9, ('esq', 'k', 'cel'), vazada='gota')
for i, l in enumerate(['O que falta', 'no balcão do', 'seu comércio?']):
    t, _, _ = txt(FR, l, 80, 760 + i * 140, 136, C['preto']); body += t
t, _, _ = txt(DM4, 'Conta nos comentários.', 84, 1136, 46, C['preto']); body += t
files['ig-post-09'] = svg(W, H, K9['fundo'], body + assina(80, 1270, 62, K9))

for k, v in files.items():
    open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8').write(v)
    pymupdf.open(stream=v.encode('utf-8'), filetype='svg')[0].get_pixmap().save(os.path.join(OUT, k + '.png'))
print({'post04_line_widths': [round(w) for w in widths], 'n': len(files)})

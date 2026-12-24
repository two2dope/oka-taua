"""Estudo: "oka tauá" construído por inteiro. Reusa as formas aprovadas de tools/simbolo.
Uso, na pasta virtual: .venv/Scripts/python kit/estudo-objeto/nome-inteiro.py <pasta_saida>
Gera os SVG do estudo e folha.html."""
import json, os, re, sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.join(AQUI, '..', '..'); OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
ler = lambda n: json.load(open(os.path.join(RAIZ, 'tools', 'simbolo', n)))
W, M, SEM = ler('formas_palavra.json'), ler('formas_mono.json'), ler('sem.json')
F = instancer.instantiateVariableFont(TTFont(os.path.join(RAIZ, 'fonts_dl', 'Fraunces-roman.ttf')), {'wght': 800, 'opsz': 144, 'SOFT': 100, 'WONK': 0})
GS, CM, S, Y = F.getGlyphSet(), F.getBestCmap(), 590/F['head'].unitsPerEm, 640
XO, XK, XA = SEM['XS']

def caixa(c):
    p = BoundsPen(GS); GS[CM[ord(c)]].draw(p); return p.bounds[0]*S, p.bounds[2]*S
def letra(c, x):
    p = SVGPathPen(GS, ntos=lambda v: '%.2f' % v); GS[CM[ord(c)]].draw(TransformPen(p, (S, 0, 0, -S, x, Y))); return p.getCommands()
def move(ds, dx, dy=0, k=1):
    """As formas aprovadas só usam M, L, C e Z em coordenada absoluta."""
    def um(d):
        assert not re.search('[^MLCZ0-9 .,\\-e]', d), d[:80]
        i = [0]
        def n(m):
            v = float(m.group())*k + (dy if i[0] % 2 else dx); i[0] += 1; return '%.2f' % v
        return re.sub(r'-?\d+\.?\d*', n, d)
    return ''.join(um(d) for d in ds)

# folga entre letras igual à que já existe entre "k" e "a" na palavra aprovada
FOLGA = (XA+caixa('a')[0]) - (XK+caixa('k')[1])
ESP = 118                                             # vão entre as palavras
fim = XA+caixa('a')[1]; X = {}
for nome, c, g in (('t', 't', ESP), ('a1', 'a', FOLGA+4), ('u', 'u', FOLGA+6), ('a2', 'a', FOLGA+6)):
    X[nome] = fim+g-caixa(c)[0]; fim = X[nome]+caixa(c)[1]
D1, D2 = X['a1']-XA, X['a2']-XA
P = dict(o_esq=move(W['o_esq'], 0), o_dir=move(W['o_dir'], 0), o_lou=move(W['o_lou'], 0), k=move(W['k_sol'], 0), a=move(W['a_sol'], 0),
         t=letra('t', X['t']), a1=move(W['a_sol'], D1), u=letra('u', X['u']), a2=move(W['a_sol'], D2), a2v=move(W['a_vor'], D2), gota=move(W['gota'], D2))
C = dict(preto='#1E1F22', arg='#F2F2F2', palha='#D9BD8B', barro='#A66151', rio='#7BA1A6')
# papéis: fundo, rasgo, cheio, célula, ponto
COR = {'k1': ('preto', 'palha', 'arg', 'rio', 'barro'), 'k9': ('arg', 'barro', 'preto', 'rio', 'palha'), 'mono': ('arg',)+('preto',)*4}
VER = {
 'n1': ('N1', '"o" dividido', [('o_esq', 1), ('o_dir', 3), ('k', 2), ('a', 2), ('t', 2), ('a1', 2), ('u', 2), ('a2', 2), ('gota', 4)]),
 'n2': ('N2', 'começa em rasgo, termina em célula', [('o_lou', 1), ('k', 2), ('a', 2), ('t', 2), ('a1', 2), ('u', 2), ('a2v', 3), ('gota', 4)]),
 'n3': ('N3', '"o" dividido, "tauá" na cor da célula', [('o_esq', 1), ('o_dir', 3), ('k', 2), ('a', 2), ('t', 3), ('a1', 3), ('u', 3), ('a2', 3), ('gota', 4)]),
 'n4': ('N4', 'símbolo aprovado ao lado do nome cheio', None)}
X0, TOPO, BASE = 42, 172, 662
REGRA = dict(t='nonzero', u='nonzero')                # contornos da fonte se sobrepõem no t e no u

def svg(v, c, classe=''):
    cs = COR[c]; partes = VER[v][2]
    if partes:
        g = ''.join('<path fill="%s" fill-rule="%s" d="%s"/>' % (C[cs[i]], REGRA.get(n, 'evenodd'), P[n]) for n, i in partes); x0, x1 = X0, fim+12
    else:
        k = .62; cx = XO+caixa('o')[0]-70-900*k; dy = 425-500*k
        g = ''.join('<path fill="%s" d="%s"/>' % (C[cs[i]], move(M[n], cx, dy, k)) for n, i in (('esq', 1), ('k', 2), ('cel', 3), ('gota', 4)))
        g += ''.join('<path fill="%s" fill-rule="%s" d="%s"/>' % (C[cs[2]], REGRA.get(n, 'evenodd'), d) for n, d in [('o', letra('o', XO))]+[(n, P[n]) for n in ('k', 'a', 't', 'a1', 'u', 'a2')])+'<path fill="%s" d="%s"/>' % (C[cs[4]], P['gota'])
        x0, x1 = cx+90*k, fim+12
    return '<svg xmlns="http://www.w3.org/2000/svg" class="%s" viewBox="%.0f %d %.0f %d" role="img"><title>oka tauá</title><g fill-rule="evenodd">%s</g></svg>' % (classe, x0, TOPO, x1-x0, BASE-TOPO, g)

for v in VER:
    for c in COR: open(os.path.join(OUT, 'oka-taua-%s-%s.svg' % (v, c)), 'w', encoding='utf-8', newline='\n').write(svg(v, c))

fonte = 'file:///'+os.path.abspath(os.path.join(RAIZ, 'fonts_dl', 'DMSans-roman.ttf')).replace('\\', '/')
css = '''@font-face{font-family:DM;src:url("%s")}*{box-sizing:border-box;margin:0}body{font-family:DM;background:#dcdad6;color:#1E1F22;width:1800px;padding:40px}
.l{display:grid;grid-template-columns:1000px 1fr;gap:16px;margin-bottom:34px}.p{background:#1E1F22;padding:56px 60px;display:flex;align-items:center}.p svg{width:100%%}
.d{display:grid;grid-template-rows:1fr 1fr;gap:16px}.c{background:#F2F2F2;padding:20px 40px;display:flex;align-items:center;gap:34px}.g svg{width:560px}
h2{font-size:24px;font-weight:500;margin-bottom:10px}.a{display:flex;gap:40px}.post{width:840px;height:1050px;background:#1E1F22;color:#F2F2F2;padding:150px 62px 70px;display:flex;flex-direction:column}
.post svg{width:100%%}.post p{font-size:47px;line-height:1.35;margin-top:90px}.post small{margin-top:auto;font-size:21px;letter-spacing:.18em;line-height:1.8;color:#D9BD8B}''' % fonte
h = ''
for v, (n, t, _) in VER.items():
    peq = ''.join('<div style="width:%dpx">%s</div>' % (w, svg(v, 'mono' if w < 100 else 'k9').replace('<svg', '<svg style="width:%dpx;display:block"' % w)) for w in (240, 150, 90))
    h += '<h2>%s · %s</h2><div class="l"><div class="p">%s</div><div class="d"><div class="c g">%s</div><div class="c">%s</div></div></div>' % (n, t, svg(v, 'k1'), svg(v, 'k9'), peq)
posts = ''.join('<div><h2>%s no anúncio</h2><div class="post">%s<p>Uma ideia, várias linguagens,<br>um projeto só seu.</p><small>ESTÚDIO CRIATIVO<br>POR THOMÁZ FIRMO · MOGI GUAÇU</small></div></div>' % (v.upper(), svg(v, 'k1')) for v in ('n1', 'n2'))
pag = lambda c: '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Estudo oka tauá</title><style>%s</style><body>%s</body></html>' % (css, c)
open(os.path.join(OUT, 'folha.html'), 'w', encoding='utf-8').write(pag(h))
open(os.path.join(OUT, 'anuncio.html'), 'w', encoding='utf-8').write(pag('<div class="a">%s</div>' % posts))
print('largura', round(fim-X0), 'folga', round(FOLGA, 1))

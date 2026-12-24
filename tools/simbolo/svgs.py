"""Gera logo/oka-*.svg a partir de formas_*.json. Uso: python tools/simbolo/svgs.py <pasta_saida>"""
import json, os, sys
AQUI, OUT = os.path.dirname(os.path.abspath(__file__)), sys.argv[1]
C = dict(preto='#1E1F22', arg='#F2F2F2', palha='#D9BD8B', barro='#A66151', rio='#7BA1A6')
M, W, N = (json.load(open(os.path.join(AQUI, 'formas_%s.json' % n))) for n in ('mono', 'palavra', 'nome')); os.makedirs(OUT, exist_ok=True)
# papéis: rasgo, cheio, celula, ponto
COR = {'k1': ('preto', 'palha', 'arg', 'rio', 'barro'), 'k5': ('preto', 'rio', 'arg', 'palha', 'barro'), 'k9': ('arg', 'barro', 'preto', 'rio', 'palha'),
       'mono-preto': (None,)+('preto',)*4, 'mono-argila': (None,)+('arg',)*4}
PECA = {'simbolo': (M, dict(esq=1, k=2, cel=3, gota=4), '100 100 800 800', 'Símbolo Oka: O, K e A no mesmo círculo'),
        'palavra-dividida': (W, dict(o_esq=1, o_dir=3, k_sol=2, a_sol=2, gota=4), '20 170 960 510', 'oka, com o "o" dividido'),
        'palavra-materiais': (W, dict(o_lou=1, k_sol=2, a_vor=3, gota=4), '20 170 960 510', 'oka: rasgo, madeira e célula'),
        'taua-construido': (N, dict(o_lou=1, k_sol=2, a_sol=2, t_sol=2, a1_sol=2, u_sol=2, a_vor=3, gota=4), '20 170 2236 510', 'oka tauá: começa em rasgo, termina em célula')}
for p, (F, papel, vb, t) in PECA.items():
    for c, cs in COR.items():
        g = ''.join('<path id="%s" fill="%s" d="%s"/>\n' % (n, C[cs[i]], ''.join(F[n])) for n, i in papel.items())
        with open(os.path.join(OUT, 'oka-%s-%s.svg' % (p, c)), 'w', encoding='utf-8', newline='\n') as f:
            f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" role="img"><title>%s</title>\n<g fill-rule="evenodd">\n%s</g></svg>\n' % (vb, t.replace('"', '&quot;'), g))

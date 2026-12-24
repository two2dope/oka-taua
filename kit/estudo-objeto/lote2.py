"""Lote 2. Uso: lote2.py miolo <a|b|c|d> | lote2.py avor <1|2|3>"""
import sys; A2 = sys.argv[:]; sys.argv = ['mono.py', 'x']
exec(open('mono.py', encoding='utf-8').read().split("W = {")[0]); modo, q = A2[1], A2[2]
def nitido(m, r): return np.clip((suave(m, r)-.5)*max(r, 1.2)*1.1+.5, 0, 1)
if modo == 'miolo':
    k, xs = K(92); lado = disco & (X > xs); v = lado & (k > 21); baixo = v & (Y > 560) & (X < xs+46+30+(Y-467)*.66)
    d = {'k': liso(disco & (k < 0)), 'cel': melhor(v & ~baixo, c, N, 60, 940, 165, 18, 8, 25), 'gota': liso(baixo)}
    vz = ~O & disco & (X < c-G); tem = vz.any(1); vao = (X >= np.where(tem, vz.argmax(1), N)[:, None]) & (X < c)  # curva da Fraunces, sem gancho
    if q == 'c': vao = ((X-(c-G))/150)**2+((Y-500)/238)**2 < 1       # oval geométrica
    if q == 'd': vao = ((X-(c-G))/138)**2+((Y-500)/236)**2 < 1
    n, fr_ = {'a': (8, .7), 'b': (11, .68), 'c': (8, .7), 'd': (8, .7)}[q]
    y0, y1 = alt(meia); ps = (y1-y0)/(n-1+fr_); bar = meia & (((Y-y0) % ps) < ps*fr_)
    ext = nitido(bar, 7)                                              # pontas de fora macias
    if q == 'd':                                                      # aro fino em volta do miolo
        aro = (((X-(c-G))/164)**2+((Y-500)/262)**2 < 1) & (X < c-G); ext = np.maximum(ext, nitido(aro, 2))
    d['esq'] = ext*(1-nitido(vao, 2)); np.savez_compressed('m2_%s.npz' % q, **d)   # corte de dentro seco
else:
    a = letra('a', XS[2], B, SZ, WG)
    if q in '12': m = melhor(a, XS[2], N, 280, 680, 84, 14, 3, 30)
    if q == '1': d = {'a': m}
    if q == '2':                                                      # mesma trama, celulas alternadas em outra cor
        orig = celulas; guarda = []
        def celulas(sil, S, gap, r): guarda.append(S); return orig(sil, S, gap, r)
        m = melhor(a, XS[2], N, 280, 680, 84, 11, 3, 30); S = np.asarray(guarda[-1], np.float32)
        lab = np.stack([(X-x)**2+(Y-y)**2 for x, y in S]).argmin(0); print([tuple(map(int, p)) for p in S])
        o = np.argsort(S[:, 1]); t = np.isin(lab, o[[1, 4, 8]]); d = {'a': m*~t, 'b': m*t}
    if q == '3':                                                      # tela: moldura cheia, celulas vazadas
        a = letra('a', XS[2], B, SZ, 900); import math
        dentro = suave(a, 9) > .93; h = melhor(dentro, XS[2], N, 280, 680, 60, 10, 3, 30); d = {'a': solido(a)*(1-h)}
    np.savez_compressed('av_%s.npz' % q, **d)

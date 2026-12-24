"""Lote 1: camadas da palavra e da letra O (máscaras), coloridas depois. Uso: lote.py camadas <grupo> | lote.py cards"""
import sys, os, json, io, base64
A0 = sys.argv[:]; sys.argv = ['x', 'nada']
src = open('marcas2.py', encoding='utf-8').read().split("q = sys.argv[1]")[0]; exec(src); sys.argv = A0
def melhor(sil, x0, x1, y0, y1, p, gap, r, seeds, k=.3):
    """Sorteia sementes e fica com o arranjo de células mais parelhas (sem lasca)."""
    ys, xs = np.nonzero(sil[::5, ::5]); P = np.stack([xs*5, ys*5], 1).astype(np.float32); best = None
    for s in range(seeds):
        S = np.asarray(grade(x0, x1, y0, y1, p, k, s), np.float32)
        for _ in range(3):  # aproxima do centro da célula e tira as pequenas
            lab = ((P[:, None]-S[None])**2).sum(2).argmin(1); n = np.bincount(lab, minlength=len(S)); m = n > .5*np.median(n[n > 0])
            C2 = np.stack([np.bincount(lab, P[:, i], len(S))/np.maximum(n, 1) for i in (0, 1)], 1); S = (S*.55+C2*.45)[m].astype(np.float32)
        lab = ((P[:, None]-S[None])**2).sum(2).argmin(1); n = np.bincount(lab, minlength=len(S)); q = n.min()/n.mean()
        if best is None or q > best[0]: best = (q, S)
    return celulas(sil, best[1], gap, r)[0]
SZ, B, WG = 590, 640, 800
f = fr(SZ, WG); w = [f.getlength(c) for c in 'oka']; x = (N-sum(w))/2; XS = [x, x+w[0], x+w[0]+w[1]]
def meio(m): q = np.nonzero(m.any(0))[0]; return (q[0]+q[-1])/2
def alt(m): q = np.nonzero(m.any(1))[0]; return q[0], q[-1]
def barras(m, n, frac=.68, r=4):
    a, b = alt(m); ps = (b-a)/(n-1+frac); return rasgo(m, a, ps, ps*frac, r)
def grupo(g):
    d = {}
    if g == 'w':
        o, k, a = [letra(c, X0, B, SZ, WG) for c, X0 in zip('oka', XS)]; c = meio(o)
        d.update(o_sol=solido(o), k_sol=solido(k), a_sol=solido(a), o_lou=barras(o, 7), a_lou=barras(a, 7), k_lou=barras(k, 11))
        d['o_esq'] = barras(o & (X < c-5), 7); d['o_dir'] = melhor(o & (X > c+5), c, c+200, 280, 680, 88, 10, 4, 30)
        d['gota'] = solido((X-(XS[2]+w[2]*.47))**2+(Y-(B-SZ*.655))**2 < 38**2)
    if g == 'v':
        o, a = letra('o', XS[0], B, SZ, WG), letra('a', XS[2], B, SZ, WG)
        d['a_vor'] = melhor(a, XS[2], N, 280, 680, 84, 9, 3, 30); d['o_vor'] = melhor(o, 0, XS[1], 280, 680, 88, 10, 4, 30)
    if g == 's':
        im = Image.new('L', (N, N), 0); D = ImageDraw.Draw(im); F2 = fr(1560, 800); bb = D.textbbox((0, 0), 'o', font=F2)
        D.text(((N-bb[0]-bb[2])/2, (N-bb[1]-bb[3])/2), 'o', font=F2, fill=255); O = np.asarray(im) > 128; c = meio(O); d['c'] = np.array(c)
        d['esq'] = barras(O & (X < c-10), 8, .7, 8); d['dir'] = melhor(O & (X > c+10), c, N, 60, 940, 190, 22, 9, 40)
        d['esq_sol'] = suave(O & (X < c-10), 2); d['gota'] = solido((X-500)**2+(Y-500)**2 < 62**2)
    np.savez_compressed('cam_%s.npz' % g, **d)
if __name__ == '__main__' and A0[1] == 'camadas': grupo(A0[2])

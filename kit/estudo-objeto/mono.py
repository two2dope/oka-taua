"""Monograma: O (contorno), K (hastes à direita), A (vão da perna com a gota). Uso: mono.py 1..5"""
import sys; A1 = sys.argv[:]; sys.argv = ['lote.py', 'nada']
exec(open('lote.py', encoding='utf-8').read().split("if __name__")[0]); q = A1[1]
im = Image.new('L', (N, N), 0); D = ImageDraw.Draw(im); F2 = fr(1560, 800); bb = D.textbbox((0, 0), 'o', font=F2)
D.text(((N-bb[0]-bb[2])/2, (N-bb[1]-bb[3])/2), 'o', font=F2, fill=255); O = np.asarray(im) > 128
esq = np.where(O.any(1), O.argmax(1), N); dr = np.where(O.any(1), N-1-O[:, ::-1].argmax(1), -1)
disco = (X >= esq[:, None]) & (X <= dr[:, None]); c = meio(O); G = 11
def seg(a, b):
    (x1, y1), (x2, y2) = a, b; L2 = (x2-x1)**2+(y2-y1)**2; t = np.maximum(0, ((X-x1)*(x2-x1)+(Y-y1)*(y2-y1))/L2); return np.hypot(X-x1-t*(x2-x1), Y-y1-t*(y2-y1))
def K(w, no=505, dx=300, dy=330):
    """Distância com sinal às hastes: haste vertical colada na divisão, braço e perna saindo do nó."""
    xs = c+G+w/2; h = abs(X-xs)-w/2; b = seg((xs+w*.1, no), (xs+dx, no-dy))-w*.47; p = seg((xs+w*.55, no-38), (xs+dx, no+dy))-w*.5
    return np.where(X < c+G, 999, np.minimum(np.minimum(h, b), p)), xs
def ripas(m, n, frac=.7, r=8, vao=True):
    """Barras com corte reto na abertura do O, medido no meio de cada barra."""
    y0, y1 = alt(m); ps = (y1-y0)/(n-1+frac); R = np.zeros((N, N), bool)
    for i in range(n):
        t = y0+i*ps; ym = int(t+ps*frac/2); lim = c-G
        if vao:
            v = np.nonzero(~O[ym, :int(c)] & disco[ym, :int(c)])[0]
            if len(v) and c-v[0] > 60: lim = v[0]
        R |= m & (Y >= t) & (Y < t+ps*frac) & (X < lim)
    return np.clip((suave(R, r)-.5)*r*.9+.5, 0, 1)
def liso(m, r=7): return np.clip((suave(m, r)-.5)*r*.9+.5, 0, 1)
meia = disco & (X < c-G); d = {'esq': ripas(meia, 8), 'esq_cheio': ripas(meia, 8, vao=False)}
def gota(x, y, r): return solido((X-x)**2+(Y-y)**2 < r*r)
W = {'1': 96, '2': 60, '3': 118, '4': 104, '5': 92}.get(q, 92); k, xs = K(W); lado = disco & (X > xs)
v = lado & (k > 21); baixo = v & (Y > 560) & (X < xs+W/2+30+(Y-467)*.66)
if q == '2': d['cel'] = melhor(disco & (X > c+G) & (k > 0) & ~((X > xs+130) & (Y < 260) & (X < xs+175)), c, N, 60, 940, 185, 18, 8, 25)
elif q == '3': d['k'] = melhor(disco & (k < 0), c, N, 60, 940, 150, 16, 7, 25); d['cel'] = liso(v & ~baixo); d['gota'] = liso(baixo)
elif q == '4': d['k'] = liso(disco & (k < 0)); d['gota'] = liso(baixo & (Y > 640) & (Y < 712), 5)
elif q == '5': d['k'] = liso(disco & (k < 0)); d['cel'] = melhor(v & ~baixo, c, N, 60, 940, 165, 18, 8, 25); d['gota'] = liso(baixo)
elif q == 's': d['dir'] = np.load('cam_s.npz')['dir']; d['gota'] = gota(507, 500, 46); d['esq_sol'] = np.load('cam_s.npz')['esq_sol']; np.savez_compressed('cam_s.npz', **d); sys.exit()
np.savez_compressed('mono_%s.npz' % q, **d)

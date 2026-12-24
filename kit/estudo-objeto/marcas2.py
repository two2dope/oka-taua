"""Rodada 2: rasgo reto (Louver) contra célula (Voronoi) na mesma silhueta. Uso: marcas2.py 1|2|3|folha"""
import sys, marcas as M
from marcas import *
N = 1000; M.N = N
Y, X = np.mgrid[0:N, 0:N].astype(np.float32)
def voro(sil, S, gap, r, minimo=.45):
    """Tira a semente cuja célula ficou lasca; as vizinhas ocupam o lugar."""
    S = [tuple(s) for s in S]
    y, x = np.nonzero(sil[::4, ::4]); P = np.stack([x*4, y*4], 1).astype(np.float32)
    while True:
        lab = ((P[:, None]-np.asarray(S, np.float32)[None])**2).sum(2).argmin(1); n = np.bincount(lab, minlength=len(S))
        S2 = [s for s, k in zip(S, n) if k]; n = n[n > 0]; k = n.argmin()
        if n[k] >= minimo*np.median(n) or len(S2) < 4: return celulas(sil, S2, gap, r)[0]
        S = S2[:k]+S2[k+1:]
def rasgo(sil, y0, passo, cheio, r=5):
    m = sil & (((Y-y0) % passo) < cheio); return np.clip((suave(m, r)-.5)*r*.9+.5, 0, 1)
def solido(sil): return suave(sil, 1)
def monta(camadas):
    im = np.empty((N, N, 3)); im[:] = rgb(PRETO)
    for a, c in camadas: im = im*(1-a[..., None])+np.array(rgb(c))*a[..., None]
    return Image.fromarray(im.astype('uint8'))
def letra(ch, x, base, size, w=800):
    im = Image.new('L', (N, N), 0); ImageDraw.Draw(im).text((x, base), ch, font=fr(size, w), fill=255, anchor='ls'); return np.asarray(im) > 128
def grade(x0, x1, y0, y1, p, k, seed):
    g = np.random.default_rng(seed); return [(x+g.uniform(-k, k)*p, y+g.uniform(-k, k)*p) for j, y in enumerate(np.arange(y0, y1+p, p)) for x in np.arange(x0+(j % 2)*p/2, x1+p, p)]
def r1():
    sz = 560; f = fr(sz, 800); w = [f.getlength(c) for c in 'oka']; x = (N-sum(w))/2; b = 640
    o, k, a = letra('o', x, b, sz), letra('k', x+w[0], b, sz), letra('a', x+w[0]+w[1], b, sz)
    g = (X-(x+w[0]+w[1]+w[2]*.5))**2+(Y-(b-sz*.66))**2 < 36**2
    return monta([(rasgo(o, b-286, 37, 25, 3), ARG), (solido(k), PALHA), (voro(a, grade(x+w[0]+w[1], N, 300, 700, 80, .30, 9), 11, 4), ARG), (solido(g), BARRO)])
def r2():
    cx, base, T, R = 500, 850, 150, 350
    im = Image.new('L', (N, N), 0); d = ImageDraw.Draw(im)
    d.polygon([(cx, T), (cx-R*.52, T+215), (cx-R, T+470), (cx-R, base), (cx, base)], fill=255); e = np.asarray(im) > 128
    im = Image.new('L', (N, N), 0); d = ImageDraw.Draw(im)
    d.polygon([(cx, base), (cx, T)]+[(cx+R*math.sin(t), base-(base-T)*(1-(t/(math.pi/2))**2.3)) for t in np.linspace(0, math.pi/2, 80)], fill=255); v = np.asarray(im) > 128
    po = (abs(X-cx) < 92) & (Y > 640) | ((X-cx)**2+(Y-640)**2 < 92**2) & (X >= cx) | (X < cx) & (cx-X < 92-np.maximum(0, 640-Y)) & (Y > 548)
    fe = abs(X-cx) < 9
    return monta([(rasgo(e & ~po & ~fe & (Y > 196), 210, 59.3, 40), PALHA), (voro(v & ~po & ~fe, grade(cx, 900, 150, 900, 118, .34, 3), 17, 7), ARG)])
def r3():
    c = 500; r = np.hypot(X-c, Y-c); oc = np.maximum(np.maximum(abs(X-c), abs(Y-c)), (abs(X-c)+abs(Y-c))/math.sqrt(2))
    e = (X < c-9) & (oc < 385) & (oc > 170); v = (X > c+9) & (r < 385) & (r > 170); g = np.random.default_rng(12); S = []
    for R, n in ((225, 5), (330, 7)):
        for i in range(n):
            t = -math.pi/2+math.pi*(i+.5+g.uniform(-.28, .28))/n; q = R+g.uniform(-22, 22); S.append((c+q*math.cos(t), c+q*math.sin(t)))
    return monta([(rasgo(e, 115, 88.4, 62.8, 7), PALHA), (voro(v, S, 18, 8), ARG), (solido((r < 62)), BARRO)])
q = sys.argv[1]
if q in '123': [r1, r2, r3][int(q)-1]().save('m2_%s.png' % q)
else:
    ims = [Image.open('m2_%d.png' % k) for k in (1, 2, 3)]; fo = Image.new('RGB', (2320, 1100), '#E4E0DA'); d = ImageDraw.Draw(fo)
    for k, (i, n) in enumerate(zip(ims, ['1  Palavra construída', '2  Oca', '3  O anel'])):
        x = 40+k*760; fo.paste(i.resize((720, 720), Image.LANCZOS), (x, 40)); d.text((x, 785), n, font=dm(34), fill=ARO); px = x
        for s in (180, 96, 48, 32):
            a, m = redondo(i, s); fo.paste(a, (px, 860), m); px += s+30
    fo.save('marcas2.png')

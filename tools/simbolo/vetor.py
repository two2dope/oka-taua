"""Marca Oka em curvas. Gera formas.json: {nome: [caminho SVG por parte]}. Uso: vetor.py mono|palavra|nome (nome depende de formas_palavra.json)"""
import sys, json, math, re
from build123d import Face, Edge, Wire, Vector, Vertex
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.gp import gp_Pnt, gp_Vec
GL = json.load(open('glifos.json')); U = GL['upm']
def poli(ps):
    if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ps, ps[1:]+ps[:1])) < 0: ps = ps[::-1]   # mesma normal, senão a união falha
    return Face(Wire.make_polygon([Vector(*p) for p in ps], close=True))
def ret(x0, y0, x1, y1): return poli([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
def elipse(x, y, a, b):
    from build123d import Plane
    r = Plane.XY if a >= b else Plane(origin=(0, 0, 0), x_dir=(0, 1, 0), z_dir=(0, 0, 1))
    e = Edge.make_ellipse(max(a, b), min(a, b), r); return Face(Wire([e])).moved(__import__('build123d').Location((x, y, 0)))
def faces(s):
    if s is None: return []
    return [f for t in s for f in faces(t)] if isinstance(s, (list, tuple)) else [f for f in s.faces() if f.area > 60]
def corta(fs, *b): return faces([f.cut(*b) for f in faces(fs)])
def cruza(fs, b): return faces([f.intersect(b) for f in faces(fs)])
def une(fs):
    fs = faces(fs); return faces(fs[0].fuse(*fs[1:]).clean()) if len(fs) > 1 else fs
def contorno(ch, x, y, s, qual=None):
    ws = []
    for segs in GL[ch]:
        P = lambda p: Vector(x+p[0]*s, y-p[1]*s)
        ws.append(Wire([Edge.make_line(*map(P, g)) if len(g) == 2 else Edge.make_bezier(*map(P, g)) for g in segs]))
    ws.sort(key=lambda w: -Face(w).area); return ws
def sinal(segs): return sum(g[0][0]*g[-1][1]-g[-1][0]*g[0][1] for g in segs) > 0
def glifo(ch, x, y, s):
    """Contorno no mesmo sentido soma; no sentido contrário, fura."""
    cs = GL[ch]; m = max(cs, key=lambda c: abs(sum(g[0][0]*g[-1][1]-g[-1][0]*g[0][1] for g in c))); F = []; B = []
    for c in cs:
        P = lambda p: Vector(x+p[0]*s, y-p[1]*s)
        (F if sinal(c) == sinal(m) else B).append(Face(Wire([Edge.make_line(*map(P, g)) if len(g) == 2 else Edge.make_bezier(*map(P, g)) for g in c])))
    F = une(F); return corta(F, *B) if B else F
def pts(e):
    c = BRepAdaptor_Curve(e.wrapped); return c, c.FirstParameter(), c.LastParameter()
def d1(c, t):
    p, v = gp_Pnt(), gp_Vec(); c.D1(t, p, v); return (p.X(), p.Y()), (v.X(), v.Y())
def quinas(f, ang=14):
    """Vértices em que a direção muda de fato (os nós lisos da letra ficam de fora)."""
    o = []
    for v in f.vertices():
        ts = []
        for e in f.edges():
            c, a, b = pts(e)
            for t, s in ((a, 1), (b, -1)):
                p, d = d1(c, t)
                if math.dist(p, (v.X, v.Y)) < 1e-3: n = math.hypot(*d) or 1; ts.append((s*d[0]/n, s*d[1]/n))
        if len(ts) == 2:
            k = max(-1, min(1, ts[0][0]*ts[1][0]+ts[0][1]*ts[1][1]))
            if 180-math.degrees(math.acos(k)) > ang: o.append(v)
    return o
def macia(fs, r, filtro=None):
    out = []
    for f in faces(fs):
        q = [v for v in quinas(f) if not filtro or filtro(v.X, v.Y)]
        try: g = f.fillet_2d(r, q); assert g.is_valid and g.area > .5*f.area; out.append(g); continue
        except Exception: pass
        for p in [(v.X, v.Y) for v in q]:
            for k in (1, .7, .45, .25):
                try:
                    v = min(f.vertices(), key=lambda v: math.dist((v.X, v.Y), p)); assert math.dist((v.X, v.Y), p) < .01
                    g = f.fillet_2d(r*k, [v]); assert g.is_valid and g.area > .5*f.area; f = g; break
                except Exception: pass
            else: print('  quina viva em', [round(z) for z in p])
        out.append(f)
    return out
def caminho(f):
    s = ''
    for w in f.wires():
        cur = None
        for e in w.order_edges():
            c, a, b = pts(e); pa, pb = d1(c, a)[0], d1(c, b)[0]
            if cur is None:
                n = [d1(*(lambda q: (q[0], t))(pts(e2)))[0] for e2 in w.order_edges()[1:2] for t in pts(e2)[1:]]
                if n and min(math.dist(pa, z) for z in n) < min(math.dist(pb, z) for z in n): a, b, pa, pb = b, a, pb, pa
                s += 'M%.2f %.2f' % pa
            elif math.dist(pb, cur) < math.dist(pa, cur): a, b, pa, pb = b, a, pb, pa
            cur = pb
            if str(e.geom_type).endswith('LINE') and 'SP' not in str(e.geom_type): s += 'L%.2f %.2f' % pb; continue
            n = max(1, math.ceil(abs(b-a)/.8)) if 'CIRC' in str(e.geom_type) or 'ELL' in str(e.geom_type) else 2
            for i in range(n):
                t0, t1 = a+(b-a)*i/n, a+(b-a)*(i+1)/n; (p, u), (q, v) = d1(c, t0), d1(c, t1); h = (t1-t0)/3
                s += 'C%.2f %.2f %.2f %.2f %.2f %.2f' % (p[0]+u[0]*h, p[1]+u[1]*h, q[0]-v[0]*h, q[1]-v[1]*h, *q)
        s += 'Z'
    return s
def ripas(fs, n, frac, y0, y1):
    ps = (y1-y0)/(n-1+frac); return faces([cruza(fs, ret(-50, y0+i*ps, 1050, y0+(i+frac)*ps)) for i in range(n)])
def voronoi(fs, S, gap):
    out = []
    for i, (x, y) in enumerate(S):
        P = [(-200, -200), (1200, -200), (1200, 1200), (-200, 1200)]
        for j, (u, v) in enumerate(S):
            if i == j: continue
            d = math.dist((x, y), (u, v)); nx, ny = (u-x)/d, (v-y)/d; lim = ((x+u)/2-nx*gap/2)*nx+((y+v)/2-ny*gap/2)*ny; Q = []
            for a, b in zip(P, P[1:]+P[:1]):
                da, db = a[0]*nx+a[1]*ny-lim, b[0]*nx+b[1]*ny-lim
                if da <= 0: Q.append(a)
                if da*db < 0: k = da/(da-db); Q.append((a[0]+(b[0]-a[0])*k, a[1]+(b[1]-a[1])*k))
            P = Q
        out += cruza(fs, poli(P))
    return out
def faixa(x1, y1, x2, y2, h, L=900):
    d = math.dist((x1, y1), (x2, y2)); ux, uy = (x2-x1)/d, (y2-y1)/d; a, b = (x1, y1), (x1+ux*L, y1+uy*L)
    return poli([(a[0]-uy*h, a[1]+ux*h), (b[0]-uy*h, b[1]+ux*h), (b[0]+uy*h, b[1]-ux*h), (a[0]+uy*h, a[1]-ux*h)])
def move(ds, dx):
    """Desloca na horizontal caminhos que só usam M, L, C e Z absolutos."""
    def um(d):
        i = [0]
        def n(m): v = float(m.group())+(0 if i[0] % 2 else dx); i[0] += 1; return '%.2f' % v
        return re.sub(r'-?\d+\.?\d*', n, d)
    return [um(d) for d in ds]
if __name__ == '__main__' and sys.argv[1] == 'mono':
    s = 1560/U; w = contorno('o', 0, 0, s)[0]; b = w.bounding_box(); disco = Face(contorno('o', 500-(b.min.X+b.max.X)/2, 500-(b.min.Y+b.max.Y)/2, s)[0])
    b = disco.bounding_box(); y0, y1, G, c = b.min.Y, b.max.Y, 11, 500; e = c-G; xs = c+G+46
    meia = cruza(disco, ret(0, 0, e, 1000)); R = macia(ripas(meia, 8, .7, y0, y1), 9)
    esq_lado = ret(0, 0, e, 1000); aro = cruza(elipse(e, 500, 148, 226), esq_lado); vao = macia(cruza(elipse(e, 500, 122, 200), ret(0, 0, e-24, 1000)), 5)
    esq = corta(une(R+aro), *vao)
    def K(m): return une([ret(xs-46-(G*2 if m else 0), -50, xs+46+m, 1050), faixa(xs+9, 505, xs+300, 175, 43+m), faixa(xs+20, 421, xs+300, 835, 46+m)])
    kk = K(0); print('K em', len(kk), 'peça'); assert len(kk) == 1; k = macia(cruza(disco, kk[0]), 9)
    vz = corta(cruza(disco, ret(xs, 0, 1000, 1000)), *K(22)); vz.sort(key=lambda f: f.center().Y); print('vaos', len(vz), [round(f.area) for f in vz])
    J = json.load(open('sem2.json')); cel = macia(voronoi(vz[:-1], J['cel'], 18), 9); gota = macia(vz[-1:], 9)
    F = dict(esq=esq, k=k, cel=cel, gota=gota)
elif sys.argv[1] == 'nome':
    # "oka tauá": o em rasgo, último a em célula. Reusa a palavra aprovada; só t e u vêm da fonte.
    s = 590/U; W = json.load(open('formas_palavra.json')); XS = json.load(open('sem.json'))['XS']
    def lados(ch, x): b = [f.bounding_box() for f in glifo(ch, x, 640, s)]; return min(q.min.X for q in b), max(q.max.X for q in b)
    folga = lados('a', XS[2])[0]-lados('k', XS[1])[1]; fim = lados('a', XS[2])[1]; X = []
    for ch, g in (('t', 118), ('a', folga+4), ('u', folga+6), ('a', folga+6)):
        X.append(fim+g-lados(ch, 0)[0]); fim = lados(ch, X[-1])[1]
    d1_, d2_ = X[1]-XS[2], X[3]-XS[2]; print('x de', round(lados('o', XS[0])[0], 1), 'a', round(fim, 1))
    F = dict(o_lou=W['o_lou'], k_sol=W['k_sol'], a_sol=W['a_sol'], t_sol=glifo('t', X[0], 640, s), a1_sol=move(W['a_sol'], d1_),
             u_sol=glifo('u', X[2], 640, s), a_vor=move(W['a_vor'], d2_), gota=move(W['gota'], d2_))
else:
    s = 590/U; J = json.load(open('sem.json')); X = J['XS']; o, k, a = [glifo(ch, x, 640, s) for ch, x in zip('oka', X)]
    b = o[0].bounding_box(); c = (b.min.X+b.max.X)/2; y0, y1 = b.min.Y, b.max.Y
    # juntas do "a" postas à mão: haste separada do bojo, sem ponta fina junto do miolo
    SA = [(722, 458), (772, 392), (882, 396), (874, 456), (884, 512), (882, 606), (768, 516), (694, 552), (708, 636), (766, 640)]
    F = dict(o_lou=macia(ripas(o, 7, .68, y0, y1), 5), o_esq=macia(ripas(cruza(o, ret(0, 0, c-5, 1000)), 7, .68, y0, y1), 5),
             o_dir=macia(voronoi(cruza(o, ret(c+5, 0, 1000, 1000)), J['o'], 10), 5), k_sol=k, a_sol=a, a_vor=macia(voronoi(a, SA, 14), 4), gota=[elipse(J['gx'], 640-590*.655, 38, 38)])
F = {n: [f if isinstance(f, str) else caminho(f) for f in v] for n, v in F.items()}
json.dump(F, open('formas_%s.json' % sys.argv[1], 'w')); print({n: len(v) for n, v in F.items()})

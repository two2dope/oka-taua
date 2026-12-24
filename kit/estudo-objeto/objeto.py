"""Teste de direção: a arte como objeto (casco chanfrado, painel, trama, pinus). Texto e logo vêm do build_kit."""
import sys, os, math, random, base64, io
SC = os.path.dirname(os.path.abspath(__file__)); V = r'C:\Users\thomaz\Projetos\02_design-marcas\virtual'
OUT = os.path.join(SC, 'obj'); os.makedirs(OUT, exist_ok=True)
sys.argv = ['x', os.path.join(V, 'fonts_dl'), os.path.join(SC, 'kit')]
sys.path.insert(0, os.path.join(V, 'tools'))
from build_kit import txt, wordmark, FR, DM, DM4, C, fmt, bar
import pymupdf
from PIL import Image
G = dict(casco='#33363B', luz='#4A4E54', sombra='#222428', fundo='#26282C', pinus='#DDBB8E', pinus_l='#E9CDA6', pinus_s='#B98F5F', veio='#C79F6E', chao='#E4E0DA')

def mix(a, b, t):
    A = [int(a[i:i+2], 16) for i in (1, 3, 5)]; B = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(round(x + (y - x) * t) for x, y in zip(A, B))
def poly(p, fill): return '<path fill="%s" d="M%sZ"/>' % (fill, 'L'.join('%s %s' % (fmt(x), fmt(y)) for x, y in p))
def cham(x, y, w, h, c): return [(x+c, y), (x+w-c, y), (x+w, y+c), (x+w, y+h-c), (x+w-c, y+h), (x+c, y+h), (x, y+h-c), (x, y+c)]

def casco(x, y, w, h, c, b, cor):
    """Moldura chanfrada com 8 facetas e painel encaixado."""
    o, i = cham(x, y, w, h, c), cham(x+b, y+b, w-2*b, h-2*b, c - b*0.42)
    tons = [G['luz'], mix(G['casco'], G['luz'], .3), G['casco'], G['sombra'], G['sombra'], mix(G['casco'], G['sombra'], .5), G['casco'], mix(G['casco'], G['luz'], .8)]
    s = ''.join(poly([o[k], o[(k+1) % 8], i[(k+1) % 8], i[k]], tons[k]) for k in range(8))
    r = 7; j = cham(x+b+r, y+b+r, w-2*b-2*r, h-2*b-2*r, c - b*0.42 - r*0.42)
    return s + poly(i, G['sombra']) + poly(j, cor), j

def parafuso(x, y, r, cor):
    esc, clr = mix(cor, '#000000', .35), mix(cor, '#FFFFFF', .22)
    hexa = [(x + r*.5*math.cos(math.pi/3*k + .3), y + r*.5*math.sin(math.pi/3*k + .3)) for k in range(6)]
    return '<circle cx="%s" cy="%s" r="%s" fill="%s"/><circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (fmt(x), fmt(y), r, esc, fmt(x), fmt(y), r*.82, clr) + poly(hexa, esc)

def corta(P, nx, ny, d):  # mantém nx*x+ny*y <= d
    R = []
    for k in range(len(P)):
        a, b = P[k], P[(k+1) % len(P)]; da = nx*a[0]+ny*a[1]-d; db = nx*b[0]+ny*b[1]-d
        if da <= 0: R.append(a)
        if da*db < 0: t = da/(da-db); R.append((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t))
    return R

def redondo(P, r, fill):
    Q = [p for k, p in enumerate(P) if math.dist(p, P[k-1]) > 1.5]
    if len(Q) < 3: return ''
    d = ''
    for k, p in enumerate(Q):
        a, b = Q[k-1], Q[(k+1) % len(Q)]; la, lb = math.dist(a, p), math.dist(b, p); ra, rb = min(r, la*.45), min(r, lb*.45)
        u = (p[0]+(a[0]-p[0])*ra/la, p[1]+(a[1]-p[1])*ra/la); v = (p[0]+(b[0]-p[0])*rb/lb, p[1]+(b[1]-p[1])*rb/lb)
        d += '%s%s %sQ%s %s %s %s' % ('L' if d else 'M', fmt(u[0]), fmt(u[1]), fmt(p[0]), fmt(p[1]), fmt(v[0]), fmt(v[1]))
    return '<path fill="%s" d="%sZ"/>' % (fill, d)

def trama(reg, nx, ny, gap, cor, seed=4, forca=.62, some=None, inverte=False):
    """Voronoi que nasce como grade reta (industrial) e se solta até virar célula (orgânico)."""
    random.seed(seed); x0 = min(p[0] for p in reg); x1 = max(p[0] for p in reg); y0 = min(p[1] for p in reg); y1 = max(p[1] for p in reg)
    dx, dy = (x1-x0)/nx, (y1-y0)/ny; S = []
    for j in range(-1, ny+1):
        for i in range(-1, nx+1):
            t = min(1, max(0, (i+.5)/nx)); t = 1-t if inverte else t; k = max(0, (t-.22)/.78)**1.2*forca
            S.append((x0+(i+.5+random.uniform(-k, k))*dx, y0+(j+.5+random.uniform(-k, k))*dy, i, j, t))
    s = ''; esc = mix(cor, '#000000', .5); cl = mix(cor, '#FFFFFF', .16)
    for a in S:
        P = list(reg)
        for b in S:
            if a is b: continue
            d = math.hypot(b[0]-a[0], b[1]-a[1])
            if d > 4.5*max(dx, dy): continue
            u, v = (b[0]-a[0])/d, (b[1]-a[1])/d
            P = corta(P, u, v, u*(a[0]+b[0])/2+v*(a[1]+b[1])/2-gap/2)
            if len(P) < 3: break
        if len(P) < 3: continue
        area = abs(sum(P[k-1][0]*P[k][1]-P[k][0]*P[k-1][1] for k in range(len(P))))/2
        if area < dx*dy*.3 or (some and random.random() < some(a[4], (a[3]+.5)/ny)): continue
        r = 7 + 16*a[4]
        s += redondo([(p[0], p[1]+3) for p in P], r, cl) + redondo(P, r, esc)
    return s

def pinus(x, y, w, h, c=0, seed=1, deitado=True, topo=0):
    """Ripa de pinus em cor chapada, veios longos e chanfro."""
    random.seed(seed); s = poly(cham(x, y, w, h, c) if c else [(x, y), (x+w, y), (x+w, y+h), (x, y+h)], G['pinus'])
    L, A = (w, h) if deitado else (h, w); n = max(3, int(A/13))
    for k in range(1, n):
        o = A*k/n + random.uniform(-3, 3); q = random.uniform(-6, 6); e = random.uniform(1.2, 2.8)
        i0 = c + 2 + random.uniform(0, L*.12); i1 = L - c - 2 - random.uniform(0, L*.12)
        o = min(max(o, 9), A-9); q = max(min(q, A-6-o), 6-o)
        pt = lambda l, a: (x+l, y+a) if deitado else (x+a, y+l)
        p = [pt(i0, o), pt(i0+(i1-i0)*.33, o+q), pt(i0+(i1-i0)*.66, o-q*.6), pt(i1, o)]
        s += '<path fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" d="M%s %sC%s"/>' % (G['veio'], fmt(e), fmt(p[0][0]), fmt(p[0][1]), ' '.join('%s %s' % (fmt(a), fmt(b)) for a, b in p[1:]))
    if topo and deitado: s += '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (fmt(x+c), fmt(y), fmt(w-2*c), topo, G['pinus_l'])
    return s

def rasgos(x, y, w, n, h, gap, cor):
    return ''.join(bar(x, y+k*(h+gap)+2, w, h, mix(cor, '#FFFFFF', .16)) + bar(x, y+k*(h+gap), w, h, mix(cor, '#000000', .5)) for k in range(n))

def salva(n, W, H, bg, body):
    s = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"><rect width="%d" height="%d" fill="%s"/>%s</svg>' % (W, H, W, H, W, H, bg, body)
    open(os.path.join(OUT, n+'.svg'), 'w', encoding='utf-8').write(s)
    pymupdf.open(stream=s.encode(), filetype='svg')[0].get_pixmap().save(os.path.join(OUT, n+'.png'))

def berco(x, y, w, h, seed=3):
    """Berço de madeira: dois montantes e travessa, como o da Okabox."""
    return pinus(x+70, y+h*.42, w-140, h*.34, 0, seed, True, 8) + pinus(x, y, 118, h, 14, seed+1, False) + pinus(x+w-118, y, 118, h, 14, seed+2, False)

T = lambda *a, **k: txt(*a, **k)[0]
A = C['aro']; W, H = 1080, 1350
# ---- Post 1: o anúncio é o painel frontal de um objeto
def post1():
    b = '<rect x="0" y="1168" width="1080" height="182" fill="%s"/>' % mix(G['chao'], '#000000', .1)
    b += '<ellipse cx="540" cy="1262" rx="440" ry="20" fill="%s"/>' % mix(G['chao'], '#000000', .24)
    c, j = casco(60, 70, 960, 1090, 120, 40, A); b += berco(150, 1096, 780, 164) + c
    b += trama(cham(150, 156, 780, 318, 52), 9, 4, 15, A, 11)
    for x, y in ((166, 1016), (914, 1016)): b += parafuso(x, y, 17, C['ocre'])
    b += wordmark(158, 700, 186, C['arg'], C['palha'])[0] + T(DM, 'ESTÚDIO CRIATIVO', 164, 764, 30, C['palha'], 10)
    b += T(DM4, 'Uma ideia, várias linguagens,', 164, 890, 50, C['arg']) + T(DM4, 'um projeto só seu.', 164, 954, 50, C['arg'])
    b += T(DM, 'POR THOMÁZ FIRMO · MOGI GUAÇU', 540, 1056, 21, C['palha'], 6, 'middle')
    salva('obj-post-01', W, H, G['chao'], b)
# ---- Post 2: estante modular, três módulos entre montantes de pinus
def post2():
    b = T(DM, 'TRÊS NOMES, UM ESTÚDIO', 96, 100, 28, A, 9)
    b += '<rect x="0" y="1286" width="1080" height="64" fill="%s"/>' % mix(G['chao'], '#000000', .1)
    b += pinus(70, 146, 62, 1176, 0, 5, False) + pinus(948, 146, 62, 1176, 0, 6, False)
    dados = [('oka', 'O QUE SE CONSTRÓI', 'Madeira, impressão 3D, objeto, display.', G['casco'], C['ocre']),
             ('tauá', 'O QUE SE VÊ', 'Marca, artes visuais, foto, vídeo, campanha.', C['barro'], C['arg']),
             ('mutirão', 'COMO TRABALHAMOS', 'Junto com você, da conversa à entrega.', A, C['palha'])]
    for i, (n, r, d, cor, ac) in enumerate(dados):
        y = 170 + i*376
        b += pinus(110, y+312, 860, 34, 0, 20+i, True, 7)
        b += poly(cham(132, y, 816, 312, 46), mix(cor, '#000000', .4)) + poly(cham(139, y+7, 802, 298, 43), cor)
        reg = cham(640, y+38, 264, 150, 26)
        b += rasgos(640, y+44, 264, 5, 14, 17, cor) if i == 0 else trama(reg, 5, 3, 12, cor, 8, .62) if i == 1 else trama(reg, 7, 3, 11, cor, 5, .7)
        b += T(FR, n, 186, y+158, 122, C['arg']) + T(DM, r, 190, y+208, 25, ac, 7) + T(DM4, d, 190, y+258, 32, C['arg'])
        for x in (101, 979): # nó impresso prende a prateleira ao montante
            b += poly(cham(x-39, y+286, 78, 82, 16), G['casco']) + parafuso(x, y+327, 13, G['luz'])
    salva('obj-post-02', W, H, G['chao'], b)
# ---- Destaque: miolo cabe no círculo do Instagram
def destaque():
    b, j = casco(90, 510, 900, 900, 210, 46, A)
    b += trama(cham(290, 640, 500, 170, 44), 6, 2, 14, A, 9)
    b += T(FR, 'oka', 540, 1050, 250, C['arg'], 0, 'middle') + T(DM, 'O QUE SE CONSTRÓI', 540, 1140, 32, C['palha'], 9, 'middle')
    b += pinus(330, 1210, 420, 56, 12, 7, True)
    salva('obj-destaque-oka', 1080, 1920, G['fundo'], b)
# ---- Projeto: a peça como foto, moldura do mesmo sistema
def projeto():
    im = Image.open(r'C:\Users\thomaz\Projetos\03_cultura-projetos\3d-crab_lab\okabox\midia\assets\still_voronoi_split.png').convert('RGB')
    f = io.BytesIO(); im.save(f, 'JPEG', quality=93)
    b = '<image x="0" y="0" width="1080" height="760" href="data:image/jpeg;base64,%s"/>' % base64.b64encode(f.getvalue()).decode()
    b += '<rect x="0" y="760" width="1080" height="590" fill="%s"/>' % G['casco'] + pinus(0, 748, 1080, 38, 0, 9, True, 7)
    b += T(FR, 'Okabox Kora', 80, 950, 120, C['arg']) + T(DM, 'CAIXA DE SOM DE MESA', 86, 1006, 26, C['ocre'], 8)
    b += T(DM4, 'Casco impresso em 3D, berço de madeira.', 86, 1096, 40, C['arg'])
    b += wordmark(80, 1270, 62, C['arg'], C['ocre'])[0] + T(DM, 'IMAGEM DE PROJETO', 1000, 1266, 20, C['palha'], 5, 'end')
    salva('obj-projeto-okabox', W, H, G['casco'], b)
post1(); post2(); destaque(); projeto()

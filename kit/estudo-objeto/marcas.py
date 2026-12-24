"""Três silhuetas para a trama. Estudo em raster (numpy + PIL); a escolhida vira vetor depois."""
import numpy as np, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SC = os.path.dirname(os.path.abspath(__file__)); F = r'C:\Users\thomaz\Projetos\02_design-marcas\virtual\fonts_dl'
PRETO, ARG, PALHA, BARRO, ARO, PINUS = '#1E1F22', '#F2F2F2', '#D9BD8B', '#A66151', '#734959', '#DDBB8E'
rgb = lambda h: tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
N = 1400  # lado de cálculo

def fr(size, wght=500):
    f = ImageFont.truetype(os.path.join(F, 'Fraunces-roman.ttf'), size)
    ax = {b'Weight': wght, b'Optical Size': 144, b'Softness': 100, b'Wonky': 0}
    f.set_variation_by_axes([ax.get(a['name'], a['default']) for a in f.get_variation_axes()]); return f
def dm(size):
    f = ImageFont.truetype(os.path.join(F, 'DMSans-roman.ttf'), size)
    f.set_variation_by_axes([500 if a['name'] == b'Weight' else 14 for a in f.get_variation_axes()]); return f
def suave(m, r):
    return np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)), float)/255
def encolhe(m, d):  # recuo da borda, para a célula não encostar no contorno
    return suave(m, d) > .82

def celulas(sil, S, gap, r):
    """Máscara das células recortadas pela silhueta e índice de cada pixel."""
    H, W = sil.shape; Y, X = np.mgrid[0:H, 0:W].astype(np.float32); S = np.asarray(S, np.float32)
    best = np.full((H, W), 1e12, np.float32); lab = np.zeros((H, W), int)
    for i, (x, y) in enumerate(S):
        d = (X-x)**2+(Y-y)**2; m = d < best; best[m] = d[m]; lab[m] = i
    borda = np.full((H, W), 1e6, np.float32); ax, ay = S[lab, 0], S[lab, 1]
    for i, (x, y) in enumerate(S):
        q = np.hypot(ax-x, ay-y); d = np.where(lab == i, 1e6, ((X-x)**2+(Y-y)**2-best)/(2*np.maximum(q, 1e-3))); borda = np.minimum(borda, d)
    m = (borda > gap/2) & sil
    s = suave(m, r); a = np.clip((s-.5)*r*.9+.5, 0, 1)  # cantos arredondados com borda macia
    return a, lab

def pinta(a, lab, cor, acento=None, cor2=BARRO, fundo=PRETO):
    im = np.empty(a.shape+(3,)); im[:] = rgb(fundo); c = np.empty(a.shape+(3,)); c[:] = rgb(cor)
    for i in (acento or []): c[lab == i] = rgb(cor2)
    return Image.fromarray((im*(1-a[..., None])+c*a[..., None]).astype('uint8'))

rng = np.random.default_rng(7)
def solta(t, ini=.35, forca=.36): return max(0, (t-ini)/(1-ini))**1.1*forca

def m1():
    """A palavra é a trama: as letras são a janela, de grade reta a célula solta."""
    im = Image.new('L', (N, N), 0); d = ImageDraw.Draw(im); f = fr(790, 700)
    b = d.textbbox((0, 0), 'oka', font=f); d.text(((N-b[2]-b[0])/2, (N-b[3]-b[1])/2), 'oka', font=f, fill=255)
    sil = np.asarray(im) > 128; p = 62; S = []
    for j in range(-1, N//p+2):
        for i in range(-1, N//p+2):
            k = solta(i*p/N, .3, .42); S.append(((i+.5+rng.uniform(-k, k))*p, (j+.5+rng.uniform(-k, k))*p))
    a, lab = celulas(sil, S, 9, 4); return pinta(a, lab, PALHA)

def m2():
    """Oca: metade construída em facetas retas, metade em curva; a trama assenta em fiadas."""
    cx, base, R, T = N/2, 1180, 520, 220
    esq = [(cx, T), (cx-215, T+95), (cx-415, T+330), (cx-R, T+620), (cx-R, base)]
    dirr = [(cx+R*math.sin(t)**.92, base-(base-T)*math.cos(t)**.8) for t in np.linspace(0, math.pi/2, 60)]
    im = Image.new('L', (N, N), 0); d = ImageDraw.Draw(im); d.polygon(esq[::-1]+dirr+[(cx, base)], fill=255)
    pw, ph = 118, 330  # porta: mesma colisão, lado reto e lado curvo
    porta = [(cx-pw, base+9), (cx-pw, base-ph+95), (cx-pw+80, base-ph), (cx, base-ph)]+[(cx+pw*math.sin(t), base-ph+(ph)*(1-math.cos(t))*.55) for t in np.linspace(0, math.pi/2, 30)]+[(cx+pw, base+9)]
    d.polygon(porta, fill=0); sil = np.asarray(im) > 128
    S = []; fi = 8; h = (base-T)/fi
    for j in range(-1, fi+1):
        n = 10
        for i in range(-1, n+1):
            x = cx-R+(i+.5+(.5 if j % 2 else 0))*2*R/n; t = (x-(cx-R))/(2*R); k = solta(t, .42, .46)
            S.append((x+rng.uniform(-k, k)*2*R/n, base-(j+.5+rng.uniform(-k, k))*h))
    a, lab = celulas(sil, S, 20, 9)
    return pinta(a, lab, PALHA), sil

def m3():
    """Anel: aldeia vista de cima, alto-falante e veio da madeira; o vazio do meio é o 'o'."""
    c = N/2; Y, X = np.mgrid[0:N, 0:N]; r = np.hypot(X-c, Y-c); ang = np.arctan2(Y-c, X-c)
    def octo(R): return np.maximum(np.maximum(abs(X-c), abs(Y-c)), (abs(X-c)+abs(Y-c))/math.sqrt(2)) < R
    t = np.clip((X-c)/260+.5, 0, 1)  # esquerda octogonal, direita circular
    fora = np.where(X < c, octo(560), r < 560); dentro = np.where(X < c, octo(215), r < 215); sil = fora & ~dentro
    S = []
    for R, n in ((275, 12), (390, 16), (505, 20), (620, 22), (150, 8)):
        for i in range(n):
            th = 2*math.pi*(i+.5)/n; q = (math.cos(th)+1)/2; k = solta(q, .45, .42)
            RR = R+rng.uniform(-k, k)*115; th += rng.uniform(-k, k)*2*math.pi/n; S.append((c+RR*math.cos(th), c+RR*math.sin(th)))
    a, lab = celulas(sil, S, 18, 8); im = pinta(a, lab, PALHA); return im

def redondo(im, s, cor=None):
    q = im.resize((s*4, s*4), Image.LANCZOS); m = Image.new('L', (s*4, s*4), 0); ImageDraw.Draw(m).ellipse((0, 0, s*4, s*4), fill=255)
    return q.resize((s, s), Image.LANCZOS), m.resize((s, s), Image.LANCZOS)

if __name__ == '__main__':
    ims = [m1(), m2()[0], m3()]
    for k, i in enumerate(ims): i.save(os.path.join(SC, 'marca%d.png' % (k+1)))
    W = 3*760+40; fo = Image.new('RGB', (W, 1100), '#E4E0DA'); d = ImageDraw.Draw(fo)
    for k, (i, n) in enumerate(zip(ims, ['1  A palavra é a trama', '2  Oca, metade reta, metade curva', '3  Anel'])):
        x = 40+k*760; fo.paste(i.resize((720, 720), Image.LANCZOS), (x, 40)); d.text((x, 785), n, font=dm(34), fill=ARO); px = x
        for s in (180, 96, 48, 32):
            q, m = redondo(i, s); fo.paste(q, (px, 860), m); px += s+30
    fo.save(os.path.join(SC, 'marcas.png'))

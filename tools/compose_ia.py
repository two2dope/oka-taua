"""Aplica o logo oficial e o texto (em curvas) sobre imagens geradas por IA.
Uso: python tools/compose_ia.py <fonts_dir> <foto_post_1x1> <foto_video_16x9> <out_dir>
Regra da marca: o modelo gera só a imagem; logo e título entram aqui, em arquivo (nunca gerados).
Saída: ia-post-pigmentos.png (1080x1080) e ia-quadro-video-colcha.png (1920x1080).
Textos de exemplo: trocar em POST_TITULO e VIDEO_LINHA conforme o uso.
"""
import base64, io, os, re, sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image
import pymupdf

FONTS, FOTO_POST, FOTO_VIDEO, OUT = sys.argv[1:5]
PRJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(OUT, exist_ok=True)
ARO, MATA, BARRO, RIO = '#734959', '#838973', '#A66151', '#7BA1A6'
POST_TITULO = ['Imagem e marca,', 'sob medida.']
VIDEO_LINHA = 'Uma ideia, várias linguagens, um projeto só seu.'


def fmt(v):
    s = ('%.3f' % v).rstrip('0').rstrip('.')
    return s if s not in ('-0', '') else '0'


class Face:
    def __init__(self, f):
        self.gs = f.getGlyphSet(); self.cmap = f.getBestCmap(); self.upm = f['head'].unitsPerEm
        self.h = f['hmtx']

    def adv(self, ch): return self.h[self.cmap.get(ord(ch), self.cmap[ord('?')])][0]

    def width(self, t, size, ls=0.0): return sum(self.adv(c) * size / self.upm + ls for c in t) - (ls if t else 0)

    def path(self, t, x, y, size, ls=0.0):
        k = size / self.upm; d = []; cur = x
        for ch in t:
            pen = SVGPathPen(self.gs, ntos=fmt)
            self.gs[self.cmap.get(ord(ch), self.cmap[ord('?')])].draw(TransformPen(pen, (k, 0, 0, -k, cur, y)))
            c = pen.getCommands()
            if c: d.append(c)
            cur += self.adv(ch) * k + ls
        return ''.join(d)


def load(n, axes):
    return instancer.instantiateVariableFont(TTFont(os.path.join(FONTS, n)), axes, inplace=False)


FR = Face(load('Fraunces-roman.ttf', {'wght': 500, 'opsz': 144, 'SOFT': 100, 'WONK': 0}))
DM = Face(load('DMSans-roman.ttf', {'wght': 400, 'opsz': 14}))


def T(face, t, x, y, size, fill, ls=0.0):
    return '<path fill="%s" d="%s"/>' % (fill, face.path(t, x, y, size, ls))


def logo(x, y, w):
    """Logo oficial positivo (logo/oka-taua-positivo.svg), 360x170, escalado à largura w."""
    s = open(os.path.join(PRJ, 'logo', 'oka-taua-positivo.svg'), encoding='utf-8').read()
    inner = re.search(r'</desc>(.*)</svg>', s, re.S).group(1)
    return '<g transform="translate(%s %s) scale(%s)">%s</g>' % (fmt(x), fmt(y), fmt(w / 360.0), inner)


def foto_uri(path, W, H, q=90):
    im = Image.open(path).convert('RGB')
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    l, t = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((l, t, l + W, t + H))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=q)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()


def render(name, W, H, body, uri):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">'
           '<image x="0" y="0" width="%d" height="%d" href="%s"/>%s</svg>') % (W, H, W, H, W, H, uri, body)
    doc = pymupdf.open(stream=svg.encode('utf-8'), filetype='svg')
    doc[0].get_pixmap(matrix=pymupdf.Matrix(1, 1)).save(os.path.join(OUT, name + '.png'))


# ---- Post 1080x1080: metade esquerda livre da foto, logo e título à esquerda, 3 linhas de borda a borda embaixo
W = H = 1080
b = logo(84, 84, 340)
for i, l in enumerate(POST_TITULO):
    b += T(FR, l, 84, 520 + i * 72, 60, ARO, -0.6)
b += '<rect x="0" y="984" width="1080" height="5" fill="%s"/>' % MATA
b += '<rect x="0" y="1008" width="1080" height="5" fill="%s" fill-opacity="0.7"/>' % BARRO
b += '<rect x="0" y="1032" width="1080" height="5" fill="%s" fill-opacity="0.55"/>' % RIO
render('ia-post-pigmentos', W, H, b, foto_uri(FOTO_POST, W, H))

# ---- Quadro de vídeo 1920x1080: bloco à esquerda dentro da área limpa
W, H = 1920, 1080
b = logo(720, 300, 520)
b += T(DM, VIDEO_LINHA, 766, 640, 34, ARO)
render('ia-quadro-video-colcha', W, H, b, foto_uri(FOTO_VIDEO, W, H))
print('ok')

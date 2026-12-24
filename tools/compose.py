"""Fotos e texturas com painel do kit: python tools/compose.py <overlays> <raiz_do_projeto>"""
import json, sys, os
import pymupdf
from PIL import Image, ImageDraw, ImageEnhance
ov, prj = sys.argv[1], sys.argv[2]
kit = os.path.join(prj, 'kit')
img_blocks = Image.open(os.path.join(prj, 'Gemini_Generated_Image_77d6hd77d6hd77d6.jpeg')).convert('RGB')
img_taipa  = Image.open(os.path.join(prj, 'Gemini_Generated_Image_aljulvaljulvalju.jpeg')).convert('RGB')
PRETO = (30, 31, 34)

def overlay(name):
    pg = pymupdf.open(os.path.join(ov, name + '.svg'))[0]
    pix = pg.get_pixmap(matrix=pymupdf.Matrix(1, 1), alpha=True)
    return Image.frombytes('RGBA', (pix.width, pix.height), pix.samples)

def cover_crop(im, w, h, cx=0.5, cy=0.5):
    s = max(w / im.width, h / im.height)
    r = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = round((r.width - w) * cx); y = round((r.height - h) * cy)
    return r.crop((x, y, x + w, y + h))

# posts com foto em cima e painel em baixo
for name, src, cy in (('mutirao', img_blocks, 0.5), ('taua', img_taipa, 0.3)):
    base = Image.new('RGB', (1080, 1350), PRETO)
    base.paste(cover_crop(src, 1080, 800, 0.5, cy), (0, 0))
    base = base.convert('RGBA'); base.alpha_composite(overlay('ov-post-' + name))
    base.convert('RGB').save(os.path.join(kit, 'ig-post-extra-' + name + '.png'), optimize=True)

# bancada e laboratório: fotos reais do Thomáz e caminho de impressão real (kit/fonte/)
def foto(nome, w, h, cx=0.5, cy=0.5):
    im = cover_crop(Image.open(os.path.join(kit, 'fonte', nome)).convert('RGB'), w, h, cx, cy)
    return ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(0.8)).enhance(0.94)

def trilha(w, h, z=2):
    """Metade em rasgo, metade em célula: camada 12 dos dois painéis da Okabox Kora."""
    P = json.load(open(os.path.join(kit, 'fonte', 'okabox-paineis-camada-12.json')))
    COR = {'Outer wall': (242, 242, 242), 'Inner wall': (217, 189, 139)}
    k = h * z / 94.0; im = Image.new('RGB', (w * z, h * z), PRETO)
    for nome, x0 in (('louver', 0), ('voronoi', w * z // 2)):
        m = Image.new('RGB', im.size, PRETO); d = ImageDraw.Draw(m)
        for t, pts in sorted(P[nome], key=lambda q: q[0] in COR):  # paredes por cima do preenchimento
            d.line([(w * z / 2 + (y - 130) * k, h * z / 2 + (130 - x) * k) for x, y in pts], fill=COR.get(t, (78, 101, 105)), width=round(0.27 * k), joint='curve')
        im.paste(m.crop((x0, 0, x0 + w * z // 2, h * z)), (x0, 0))
    ImageDraw.Draw(im).rectangle((w * z // 2 - 5 * z, 0, w * z // 2 + 5 * z, h * z), fill=PRETO)
    return im.resize((w, h), Image.LANCZOS)

for name, im in (('oka', foto('bancada-paquimetro.jpg', 1080, 800, 0.0)), ('bancada', foto('bancada-grade.jpg', 1080, 800)), ('laboratorio', trilha(1080, 800))):
    base = Image.new('RGBA', (1080, 1350), PRETO + (255,)); base.paste(im, (0, 0))
    base.alpha_composite(overlay('ov-post-' + name))
    base.convert('RGB').save(os.path.join(kit, 'ig-post-extra-' + name + '.png'), optimize=True)
base = Image.new('RGBA', (1920, 1080), PRETO + (255,)); base.paste(foto('bancada-paquimetro.jpg', 1100, 1080, 0.62), (820, 0))
base.alpha_composite(overlay('ov-quadro-bancada'))
base.convert('RGB').save(os.path.join(kit, 'quadro-video-bancada.png'), optimize=True)
print('ok')

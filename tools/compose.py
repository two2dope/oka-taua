import sys, os
import pymupdf
from PIL import Image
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
print('ok')

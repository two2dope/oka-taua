"""Gera site/index.html, arquivo único, a partir de tools/site/modelo.html.
Uso: python tools/build_site.py <fonts_dir>
Fontes reduzidas aos caracteres usados, foto e caminhos de impressão entram embutidos: a página abre sem internet.
"""
import base64, io, json, os, re, sys
from urllib.parse import quote
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from PIL import Image

FONTS = sys.argv[1]
PRJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZAP = 'https://wa.me/5519996070150?text=' + quote('Oi, Thomáz. Vi a página do Oka Tauá e quero contar uma ideia.')
b64 = lambda b: base64.b64encode(b).decode()
ler = lambda *p: open(os.path.join(PRJ, *p), encoding='utf-8').read()


def fonte(nome, eixos):
    f = instancer.instantiateVariableFont(TTFont(os.path.join(FONTS, nome)), eixos)
    o = subset.Options(); o.flavor = 'woff'; o.layout_features = ['kern', 'liga', 'mark', 'ccmp']
    s = subset.Subsetter(o); s.populate(unicodes=list(range(0x20, 0x7F)) + list(range(0xA0, 0x100)) + [0x2013, 0x2018, 0x2019, 0x201C, 0x201D, 0x2026])
    s.subset(f); f.flavor = 'woff'; b = io.BytesIO(); f.save(b); return b64(b.getvalue())


def svg(nome, rotulo, viewbox=None):
    s = ler('logo', nome)
    s = re.sub(r'<title>.*?</title>\s*|<desc>.*?</desc>\s*|<\?xml.*?\?>\s*', '', s, flags=re.S)
    s = re.sub(r' id="[^"]*"', '', s)
    if viewbox: s = re.sub(r'viewBox="[^"]*"', 'viewBox="%s"' % viewbox, s, count=1)
    s = re.sub(r' (role|aria-label|aria-labelledby)="[^"]*"', '', s)
    return s.replace('<svg ', '<svg role="img" aria-label="%s" ' % rotulo, 1).strip()


def caminhos():
    tipo = {'Outer wall': 2, 'Inner wall': 1}
    d = json.loads(ler('kit', 'fonte', 'okabox-paineis-camada-12.json')); out = []
    for nome in ('louver', 'voronoi'):
        lista = []
        for t, pts in d[nome]:
            q, ax, ay = [tipo.get(t, 0)], 0, 0
            for x, y in pts:
                a, b = round((x - 85.41) * 20), round((y - 38.41) * 20); q += [a - ax, b - ay]; ax, ay = a, b
            lista.append(q)
        out.append(lista)
    return json.dumps(out, separators=(',', ':'))


im = Image.open(os.path.join(PRJ, 'kit', 'fonte', 'bancada-paquimetro.jpg')).convert('RGB')
im.thumbnail((1920, 1920), Image.LANCZOS); foto = io.BytesIO(); im.save(foto, 'JPEG', quality=76, optimize=True, progressive=True)

html = ler('tools', 'site', 'modelo.html')
for chave, valor in {
    'FRAUNCES': fonte('Fraunces-roman.ttf', dict(opsz=144, wght=500, SOFT=100, WONK=0)),
    'DMSANS': fonte('DMSans-roman.ttf', dict(opsz=14, wght=(400, 500))),
    'ICONE': b64(ler('logo', 'oka-simbolo-k1.svg').encode()),
    'NOME': svg('oka-taua-construido-k1.svg', 'Oka Tauá, estúdio criativo', '45 194 2182 454'),
    'SIMBOLO': svg('oka-simbolo-k1.svg', 'Símbolo do Oka Tauá', '122 122 756 756'),
    'LOGO': svg('oka-taua-mono-branco.svg', 'Oka Tauá, estúdio criativo'),
    'FOTO': b64(foto.getvalue()), 'CAMINHOS': caminhos(), 'ZAP': ZAP,
}.items():
    assert '{{%s}}' % chave in html, chave
    html = html.replace('{{%s}}' % chave, valor)
assert '{{' not in html
os.makedirs(os.path.join(PRJ, 'site'), exist_ok=True)
open(os.path.join(PRJ, 'site', 'index.html'), 'w', encoding='utf-8', newline='\n').write(html)
print('site/index.html', round(len(html) / 1024), 'KB')

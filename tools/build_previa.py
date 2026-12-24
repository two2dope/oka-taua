"""Prévia do kit em uma página só, com miniaturas embutidas.
Uso: python tools/build_previa.py   (lê kit/ e grava 10_kit-previa.html)
"""
import base64, io, os
from PIL import Image
PRJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PECAS = [
    ('Perfil', [('ig-avatar', 'Foto de perfil'), ('google-logo', 'Logo do Google'), ('google-capa', 'Capa do Google')]),
    ('Destaques do Instagram', [('ig-destaque-oka', 'Oka'), ('ig-destaque-taua', 'Tauá'), ('ig-destaque-mutirao', 'Mutirão'),
                                ('ig-destaque-projetos', 'Projetos'), ('ig-destaque-contato', 'Contato')]),
    ('Posts com arte', [('ig-post-01', 'Post 1 · Anúncio, 01/02'), ('ig-post-02', 'Post 2 · Oka, Tauá, Mutirão, 03/02'),
                        ('ig-post-07-1', 'Post 7 · Como funciona, tela 1, 19/02'), ('ig-post-07-2', 'Post 7 · tela 2'),
                        ('ig-post-07-3', 'Post 7 · tela 3'), ('ig-post-07-4', 'Post 7 · tela 4'),
                        ('ig-post-09', 'Post 9 · Pergunta, 24/02')]),
    ('Papelaria', [('../aplicacoes/cartao-frente', 'Cartão, frente'), ('../aplicacoes/cartao-verso', 'Cartão, verso'),
                   ('../aplicacoes/papel-timbrado', 'Papel timbrado'), ('../aplicacoes/capa-proposta', 'Capa de proposta')]),
    ('Reservas', [('ig-post-extra-oka', 'Oka (foto real)'), ('ig-post-extra-bancada', 'Bancada (foto real)'), ('ig-post-extra-laboratorio', 'Laboratório (caminho de impressão real)'),
                  ('quadro-video-bancada', 'Quadro de vídeo, bancada (foto real)'), ('ig-post-extra-taua', 'Tauá (imagem feita com IA)'), ('ig-post-extra-mutirao', 'Mutirão (imagem feita com IA)'), ('ig-post-extra-ia', 'IA com direção humana'),
                  ('ia-post-pigmentos', 'Pigmentos (imagem feita com IA)'), ('ia-quadro-video-colcha', 'Quadro de vídeo (imagem feita com IA)')]),
]
CSS = '''*{box-sizing:border-box}body{margin:0;background:#F2F2F2;color:#2b1f24;font-family:"DM Sans",system-ui,sans-serif}
main{max-width:1080px;margin:0 auto;padding:40px 20px}h1,h2{font-family:Fraunces,Georgia,serif;font-weight:500;color:#734959}
h1{font-size:40px;margin:0 0 8px}h2{font-size:24px;margin:36px 0 14px}p{margin:0;max-width:70ch}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:18px}figure{margin:0;background:#fff;border:1px solid #d9d4cf}
.im{height:300px;padding:14px;display:flex;align-items:center;justify-content:center;background:#e9e5e0}img{max-width:100%;max-height:100%}
figcaption{padding:10px 12px;font-size:13px}code{display:block;font-size:11px;color:#5b514b;margin-top:3px}'''
h = ''
for sec, itens in PECAS:
    h += '<h2>%s</h2><div class="g">' % sec
    for n, leg in itens:
        im = Image.open(os.path.join(PRJ, 'kit', n + '.png')).convert('RGB'); w, hh = im.size
        im.thumbnail((640, 640), Image.LANCZOS); b = io.BytesIO(); im.save(b, 'JPEG', quality=86)
        h += ('<figure><div class="im"><img alt="%s" src="data:image/jpeg;base64,%s"></div><figcaption><b>%s</b><code>%s.png · %d x %d</code></figcaption></figure>'
              % (leg, base64.b64encode(b.getvalue()).decode(), leg, ('kit/' + n).replace('kit/../', ''), w, hh))
    h += '</div>'
open(os.path.join(PRJ, '10_kit-previa.html'), 'w', encoding='utf-8').write(
    '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>Oka Tauá: kit e papelaria</title><style>%s</style></head><body><main><h1>Kit e papelaria</h1>'
    '<p>Miniaturas. Os arquivos em tamanho cheio estão em <b>kit/</b>. Os posts 3 a 6 e 8 usam foto real e não têm arte. A papelaria aparece com a sangria de 3 mm.</p>%s</main></body></html>' % (CSS, h))
print('previa', sum(len(i) for _, i in PECAS))

"""Cards do lote 2. Papel das cores: rasgo (reto), k (cheio), celula (organico), ponto (gota e triangulo do A)."""
s = open('cards.py', encoding='utf-8').read(); exec(s.split("base=('arg'")[0]); I=[]; V=[]
exec([l for l in s.splitlines() if l.startswith('def add')][0])
MI = {q: dict(np.load('m2_%s.npz' % q)) for q in 'abcd'}; AV = {i: dict(np.load('av_%d.npz' % i)) for i in (1, 2, 3)}
def mono(q, bg, r, k, c, p): return comp(MI[q], [('esq', r), ('cel', c), ('k', k), ('gota', p)], bg)
def p1(i, bg, r, k, c, p):
    L['x'] = AV[i]['a']; cam = [('o_lou', r), ('k_sol', k), ('x', c), ('gota', p)]
    if 'b' in AV[i]: L['y'] = AV[i]['b']; cam.append(('y', p))
    return comp(L, cam, bg).crop((0, 120, 1000, 720))
def p2(bg, r, k, c, p): return comp(L, [('o_esq', r), ('o_dir', c), ('k_sol', k), ('a_sol', k), ('gota', p)], bg).crop((0, 120, 1000, 720))
def mini(im, z): return im.resize((z, z), Image.LANCZOS)
B0 = ('preto', 'palha', 'arg', 'palha', 'barro')
for q, t, ctx in (('a', 'curva da Fraunces', 'Mesma curva inclinada do "o" da palavra, com corte seco. É a mais fiel ao teu pedido "como na escrita".'),
                  ('b', 'curva da Fraunces, 11 ripas', 'Ripas mais finas desenham melhor a curva. Em 32 px começam a embolar.'),
                  ('c', 'oval reta', 'Oval geométrica encostada na haste do K. O "O" aparece antes. Minha recomendação, e a que usei nos cards de cor.'),
                  ('d', 'oval com aro', 'A mesma oval, com um aro fino que amarra as ripas, como a moldura de um painel. Imprime em peça única.')):
    f = Image.new('RGB', (1000, 600), C['preto']); m = mono(q, *B0); f.paste(mini(m, 560), (40, 20)); x = 660
    for z in (150, 64, 32): f.paste(mini(m, z), (x, 180-z//2)); x += z+24
    f.paste(mini(mono(q, 'preto', *['arg']*4), 200), (690, 330)); add('O%d' % ('abcd'.index(q)+1), 'Miolo do O · '+t, f, ctx, 'dec')
for i, t, ctx in ((1, 'junta mais larga', 'Mesmo desenho aprovado, com o espaço entre as células maior.'),
                  (2, 'células em duas cores', 'Três células em barro separam a trama sem afastar as peças.'),
                  (3, 'tela vazada', 'O Voronoi vira estrutura, como no painel da Okabox. O mais evidente. Em tamanho pequeno a letra fica mais fina que as outras.')):
    im = p1(i, 'preto', 'arg', 'palha', 'arg', 'barro'); f = Image.new('RGB', (1000, 760), C['preto']); f.paste(im, (0, 0)); x = 60
    for w in (300, 160, 90): f.paste(im.resize((w, int(w*.6)), Image.LANCZOS), (x, 670-int(w*.3))); x += w+50
    add('A%d' % i, 'Letra A · '+t, f, ctx, 'dec')
CO = [('K1', 'Quatro cores: palha, argila, rio e barro', ('preto', 'palha', 'arg', 'rio', 'barro'), 'O teu C8 com o miolo novo. Cada material tem uma cor: palha na madeira, rio na trama, barro no ponto.'),
      ('K2', 'Três cores: palha, argila e rio', ('preto', 'palha', 'arg', 'rio', 'palha'), 'Sai o barro. Responde à tua dúvida "não fica muito?".'),
      ('K3', 'Três cores: palha, argila e barro na trama', ('preto', 'palha', 'arg', 'barro', 'barro'), 'Sai o rio. Tudo quente, e a trama ganha a cor de destaque.'),
      ('K4', 'Rio só no ponto', ('preto', 'palha', 'arg', 'palha', 'rio'), 'O C1 com o azul no lugar do barro: uma gota de cor fria.'),
      ('K5', 'Rio no rasgo, palha na trama', ('preto', 'rio', 'arg', 'palha', 'barro'), 'O K1 invertido: o lado industrial fica frio e o orgânico, quente.'),
      ('K6', 'K em palha', ('preto', 'arg', 'palha', 'rio', 'barro'), 'A madeira vira a haste, como na Construção 1. O K perde um pouco de brilho.'),
      ('K7', 'Fundo palha com argila', ('palha', 'barro', 'preto', 'aro', 'arg'), 'O teu C5 com a cor que faltava. A aroeira entra só nas células, longe do fundo açaí.'),
      ('K8', 'Fundo barro com rio', ('barro', 'palha', 'arg', 'preto', 'rio'), 'O C7 com uma quarta cor no triângulo do A.'),
      ('K9', 'Fundo claro com rio', ('arg', 'barro', 'preto', 'rio', 'palha'), 'O C6 menos sóbrio, para papel, proposta e nota.')]
for id, t, c, ctx in CO:
    f = Image.new('RGB', (1000, 940), C[c[0]]); f.paste(p2(*c), (0, 0)); m = mono('c', *c); f.paste(mini(m, 350), (30, 565)); x = 400
    for z in (64, 32): f.paste(mini(m, z), (x, 740-z//2)); x += z+16
    f.paste(p1(1, *c).resize((400, 240), Image.LANCZOS), (570, 620)); add(id, 'Cor · '+t, f, ctx)
json.dump(I, open('itens2.json', 'w', encoding='utf-8'), ensure_ascii=False)
w = 640
for n, v, k in (('l3.png', V[:7], 4), ('l4.png', V[7:], 3)):
    h = int(max(i.height/i.width for i in v)*w); f = Image.new('RGB', (k*(w+14), -(-len(v)//k)*(h+14)), 'white')
    for j, i in enumerate(v): f.paste(i.resize((w, int(i.height*w/i.width)), Image.LANCZOS), (j % k*(w+14), j//k*(h+14)))
    f.save(n)

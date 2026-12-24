import numpy as np, json, io, base64, os
from PIL import Image, ImageDraw
C=dict(preto='#1E1F22',arg='#F2F2F2',palha='#D9BD8B',barro='#A66151',aro='#734959',ocre='#BF8E63',rio='#7BA1A6',mata='#838973',grafite='#3A3D42')
rgb=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
L={k:v for g in 'wv' for k,v in np.load('cam_%s.npz'%g).items()}; S=dict(np.load('cam_s.npz'))
def comp(D,cam,bg):
    im=np.empty(next(iter(L.values())).shape+(3,)); im[:]=rgb(C[bg])
    for k,c in cam: a=D[k][...,None]; im=im*(1-a)+rgb(C[c])*a
    return Image.fromarray(im.round().astype('uint8'))
PAL={'P1':('oka: o rasgo, k madeira, a célula',lambda c:[('o_lou',c[0]),('k_sol',c[1]),('a_vor',c[2]),('gota',c[3])]),
 'P2':('oka: o dividido, k e a cheios',lambda c:[('o_esq',c[1]),('o_dir',c[0]),('k_sol',c[2]),('a_sol',c[2]),('gota',c[3])]),
 'P3':('oka: o dividido, k madeira, a célula',lambda c:[('o_esq',c[1]),('o_dir',c[0]),('k_sol',c[1]),('a_vor',c[2]),('gota',c[3])]),
 'P4':('oka: o célula, k madeira, a rasgo',lambda c:[('o_vor',c[0]),('k_sol',c[1]),('a_lou',c[2]),('gota',c[3])])}
def word(p,bg,c): return comp(L,PAL[p][1](c),bg).crop((0,120,1000,720))
def simb(bg,e,d,g=None,esq='esq'): return comp(S,[(esq,e),('dir',d)]+([('gota',g)] if g else []),bg)
def uri(im):
    b=io.BytesIO(); im.save(b,'PNG',optimize=True); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
base=('arg','palha','arg','barro'); I=[]; V=[]
def add(id,t,im,ctx,sev='rec'): I.append(dict(id=id,title=t,sev=sev,img=uri(im),alt=t,contexto=ctx)); V.append(im)
for p,ctx in zip(('P1','P2','P3','P4'),('A que viste, com o "a" redesenhado e o peso das letras maior.','A colisão mora só no "o". O resto fica legível em qualquer tamanho e a palavra combina com o símbolo.','A colisão está no "o" e continua no "a".','A ordem invertida: começa orgânica e termina reta.')): add(p,'Construção '+p[1]+' · '+PAL[p][0],word(p,'preto',base),ctx,'dec')
M={k:dict(np.load('mono_%d.npz'%k)) for k in (3,4,5)}
def mono(n,bg,e,k,cel,g): return comp(M[n],[('esq',e)]+([('cel',cel)] if 'cel' in M[n] else [])+[('k',k),('gota',g)],bg)
for n,t,im,ctx in (('M1','Monograma OKA · K cheio',mono(5,'preto','palha','arg','palha','barro'),'O contorno é o O, a haste é o K, e o triângulo de barro sob a perna fecha o A.'),
 ('M2','Monograma OKA · K feito de célula',mono(3,'preto','palha','arg','palha','barro'),'A trama vira a letra K. Mais rico em tamanho grande, mais confuso no pequeno.'),
 ('M3','Monograma OKA · K solto',mono(4,'preto','palha','arg','palha','barro'),'Sem células. O K fecha o círculo sozinho. O mais limpo e o menos orgânico.'),
 ('M4','Monograma OKA · uma cor só',mono(5,'preto','arg','arg','arg','arg'),'A versão M1 para carimbo, gravação e peça impressa em uma cor.'),
 ('S1','Letra O · sem K, com a gota',simb('preto','palha','arg','barro'),'A tua primeira ideia: só o "o" da tipografia, dividido, sem sextavado.')):
    f=Image.new('RGB',(1000,600),C['preto']); f.paste(im.resize((560,560),Image.LANCZOS),(60,20)); x=690
    for z in (150,64,32): f.paste(im.resize((z,z),Image.LANCZOS),(x,300-z//2)); x+=z+24
    add(n,t,f,ctx,'dec')
CORES=[('C1','Preto, palha e argila','preto',('arg','palha','arg','barro'),'A paleta de que gostaste.'),('C2','Preto, tudo palha','preto',('palha','palha','palha','barro'),'Uma cor só de letra: madeira sobre preto.'),('C3','Preto e barro','preto',('arg','barro','arg','palha'),'O barro sobe para a letra e a gota vira palha.'),('C4','Aroeira e preto','aro',('palha','preto','arg','palha'),'Mantém a cor antiga da marca como fundo.'),('C5','Palha e preto','palha',('preto','barro','preto','barro'),'Fundo cor de madeira. Bom para embalagem e etiqueta.'),('C6','Argila e preto','arg',('preto','barro','preto','barro'),'Versão clara, para papel e proposta.'),('C7','Barro e preto','barro',('preto','palha','arg','preto'),'A mais quente e a que mais chama no feed.'),('C8','Preto, rio e palha','preto',('rio','palha','arg','barro'),'Entra o azul frio, para contrastar com a madeira.')]
for i,t,bg,c,ctx in CORES:
    f=Image.new('RGB',(1000,820),C[bg]); f.paste(word('P2',bg,c),(0,0)); s=mono(5,bg,c[1],c[2] if i!='C4' else 'arg',c[1] if i not in('C4','C7','C8') else c[0],c[3]); f.paste(s.resize((260,260),Image.LANCZOS),(60,550)); f.paste(word('P1',bg,c).resize((367,220),Image.LANCZOS),(560,585)); add(i,'Cor '+i[1]+' · '+t,f,ctx)
json.dump(I,open('itens.json','w',encoding='utf-8'),ensure_ascii=False)
def folha(v,n,cols):
    w=560; hs=max(int(i.height*w/i.width) for i in v); f=Image.new('RGB',(cols*(w+14),((len(v)+cols-1)//cols)*(hs+14)),'white')
    for k,i in enumerate(v): f.paste(i.resize((w,int(i.height*w/i.width)),Image.LANCZOS),((k%cols)*(w+14),(k//cols)*(hs+14)))
    f.save(n)
folha(V[4:9],'l1.png',5); folha(V[9:],'l2.png',4)

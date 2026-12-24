from marcas import *
from PIL import Image, ImageDraw
import subprocess
L=[]
for k in (1,2,3):
    im=Image.new('RGB',(1080,1350),PRETO); d=ImageDraw.Draw(im); m=Image.open('m2_%d.png'%k)
    m=m.resize((1080,1080),Image.LANCZOS) if k!=1 else m.resize((1120,1120),Image.LANCZOS)
    im.paste(m,(0,-70) if k==3 else (0,-90) if k==2 else (-20,-150))
    d.text((80,1010),'Uma ideia, várias linguagens,',font=fr(66),fill=ARG); d.text((80,1086),'um projeto só seu.',font=fr(66),fill=ARG)
    x=84
    for c in 'OKA TAUÁ · ESTÚDIO CRIATIVO · POR THOMÁZ FIRMO': d.text((x,1236),c,font=dm(24),fill=PALHA); x+=dm(24).getlength(c)+5.5
    im.save('ap%d.png'%k); L.append(im)
f=Image.new('RGB',(3*720+80,900),'#E4E0DA')
for i,im in enumerate(L): f.paste(im.resize((720,900),Image.LANCZOS),(i*760,0))
f.save('aplicadas.png')

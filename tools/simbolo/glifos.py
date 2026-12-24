import json, os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.recordingPen import DecomposingRecordingPen
f = instancer.instantiateVariableFont(TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'fonts_dl', 'Fraunces-roman.ttf')), {'wght': 800, 'opsz': 144, 'SOFT': 100, 'WONK': 0})
gs = f.getGlyphSet(); out = {'upm': f['head'].unitsPerEm}
for c in 'okatu':
    p = DecomposingRecordingPen(gs); gs[f.getBestCmap()[ord(c)]].draw(p); cs = []; cur = None
    for op, a in p.value:
        if op == 'moveTo': ini = cur = a[0]; segs = []
        elif op == 'lineTo': segs.append([cur, a[0]]); cur = a[0]
        elif op == 'qCurveTo':
            pts = list(a)
            for i in range(len(pts)-1):
                fim = pts[-1] if i == len(pts)-2 else ((pts[i][0]+pts[i+1][0])/2, (pts[i][1]+pts[i+1][1])/2)
                segs.append([cur, pts[i], fim]); cur = fim
        elif op == 'closePath':
            if cur != ini: segs.append([cur, ini])
            cs.append(segs)
    out[c] = cs; print(c, len(cs), [len(s) for s in cs])
json.dump(out, open('glifos.json', 'w'))

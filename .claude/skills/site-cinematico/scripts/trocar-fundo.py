#!/usr/bin/env python3
# Uso: trocar-fundo.py quadro1.webp quadro2.webp ... (sobrescreve). Troca fundo preto por BEGE; ajuste BEGE abaixo. Requer numpy, pillow, scipy.
# Troca o fundo preto por bege: núcleo do objeto intacto; borda/halo em "screen" sobre o bege (sem contorno escuro).
import sys, numpy as np
from PIL import Image
from scipy import ndimage
BEGE=np.array([232,221,203])/255.0
def key(src, dst, T=0.24, erode=3, blur=1.6, q=80):
    a=np.asarray(Image.open(src).convert('RGB')).astype(np.float32)/255.0
    mx=a.max(axis=2)
    obj=ndimage.binary_fill_holes(mx>T)
    obj=ndimage.binary_opening(obj,iterations=1)
    core=ndimage.binary_erosion(obj,iterations=erode)
    w=np.clip(ndimage.gaussian_filter(core.astype(np.float32),blur),0,1)[...,None]
    screen=1-(1-BEGE)*(1-a)
    out=a*w+screen*(1-w)
    img=Image.fromarray((np.clip(out,0,1)*255+.5).astype(np.uint8))
    if dst.endswith('.webp'): img.save(dst,quality=q,method=6)
    else: img.save(dst,quality=86,optimize=True,progressive=True)
if __name__=='__main__':
    for s in sys.argv[1:]: key(s, s)

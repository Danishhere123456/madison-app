from plates import *
from PIL import Image
P,al=clean('out/air.exr')
for lk in LOOK:save(mix(P,al,lk,near=True),IMG+f'air_{lk}.webp',90)
f=OpenEXR.File('out/airm.exr');C={n:c.pixels for p in f.parts for n,c in p.channels.items()};k=[n for n in C if n.split('.')[-1]=='Combined' or n=='Combined'][0];c=np.asarray(C[k],np.float32);m=np.zeros(c.shape[:2]+(4,),np.uint8);m[...,:3]=255;m[...,3]=(np.clip(c[...,0],0,1)*255+.5).astype(np.uint8);Image.fromarray(m).save(IMG+'air_mask.webp',lossless=True)

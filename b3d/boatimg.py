import sys;from plates import *
import cv2
P,al=clean(sys.argv[1]);q=int(sys.argv[3])
for lk in LOOK:save(mix(P,al,lk,near=True),IMG+f'floats_{lk}.webp',q)
f=OpenEXR.File(sys.argv[2]);C={n:c.pixels for p in f.parts for n,c in p.channels.items()};k=[n for n in C if n.endswith('Combined')or'Combined' in n and 'Noisy' not in n];c=C[[n for n in k if n.split('.')[-1]=='Combined' or n=='Combined'][0]] if any(n.split('.')[-1]=='Combined' for n in k) else None
if c is None:print(k);sys.exit()
h,w=c.shape[:2];m=np.zeros((h,w*2,4),np.float32);m[...,:3]=1;m[:,:w,3]=np.clip(c[...,0],0,1);m[:,w:,3]=np.clip(c[...,1],0,1)
from PIL import Image
Image.fromarray((m*255+.5).astype(np.uint8)).save(IMG+'floats_mask.webp',lossless=True)

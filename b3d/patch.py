# Lays freshly rendered pieces into a finished render, softly at their edges, and makes the pictures for every light.
import sys,json
from plates import *
from PIL import Image
n=sys.argv[1];P,al=clean(f'out/{n}.exr');H,W=al.shape
for k,(x,y) in enumerate(json.load(open(f'out/p_{n}.json'))):
    Q,ql=clean(f'out/p_{n}_{k}.exr');h,w=ql.shape;h2,w2=min(h,H-y),min(w,W-x);yy,xx=np.mgrid[0:h2,0:w2].astype(np.float32);f=12
    e=np.minimum(yy,h2-1-yy);e=np.minimum(e,xx if x>2 else 99);e=np.minimum(e,(w2-1-xx) if x+w2<W-2 else 99);m=np.clip(e/f,0,1)
    for g in P:P[g][y:y+h2,x:x+w2]=P[g][y:y+h2,x:x+w2]*(1-m[...,None])+Q[g][:h2,:w2]*m[...,None]
    al[y:y+h2,x:x+w2]=al[y:y+h2,x:x+w2]*(1-m)+ql[:h2,:w2]*m;print(n,k,(x,y),(w,h),flush=True)
for lk in LOOK:save(mix(P,al,lk,near=True,snow=n.endswith('snow')),IMG+f'{n}_{lk}.webp',84)
print(n,al.shape,flush=True)

# The city for the phone's widget, sharper: rendered at four points to a unit, brought down to 2.7 with a clean filter, edges a touch crisper.
import sys,cv2,numpy as np
from plates import *
q=sys.argv[1];P,al=clean(f'out/city_{q}.exr');W,H=int(1050*2.7),int(round(166*2.7))
for lk in LOOK:
    m=mix(P,al,lk,near=False,snow=q=='snow').astype(np.float32);a=m[...,3:];pm=np.dstack([m[...,:3]*a,a])
    s=cv2.resize(pm,(W,H),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(s,(0,0),.9);s=np.clip(s+.55*(s-b),0,1);al2=np.clip(s[...,3:],0,1);rgb=np.clip(s[...,:3]/np.maximum(al2,1e-3),0,1)
    # colour under the clear parts, so that no dark rim shows when it is scaled
    k=(al2[...,0]>.4).astype(np.float32)[...,None];bl=cv2.GaussianBlur(rgb*k,(0,0),3)/np.maximum(cv2.GaussianBlur(k,(0,0),3)[...,None] if k.ndim==2 else cv2.GaussianBlur(k,(0,0),3).reshape(H,W,1),1e-3);rgb=np.where(k>0,rgb,np.clip(bl,0,1));save(np.dstack([rgb,al2]),IMG+f'city_{q}_{lk}.webp',90)
print(q,al.shape,flush=True)

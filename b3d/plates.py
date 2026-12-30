import sys,os,pyoidn
from mixp import *
IMG='/home/claude/madison/webp/';os.makedirs(IMG,exist_ok=True)
def clean(p):
    f=OpenEXR.File(p);C={n.split('.',1)[1]:c.pixels for q in f.parts for n,c in q.channels.items()};alb=np.clip(C['Denoising Albedo'].astype(np.float32),0,1).copy();nor=np.dstack([C['Denoising Normal.'+a].astype(np.float32) for a in'XYZ']).copy();out={}
    for g in['sky','day','rise','set','moon','lamp']:out[g]=np.maximum(pyoidn.denoise(np.maximum(C['Combined_'+g].astype(np.float32),0).copy(),alb,nor,hdr=True),0)
    return out,C['Combined'][...,3].astype(np.float32)
if __name__=='__main__':
    for n in sys.argv[1:]:
        P,al=clean(f'out/{n}.exr');near=not n.startswith('far');snow=n.endswith('snow')
        for lk in LOOK:
            if n in('boats','craft'):save(mix(P,al,lk,near=True),IMG+f'{n}_{lk}.webp',90);continue
            m=mix(P,al,lk,near=near,snow=snow);save(m,IMG+f'{n}_{lk}.webp',86 if near else 90)
        print(n,al.shape,flush=True)

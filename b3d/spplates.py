# Turns a render into the six pictures the phone mixes: skylight (with the outline), light from the left, the right, high in front, from behind, and the lamps.
import sys,os,cv2,numpy as np
from look import clean
from PIL import Image
OUT='/home/claude/madison/webp/sp/';os.makedirs(OUT,exist_ok=True);MX=dict(sky=1.3,left=1.3,right=1.3,high=1.3,back=1.3,lamp=3.0);Q=dict(sky=84,left=78,right=78,high=82,back=72,lamp=80)
def write(name,season,P,al):
    tot=0;a=np.clip(al,0,1);k=(a>.35).astype(np.float32);H,W=a.shape
    for g,M in MX.items():
        v=np.maximum(P[g],0)/np.maximum(a,1e-3)[...,None];v[a<.02]=0;v=np.sqrt(np.clip(v/M,0,1)).astype(np.float32)
        if g!='lamp':b=cv2.GaussianBlur(v,(0,0),.8);v=np.clip(v+.35*(v-b),0,1)
        # colour carried on past the outline, so no rim shows
        n=cv2.GaussianBlur(k,(0,0),4)[...,None];f=cv2.GaussianBlur(v*k[...,None],(0,0),4)/np.maximum(n,1e-3);n2=cv2.GaussianBlur(k,(0,0),40)[...,None];f2=cv2.GaussianBlur(v*k[...,None],(0,0),40)/np.maximum(n2,1e-4);f=np.where(n>.02,f,f2);v=np.where(k[...,None]>0,v,np.clip(f,0,1));u=(v*255+.5).clip(0,255).astype(np.uint8)
        p=OUT+f'{name}_{season}_{g}.webp'
        if g=='sky':Image.fromarray(np.dstack([u,(a*255+.5).astype(np.uint8)]),'RGBA').save(p,quality=Q[g],method=6,exact=True)
        else:Image.fromarray(u).save(p,quality=Q[g],method=6)
        tot+=os.path.getsize(p)
    return tot
def ids(name,f):# what stands where, for taps
    import OpenEXR
    F=OpenEXR.File(f);a=[c.pixels for q in F.parts for n,c in q.channels.items() if 'IndexOB' in n or 'Object Index' in n][0];a=np.asarray(a,np.float32);a=a[...,0] if a.ndim==3 else a;H,W=a.shape;y=((np.arange(167)+.5)*H/167).astype(int);x=((np.arange(500)+.5)*W/500).astype(int);Image.fromarray(np.clip(np.rint(a[y][:,x]),0,255).astype(np.uint8),'L').save(OUT+name+'_id.png',optimize=True)
if __name__=='__main__':
    for f in sys.argv[1:]:
        n=os.path.basename(f)[:-4];name,season=n.rsplit('_',1);P,al=clean(f);season=='summer' and ids(name,f);print(n,al.shape,write(name,season,P,al)//1024,'KB',flush=True)

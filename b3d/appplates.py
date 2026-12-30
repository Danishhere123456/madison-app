# The render of one new place as the pictures the phone mixes: six lights, how far away everything is, the glow of the lamps, and what stands where. After rain: only the light of the sky and of the lamps.
import sys,os,cv2,json,shutil,numpy as np,OpenEXR
from look import clean
from PIL import Image
MX=dict(sky=1.3,left=1.3,right=1.3,high=1.3,back=1.3,lamp=3.0);Q=dict(sky=82,left=72,right=76,high=80,back=66,lamp=76)
def chan(f,key):
    F=OpenEXR.File(f)
    for q in F.parts:
        for n,c in q.channels.items():
            if key in n:d=c.pixels;return np.asarray(d[...,0] if d.ndim==3 else d,np.float32)
def carry(v,k,s1=4,s2=40):# colour carried on past the outline, so no rim shows
    k=k[...,None];g=lambda s:(cv2.GaussianBlur(k,(0,0),s)[...,None],cv2.GaussianBlur((v*k).astype(np.float32),(0,0),s));n,f=g(s1);n2,f2=g(s2)
    f=f.reshape(v.shape)/np.maximum(n,1e-3);f2=f2.reshape(v.shape)/np.maximum(n2,1e-4);return np.where(k>0,v,np.clip(np.where(n>.02,f,f2),0,1))
def run(f,O):
    os.makedirs(O,exist_ok=True);n=os.path.basename(f)[:-4];wet=n.endswith('_wet');n=n[:-4] if wet else n;name,season=n.rsplit('_',1);P,al=clean(f);a=np.clip(al,0,1);k=(a>.35).astype(np.float32);H,W=a.shape;tot=0
    if name=='bascom':# the court lies in the shade of the elms behind us: the eye goes to the lit stone
        y_=np.clip((np.arange(H)/(W/1500)-690)/150,0,1)[:,None,None]
        for g in P:
            if g!='lamp':P[g]=P[g]*(1-.34*y_**1.2).astype(np.float32)
    for g in(('sky','lamp') if wet else MX):
        v=np.maximum(P[g],0)/np.maximum(a,1e-3)[...,None];v[a<.02]=0;v=np.sqrt(np.clip(v/MX[g],0,1)).astype(np.float32)
        if g!='lamp':v=np.clip(v+.35*(v-cv2.GaussianBlur(v,(0,0),.8)),0,1)
        u=(carry(v,k)*255+.5).clip(0,255).astype(np.uint8);p=f'{O}/{name}_{season}{"wet" if wet else ""}_{g}.webp'
        if g=='sky' and not wet:Image.fromarray(np.dstack([u,(a*255+.5).astype(np.uint8)]),'RGBA').save(p,quality=Q[g],method=6,exact=True)
        else:Image.fromarray(u).save(p,quality=Q[g],method=6)
        tot+=os.path.getsize(p)
    if wet:print(n,'wet',tot//1024,'KB');return
    d=chan(f,'Depth');far=1-np.exp(-np.maximum(np.where(d<1e8,d,0)-25,0)/480);far=np.where(k>0,far,0).astype(np.float32);far=carry(far[...,None],k,3,30)[...,0];h2,w2=H//2,W//2;p=f'{O}/{name}_{season}_far.webp';Image.fromarray((cv2.resize(far,(w2,h2),interpolation=cv2.INTER_AREA)*255+.5).clip(0,255).astype(np.uint8)).convert('RGB').save(p,quality=74,method=6);tot+=os.path.getsize(p)
    e=np.minimum(np.maximum(P['lamp'],0)*np.array((1.1,.88,.58),np.float32),1.4);e=np.where(e.max(2,keepdims=True)>.26,e,0).astype(np.float32);s=W/1500;G=.20*cv2.GaussianBlur(e,(0,0),3.4*s)+.17*cv2.GaussianBlur(e,(0,0),13*s)+.11*cv2.GaussianBlur(e,(0,0),42*s);G=cv2.resize(G,(W//4,H//4),interpolation=cv2.INTER_AREA);p=f'{O}/{name}_{season}_glow.webp';Image.fromarray((np.sqrt(np.clip(G/.6,0,1))*255+.5).astype(np.uint8)).save(p,quality=80,method=6);tot+=os.path.getsize(p)
    if season=='winter' and name in('bascom','tenney','hill','state','gym'):
        i=chan(f,'IndexOB');i=chan(f,'Object Index') if i is None else i;R=int(round(H/W*500));y=((np.arange(R)+.5)*H/R).astype(int);x=((np.arange(500)+.5)*W/500).astype(int);Image.fromarray(np.clip(np.rint(i[y][:,x]),0,255).astype(np.uint8),'L').save(f'{O}/{name}_idw.png',optimize=True);j=f[:-4]+'.json';os.path.exists(j) and shutil.copy(j,f'{O}/{name}_w.json')
    if season=='summer':
        i=chan(f,'IndexOB');i=chan(f,'Object Index') if i is None else i;R=int(round(H/W*500));y=((np.arange(R)+.5)*H/R).astype(int);x=((np.arange(500)+.5)*W/500).astype(int);Image.fromarray(np.clip(np.rint(i[y][:,x]),0,255).astype(np.uint8),'L').save(f'{O}/{name}_id.png',optimize=True);j=f[:-4]+'.json';os.path.exists(j) and shutil.copy(j,f'{O}/{name}.json')
    # a small one for the list in the app
    from look import mix
    m=mix(P,al,'day' if season!='snow' else 'day',season=='snow');np.save(f'{O}/{name}_{season}_t.npy',cv2.resize((np.dstack([m,al])).astype(np.float32),(750,int(H*750/W)),interpolation=cv2.INTER_AREA).astype(np.float16));print(n,al.shape,tot//1024,'KB',flush=True)
if __name__=='__main__':[run(f,sys.argv[1]) for f in sys.argv[2:]]

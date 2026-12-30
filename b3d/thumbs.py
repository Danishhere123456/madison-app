# The small pictures in the app's list of places: each place in each season, in the soft light of an afternoon. From the six finished webps, so nothing has to be rendered again.
import sys,re,os,glob,numpy as np,cv2
from PIL import Image
from strips import T,W
O='/home/claude/madison/webp/sp/';s=open('/home/claude/madison/app/js/spots.js').read();MID={a:(int(m),int(t)) for a,m,t in re.findall(r"^ ?(\w+):\{(?=[^\n]*n:')[^\n]*?wide:\[(\d+),\d+,(\d+)\]",s,re.M)};MX=dict(sky=1.3,left=1.3,right=1.3,high=1.3,back=1.3,lamp=3)
def one(name,season):
    I={};
    for g in MX:
        a=np.asarray(Image.open(f'{O}{name}_{season}_{g}.webp').convert('RGBA' if g=='sky' else 'RGB')).astype(np.float32)/255
        if g=='sky':al=a[...,3];a=a[...,:3]
        I[g]=a*a*MX[g]
    r=T['afternoon'];o=sum(I[g]*np.array(c,np.float32) for g,c in zip(MX,r[:6]) if c)*(.86 if season=='snow' else 1);h,w=al.shape;k=w/1500;mid,top=MID[name];lo=700 if h/k>700 else 476;H=lo-max(0,top-34);cw=H*276/184;x0=int(np.clip(mid-cw/2,0,1500-cw)*k);y0=int(max(0,top-34)*k);o=o[y0:int(lo*k),x0:int(x0+cw*k)];al=al[y0:int(lo*k),x0:int(x0+cw*k)]
    hz=np.array(r[6],np.float32);o=o*(1-r[7])+hz*r[7]*.9;g=(o@np.array((.21,.72,.07),np.float32))[...,None];o=np.maximum(g+(o-g)*1.12,0);o=o*(1+o/5.5)/(1+o*.82)*1.36;o=np.clip(o,0,1);o=np.where(o<=.0031308,o*12.92,1.055*np.power(np.maximum(o,1e-8),1/2.4)-.055)
    t=np.linspace(0,1,o.shape[0])[:,None,None];sky=(np.array((74,148,214))*(1-t)+np.array((226,232,226))*t)/255;o=o*al[...,None]+sky*(1-al[...,None]);o=cv2.resize(o.astype(np.float32),(276,184),interpolation=cv2.INTER_AREA);Image.fromarray((o*255+.5).clip(0,255).astype(np.uint8)).save(f'{O}t_{name}_{season}.jpg',quality=84)
if __name__=='__main__':
    n=0
    for f in sorted(f for f in glob.glob(O+'*_lamp.webp') if 'wet_' not in f and 'open_' not in f and 'ice_' not in f and 'ban_' not in f and 'veh_' not in f):
        a,b=os.path.basename(f)[:-10].rsplit('_',1);p=f'{O}t_{a}_{b}.jpg'
        if not os.path.exists(p) or os.path.getmtime(p)<os.path.getmtime(f):one(a,b);n+=1
    print(n,'thumbs')

# The city as a strip for the schedule, lit for seven hours of the day with the phone's own light table; and the small pictures for the app's list of places.
import sys,re,json,os,cv2,numpy as np
from look import clean
from PIL import Image
W='/home/claude/madison/webp/';os.makedirs(W+'day',exist_ok=True)
s=open('/home/claude/madison/app/js/spots.js').read();i=s.index('const L={')+8;j=s.index('}',i)+1
T=json.loads(re.sub(r'(\w+):',r'"\1":',re.sub(r'(?<![\d.])\.(\d)',r'0.\1',s[i:j])))
def lit(P,al,n,snow):
    r=T[n];o=0
    for g,c in zip(('sky','left','right','high','back','lamp'),r[:6]):
        if c:o=o+P[g]*np.array(c,np.float32)
    o=o*(.86 if snow else 1)/np.maximum(al,1e-4)[...,None];hz=np.array(r[6],np.float32);k=r[7];o=o*(1-k)+hz*k*.9;g=(o@np.array((.21,.72,.07),np.float32))[...,None];o=np.maximum(g+(o-g)*1.12,0);o=o*(1+o/5.5)/(1+o*.82)*1.36;o=np.clip(o,0,1);return np.where(o<=.0031308,o*12.92,1.055*np.power(np.maximum(o,1e-8),1/2.4)-.055)
def strip(f):
    season=os.path.basename(f)[:-4].rsplit('_',1)[1];P,al=clean(f);H,Wd=al.shape;a,b=int(H*130/500),int(H*476/500);P={k:v[a:b] for k,v in P.items()};al=al[a:b];t=0
    for n in('late','sunrise','day','afternoon','sunset','dusk','night'):
        m=lit(P,al,n,season=='snow');m=cv2.resize(np.dstack([m*al[...,None],al]).astype(np.float32),(1200,int(round(1200*(b-a)/Wd))),interpolation=cv2.INTER_AREA);A=np.clip(m[...,3:],0,1);C=np.clip(m[...,:3]/np.maximum(A,1e-3),0,1);p=f'{W}day/{season}_{n}.webp';Image.fromarray((np.dstack([C,A])*255+.5).astype(np.uint8),'RGBA').save(p,quality=82,method=6);t+=os.path.getsize(p)
    print(season,m.shape,t//1024,'KB')
if __name__=='__main__':
    for f in sys.argv[1:]:strip(f)

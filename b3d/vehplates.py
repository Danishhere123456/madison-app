# the vehicles as one sheet for the phone: a row for each, facing right in the left half and left in the right half
import sys,glob,cv2,numpy as np
from look import clean,mix
from PIL import Image
from appplates import MX,carry
D='/home/claude/b3d/out/veh/';O=sys.argv[1];CW,CH=170,72;BW,BH=424,130
S={g:None for g in MX};n=len(glob.glob(D+'v*_0.exr'));W=BW*2;H=CH*(n-1)+BH;S={g:np.zeros((H,W,3),np.float32) for g in MX};A=np.zeros((H,W),np.float32)
for i in range(n):
    for q in(0,1):
        P,al=clean(f'{D}v{i}_{q}.exr');h,w=al.shape;y=i*CH if i<n-1 else (n-1)*CH;x=q*BW;hh=CH if i<n-1 else BH;y0=y+hh-h;print(i,q,h,w)
        k=(np.clip(al,0,1)>.35).astype(np.float32)
        for g in MX:v=np.maximum(P[g],0)/np.maximum(al,1e-3)[...,None];v[al<.02]=0;S[g][y0:y0+h,x:x+w]=carry(np.sqrt(np.clip(v/MX[g],0,1)).astype(np.float32),k)
        A[y0:y0+h,x:x+w]=np.clip(al,0,1)
for g in MX:
    u=(S[g]*255+.5).clip(0,255).astype(np.uint8);p=f'{O}/veh_{g}.webp'
    if g=='sky':Image.fromarray(np.dstack([u,(A*255+.5).astype(np.uint8)]),'RGBA').save(p,quality=86,method=6,exact=True)
    else:Image.fromarray(u).save(p,quality=82,method=6)
from look import tone
im=(S['sky']**2*1.3*np.array((.5,.6,.74))+S['high']**2*1.3*np.array((1.02,.96,.84)));nt=S['sky']**2*1.3*np.array((.09,.11,.24))+S['lamp']**2*3*np.array((1.1,.88,.58))
a=A[...,None];Image.fromarray((np.hstack([tone(im)*a+.55*(1-a),tone(nt)*a+.12*(1-a)])*255).clip(0,255).astype(np.uint8)).save('/tmp/veh.png');print(H,W)

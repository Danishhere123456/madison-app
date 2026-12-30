import sys
from mixp import *
P,al,_=load(sys.argv[1]);lk=sys.argv[3];m=mix(P,al,lk,near=True);h,w=al.shape;bg={'day':(120,178,214),'dusk':(66,58,110)}[lk];a=m[...,3:];im=Image.fromarray((m[...,:3]*255*a+np.array(bg)*(1-a)).astype(np.uint8))
r=[int(x) for x in sys.argv[4].split(',')];cw,ch=w/18,h/4;rows=[im.crop((int(c*cw),int((3-q)*ch),int((c+9)*cw),int((4-q)*ch))) for q in r for c in(0,9)]
o=Image.new('RGB',(rows[0].width,sum(x.height for x in rows)));y=0
for x in rows:o.paste(x,(0,y));y+=x.height
o.save(sys.argv[2])

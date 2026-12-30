import sys
from peek import *
# full picture as the planner would crop it: python hero.py far near out looks W
far,near,out,looks=sys.argv[1:5];W=int(sys.argv[5]) if len(sys.argv)>5 else 1029;S=float(sys.argv[6]) if len(sys.argv)>6 else 1.25
P2,a2,_=load(far);P,a1,_=load(near);rows=[];H=477
for n in looks.split(','):
    b=sky(n,int(1640*S),int(H*S),int(H*S),0);im=Image.fromarray(b.astype(np.uint8));m=save(mix(P2,a2,n),'/tmp/x.png').resize((int(1640*S),int(166*S)),Image.LANCZOS);im.paste(m,(0,int(146*S)),m)
    y=int(296*S);h=int(82*S);ref=im.crop((0,y-int(h*1.9),im.width,y)).transpose(Image.FLIP_TOP_BOTTOM).resize((im.width,h),Image.LANCZOS);t=Image.new('RGB',ref.size,{'day':(70,140,190),'dusk':(48,44,100),'night':(16,26,62),'sunset':(110,70,110),'sunrise':(120,130,160),'grey':(120,140,155)}[n]);im.paste(Image.blend(ref,t,.42),(0,y));im.paste(t.getpixel((0,0)),(0,y+h,im.width,im.height))
    k=save(mix(P,a1,n,near=True),'/tmp/x.png').resize((int(1640*S),int(337*S)),Image.LANCZOS);im.paste(k,(0,int(140*S)),k);x0=int((1640-W)/2*S);im=im.crop((x0,0,x0+int(W*S),im.height));rows.append(im)
o=Image.new('RGB',(rows[0].width,sum(r.height for r in rows)));y=0
for r in rows:o.paste(r,(0,y));y+=r.height
o.save(out)

import sys
from mixp import *
from PIL import Image,ImageDraw
SKY={'day':('#71b0df','#afd8ec','#ecf2e6'),'sunrise':('#6282ae','#c29c9c','#ecc5af'),'sunset':('#454b89','#b87678','#e4ae84'),'dusk':('#272e60','#6a4f79','#b77781'),'night':('#0d1330','#1d2755','#3f4379'),'grey':('#a9b7c2','#c3ccd2','#dfe3e2')}
def sky(n,w,h,H,y0):
    c=[np.array([int(k[i:i+2],16) for i in(1,3,5)],float) for k in SKY[n]];o=np.zeros((h,w,3))
    for y in range(h):
        t=(y+y0)/H;k=c[0]+(c[1]-c[0])*(t/.42) if t<.42 else c[1]+(c[2]-c[1])*min(1,(t-.42)/.32);o[y]=k
    return o
def over(n,P,al,H,y0):
    m=mix(P,al,n);h,w=al.shape;b=sky(n,w,h,H,y0);a=m[...,3:];return Image.fromarray((m[...,:3]*255*a+b*(1-a)).astype(np.uint8))
if __name__=='__main__':
    P,al,_=load(sys.argv[1]);s=float(sys.argv[3]);ims=[over(n,P,al,477*s,170*s) for n in sys.argv[4].split(',')];w,h=ims[0].size;o=Image.new('RGB',(w,h*len(ims)))
    for i,m in enumerate(ims):o.paste(m,(0,i*h))
    o.save(sys.argv[2])

# a quick look at a render: light mixed as the phone does it
import sys,OpenEXR,numpy as np,pyoidn,cv2
L=lambda *c:np.array(c,np.float32)
def clean(p):
    f=OpenEXR.File(p);C={n.split('.',1)[1]:c.pixels for q in f.parts for n,c in q.channels.items()};alb=np.clip(C['Denoising Albedo'].astype(np.float32),0,1).copy();nor=np.dstack([C['Denoising Normal.'+a].astype(np.float32) for a in'XYZ']).copy();D=lambda g:np.maximum(pyoidn.denoise(np.maximum(C['Combined_'+g].astype(np.float32),0).copy(),alb,nor,hdr=True),0);al=C['Combined'][...,3].astype(np.float32)
    if 'Combined_left' in C:return {g:D(g) for g in('sky','left','right','high','back','lamp')},al
    P=dict(sky=D('sky'),left=D('rise'),right=D('set'),high=D('day'),lamp=D('lamp'));P['back']=P['sky']*L(.42,.36,.30)+P['left']*.10+P['right']*.10
    # the skyline was modelled earlier, in another picture size: set it into the frame that the nine places use (its shore on row 476)
    k=al.shape[1]/1500;H=int(500*k);y0=int(round((476-(304.5-146)*2.069)*k))
    def pad(x):o=np.zeros((H,)+x.shape[1:],np.float32);n=min(H-y0,x.shape[0]);o[y0:y0+n]=x[:n];return o
    return {g:pad(v) for g,v in P.items()},pad(al)
def tone(x):x=np.maximum(x,0);x=x*(1+x/5.5)/(1+x*.82)*1.36;x=np.clip(x,0,1);return np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-8),1/2.4)-.055)
MIX=dict(gold=(dict(sky=L(.30,.38,.62),right=L(1.55,.86,.42),high=L(.10,.08,.06),lamp=L(.16,.13,.08)),L(.60,.62,.80),.03),day=(dict(sky=L(.50,.60,.74),high=L(1.02,.96,.84)),L(.80,.90,.95),.04),sunset=(dict(sky=L(.36,.30,.46),right=L(1.20,.58,.34),lamp=L(.62,.50,.32)),L(.72,.42,.36),.10),back=(dict(sky=L(.42,.36,.50),back=L(1.3,.72,.42),lamp=L(.62,.50,.32)),L(.80,.50,.40),.10),night=(dict(sky=L(.060,.074,.165),high=L(.085,.105,.19),lamp=L(1.1,.88,.58)),L(.045,.05,.14),.08))
def mix(P,al,n,snow=False):
    K,hc,hk=MIX[n];o=sum(P[g]*v for g,v in K.items())*(.86 if snow else 1);a=np.maximum(al,1e-4)[...,None];o=o/a;o=o*(1-hk)+hc*hk*.9;g=(o@L(.21,.72,.07))[...,None];return tone(g+(o-g)*1.12)
if __name__=='__main__':
    P,al=clean(sys.argv[1]);bg=dict(gold=((40,96,180),(168,196,226)),day=((104,170,226),(196,226,240)),sunset=((96,70,140),(250,170,110)),back=((96,70,140),(255,190,120)),night=((14,20,52),(40,50,96)))
    out=[]
    for n in sys.argv[3].split(','):
        m=mix(P,al,n,'snow' in sys.argv[1]);h,w=al.shape;t=np.linspace(0,1,h)[:,None,None];B=(np.array(bg[n][0])*(1-t)+np.array(bg[n][1])*t)/255;im=m*al[...,None]+B*(1-al[...,None]);out.append(im)
    cv2.imwrite(sys.argv[2],cv2.cvtColor((np.vstack(out)*255).clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))

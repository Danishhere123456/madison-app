# puts a finished picture together: the app's sky, the relit 3D scene, air, glow, and what drifts through it
import sys,cv2,numpy as np,OpenEXR,math,os
from look import clean,tone,L
VIEW=dict(state=(872,700),bascom=(849,720),randall=(890,740),gym=(905,760),thai=(884,860),allen=(812,900),tenney=(884,820));HOR=dict(state=435,bascom=455,randall=450,gym=450,thai=417,allen=412,tenney=455)
W,H=1376,1728;WL=620
Z=(0,0,0)
#            sky              left             right            high             back             lamp             haze colour     haze  far
LIGHT=dict(
 day      =((.50,.60,.74),Z,Z,(1.06,.99,.86),Z,Z,(.78,.88,.95),.42,900),
 morning  =((.46,.52,.66),(1.35,.98,.62),Z,(.10,.09,.07),(.10,.07,.04),Z,(.98,.88,.76),.62,260),
 golden   =((.36,.38,.54),Z,(1.62,1.00,.54),(.10,.08,.05),(.20,.11,.05),(.19,.15,.095),(1.0,.76,.52),.50,520),
 sunset   =((.34,.30,.46),Z,(1.50,.72,.36),Z,(.34,.16,.09),(.62,.50,.32),(.98,.56,.40),.46,480),
 dusk     =((.235,.215,.40),Z,(.30,.13,.12),(.06,.07,.15),Z,(1.15,.90,.58),(.46,.28,.40),.40,420),
 night    =((.085,.105,.225),Z,Z,(.10,.13,.24),Z,(1.25,.98,.62),(.09,.11,.26),.45,420),
 snowdusk =((.30,.33,.56),Z,(.40,.19,.17),(.05,.06,.12),Z,(1.05,.80,.50),(.55,.42,.58),.45,360),
 snowday  =((.50,.58,.74),Z,(.55,.42,.30),(.44,.42,.38),Z,(.10,.08,.05),(.86,.90,.97),.45,420),
 grey     =((.78,.84,.94),Z,Z,(.10,.10,.10),Z,(.24,.19,.12),(.72,.78,.84),.5,400))
def srgb(x):return np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-8),1/2.4)-.055)
def lin(x):return np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
def depth(p):
    f=OpenEXR.File(p)
    for q in f.parts:
        for n,c in q.channels.items():
            if 'Depth' in n:d=c.pixels;d=d[...,0] if d.ndim==3 else d;return np.asarray(d,np.float32)
def comp(name,exr,sky,look,out,fx=(),lamp=1.,exp=1.,snow=False,seed=3,sun=None,shift=None,sat=1.08,k=None,wrap=.35):
    mid,wd=VIEW[name];u=W/wd;top=WL-.68*H/u;P,al=clean(exr);d=depth(exr);h0,w0=al.shape;sc=w0/(wd+12);K=LIGHT[look]
    # where the crop of the render lies in the finished picture
    M=np.float32([[u/sc,0,-6*u],[0,u/sc,-top*u]]);T=lambda a,f=cv2.INTER_CUBIC:cv2.warpAffine(a,M,(W,H),flags=f,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    a=np.maximum(al,1e-4)[...,None];o=np.zeros(al.shape+(3,),np.float32);lp=np.zeros_like(o)
    for g,v in zip(('sky','left','right','high','back','lamp'),K[:6]):
        if any(v):
            q=P[g]*np.array(v,np.float32)*(lamp if g=='lamp' else 1);o+=q
            if g=='lamp':lp=q
    o=o/a*(.86 if snow else 1)*exp;lp=lp*exp;dd=np.where(d<1e8,d,2200.);hz=(K[7]*(1-np.exp(-np.maximum(dd-25,0)/K[8])))[...,None]
    if k is not None:hz=np.clip(hz*k,0,.95)
    o=o*(1-hz)+np.array(K[6],np.float32)*hz*.62;g=(o@L(.21,.72,.07))[...,None];o=np.maximum(g+(o-g)*1.12,0)
    A=np.clip(T(al),0,1)[...,None];F=np.maximum(T((o*a).astype(np.float32)),0)/np.maximum(A,1e-3);LP=np.maximum(T(lp.astype(np.float32),cv2.INTER_LINEAR),0);DD=T(np.minimum(dd,3000).astype(np.float32),cv2.INTER_LINEAR)
    B=cv2.cvtColor(cv2.imread(sky),cv2.COLOR_BGR2RGB).astype(np.float32)/255;B=cv2.resize(B,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1);hs=int(.697*H);hy=int((HOR[name]-top)*u);sh=max(0,hs-hy-int(.05*H)) if shift is None else int(shift*H)
    S=B[:hs-2];S=S[sh:] if sh>=0 else S;S=np.vstack([S,np.repeat(S[-1:],H-S.shape[0],0)]);S=lin(S)
    f=lin(np.clip(tone(F),0,1).astype(np.float32));im=S*(1-A)+f*A
    # the bright sky creeps round the edges of what stands before it
    w_=cv2.GaussianBlur((S*(1-A)).astype(np.float32),(0,0),14);im+=w_*A*wrap*.5;w_=cv2.GaussianBlur((S*(1-A)).astype(np.float32),(0,0),90);im+=w_*A*wrap*.35
    # lamps and lit windows glow into the air
    e=np.minimum(LP,1.4);e=np.where(e.max(2,keepdims=True)>.30,e,0).astype(np.float32);im+=.18*cv2.GaussianBlur(e,(0,0),7)+.16*cv2.GaussianBlur(e,(0,0),26)+.10*cv2.GaussianBlur(e,(0,0),80)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    if sun:x,y,c,s_=sun;r=np.hypot(xx-x*W,yy-y*H)/W;im+=(np.exp(-(r/.12)**1.2)*.40+np.exp(-(r/.42)**1.3)*.22)[...,None]*np.array(c,np.float32)*s_
    r=np.random.default_rng(seed);im=im.astype(np.float32)
    if 'mist' in fx:# a low veil over the water, thicker further off
        n=cv2.resize(r.random((7,9)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);yb=(480-top)*u;v=np.exp(-((yy-yb)/(70*u))**2)*(.35+.5*n)*np.clip((DD-14)/30,0,1);im=im*(1-v[...,None]*.62)+np.array(K[6],np.float32)*v[...,None]*.62*.8
    def spots(n,y0,y1,s0,s1,c,b,glow=0,occ=None):
        ov=np.zeros((H,W),np.float32)
        for _ in range(n):x=r.uniform(0,W);y=r.uniform(y0,y1)*H;s=r.uniform(s0,s1);cv2.circle(ov,(int(x*8),int(y*8)),int(s*8),float(r.uniform(.45,1)),-1,cv2.LINE_AA,3)
        return ov
    if 'fireflies' in fx:
        ov=spots(46,.50,.93,1.6,3.6,0,0);im+=(ov[...,None]*1.0+cv2.GaussianBlur(ov,(0,0),6)[...,None]*2.6+cv2.GaussianBlur(ov,(0,0),20)[...,None]*3.2)*np.array((1.0,.92,.34),np.float32)
    if 'snow' in fx:
        for n,s0,s1,bl,al_ in((900,1.0,2.0,.6,.55),(260,2.2,4.2,1.3,.60),(46,7,13,5.5,.42)):ov=cv2.GaussianBlur(spots(n,0,1,s0,s1,0,0),(0,0),bl)[...,None]*al_;im=im*(1-ov)+ov*np.array((.92,.95,1.0),np.float32)*(.95 if look in('snowday','grey') else .62)
    if 'leaves' in fx or 'petals' in fx:
        C=((.86,.30,.06),(.70,.12,.05),(.90,.55,.08),(.62,.22,.05)) if 'leaves' in fx else((1,.62,.74),(1,.76,.84),(.98,.52,.66))
        for i in range(30 if 'leaves' in fx else 46):
            x,y=r.uniform(0,W),r.uniform(.22,.90)*H;big=r.random()<.12;s=r.uniform(20,30) if big else r.uniform(6,13);an=r.uniform(0,6.28);sq=r.uniform(.3,.8);m=np.zeros((H,W),np.float32);pts=[]
            for t in np.linspace(0,6.283,22):q=s*(1 if 'petals' in fx else (.62+.38*abs(math.cos(t*2.5))));px,py=math.cos(t)*q,math.sin(t)*q*sq;pts.append((x+px*math.cos(an)-py*math.sin(an),y+px*math.sin(an)+py*math.cos(an)))
            cv2.fillPoly(m,[np.array(np.array(pts)*8,np.int32)],1.,cv2.LINE_AA,3);y0,y1=int(max(0,y-60)),int(min(H,y+60));m[y0:y1]=cv2.GaussianBlur(m[y0:y1],(0,0),4.2 if big else .7);m=m[...,None]*(.75 if big else .95);im=im*(1-m)+m*np.array(C[i%len(C)],np.float32)*(1.0 if look in('golden','day','morning') else .5)*r.uniform(.75,1.2)
    if 'rain' in fx:
        ov=np.zeros((H,W),np.float32)
        for _ in range(520):x,y=r.uniform(-60,W),r.uniform(-80,H);l=r.uniform(26,74);cv2.line(ov,(int(x*8),int(y*8)),(int((x+l*.12)*8),int((y+l)*8)),float(r.uniform(.25,.8)),1,cv2.LINE_AA,3)
        im+=cv2.GaussianBlur(ov,(0,0),.7)[...,None]*np.array((.50,.56,.72),np.float32)*.34
    v=1-.20*np.clip(np.hypot((xx-W/2)/(W*.78),(yy-H*.52)/(H*.72))-.45,0,1)**1.5*1.6;im=im*v[...,None];im=np.clip(im,0,None);im=im/(1+.10*np.maximum(im-.7,0)*1.4)
    s=srgb(np.clip(im,0,1));s=np.clip((s-.5)*1.05+.5,0,1);g=(s@L(.3,.59,.11))[...,None];q=(s.max(2,keepdims=True)-s.min(2,keepdims=True))*sat;s=np.clip(g+(s-g)*sat*np.where(q>.62,(.62+(q-.62)*.45)/np.maximum(q,1e-3),1),0,1);s=s+(cv2.GaussianBlur(s.astype(np.float32),(0,0),1.1)-s)*-.35
    s=np.clip(s+(r.random((H,W,1))-.5)/255*1.2,0,1);cv2.imwrite(out,cv2.cvtColor((s*255+.5).astype(np.uint8),cv2.COLOR_RGB2BGR));return al.shape

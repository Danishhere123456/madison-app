# Turns light passes into finished pictures for each time of day.
import OpenEXR,numpy as np
from PIL import Image
def load(p):
    f=OpenEXR.File(p);P={}
    for part in f.parts:
        for n,c in part.channels.items():P[n]=c.pixels
    out={};al=None
    for k,v in P.items():
        for g in['sky','day','rise','set','moon','lamp']:
            if ('Combined_'+g) in k and v.ndim==3:out[g]=v[...,:3].astype(np.float32)
        if k.split('.')[-1] in('Combined','RGBA') or k.endswith('Combined') :
            if v.ndim==3 and v.shape[2]==4:al=v[...,3].astype(np.float32)
    return out,al,list(P)
L=lambda *c:np.array(c,np.float32)
LOOK={# colour of each light, then a lift toward the haze
 'predawn':dict(sky=L(.115,.150,.260),moon=L(.05,.06,.11),rise=L(.075,.045,.05),lamp=L(.86,.68,.44),haze=(L(.16,.19,.30),.14)),
 'sunrise':dict(sky=L(.50,.46,.56),rise=L(1.12,.70,.46),lamp=L(.30,.24,.16),haze=(L(.86,.62,.52),.12)),
 'morning':dict(sky=L(.50,.59,.72),rise=L(.42,.35,.25),day=L(.70,.66,.56),haze=(L(.88,.92,.92),.07)),
 'day':dict(sky=L(.50,.60,.74),day=L(1.02,.96,.84),haze=(L(.80,.90,.95),.04)),
 'afternoon':dict(sky=L(.47,.54,.64),day=L(.64,.58,.46),set=L(.50,.38,.22),haze=(L(.90,.86,.76),.05)),
 'sunset':dict(sky=L(.36,.30,.46),set=L(1.20,.58,.34),lamp=L(.62,.50,.32),haze=(L(.72,.42,.36),.13)),
 'dusk':dict(sky=L(.205,.17,.33),moon=L(.10,.10,.20),set=L(.06,.03,.04),lamp=L(1.05,.84,.56),haze=(L(.26,.16,.27),.12)),
 'night':dict(sky=L(.060,.074,.165),moon=L(.085,.105,.19),lamp=L(1.1,.88,.58),haze=(L(.045,.050,.14),.10)),
 'midnight':dict(sky=L(.036,.050,.125),moon=L(.100,.130,.250),lamp=L(.62,.50,.34),haze=(L(.022,.032,.09),.10)),
 'late':dict(sky=L(.030,.050,.105),moon=L(.070,.098,.180),lamp=L(.17,.135,.09),haze=(L(.020,.036,.08),.14)),
 'grey':dict(sky=L(.80,.85,.92),day=L(.10,.10,.10),lamp=L(.22,.18,.12),haze=(L(.70,.75,.80),.10)),
}
def tone(x):x=np.maximum(x,0);x=x*(1+x/5.5)/(1+x*.82)*1.36;x=np.clip(x,0,1);return np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-8),1/2.4)-.055)
def mix(P,al,name,sat=1.12,haze=1,gain=1,near=False,snow=False):
    if snow:gain*=.86
    sat*=1.10 if near else 1.0
    K=dict(LOOK[name])
    if near:
        haze=.22;K.update(NEAR.get(name,{}))
    o=np.zeros_like(P['sky'])
    for g,v in K.items():
        if g!='haze' and g in P:o+=P[g]*v*gain
    a=np.maximum(al,1e-4)[...,None];o=o/a;hc,hk=K['haze'];o=o*(1-hk*haze)+hc*hk*haze*.9;g=o@L(.21,.72,.07);o=g[...,None]+(o-g[...,None])*sat;y=tone(o);k=1.10 if name in('day','sunrise','grey') else 1.05;y=np.clip((y-.5)*k+.5-(.015 if name=='day' else 0),0,1);return np.dstack([y,np.clip(al,0,1)])
def save(a,p,q=90):im=Image.fromarray((a*255+.5).astype(np.uint8),'RGBA');im.save(p,quality=q,method=6) if p.endswith('webp') else im.save(p);return im
NEAR={'day':dict(sky=L(.46,.56,.66),day=L(.98,.93,.80)),'morning':dict(sky=L(.46,.55,.65),rise=L(.40,.34,.24),day=L(.68,.65,.54)),'afternoon':dict(sky=L(.44,.51,.59),day=L(.62,.57,.45),set=L(.48,.37,.21)),
 'predawn':dict(sky=L(.17,.21,.34),moon=L(.08,.10,.16),rise=L(.09,.06,.06),lamp=L(.95,.72,.44)),
 'dusk':dict(sky=L(.30,.27,.46),moon=L(.16,.17,.30),set=L(.10,.05,.06),lamp=L(1.2,.90,.54)),'night':dict(sky=L(.105,.135,.26),moon=L(.15,.20,.32),lamp=L(1.25,.94,.56)),
 'midnight':dict(sky=L(.062,.086,.185),moon=L(.150,.200,.350),lamp=L(.80,.60,.36)),'late':dict(sky=L(.052,.082,.155),moon=L(.110,.155,.265),lamp=L(.26,.195,.12)),
 'sunset':dict(sky=L(.42,.36,.50),set=L(1.25,.66,.36),lamp=L(.6,.46,.28))}

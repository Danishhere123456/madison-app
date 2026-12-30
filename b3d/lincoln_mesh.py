# The seated Lincoln before Bascom Hall, sculpted as one smooth body from simple solids (a distance field), saved as a mesh so that the render needs nothing extra.
import numpy as np
from skimage.measure import marching_cubes
h=.02;x=np.arange(-1.35,1.351,h);y=np.arange(-1.65,1.25,h);z=np.arange(-.30,3.35,h);X,Y,Z=np.meshgrid(x,y,z,indexing='ij');P=np.stack([X,Y,Z],-1).astype(np.float32)
def ell(c,r):r=np.array(r,np.float32);q=(P-np.array(c,np.float32))/r;k=np.linalg.norm(q,axis=-1);k2=np.linalg.norm(q/r,axis=-1);return k*(k-1)/np.maximum(k2,1e-5)
def cap(a,b,r0,r1=None):
    r1=r0 if r1 is None else r1;a=np.array(a,np.float32);b=np.array(b,np.float32);d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(r0+(r1-r0)*t)
def box(c,s,rd=.03,rot=None):
    q=P-np.array(c,np.float32)
    if rot:ax,a=rot;ca,sa=np.cos(a),np.sin(a);i,j={'x':(1,2),'z':(0,1),'y':(0,2)}[ax];q=q.copy();u=q[...,i]*ca+q[...,j]*sa;v=-q[...,i]*sa+q[...,j]*ca;q[...,i]=u;q[...,j]=v
    q=np.abs(q)-np.array(s,np.float32)+rd;return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-rd
def su(a,b,k=.06):m=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-m)+a*m-k*m*(1-m)
def U(L,k=.05):
    d=L[0]
    for e in L[1:]:d=su(d,e,k)
    return d
# the chair: a block with a curved back, broad arms that end in scrolls, a low plinth
chair=np.minimum.reduce([box((0,-.10,-.10),(1.12,1.30,.12),.03),box((0,.34,.58),(.80,.56,.58),.04),box((0,.92,1.15),(.86,.13,1.18),.08),cap((-.80,.92,2.33),(.80,.92,2.33),.13)]+[f for q in(-1,1) for f in(box((q*.88,.10,1.40),(.125,.88,.10),.06),cap((q*.88,-.80,1.40),(q*.88,-.80,1.41),.17),box((q*.88,-.70,.68),(.115,.12,.68),.03),box((q*.88,.30,.70),(.06,.62,.66),.02),box((q*.88,-.72,.08),(.16,.17,.10),.03))])
# the body: trousers, a long coat open at the front, a waistcoat, a bow tie
legs=[]
for q,fy in((-1,-.98),(1,-.80)):
    legs.append(U([cap((q*.24,.25,1.36),(q*.31,-.70,1.40),.225,.185),cap((q*.31,-.70,1.38),(q*.29,fy+.06,.24),.165,.115),ell((q*.31,-.74,1.40),(.175,.19,.18))],.07));legs.append(U([ell((q*.29,fy-.14,.10),(.115,.27,.095)),ell((q*.29,fy+.04,.15),(.115,.16,.13))],.05))
torso=U([ell((0,.36,1.52),(.43,.34,.40)),ell((0,.42,2.02),(.45,.29,.50)),cap((-.40,.46,2.36),(.40,.46,2.36),.175),ell((0,.38,2.42),(.26,.20,.16))],.12)
arms=[]
for q,h1 in((-1,(-.84,-.66,1.60)),(1,(.70,-.44,1.70))):
    e=(q*.80,.20,1.74);arms.append(U([cap((q*.52,.45,2.33),e,.155,.135),cap(e,h1,.135,.098)],.06));k=np.array(h1)+np.array((0,-.09,-.02));arms.append(U([ell(k,(.085,.13,.065))]+[cap(k+np.array((dx,-.06,0)),k+np.array((dx*1.15,-.20,-.05)),.026,.020) for dx in(-.055,-.018,.018,.055)],.03))
coat=[U([cap((q*.47,.30,1.42),(q*.56,-.34,1.28),.16,.13),cap((q*.56,-.34,1.28),(q*.57,-.52,.78),.12,.07),box((q*.60,-.12,1.02),(.075,.42,.34),.06)],.10) for q in(-1,1)]
lap=[U([cap((q*.30,.27,2.44),(q*.20,.09,2.16),.055,.065),cap((q*.20,.09,2.16),(q*.13,.08,1.72),.060,.035)],.04) for q in(-1,1)]
body=U([torso]+legs[::2]+arms[::2]+coat,.05);body=U([body]+lap,.018);body=np.minimum.reduce([body]+legs[1::2]+arms[1::2]+[U([ell((-.075,.115,2.44),(.075,.035,.045)),ell((.075,.115,2.44),(.075,.035,.045)),ell((0,.105,2.44),(.03,.035,.035))],.01),ell((0,.085,2.02),(.018,.018,.018)),ell((0,.075,1.88),(.018,.018,.018)),ell((0,.075,1.74),(.018,.018,.018))])
body=su(body,box((.36,-.30,1.70),(.20,.26,.022),.015,('x',.20)),.02)# the paper under his left hand
# folds in the cloth, small and only on the coat and trousers
fold=.010*np.sin(17*Z+9*X+6*np.sin(5*Y))*np.clip((2.3-Z)*2,0,1)+.008*np.sin(23*Y+11*Z);body=body+fold*(Z>.3)
# the head: long, hollow-cheeked, deep brow, beard without a moustache, thick unruly hair
H=lambda *c:(c[0],c[1]+.03,c[2]+.03)
head=U([cap(H(0,.36,2.46),H(0,.26,2.66),.125,.115),ell(H(0,.20,2.84),(.150,.175,.215)),ell(H(0,.145,2.72),(.115,.135,.12))],.05)
face=U([head,cap(H(-.085,.045,2.905),H(.085,.045,2.905),.030),cap(H(0,.028,2.89),H(0,-.012,2.795),.022,.034),cap(H(-.10,.075,2.81),H(-.115,.11,2.84),.030),cap(H(.10,.075,2.81),H(.115,.11,2.84),.030),cap(H(-.045,.040,2.735),H(.045,.040,2.735),.018)],.022)
for q in(-1,1):face=np.maximum(face,-ell(H(q*.062,.022,2.855),(.036,.030,.024)));face=su(face,ell(H(q*.060,.050,2.855),(.022,.022,.018)),.008);face=np.minimum(face,ell(H(q*.158,.19,2.82),(.022,.042,.062)))
beard=U([ell(H(0,.075,2.655),(.095,.085,.095)),cap(H(-.125,.15,2.76),H(-.06,.075,2.655),.045,.05),cap(H(.125,.15,2.76),H(.06,.075,2.655),.045,.05)],.03)+.007*np.sin(60*X)*np.sin(38*Z)
hair=U([ell(H(0,.245,2.94),(.175,.185,.155)),ell(H(-.12,.20,2.98),(.085,.13,.09)),ell(H(.07,.17,3.02),(.11,.12,.065)),cap(H(-.155,.22,2.90),H(-.150,.24,2.72),.050,.04),cap(H(.155,.22,2.90),H(.150,.24,2.72),.050,.04),ell(H(0,.33,2.82),(.14,.11,.16))],.03)+.010*np.sin(46*X+20*Z)*np.sin(30*Y+14*Z)
d=np.minimum(U([body,head],.04),np.minimum.reduce([face,beard,hair]));d=np.minimum(d,chair).astype(np.float32)
v,f,_,_=marching_cubes(d,0,spacing=(h,h,h));v+=np.array((x[0],y[0],z[0]));print(len(v),len(f));np.savez_compressed('/home/claude/b3d/lincoln.npz',v=v.astype(np.float32),f=f.astype(np.int32))

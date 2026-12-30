import sys;from kit import *
season=sys.argv[1];SPP=int(sys.argv[2]);scale=float(sys.argv[3]);out=sys.argv[4]
snow=season=='snow';bare=season in('snow','winter');R=random.Random(7);random.seed(7);MATS.clear();s=reset();lights();cam(sc=scale,f=1152);border(146,312);s.cycles.sample_clamp_indirect=4
X=lambda px,d:(px-820)*d/1152
W=winmat(.56);V=vcol();VS=vcol('smooth',.9,.1);bl=Bag();ex=Bag();sm=Bag()

CX,CY=X(1025,960),960
def bump(x,c,w):return math.exp(-((x-c)/w)**2)
BX,BY=X(556,930),930
def ground(x,y):# a soft rise under the Capitol, and a rounder hill for the old hall
    t=min(1,max(0,(y-792)/90));return 1.4+t*(3+9*bump(x,CX,120)+27*bump(x,BX,66)*min(1,max(0,(y-812)/80)))
gc='#f6f9fd' if snow else {'spring':'#93c766','summer':'#7fbb58','fall':'#a3b85a','winter':'#8bb465'}[season]
G=Bag();xs=np.linspace(-1000,1000,221);ys=[786,790,794,802,815,830,850,872,895,920,950,1000,1100,1250];vv=[(x,y,ground(x,y) if y>788 else -.6) for y in ys for x in xs];n=len(xs);G.add(vv,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(ys)-1) for i in range(n-1)],gc);G.obj('land',V,True)
# soft hills far behind, for depth
HC={'spring':('#a9cfa0','#bcd9c4'),'summer':('#93c394','#b2d3c6'),'fall':('#d9a877','#dcc3ab'),'winter':('#a7bba4','#c0cfcd'),'snow':('#e3ecf5','#eef3f9')}[season]
for D_,hh,c,ph in((1700,62,HC[0],.4),(2500,124,HC[1],2.1)):
    h=Bag();q=np.linspace(-2300,2300,240);top=[hh*(.62+.24*math.sin(x*.0031+ph)+.14*math.sin(x*.0077+ph*2)+.03*math.sin(x*.031)) for x in q];h.add([(x,D_,-5) for x in q]+[(x,D_+hh*2,z) for x,z in zip(q,top)],[(i,i+1,240+i+1,240+i) for i in range(239)],c);h.obj('hill',V,True)
rf=lambda c:'#ffffff' if snow else c
def bldg(px,y,w,h,c,k='a',seed=1,trim='#fbf4e6',crown=0):# big clear windows, one tidy crown
    x=X(px,y);z=ground(x,y)-1;d=w*.62;sd=seed*13.7
    win={'a':(4.4,4.8,.46,.56),'b':(3.2,4.7,.80,.60),'c':(5.2,5.2,.44,.58)}[k];bl.box(x,y,z,w,d,h,c,0,rf('#a39c91'),win,sd);ex.box(x,y,z+h,w+1.4,d+1.4,1.3,trim)
    if k=='c':ex.box(x,y,z+6.2,w+.8,d+.8,.8,trim)
    if crown==1:bl.box(x,y,z+h+1.2,w*.62,d*.6,h*.2,c,0,rf('#a39c91'),win,sd+2);ex.box(x,y,z+h*1.2+1.2,w*.62+1,d*.6+1,1,trim)
    if crown==2:sm.prism(x,y,z+h+1.2,w+1.6,d+1.6,h*.2,rf('#6f8f8c'),0,w*.28)
    if crown==3:sm.lathe(x,y,z+h+1.2,[(w*.2,0),(w*.2,3.4),(w*.17,4.4),(w*.1,6.4),(.05,7.4)],20,rf('#7fa6a2'))
    if crown==4:[blobs.append((x+q*w*.24,y-d*.25,z+h+1,4.2)) for q in(-1,0,1)]
    if snow:ex.box(x,y,z+h+1.2,w+.6,d+.6,.9,'#ffffff')
blobs=[]
for a in((806,1010,34,31,'#a9cbd8','b',1,'#eef4f4',0),(846,1000,36,46,'#eed7ad','a',2,'#fff6e4',1),(885,990,34,60,'#9fc4d6','b',3,'#eef4f4',0),(921,1000,34,49,'#d9836a','c',4,'#f8e6cf',3),(954,1010,26,42,'#f3e3c6','a',5,'#ffffff',2),
 (828,930,36,24,'#cf7358','c',6,'#f8e6cf',0),(872,925,40,33,'#f4e6cb','a',7,'#ffffff',4),(916,930,36,28,'#b9583f','c',8,'#f3dcc0',2),
 (1096,1010,30,45,'#f0dcb6','a',9,'#fff6e4',1),(1131,1000,34,57,'#a4c6d2','b',10,'#eef4f4',0),(1168,1005,32,43,'#d88a68','c',11,'#f8e6cf',2),(1202,1015,30,31,'#efe2cc','a',12,'#ffffff',3),
 (1146,930,40,26,'#c4634b','c',13,'#f8e6cf',4),(1106,928,28,20,'#f4e6cb','a',14,'#ffffff',2),
 (1290,1000,34,38,'#f0dcb6','a',15,'#fff6e4',0),(1330,1000,36,50,'#a4c6d2','b',16,'#eef4f4',1),(1376,1000,36,34,'#cf7358','c',17,'#f8e6cf',2),(1430,1000,36,44,'#eed7ad','a',18,'#ffffff',0),(1484,1000,34,30,'#a9cbd8','b',19,'#eef4f4',3),(1540,1000,34,24,'#d88a68','c',20,'#f8e6cf',0),
 (150,1000,36,34,'#eed7ad','a',21,'#ffffff',2),(204,1000,34,46,'#a9cbd8','b',22,'#eef4f4',0),(256,1000,34,36,'#cf7358','c',23,'#f8e6cf',1),(310,1000,34,27,'#f3e3c6','a',24,'#fff6e4',0),(90,1000,34,24,'#d88a68','c',25,'#f8e6cf',0)):bldg(*a)
# painted lakefront houses
def house(px,y,w,h,c,roof,turn=0):
    x=X(px,y);z=ground(x,y)-.8;d=w*.9;bl.box(x,y,z,w,d,h,c,0,None,(4.2,4.6,.46,.60),px*.7)
    if turn:sm.prism(x,y,z+h,d+2.4,w+2.4,w*.52,rf(roof),math.pi/2);sm.add([(x-w/2,y-d/2-.02,z+h),(x+w/2,y-d/2-.02,z+h),(x,y-d/2-.02,z+h+w*.5)],[(0,1,2)],c);ex.box(x,y-d/2-.1,z+h+w*.12,2.4,.3,3,'#5d7684')
    else:sm.prism(x,y,z+h,w+2.6,d+2.4,h*.5,rf(roof),0,w*.16);[(ex.box(x+q*w*.24,y-d*.36,z+h+.6,3,2.6,3.4,c),sm.prism(x+q*w*.24,y-d*.36,z+h+4,3.4,3.8,1.9,rf(roof),math.pi/2)) for q in(-1,1)]
    ex.box(x,y-d/2-1.6,z,w*.84,3,.7,'#fffaf0');ex.box(x,y-d/2-1.6,z+4.4,w*.9,3.4,.5,'#fffaf0');[ex.box(x+q*w*.38,y-d/2-2.8,z,.5,.5,4.4,'#fffaf0') for q in(-1,-.33,.33,1)];ex.box(x+w*.3,y,z+h,1.7,1.7,h*.62,'#a9583f')
for a in((776,820,17,10,'#f7d9a8','#8a5b48',1),(803,826,19,11,'#8fb9c9','#5d6f78',0),(834,820,17,10,'#f3b8a0','#7a5248',1),(1088,820,17,10,'#f8efe0','#6b7d80',1),(1116,826,20,11,'#e9a07c','#6d4f48',0),(1147,820,17,10,'#a7c6a2','#5f6f68',1),(1175,826,18,11,'#f7e3b4','#8a5b48',0),(1300,822,19,11,'#8fb9c9','#5d6f78',1),(1352,824,19,11,'#f7d9a8','#8a5b48',0),(1410,822,18,10,'#f3b8a0','#7a5248',1),(1470,824,19,11,'#f8efe0','#6b7d80',0),(230,822,19,11,'#e9a07c','#6d4f48',1),(170,824,19,11,'#f8efe0','#6b7d80',0),(110,822,18,10,'#8fb9c9','#5d6f78',1)):house(*a)
# ---- the old hall on its hill: a long white front, six tall columns, a pediment
z=ground(BX,BY)-1.2;WH='#f8f0de';bl.box(BX,BY,z,92,24,23,WH,0,rf('#b9ab95'),(5.4,6.6,.42,.60),5);ex.box(BX,BY,z+23,94,26,1.8,'#fffaf0');ex.box(BX,BY-13,z,30,6,2,'#fffaf0');ex.box(BX,BY-13,z+22,31,7,2.6,'#fffaf0');sm.prism(BX,BY-12,z+24.6,33,9,7.5,rf('#fffaf0'));sm.add([(BX-15.5,BY-16.6,z+24.7),(BX+15.5,BY-16.6,z+24.7),(BX,BY-16.6,z+31.4)],[(0,1,2)],'#fffaf0')
for i in range(6):sm.lathe(BX-12.5+i*5,BY-15,z+2,[(1.25,0),(1.05,1),(.9,18.6),(1.35,20)],12,'#fffdf6')
for q in(-1,1):bl.box(BX+q*39,BY-2,z,18,28,25,WH,0,rf('#b9ab95'),(5.4,6.6,.42,.60),6);ex.box(BX+q*39,BY-2,z+25,19.6,29.6,1.8,'#fffaf0')
W2=Bag();W2.add([(BX-3+q*8,yy,ground(BX,yy)+.25) for yy in(800,830,860,890,914) for q in(-.25,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(4)],'#eef3f8' if snow else '#ead9b8');W2.obj('walk',V)
# ---- the lakeside union: arcades, a red tile roof and a terrace with bright umbrellas
ux,uy=X(706,812),812;z=2;UC='#f6e6c6';bl.box(ux,uy,z,74,20,17,UC,0,None,(6.2,9,.5,.6),12);sm.prism(ux,uy,z+17,78,24,7.5,rf('#c2694a'),0,8);ex.box(ux,uy,z+16.4,77,23,1,'#fffaf0')
for q in(-1,1):bl.box(ux+q*29,uy-3,z,17,22,20,UC,0,None,(5.4,9.4,.46,.6),14);sm.prism(ux+q*29,uy-3,z+20,20,25,6,rf('#c2694a'),0,8);ex.box(ux+q*29,uy-3,z+19.5,19,24,.9,'#fffaf0')
for i in range(9):# arches along the front
    u=ux-18.4+i*4.6;ex.box(u,uy-10.6,z+.4,2.7,.5,4.6,'#5b6f78');ar=Bag();ar.lathe(0,0,0,[(1.35,0),(.001,.01)],14,'#5b6f78');sm.add([(u+math.cos(t)*1.35,uy-10.86,z+5+math.sin(t)*1.5) for t in np.linspace(0,math.pi,9)],[tuple(range(9))],'#5b6f78');sm.cyl(u+2.3,uy-11.6,z,.5,7,'#fffaf0',8)
ex.box(ux,uy-14,z-.2,96,9,.7,'#f3e6cb');ex.box(ux,uy-20,z-1.3,96,5,.9,'#e7d8bb')
if not snow:
    for i,c in enumerate(['#e8503a','#f2b632','#3f9a6b','#e8503a','#2f86b8','#f2b632','#e8503a','#3f9a6b','#f2b632','#2f86b8']):u=ux-41+i*9.1;sm.cyl(u,uy-15.5+(i%2)*2.4,z+.3,.16,4,'#ffffff',5);sm.lathe(u,uy-15.5+(i%2)*2.4,z+4,[(3.1,0),(.05,1.9)],10,c,False)
else:
    for i in range(7):sm.ball(ux-38+i*12,uy-15,z+.6,1.6,'#ffffff',8,5,.5)
# ---- the red gym, a small brick castle by the water
gx,gy=X(1242,814),814;z=2;BR='#c45a41';bl.box(gx,gy,z,34,20,18,BR,0,rf('#8b5445'),(5.6,7,.4,.6),9);ex.box(gx,gy,z+18,35.4,21.4,1.4,'#d77358')
for i in range(8):ex.box(gx-15.4+i*4.4,gy-10.4,z+19.2,2.5,1.2,2.3,'#d77358')
for q in(-1,1):
    tx=gx+q*18;sm.cyl(tx,gy-9,z,6.2,27,BR,20);sm.lathe(tx,gy-9,z+25,[(6.2,0),(7.3,1.4),(7.3,3.6),(6.4,3.6)],20,'#d77358')
    for i in range(10):t=i*.628;ex.box(tx+math.cos(t)*6.8,gy-9+math.sin(t)*6.8,z+28.4,2.2,1.6,2.4,'#d77358',t+1.571)
    for f in(7,15):ex.box(tx,gy-15.3,z+f,1.7,.6,4.4,'#4d3a38')
ex.box(gx,gy-10.4,z,7,.8,8,'#4d3a38');sm.add([(gx+math.cos(t)*3.5,gy-10.85,z+8+math.sin(t)*3.4) for t in np.linspace(0,math.pi,10)],[tuple(range(10))],'#4d3a38');sm.tube((gx,gy,z+18),(gx,gy,z+36),.25,.18,'#f4f4f4',6);ex.box(gx+3.6,gy,z+31.8,7,.3,4,'#e8483f')
# one steeple in town
sx_,sy=X(980,940),940;z=ground(sx_,sy)-1;bl.box(sx_-9,sy+4,z,20,14,13,'#ecd8b6',0,None,(5,8,.4,.6),2);sm.prism(sx_-9,sy+4,z+13,22,16,7,rf('#7a5a4c'));bl.box(sx_+5,sy,z,9,9,25,'#ecd8b6',0,None,(4.5,9,.4,.55),3);sm.lathe(sx_+5,sy,z+25,[(6.2,0),(5.4,1.4),(.05,20)],4,rf('#5f8a86'),False)
# ---- the Capitol, from its published heights in feet
ft=.3048;cz=ground(CX,CY)-1;K='#f4f1e9';K2='#e2ded3';cw=Bag();cs=Bag()
def cb(x,y,z,w,d,h,c=K,win=None,b=None):(b or cw).box(CX+x*ft,CY+y*ft,cz+z*ft,w*ft,d*ft,h*ft,c,0,('#ffffff' if snow else None),win,abs(x)+y+5)
wn=(3.1,4.6,.42,.62)
for a in((428,96),(96,428)):cb(0,0,0,a[0],a[1],66,K,wn);cb(0,0,66,a[0]+6,a[1]+6,5,K2);cb(0,0,71,a[0]-4,a[1]-4,13,K);cb(0,0,84,a[0]+2,a[1]+2,2.5,K2)
for dx,dy in((-186,0),(186,0),(0,-186),(0,186)):
    w,d=((52,112) if dx else(112,52));cb(dx,dy,0,w,d,74,K,wn);cb(dx,dy,74,w+7,d+7,6,K2)
    q=Bag();zz=cz+80*ft
    if dy:sm.prism(CX,CY+(dy)*ft,zz,(w+6)*ft,(d+6)*ft,16*ft,'#ffffff' if snow else K)
    else:sm.prism(CX+dx*ft,CY,zz,(d+6)*ft,(w+6)*ft,16*ft,'#ffffff' if snow else K,math.pi/2)
for i in range(6):# the portico facing the lake
    cs.lathe(CX+(-35+i*14)*ft,CY-(214)*ft,cz+16*ft,[(3.2*ft,0),(3*ft,3*ft),(2.6*ft,52*ft),(3.4*ft,56*ft)],10,K)
cb(0,-216,66,96,14,8,K2);cb(0,-216,0,104,18,16,K2)
cb(0,0,0,168,168,98,K,None);cb(0,0,98,176,176,4,K2);cb(0,0,102,150,150,8,K)
for sx in(-1,1):
    for sy in(-1,1):# four small domes at the corners
        px_,py=CX+sx*66*ft,CY+sy*66*ft;cs.lathe(px_,py,cz+102*ft,[(11*ft,0),(11*ft,17*ft),(12.5*ft,18*ft),(12*ft,20*ft),(9.5*ft,25*ft),(5*ft,29.5*ft),(.1,31.5*ft)],16,K);cs.lathe(px_,py,cz+133*ft,[(1.4*ft,0),(.05,7*ft)],6,'#d9b24a')
L_=lambda prof,c=K,n=48,b=None:(b or cs).lathe(CX,CY,cz,[(r*ft,h*ft) for r,h in prof],n,c)
L_([(66,100),(66,112),(63,114),(63,117),(50,117)],K);L_([(46,116),(46,163)],'#cfc9ba')
for i in range(32):a=2*math.pi*(i+.5)/32;x_,y_=CX+math.cos(a)*56*ft,CY+math.sin(a)*56*ft;cs.lathe(x_,y_,cz+117*ft,[(2.7*ft,0),(2.5*ft,2*ft),(2.1*ft,40*ft),(3*ft,43*ft)],8,K);w_=(CX+math.cos(a+math.pi/32)*46.3*ft,CY+math.sin(a+math.pi/32)*46.3*ft);ex.box(w_[0],w_[1],cz+124*ft,.6,3.6*ft,22*ft,'#6e7f88',a+math.pi/32)
L_([(46,160),(60,160),(62,163),(62,168),(60,169),(60,173),(58.5,173),(58.5,170),(48,170)],K);L_([(48,169),(48,190),(50.5,191),(50.5,194),(47,195.5)],K)
for i in range(24):a=2*math.pi*(i+.5)/24;ex.box(CX+math.cos(a)*48.3*ft,CY+math.sin(a)*48.3*ft,cz+174*ft,.5,4*ft,11*ft,'#74858d',a)
dome=[(47*math.cos(t)**.92 if t<1.5 else 6,195+46*math.sin(t)) for t in np.linspace(0,1.42,15)];L_(dome,'#ffffff' if snow else '#ece9e1',64)
for i in range(24):
    a=2*math.pi*i/24
    for (r0,h0),(r1,h1) in zip(dome[:-1],dome[1:]):cs.tube((CX+math.cos(a)*r0*ft,CY+math.sin(a)*r0*ft,cz+h0*ft),(CX+math.cos(a)*r1*ft,CY+math.sin(a)*r1*ft,cz+h1*ft),1.25*ft,1.1*ft,'#d4d0c4',5)
L_([(11,239),(11.5,243),(8,243.5),(6.4,244),(6.4,259)],K,20);[cs.lathe(CX+math.cos(a)*8.4*ft,CY+math.sin(a)*8.4*ft,cz+243*ft,[(1.1*ft,0),(1*ft,16*ft)],6,K) for a in np.linspace(0,2*math.pi,10,endpoint=False)];L_([(9.6,259),(10,262),(6.5,265),(3,268.5),(2.4,270)],K,20)
g_=Bag();g_.lathe(CX,CY,cz+269.5*ft,[(2.3*ft,0),(2*ft,4*ft),(1.5*ft,8*ft),(1.7*ft,10.5*ft),(.7*ft,12*ft),(1*ft,13.4*ft),(.05,14.8*ft)],10,'#f0bb35');g_.tube((CX,CY,cz+279.5*ft),(CX+4.6*ft,CY-.4,cz+283*ft),.6*ft,.4*ft,'#f0bb35')
cw.obj('capw',W);cs.obj('caps',VS,True).data;g_.obj('gold',mat('gold','#f0b429',.35,.6),True)
bl.obj('bl',W,group='lamp');ex.obj('ex',V);sm.obj('sm',V)
for o in bpy.data.objects:
    if o.name in('capw',):o.lightgroup='lamp'
# ---- trees
def blob(name,c,k):
    b=Bag();r=random.Random(k)
    for i in range(9):
        a=r.random()*6.28;d=r.random()*.55;h=.62+r.random()*.62;b.ball(math.cos(a)*d,math.sin(a)*d,h,.36+r.random()*.2,c if r.random()<.6 else '#%02x%02x%02x'%tuple(int(max(0,min(255,int(c[1+2*j:3+2*j],16)*r.uniform(.82,1.16)))) for j in range(3)),9,6,.88,.16,r)
    b.tube((0,0,-.1),(0,0,.6),.06,.045,'#6a5546',6);o=b.obj(name,V,True);return o
def fir(name,c,k):
    b=Bag();r=random.Random(k)
    for i in range(6):
        h=i*.23;w=(.44-i*.062);b.lathe(0,0,.14+h,[(w,0),(w*.5,.22),(.02,.42)],11,c if not(snow and i%1==0) else c);
        if snow:b.lathe(0,0,.2+h,[(w*.86,0),(w*.45,.2),(.02,.4)],11,'#ffffff')
    return b.obj(name,V)
def twig(name,k):
    b=Bag();r=random.Random(k);col='#7a6a5c'
    def br(p,a,e,l,w,d):
        q=p+Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))*l;b.tube(p,q,w,w*.7,col,5)
        if snow and w>.012:b.tube(p+Vector((0,0,w*.8)),q+Vector((0,0,w*.6)),w*.8,w*.5,'#ffffff',5)
        if d>0:[br(q,a+r.uniform(-1.6,1.6),min(1.5,max(.12,e+r.uniform(-.75,.45))),l*r.uniform(.62,.82),w*.64,d-1) for _ in range(3)]
    br(Vector((0,0,0)),0,1.55,.34,.035,4)
    if snow:
        for i in range(26):a=r.random()*6.28;d=r.random()*.5;b.ball(math.cos(a)*d,math.sin(a)*d,.55+r.random()*.6,.07+r.random()*.05,'#f4f8fc',5,4,.7,.2,r)
    return b.obj(name,V)
LEAF={'spring':['#a9d873','#93cd66','#c6e58e','#ffc2d6','#ffdbe7','#ffafca'],'summer':['#74bd5c','#86cb69','#62ab52','#98d57a'],'fall':['#f0983f','#e06a38','#f5c04a','#cf4a34','#ee8740','#b9bf5c'],'winter':[],'snow':[]}[season]
pro=[blob(f'b{i}',c,i) for i,c in enumerate(LEAF*2)] or [twig(f't{i}',i) for i in range(6)];firs=[fir(f'f{i}',c,i) for i,c in enumerate(['#3f8463','#4c936c','#377557'])]
for o in pro+firs:o.location=(0,-500,0);o.hide_render=True
def plant(p,x,y,h,z=None):o=bpy.data.objects.new('p',p.data);link(o);o.location=(x,y,(ground(x,y)-.3) if z is None else z);k=h/1.35;o.scale=(k,k,k*R.uniform(.9,1.1));o.rotation_euler=(0,0,R.random()*6.28)
KEEP=[(500,614,935),(645,768,860),(985,1066,850),(1205,1282,860)]# landmarks stay clear in front
def clear(px,y):return not any(a<px<b and y<c for a,b,c in KEEP)
i=0
while i<230:
    px=R.uniform(0,1640);y=R.uniform(796,808) if i<70 else R.uniform(838,905);h=R.uniform(10,14) if y<810 else R.uniform(14,21)
    if not clear(px,y) or (y<810 and R.random()<.35):i+=(1 if R.random()<.3 else 0);continue
    if y>810 and (640<px<770):h*=.9
    plant(R.choice(firs) if R.random()<(.13 if not bare else .3) else R.choice(pro),X(px,y),y,h);i+=1
for px,y,h in((478,880,17),(492,905,19),(634,880,17),(622,906,19),(505,868,12),(610,868,12),(652,850,15),(764,850,15),(982,858,13),(1070,858,13),(996,850,10),(1056,850,10),(1200,850,15),(1288,850,15)):plant(R.choice(pro),X(px,y),y,h)
for px in(516,532,580,596):plant(firs[0],X(px,890),890,9)
for x,y,z,h in blobs:
    if not bare:plant(R.choice(pro),x,y,h,z)
w_=Bag()
for i in range(100):x=-990+i*20;w_.box(x,787.5,-.6,20.2,1.6,2.3,['#c9bfae','#bdb3a3','#d3cab9'][i%3])
if snow:w_.box(0,788.2,1.7,1980,1.9,.6,'#ffffff')
for px in(812,1100,1160,1320,1420,200):x=X(px,780);w_.box(x,779,.7,2.4,17,.4,'#ffffff' if snow else '#d6b98a')
if not bare:
    for px,c in((640,'#e8503a'),(664,'#2f86b8'),(690,'#f2b632'),(720,'#3f9a6b'),(744,'#e8503a'),(768,'#2f86b8'),(1112,'#e8503a'),(1172,'#2f86b8')):x=X(px,770);w_.box(x,770,.1,8,2.4,1.2,'#ffffff');w_.box(x,769.9,.1,8.1,2.5,.5,c);w_.tube((x,770,1),(x,770,12.5),.14,.09,'#ffffff',5);w_.box(x+1.6,770,2.8,4.2,.6,.6,c)
w_.obj('wall',V)
def pt(x,y,z,e,c='#ffcf8a',r=.6):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin(c)[:3];l.shadow_soft_size=r;o=link(bpy.data.objects.new('p',l));o.location=(x,y,z);o.lightgroup='lamp'
for i in range(10):a=2*math.pi*i/10+.3;pt(CX+math.cos(a)*108*ft,CY+math.sin(a)*108*ft,cz+140*ft,9000,'#ffe6bd',2.5)
for i in range(8):a=2*math.pi*i/8;pt(CX+math.cos(a)*92*ft,CY+math.sin(a)*92*ft,cz+232*ft,6500,'#fff0d2',2.5)
for x in(-160,-100,-30,30,100,160):pt(CX+x*ft,CY-(280 if abs(x)<60 else 130)*ft,cz+14*ft+6,5200,'#ffdfae',1.5)
for q in(-34,-12,12,34):pt(BX+q,BY-32,ground(BX,BY-32)+5,5200,'#ffe2b4',1.5)
for q in(-30,-10,10,30):pt(ux+q,uy-19,7,2200,'#ffcf8a',1)
for q in(-18,0,18):pt(gx+q,gy-24,6,2600,'#ffc27a',1)
bulb=mat('bulb','#ffffff',.5,.2,0,'#ffd591',26);lb=Bag()
for i in range(34):px=20+i*49;x=X(px,794);z=ground(x,794);lb.ball(x,791.5,z+5,.6,'#ffffff',8,5);pt(x,791,z+5,700,'#ffc983',.5)
if not snow:
    for i in range(22):lb.ball(ux-46+i*4.4,uy-17+math.sin(i*2)*.4,z+6.4+abs(math.sin(i*.785))*-1.2,.34,'#ffffff',6,4)
lb.obj('bulbs',bulb,group='lamp')
render(out,SPP)

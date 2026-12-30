import sys;from kit import *
season=sys.argv[1];SPP=int(sys.argv[2]);scale=float(sys.argv[3]);out=sys.argv[4]
snow=season=='snow';bare=season in('snow','winter');R=random.Random(7);random.seed(7);MATS.clear();s=reset();lights();cam(sc=scale,f=1152).location.x=46;border(146,312);s.cycles.sample_clamp_indirect=4
X=lambda px,d:px*d/900
W=winmat(.42);V=vcol();VS=vcol('smooth',.9,.1);bl=Bag();ex=Bag();sm=Bag()
def ground(x,y):# the isthmus: a low rise with the Capitol on top, and Bascom Hill to the right
    t=min(1,max(0,(y-792)/70));return 1.2+t*(3.5+7.5*math.exp(-((x-196)/170)**2)+15*math.exp(-((x-352)/62)**2)*min(1,max(0,(y-812)/50)))
G=Bag();gc='#f3f7fb' if snow else {'spring':'#8fb866','summer':'#79a95a','fall':'#8fa75a','winter':'#86a062'}[season]
xs=np.linspace(-1000,1000,161);ys=[786,790,794,802,815,830,850,880,940,1100,1300];vv=[(x,y,ground(x,y) if y>788 else -.6) for y in ys for x in xs];n=len(xs);G.add(vv,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(ys)-1) for i in range(n-1)],gc);G.obj('land',V,True)
WALL=['#c98d74','#b4654e','#a5533f','#d9c3a0','#e2d3b8','#cdb694','#bfa07f','#b9c2c6','#a3b1b9','#d8d5cd','#c7a183','#94583f','#e6dfd2','#9fa9ad'];GL=['#8fb0c0','#7f9fb2','#a7c0c9','#93a8b4'];roofc='#fbfdff' if snow else None
def bldg(x,y,w,d,h,kind=None,c=None):
    z=ground(x,y)-1;k=kind or R.choice('aaabbcccd');c=c or R.choice(WALL);sd=R.random()*900;rt=roofc or R.choice(['#8d8a84','#a19c92','#77787a','#b4aea2'])
    if k=='a':# apartments: punched windows, balconies
        win=(R.choice([2.7,3.0,3.4]),3.1,R.choice([.42,.5,.56]),.55);bl.box(x,y,z,w,d,h,c,0,rt,win,sd)
        if R.random()<.6:
            for i in range(R.randint(1,3)):
                u=x-w/2+w*(i+.5+R.random()*.3)/3
                for f in range(2,int(h/3.1)):ex.box(u,y-d/2-.6,z+f*3.1,3.2,1.3,.35,'#eceae4');
        ex.box(x,y,z+h,w+.7,d+.7,.7,'#efece6' if R.random()<.5 else c)
    elif k=='b':# offices: bands of glass
        c2=R.choice(GL);win=(R.choice([1.6,2.1]),3.7,.86,.66);bl.box(x,y,z,w,d,h,R.choice(['#d3d6d6','#c2c9cc','#b8a994','#dcd6ca']),0,rt,win,sd);ex.box(x,y,z+h,w+.4,d+.4,.9,'#dfe2e2')
    elif k=='c':# brick blocks with a cornice
        c=R.choice(WALL[:3]+WALL[10:12]);win=(3.3,3.6,.4,.54);bl.box(x,y,z,w,d,h,c,0,rt,win,sd);ex.box(x,y,z+h,w+1.3,d+1.3,1,'#e6dccb');ex.box(x,y,z+3.6,w+.5,d+.5,.45,'#e6dccb')
    else:# stepped tower
        win=(2.8,3.2,.55,.6);bl.box(x,y,z,w,d,h*.72,c,0,rt,win,sd);ex.box(x,y,z+h*.72,w+.5,d+.5,.6,'#e8e4da');bl.box(x,y+1,z+h*.72,w*.68,d*.7,h*.28,c,0,rt,win,sd+3);ex.box(x,y+1,z+h,w*.68+.5,d*.7+.5,.6,'#e8e4da')
    if h>16:
        ex.box(x+(R.random()-.5)*w*.4,y,z+h+.6,w*.24,d*.35,2.8,'#c9c7c0',0,roofc or '#a7a59e')
        if R.random()<.4:ex.box(x+(R.random()-.5)*w*.6,y,z+h+.6,w*.12,d*.2,1.7,'#9ea3a4',0,roofc)
    if snow:ex.box(x,y,z+h+.7,w*.97,d*.97,.75,'#ffffff')
CX,CY=196,872
# back to front rows; heights fall away from the middle of town, and stay under the Capitol's columns
def top(x,base):e=.98*math.exp(-((x-215)/120)**2)+.80*math.exp(-((x+190)/170)**2)+.40*math.exp(-((x+520)/200)**2)+.42;return base*min(1.12,e)
for y,hb,wr,gap in((985,58,(26,46),3),(935,52,(22,42),5),(895,43,(20,38),7),(855,31,(17,32),6)):
    x=-960
    while x<960:
        w=R.uniform(*wr);u=x+w/2;h=top(u,hb)*R.uniform(.62,1.08)
        if abs(u-CX)<105:h=min(h,{985:30,935:26,895:0,855:R.uniform(9,17)}[y])
        if y>=895 and abs(u-CX)<74:h=0
        if u>262 and u<478:h=0 if y<=935 and abs(u-352)<72 else min(h,24)
        if u>478:h*=.55
        if u<-720:h*=max(.25,1-(-720-u)/260)
        if h>6:bldg(u,y+R.uniform(-9,9),w,R.uniform(16,26),max(9,min(h,57)))
        x+=w+R.uniform(.5,gap)+(R.uniform(8,30) if R.random()<.1 else 0)
# a few recognisable tall ones
for x_,y,w,d,h,k,c in((110,905,30,22,51,'b',None),(82,930,24,20,43,'a','#d9c3a0'),(284,930,28,22,49,'a','#d8d5cd'),(252,950,24,20,55,'d','#c98d74'),(20,905,34,22,33,'a','#e2d3b8'),(-32,915,30,22,35,'c',None),(-104,905,30,22,49,'d','#b9c2c6'),(-146,925,34,22,56,'a','#e2d3b8'),(-200,905,38,22,47,'b',None),(-252,915,28,20,54,'a','#c98d74'),(-306,905,38,22,43,'c',None),(-372,905,30,22,50,'b',None),(-440,905,34,22,45,'a','#cdb694'),(-520,900,34,22,48,'d','#d8d5cd'),(-600,905,32,22,42,'a','#c98d74')):bldg(x_,y,w,d,h,k,c)
# houses and boathouses down at the water
x=-900
while x<930:
    w=R.uniform(9,15);u=x;yy=R.uniform(803,818)
    if not(250<u<440):
        z=ground(u,yy)-.5;h=R.uniform(6.5,10.5);c=R.choice(['#f1ece0','#e4d6bd','#b9654e','#a4b4b6','#d7c8a6','#8fa3a0','#c9997c','#f4f1ea']);bl.box(u,yy,z,w,11,h,c,0,None,(2.5,3.1,.42,.5),R.random()*99);sm.prism(u,yy,z+h,w+1.6,12.6,R.uniform(3.5,5.5),'#fbfdff' if snow else R.choice(['#6d5a4e','#7b7f80','#8a5a45','#56626a']),R.choice([0,0,math.pi/2]) if abs(w-11)<3 else 0,R.choice([0,2]))
    x+=w+R.uniform(4,17)
# ---- campus: the long hall on the hill, the slab tower, the red gym, the union at the water
z=ground(352,868);bl.box(345,868,z-1,58,20,15,'#eadfc6',0,roofc or '#9b9184',(3.4,4,.42,.6),5);ex.box(345,857,z-1,18,4,17,'#f2ead7');sm.prism(345,857,z+16,20,6,4,'#efe6d2');ex.box(345,868,z+14,60,22,1,'#f4eddd')
for i in range(6):sm.cyl(337.5+i*3,854.5,z,.6,14,'#fbf6ea',8)
bl.box(409,905,ground(409,905)-1,30,20,66,'#d9d1c1',0,roofc or '#8c877d',(1.5,3.5,.7,.5),77);ex.box(409,905,ground(409,905)+65,31,21,1.4,'#e7e0d2')
bl.box(268,812,1.5,30,18,15,'#b0503b',0,roofc or '#7c4a3c',(3.3,4.4,.36,.6),9)
for sx in(-1,1):
    sm.cyl(268+sx*15.5,803,1.5,4.2,20,'#b9573f',14);
    for i in range(8):a=i*math.pi/4;ex.box(268+sx*15.5+math.cos(a)*3.9,803+math.sin(a)*3.9,21.5,1.6,1.6,1.8,'#c4654b',a)
for i in range(9):ex.box(256+i*3,803,16.5,1.6,1.6,1.7,'#c4654b')
bl.box(318,806,1.5,52,18,13,'#eadcc0',0,None,(4.2,6,.55,.62),12);sm.prism(318,806,14.5,55,21,5,'#fbfdff' if snow else '#a5604a',0,6);ex.box(318,794.5,1.4,60,5,.8,'#d9cdb4')
for i in range(11):sm.cyl(295+i*4.6,796.8,1.6,.5,5,'#f3ead6',8)
ex.box(318,797,6.6,50,3,.8,'#f3ead6')
# steeples
for px,y,h,c in((-140,848,38,'#cbb79c'),(262,850,40,'#b2654d'),(-420,846,36,'#d9cbb2')):
    u=X(px,y);z=ground(u,y)-1;bl.box(u,y,z,7,7,h*.55,c,0,None,(3.5,8,.3,.5),4);sm.lathe(u,y,z+h*.55,[(5,0),(4.6,1),(.05,h*.45)],4,'#4e6a68' if not snow else '#dfe8ee',False);bl.box(u,y+14,z,11,20,12,c,0,roofc or '#6a5a50',(3,5,.4,.6),2)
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
LEAF={'spring':['#a7cc6e','#8fbf62','#bfd884','#f0b9cc','#fbe3ea'],'summer':['#5f9a50','#6fa858','#4f8a48','#7bb163'],'fall':['#e08a35','#c9502f','#eab23f','#b8432c','#d8772c','#8fa24e'],'winter':[],'snow':[]}[season]
pro=[blob(f'b{i}',c,i) for i,c in enumerate(LEAF*2)] or [twig(f't{i}',i) for i in range(6)];firs=[fir(f'f{i}',c,i) for i,c in enumerate(['#3f6f55','#4a7a5b','#356350'])]
for o in pro+firs:o.location=(0,-500,0);o.hide_render=True
def plant(p,x,y,h):o=bpy.data.objects.new('p',p.data);link(o);o.location=(x,y,ground(x,y)-.3);k=h/1.35;o.scale=(k,k,k*R.uniform(.9,1.15));o.rotation_euler=(0,0,R.random()*6.28)
for i in range(620):
    x=R.uniform(-960,960);y=R.uniform(792,806) if i<330 else R.uniform(806,850)
    if 250<x<349 and y<812 and R.random()<.8:continue
    if abs(x-CX)<60 and y>826:continue
    plant(R.choice(firs) if R.random()<(.2 if not bare else .27) else R.choice(pro),x,y,R.uniform(8,14.5)*(1 if y>800 else .82))
for i in range(46):x=R.gauss(352,46);plant(R.choice(pro+firs[:1]),x,R.uniform(815,850),R.uniform(9,14))
# seawall, piers, moored boats
w_=Bag();
for i in range(150):x=-960+i*13;w_.box(x,787.5,-.6,13.2,1.6,2.1,R.choice(['#b9b2a4','#a9a398','#c6beae']))
if snow:w_.box(0,788.2,1.5,1960,1.8,.5,'#ffffff')
for i in range(26):x=R.uniform(-900,920);w_.box(x,781,.7,1.8,13,.3,'#ffffff' if snow else '#c9b894')
if not bare:
    for i in range(20):x=R.uniform(262,400) if i<11 else R.uniform(-600,60);y=R.uniform(764,780);w_.box(x,y,.15,6,1.9,.9,'#fafafa');w_.tube((x,y,1),(x,y,9.5),.09,.06,'#eceff0',4);w_.box(x+1.1,y,2.3,2.8,.4,.4,R.choice(['#2f5f9a','#b8402f','#2f7f78']))
w_.obj('wall',V)
# ---- lights after dark
def pt(x,y,z,e,c='#ffcf8a',r=.6):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin(c)[:3];l.shadow_soft_size=r;o=link(bpy.data.objects.new('p',l));o.location=(x,y,z);o.lightgroup='lamp'
for i in range(10):a=2*math.pi*i/10+.3;pt(CX+math.cos(a)*108*ft,CY+math.sin(a)*108*ft,cz+140*ft,8200,'#ffe6bd',2.5)
for i in range(8):a=2*math.pi*i/8;pt(CX+math.cos(a)*92*ft,CY+math.sin(a)*92*ft,cz+232*ft,5600,'#fff0d2',2.5)
for x in(-150,-90,-30,30,90,150):pt(CX+x*ft,CY-(270 if abs(x)<60 else 120)*ft,cz+14*ft+6,2600,'#ffdfae',1)
bulb=mat('bulb','#ffffff',.5,.2,0,'#ffd591',26);lb=Bag()
for i in range(58):x=-940+i*33+R.uniform(-6,6);z=ground(x,794);lb.ball(x,791.5,z+4.2,.42,'#ffffff',6,4);pt(x,791.2,z+4.2,260,'#ffc983',.4)
for i in range(70):x=R.uniform(-930,930);pt(x,R.uniform(824,925),ground(x,860)+5,900,'#ffc27a',.6)
lb.obj('bulbs',bulb,group='lamp')
render(out,SPP)

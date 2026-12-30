# Four little scenes for the holiday card: the space at the left stays quiet for the words and the count.
import sys;from kit import *
which=sys.argv[1];SPP=int(sys.argv[2]);PX=int(sys.argv[3]);out=sys.argv[4]
s=reset();lights();P_=.13;WU,HU=26.0,20.6;UP=Vector((0,math.sin(P_),math.cos(P_)));FW=Vector((0,math.cos(P_),-math.sin(P_)))
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o;c.type='ORTHO';c.ortho_scale=WU;o.location=UP*(HU/2-{'ramadan':2.9,'adha':.6}.get(which,1.6))-FW*200;o.rotation_euler=(math.pi/2-P_,0,0);c.clip_end=900;s.render.resolution_x=PX;s.render.resolution_y=int(PX*HU/WU)
V=vcol();VS=vcol('smooth',.5,.4);B=Bag();S=Bag();G=Bag();L=Bag();gold=mat('gold','#eeb63f',.28,.7);glow=mat('glow','#ffe3b0',.5,.2,0,'#ffcf8c',1.15);soft=mat('softglow','#fff1d2',.5,.2,0,'#ffe9bd',.85);SG=Bag();MO=Bag();moonm=mat('moonm','#f4f6ff',.9,.1,0,'#dbe6ff',1.05)
R=random.Random(3)
def pt(x,y,z,e,col='#ffcf8a',r=.4):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin(col)[:3];l.shadow_soft_size=r;q=link(bpy.data.objects.new('p',l));q.location=(x,y,z);q.lightgroup='lamp'
def crescent(b,x,y,z,R0,ri=.80,off=.36,tilt=.6,th=.35):
    a0=math.acos((1+off*off-ri*ri)/(2*off));t=np.linspace(a0,2*math.pi-a0,40);O=[(math.cos(a)*R0,math.sin(a)*R0) for a in t];b0=math.atan2(math.sin(a0),math.cos(a0)-off);u=np.linspace(b0,2*math.pi-b0,40);I=[(off*R0+math.cos(a)*ri*R0,math.sin(a)*ri*R0) for a in u];co,si=math.cos(tilt),math.sin(tilt);W=lambda p,yy:(x+p[0]*co-p[1]*si,yy,z+p[0]*si+p[1]*co);n=40
    for k in range(n-1):
        m=[(O[k][0]+I[k][0])/2,(O[k][1]+I[k][1])/2];m2=[(O[k+1][0]+I[k+1][0])/2,(O[k+1][1]+I[k+1][1])/2]
        for a,a2,m_,m2_ in((O[k],O[k+1],m,m2),(I[k],I[k+1],m,m2)):b.add([W(a,y),W(a2,y),W(m2_,y-th),W(m_,y-th)],[(0,1,2,3),(3,2,1,0)],'#ffffff')
def star(b,x,y,z,r,n=5,k=.45,th=.2):
    P=[(math.sin(math.pi*i/n)*(r if i%2==0 else r*k),math.cos(math.pi*i/n)*(r if i%2==0 else r*k)) for i in range(2*n)];V_=[(x+a,y,z+q) for a,q in P]+[(x,y-th,z)];b.add(V_,[(i,(i+1)%(2*n),2*n) for i in range(2*n)]+[((i+1)%(2*n),i,2*n) for i in range(2*n)],'#ffffff')
def dome(b,x,y,z,r,col,on=1.0,n=40,ribs=0):
    pr=[(r*1.0,0),(r*1.05,.22*r*on),(r*1.03,.45*r*on),(r*.90,.74*r*on),(r*.66,1.0*r*on),(r*.38,1.22*r*on),(r*.14,1.40*r*on),(.03*r,1.56*r*on)];b.lathe(x,y,z,pr,n,col);G.lathe(x,y,z+1.50*r*on,[(.07*r,0),(.10*r,.10*r),(.04*r,.2*r),(.08*r,.3*r),(.02*r,.42*r),(.015*r,.6*r)],10,'#ffffff');crescent(G,x,y,z+(1.5*on+.72)*r,.17*r,tilt=1.2,th=.03*r)
    for i in range(ribs):
        a=2*math.pi*i/ribs
        for p,q in zip(pr[:-2],pr[1:-1]):b.tube((x+math.cos(a)*p[0],y+math.sin(a)*p[0],z+p[1]),(x+math.cos(a)*q[0],y+math.sin(a)*q[0],z+q[1]),.022*r,.022*r,'#ffffff' if col!='#ffffff' else '#dfe6ea',4)
def minaret(x,y,z,h,r,col,cap,k=2,hat=1):
    B.box(x,y,z,r*2.6,r*2.6,h*.16,col);S.lathe(x,y,z+h*.16,[(r*1.05,0),(r,h*.02),(r*.92,h*.36)],18,col)
    zz=z+h*.52
    for i in range(k):S.lathe(x,y,zz,[(r*.92,0),(r*1.45,h*.02),(r*1.5,h*.035),(r*1.35,h*.035),(r*1.35,h*.05)],18,'#fff8e6');[B.box(x+math.cos(a)*r*1.4,y+math.sin(a)*r*1.4,zz+h*.035,r*.12,r*.12,h*.03,'#fff8e6') for a in np.arange(0,6.28,.5)];S.lathe(x,y,zz+h*.035,[(r*(.80-.12*i),0),(r*(.74-.12*i),h*.17)],18,col);zz+=h*.19
    dome(S,x,y,zz,r*.82,cap,1.15*hat,20)
def arch(b,x,y,z,w,h,col,pt_=1,n=10):# a pointed arch facing the viewer
    P=[(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h)]+[(x+w/2*math.cos(t)*(1),y,z+h+w*.62*math.sin(t)**(.8)) for t in np.linspace(.15,math.pi-.15,n)]+[(x-w/2,y,z+h)];b.add(P,[tuple(range(len(P)))],col)
def lantern(x,y,z,k,g1='#ffffff',top=None,tone='#2fa7a0'):# a brass fanous
    n=8;q=lambda a:(a[0]*k,a[1]*k);G.lathe(x,y,z,[q(a) for a in((.30,0),(.75,.10),(.95,.32),(.86,.42))],n,'#ffffff',False);L.lathe(x,y,z+.42*k,[q(a) for a in((.80,0),(1.02,.75),(.80,1.65))],n,'#ffffff',False)
    for i in range(n):a=2*math.pi*i/n;ca,sa=math.cos(a),math.sin(a);[G.tube((x+ca*p[0]*k,y+sa*p[0]*k,z+(.42+p[1])*k),(x+ca*r_[0]*k,y+sa*r_[0]*k,z+(.42+r_[1])*k),.055*k,.055*k,'#ffffff',5) for p,r_ in(((.83,0),(1.05,.75)),((1.05,.75),(.83,1.65)))]
    G.lathe(x,y,z+1.13*k,[q(a) for a in((1.03,0),(1.10,.04),(1.03,.08))],n,'#ffffff',False);G.lathe(x,y,z+2.07*k,[q(a) for a in((.95,0),(1.0,.10),(.70,.30))],n,'#ffffff',False);S.lathe(x,y,z+2.35*k,[q(a) for a in((.72,0),(.74,.22),(.56,.62),(.28,.92),(.1,1.08))],n*2,tone);G.lathe(x,y,z+3.38*k,[q(a) for a in((.12,0),(.16,.1),(.05,.25))],8,'#ffffff')
    for i in range(12):a=2*math.pi*i/12;G.tube((x+math.cos(a)*.2*k,y,z+(3.80+math.sin(a)*.2)*k),(x+math.cos(a+.53)*.2*k,y,z+(3.80+math.sin(a+.53)*.2)*k),.035*k,.035*k,'#ffffff',5)
    if top:G.tube((x,y,z+4.0*k),(x,y,top),.035,.035,'#ffffff',5)
    pt(x,y-1.7*k,z+1.2*k,46*k*k,'#ffbe62',.5*k)
def ground(col,z=0,tone=None):B.add([(-40,-70,z),(40,-70,z),(40,60,z),(-40,60,z)],[(0,1,2,3)],col)
def string(p,q,n,sag,b=None,cols=None,r=.13):
    for i in range(n+1):
        t=i/n;x,y,z=[p[j]+(q[j]-p[j])*t for j in range(3)];z-=sag*4*t*(1-t);(b or L).ball(x,y,z,r,cols[i%len(cols)] if cols else '#ffffff',8,6)
        if i:B.tube(pr,(x,y,z),.02,.02,'#6a5a50',4)
        pr=(x,y,z)
def moon(x,y,z,R0,lit):# the moon as it really looks that night: lit is how much of it shines, from the right
    n=40;t=np.linspace(-math.pi/2,math.pi/2,n);k=1-2*lit;V_=[];B.add([(x+math.cos(a)*R0*.99,y+.4,z+math.sin(a)*R0*.99) for a in np.linspace(0,6.283,48,endpoint=False)],[tuple(range(48))],'#c9bddb')
    for a in t:V_+=[(x+math.cos(a)*R0,y,z+math.sin(a)*R0),(x+math.cos(a)*R0*k,y,z+math.sin(a)*R0)]
    MO.add(V_,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)]+[(2*i+2,2*i+3,2*i+1,2*i) for i in range(n-1)],'#ffffff')
def lamb(x,y,z,k,f=1,ribbon=None,seed=1,down=0):
    r_=random.Random(seed);W_='#fffaf0';q=lambda a,b,c_:(x+a*k*f,y+b*k,z+c_*k);bz=1.55-down*.75
    S.ball(*q(0,0,bz),1.12*k,W_,20,13,.84)
    for i in range(64):
        a=r_.random()*6.283;e=math.asin(r_.uniform(-.55,1));S.ball(*q(math.cos(a)*math.cos(e)*1.25,math.sin(a)*math.cos(e)*.92,bz+math.sin(e)*.92),r_.uniform(.24,.36)*k,W_ if r_.random()<.75 else '#f4ead9',9,7)
    hx,hz_=1.42,bz+1.02-down*.1;S.ball(*q(hx,-.12,hz_),.50*k,'#e9cdb0',16,11,1.0);S.ball(*q(hx+.34,-.24,hz_-.14),.33*k,'#f1d9bf',14,10,.9);S.ball(*q(hx+.60,-.34,hz_-.10),.09*k,'#a86a5c',8,6,.7)
    for i in range(9):S.ball(*q(hx-.22+r_.uniform(-.2,.26),-.05+r_.uniform(-.25,.25),hz_+.40+r_.uniform(-.05,.14)),.21*k,W_,8,6)
    for sg in(-1,1):S.tube(q(hx-.10,sg*.36-.05,hz_+.16),q(hx-.26,sg*.80-.05,hz_-.04),.17*k,.07*k,'#e0bfa2',9);S.ball(*q(hx+.30,sg*.27-.26,hz_+.12),.075*k,'#2a2320',9,7);S.ball(*q(hx+.33,sg*.27-.30,hz_+.15),.022*k,'#ffffff',5,4)
    if not down:
        for a,b in((-.62,-.42),(-.62,.42),(.62,-.42),(.62,.42)):S.tube(q(a,b,.0),q(a,b,1.0),.15*k,.19*k,'#d9bb9c',9);S.ball(*q(a,b,.08),.17*k,'#5a463a',9,6,.7)
    else:[S.tube(q(a,-.8,.18),q(a+.7,-1.02,.14),.17*k,.14*k,'#d9bb9c',9) for a in(-.5,.5)]
    S.ball(*q(-1.36,0,bz+.12),.30*k,W_,9,7)
    if ribbon:
        S.lathe(x+1.0*k*f,y-.06*k,z+(bz+.42)*k,[(.52*k,0),(.56*k,.09*k),(.50*k,.18*k)],16,ribbon);G.ball(*q(1.16,-.62,bz+.36),.14*k,'#ffffff',12,8)
def dates(x,y,z,k,bowl):
    S.lathe(x,y,z,[(.6*k,0),(.7*k,.3*k),(1.9*k,.55*k),(2.0*k,.68*k),(1.8*k,.66*k)],40,bowl);G.lathe(x,y,z+.58*k,[(1.96*k,0),(2.02*k,.05*k),(1.96*k,.1*k)],40,'#ffffff')
    for h,m,rr in((.80,11,1.35),(1.12,8,.9),(1.42,4,.42)):[S.tube((x+math.cos(a)*rr*k-.30*k*math.sin(a),y+math.sin(a)*rr*.8*k+.2*k*math.cos(a),z+h*k),(x+math.cos(a)*rr*k+.30*k*math.sin(a),y+math.sin(a)*rr*.8*k-.2*k*math.cos(a),z+(h+.05)*k),.27*k,.22*k,['#6a2f17','#7d3d1d','#552410'][i%3],12) for i,a in enumerate(np.arange(0,6.28,6.283/m))]
if which=='ramadan':
    ground('#5b4f92',-.2);WL,CP,TL='#f3e3cf','#2f8f96','#e7cfae'
    for k,(x,y,w,h,cc) in enumerate(((-9,24,26,3.4,'#5a4f97'),(10,30,30,4.4,'#6b5aa4'),(-2,16,30,1.6,'#4d448a'))):S.ball(x,y,-.6,w/2,cc,40,14,h/(w/2))
    _B,_S,_G,_L=B,S,G,L;B,S,G,L=Bag(),Bag(),Bag(),Bag()
    B.box(5.6,6,0,11.5,6,4.4,WL);B.box(5.6,6,4.4,12.1,6.6,.35,TL);[B.box(.2+i*.72,2.8,4.75,.36,.3,.42,TL) for i in range(16)];S.lathe(5.6,5.4,4.7,[(3.0,0),(3.0,1.0),(3.15,1.1),(3.15,1.35)],40,WL);dome(S,5.6,5.4,6.0,2.95,CP,1.02,48,16)
    for q in(-1,1):S.lathe(5.6+q*4.3,5,4.7,[(1.1,0),(1.1,.5),(1.2,.6)],24,WL);dome(S,5.6+q*4.3,5,5.3,1.12,CP,1.05,28)
    for i,a in enumerate(np.linspace(.35,2.79,7)):arch(L,5.6-math.cos(a)*3.02,5.4-math.sin(a)*3.04,4.95,.42,.38,'#ffffff')
    arch(G,5.6,2.96,0,2.9,2.4,'#ffffff');arch(L,5.6,2.92,0,2.3,2.1,'#ffffff');[arch(L,5.6+q,2.96,.9,.95,1.5,'#ffffff') for q in(-4.6,-3.2,3.2,4.6)]
    minaret(-1.6,6.5,0,12.4,.62,WL,CP);minaret(12.0,6.5,0,13.6,.62,WL,CP)
    for a,b in((_B,B),(_S,S),(_G,G),(_L,L)):# lift it onto the hill
        a.add([(x*.86+1.0,y+6,z*.86+2.9) for x,y,z in b.v],b.f,'#ffffff');a.c[-len(b.f):]=b.c
    B,S,G,L=_B,_S,_G,_L;S.ball(5.8,11,-6.0,14,'#51468f',48,18,.64)
    crescent(SG,2.1,20,13.0,1.75,ri=.90,off=.30,tilt=.75,th=.4)
    lantern(-9.8,-5,11.2,.92,top=24,tone='#8c5fc0');lantern(10.4,-6,12.2,1.0,top=24,tone='#d9574a');lantern(7.4,-6,9.8 if 0 else 14.4,.72,top=24,tone='#2fa7a0')
    # the cloth, dates, water, soup and the Quran on its stand
    S.lathe(5.4,-6.5,-.1,[(7.4,0),(7.4,.16),(.02,.18)],64,'#b5443c');S.lathe(5.4,-6.5,.08,[(6.8,0),(6.8,.04),(.02,.05)],64,'#e9c46a');S.lathe(5.4,-6.5,.12,[(6.5,0),(6.5,.04),(.02,.05)],64,'#b5443c');z=.16
    dates(2.4,-7.2,z,.92,'#2f7f8f')
    for x,y in((5.0,-8.2),(6.2,-7.6)):S.lathe(x,y,z,[(.36,0),(.42,.1),(.48,1.35),(.44,1.35)],22,'#cfeaf6');S.lathe(x,y,z+.12,[(.40,0),(.445,.92),(.02,.93)],22,'#7cc8ee')
    S.lathe(6.0,-5.2,z,[(.5,0),(.6,.2),(1.25,.62),(1.32,.78),(1.18,.76)],32,'#fff4e0');S.lathe(6.0,-5.2,z+.62,[(1.14,0),(.02,.03)],32,'#d9772e');[S.ball(6.0+math.cos(a)*.6,-5.2+math.sin(a)*.4,z+.68,.09,'#5fa24e',7,5) for a in(0,2,4)]
    qx,qy,qz=9.7,-6.6,z
    for sg in(-1,1):B.add([(qx-sg*1.35,qy+.55,qz),(qx-sg*1.35,qy-.55,qz),(qx+sg*1.55,qy-.55,qz+2.0),(qx+sg*1.55,qy+.55,qz+2.0)],[(0,1,2,3),(3,2,1,0)],'#8a5a35');B.add([(qx-sg*1.35,qy-.56,qz),(qx-sg*1.10,qy-.56,qz),(qx+sg*1.60,qy-.56,qz+1.86),(qx+sg*1.55,qy-.56,qz+2.04)],[(0,1,2,3),(3,2,1,0)],'#6f4526')
    for sg in(-1,1):
        P=[(qx+sg*(.05+1.62*u/8),qz+1.16+u/8*1.02+.20*math.sin(math.pi*u/8)) for u in range(9)]
        for u in range(8):a,b=P[u],P[u+1];B.add([(a[0],qy-1.05,a[1]),(b[0],qy-1.05,b[1]),(b[0],qy+1.05,b[1]+.34),(a[0],qy+1.05,a[1]+.34)],[(0,1,2,3),(3,2,1,0)],'#fffaf0');B.add([(a[0],qy-1.10,a[1]-.13),(b[0],qy-1.10,b[1]-.13),(b[0],qy+1.10,b[1]+.21),(a[0],qy+1.10,a[1]+.21)],[(0,1,2,3),(3,2,1,0)],'#1f6b52');B.add([(a[0],qy-1.06,a[1]-.12),(b[0],qy-1.06,b[1]-.12),(b[0],qy-1.06,b[1]),(a[0],qy-1.06,a[1])],[(0,1,2,3),(3,2,1,0)],'#f0e4c8')
        for v in range(6):yy=qy-.78+v*.30;a,b=P[1],P[7];B.add([(a[0]+sg*.05,yy,a[1]+.055+(yy-qy+1.05)*.162+.045),(b[0]-sg*.05,yy,b[1]+.02+(yy-qy+1.05)*.162+.045),(b[0]-sg*.05,yy+.09,b[1]+.035+(yy-qy+1.05)*.162+.045),(a[0]+sg*.05,yy+.09,a[1]+.07+(yy-qy+1.05)*.162+.045)],[(0,1,2,3),(3,2,1,0)],'#8a7a66')
    pt(5.8,2.6,5.6,300,'#ffc873',.8);pt(5.8,5,10,200,'#ffd59a',1);pt(4.5,-10,5,260,'#ffcf94',1.2);pt(9,-10,6,160,'#ffcf94',1);LK='dusk';SKY=('#191a4d','#3f2f78','#b0628a')
elif which=='fitr':
    ground('#e9b98a',-.2);S.ball(-6,30,-1,17,'#f0c79c',40,14,.26);S.ball(12,34,-1,18,'#e8b58d',40,14,.32)
    # a low table with sweets, tea and a gift
    S.lathe(5.2,1.5,0,[(5.9,0),(6.1,.2),(6.1,1.7),(6.25,1.85),(6.0,1.95),(.02,1.96)],56,'#fff7ea');[S.lathe(5.2,1.5,h,[(6.14,0),(6.18,.06),(6.14,.12)],56,'#2fa7a0') for h in(.45,.85)];z=1.95
    S.lathe(3.6,-1.2,z,[(.6,0),(.7,.3),(1.9,.55),(2.0,.68),(1.8,.66)],40,'#2f7fb8');G.lathe(3.6,-1.2,z+.58,[(1.96,0),(2.02,.05),(1.96,.1)],40,'#ffffff')
    for h,m,rr in((.86,9,1.25),(1.30,6,.75),(1.72,3,.34)):[S.tube((3.6+math.cos(a)*rr-.28*math.sin(a),-1.2+math.sin(a)*rr*.8+.2*math.cos(a),z+h),(3.6+math.cos(a)*rr+.28*math.sin(a),-1.2+math.sin(a)*rr*.8-.2*math.cos(a),z+h+.05),.29,.25,['#7a3b1e','#8d4a25','#6a3018'][i%3],12) for i,a in enumerate(np.arange(0,6.28,6.283/m))]
    G.lathe(7.4,.2,z,[(.7,0),(.95,.15),(1.25,.9),(1.15,1.6),(.7,2.1),(.75,2.2),(.4,2.5),(.12,2.7),(.2,2.95),(.03,3.2)],28,'#ffffff');G.tube((6.35,.1,z+.9),(5.5,0,z+2.0),.2,.1,'#ffffff',12);G.tube((5.5,0,z+2.0),(5.25,0,z+2.0),.1,.09,'#ffffff',10);[G.tube((8.45+math.cos(a)*.62,.2,z+1.2+math.sin(a)*.72),(8.45+math.cos(a+.35)*.62,.2,z+1.2+math.sin(a+.35)*.72),.1,.1,'#ffffff',8) for a in np.arange(-1.6,1.5,.35)]
    for x,y in((5.9,-2.2),(7.0,-2.5)):S.lathe(x,y,z,[(.55,0),(.58,.08),(.2,.1)],20,'#ffffff');S.lathe(x,y,z+.1,[(.25,0),(.36,.35),(.30,.6),(.40,.95)],20,'#c8571f');G.lathe(x,y,z+.95,[(.40,0),(.42,.06),(.36,.08)],20,'#ffffff')
    B.box(10.2,.4,0,3.0,2.6,3.0,'#e2503a',.2);B.box(10.2,.4,3.0,3.3,2.9,.6,'#ef6a4f',.2);B.box(10.2,.4,0,.62,2.66,3.62,'#ffe08a',.2);B.box(10.2,.4,0,3.06,.6,3.62,'#ffe08a',.2);[S.ball(10.2+q*.6,.4,4.0,.55,'#ffd05a',14,9,.62) for q in(-1,1)];S.ball(10.2,.4,3.9,.26,'#f0b52e',10,7)
    # balloons
    for x,y,zz,rr,cc in((10.6,6,12.2,1.55,'#2fa7a0'),(8.4,7,13.8,1.5,'#f4b32f'),(12.0,8,14.9,1.45,'#e86f9e'),(9.9,9,16.2,1.4,'#8c6cc8')):S.ball(x,y,zz,rr,cc,28,18,1.16);S.lathe(x,y,zz-rr*1.16-.16,[(.17,0),(.03,.18)],8,cc);B.tube((x,y,zz-rr*1.2),(10.2,.6,4.2),.025,.025,'#fff6e2',4)
    BC=['#e2503a','#f4b32f','#2fa7a0','#8c6cc8','#e86f9e','#2f7fb8']
    def bunt(p,q,n,sag):
        for i in range(n):
            f=lambda t:tuple(p[j]+(q[j]-p[j])*t-(sag*4*t*(1-t) if j==2 else 0) for j in range(3));a,b=f(i/n+.012),f((i+1)/n-.012);m=((a[0]+b[0])/2,a[1]-.05,(a[2]+b[2])/2-1.15);B.add([a,b,m],[(0,1,2),(2,1,0)],BC[i%6]);B.tube(f(i/n),f((i+1)/n),.03,.03,'#fff6e2',4)
    bunt((-14,3,18.2),(3,3,18.9),13,1.0);bunt((3,3,18.9),(15,3,18.4),9,.9)
    crescent(SG,2.2,20,13.0,1.9,ri=.90,off=.30,tilt=.75,th=.4)
    for i in range(46):x,zz=R.uniform(-13,13),R.uniform(4,18);B.box(x,-3+R.random()*2,zz,.22,.05,.13,BC[i%6],R.random()*3)
    pt(4,-6,8,260,'#ffe0b0',1.5);LK='sunrise';SKY=('#4f8fc4','#f3bd9c','#ffdfae')
elif which=='adha':
    ground('#d9c3a0',-.2);_B,_S,_G,_L=B,S,G,L;B,S,G,L=Bag(),Bag(),Bag(),Bag()
    cx,cy=5.0,4
    for k in range(5):
        rr=5.4+k*2.6;t=np.linspace(0,2*math.pi,80);B.add([(cx+math.cos(a)*r_,cy+math.sin(a)*r_,.02+k*.001) for a in t for r_ in(rr,rr+.22)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(79)],'#cdbfa6')
    a_=.42;B.box(cx,cy,0,6.1,6.1,.42,'#e6dcc8',a_);B.box(cx,cy,.42,5.4,5.4,7.0,'#1d1b20',a_);B.box(cx,cy,7.42,5.5,5.5,.16,'#2a272d',a_);g_=lambda z,h,k:G.box(cx,cy,z,5.44+k,5.44+k,h,'#ffffff',a_);g_(5.0,.86,.02);G.box(cx,cy,4.72,5.47,5.47,.09,'#ffffff',a_);G.box(cx,cy,6.0,5.47,5.47,.09,'#ffffff',a_)
    co,si=math.cos(a_),math.sin(a_);F_=lambda u,v,z:(cx+u*co-v*si,cy+u*si+v*co,z)
    for i in range(11):u=-2.4+i*.48;[B.add([F_(u-.15,-2.76,5.18),F_(u+.15,-2.76,5.18),F_(u+.1,-2.76,5.66),F_(u-.1,-2.76,5.66)],[(0,1,2,3),(3,2,1,0)],'#7a5a1e')];B.add([F_(2.76,u-.15,5.18),F_(2.76,u+.15,5.18),F_(2.76,u+.1,5.66),F_(2.76,u-.1,5.66)],[(0,1,2,3),(3,2,1,0)],'#7a5a1e')
    G.add([F_(-1.5,-2.75,1.9),F_(-.1,-2.75,1.9),F_(-.1,-2.75,4.35),F_(-1.5,-2.75,4.35)],[(0,1,2,3),(3,2,1,0)],'#ffffff');[B.add([F_(-1.38+q*.62,-2.78,2.02),F_(-.88+q*.62,-2.78,2.02),F_(-.88+q*.62,-2.78,4.2),F_(-1.38+q*.62,-2.78,4.2)],[(0,1,2,3),(3,2,1,0)],'#b98722') for q in(0,1)]
    # arcades and minarets behind
    for i in range(20):x=-14+i*1.55;B.box(x,17,0,.42,.6,3.2,'#fff6e4');arch(B,x+.775,17.2,0,1.12,2.2,'#c9a878')
    B.box(0,17.6,3.4,34,1.2,1.0,'#fff6e4');B.box(0,17.6,4.4,34.4,1.5,.25,'#e6d3b0');[dome(S,-12.4+i*3.1,18.5,4.6,.85,'#fff8ea',1.0,20) for i in range(9)]
    minaret(-1.6,20,0,10.6,.62,'#fff4e0','#fff8ea',3);minaret(11.6,20,0,11.4,.62,'#fff4e0','#fff8ea',3)
    for i in range(34):# pilgrims, small and far enough away to be only shapes
        a=R.uniform(0,6.28);rr=R.uniform(5.0,9.4);x,y=cx+math.cos(a)*rr,cy+math.sin(a)*rr*.92
        if y>cy+1 and abs(x-cx)<3.4:continue
        cc=R.choice(['#ffffff','#ffffff','#fdf6ea','#e9f0f2','#d7c7ae','#7f9fae']);S.lathe(x,y,.02,[(.24,0),(.27,.5),(.16,.98),(.05,1.08)],10,cc);S.ball(x,y,1.24,.17,R.choice(['#c98e63','#8d5a3b','#e0ab80','#3a2a22','#ffffff']),9,7)
    for a,b in((_B,B),(_S,S),(_G,G),(_L,L)):
        a.add([(x*.72+4.4,y*.72+16,z*.72+3.4) for x,y,z in b.v],b.f,'#ffffff');a.c[-len(b.f):]=b.c
    B,S,G,L=_B,_S,_G,_L;B.box(0,33,2.4,90,62,1.0,'#f3ead9')
    gr=Bag();q=np.linspace(-20,20,90);H=lambda x:3.0+1.0*math.exp(-((x-6)/8.5)**2)+.25*math.sin(x*.35+1)
    gr.add([(x,y,H(x)*(1-((y+2)/11)**2*.9) if y<-2 else H(x)) for y in np.linspace(-13,-2,14) for x in q]+[(x,-1.8,-2) for x in q],[(j*90+i,j*90+i+1,(j+1)*90+i+1,(j+1)*90+i) for j in range(14) for i in range(89)],'#7fae58');B.v+=[];B.add(gr.v,gr.f,'#86b45c')
    HY=lambda x,y:H(x)*(1-((y+2)/11)**2*.9)
    for i in range(420):x,y=R.uniform(-14,14),R.uniform(-9.5,-2.4);z=HY(x,y);h=R.uniform(.22,.5);B.add([(x-.05,y,z-.05),(x+.05,y,z-.05),(x+R.uniform(-.12,.12),y,z+h)],[(0,1,2),(2,1,0)],R.choice(['#9cc86c','#78a650','#b4d67e']))
    for i in range(26):x,y=R.uniform(-13,13),R.uniform(-9,-3);S.ball(x,y,HY(x,y)+.18,.11,R.choice(['#ffffff','#ffe08a','#ffb3c7']),6,5)
    lamb(3.5,-6.6,HY(3.5,-6.6)-.05,1.5,1,'#2f9a5f',2);lamb(10.6,-7.4,HY(10.6,-7.4)-.02,1.0,-1,'#e2503a',5);lamb(-6.4,-4.2,HY(-6.4,-4.2)-.05,.8,1,None,8)
    moon(.6,44,11.2,1.15,.80);pt(7,8,9,420,'#ffe0b0',1.5);pt(-2,22,9,160,'#ffd59a',1);pt(13,22,9,160,'#ffd59a',1);pt(6,-15,8,420,'#ffd9b0',2);LK='sunset';SKY=('#3d4788','#c97a74','#ffc58a')
else:
    ground('#2c5f52',-.1);WL='#fbf4e4';GD='#2f9a5f'
    B.box(5.4,8,0,18,7,4.2,WL);B.box(5.4,8,4.2,18.6,7.6,.4,'#e9dcc0');[B.box(-3.4+i*.8,4.2,4.6,.4,.3,.45,'#fff8ea') for i in range(23)]
    for i in range(9):x=-2.6+i*2.0;arch(B,x,4.44,0,1.5,2.3,'#d8b98a');arch(L,x,4.40,0,1.15,2.1,'#ffffff')
    S.lathe(6.0,7,4.6,[(3.1,0),(3.1,1.7),(3.3,1.8),(3.3,2.1)],48,WL);[arch(L,6.0-math.cos(a)*3.12,7-math.sin(a)*3.14,5.05,.5,.62,'#ffffff') for a in np.linspace(.3,2.84,9)];dome(S,6.0,7,6.7,3.1,GD,1.02,56,20)
    dome(S,.2,7,4.6,1.4,'#dfe8e4',1.0,28);minaret(-2.6,9,0,13.4,.68,WL,GD,3);minaret(12.0,9,0,15.6,.68,WL,GD,3)
    moon(1.7,24,12.5,1.35,.95)
    string((-14,-2,17.6),(1,-2,18.6),20,1.5,L,None,.15);string((1,-2,18.6),(14.4,-2,17.2),18,1.5,L,None,.15);string((-14,2,14.8),(-3,2,16.6),14,1.2,L,None,.12)
    # roses along the front
    for i in range(26):
        x=-13+i*1.04+R.uniform(-.3,.3);z=.35+R.random()*.6;y=-3+R.random();S.ball(x,y+.4,z-.2,.75,'#2f7a56',10,7,.8,.12,R);cc=R.choice(['#ffb3c7','#ffffff','#ff8fae','#ffd9e4']);[S.ball(x+math.cos(a)*.16,y-.2+math.sin(a)*.12,z+.46+(q%2)*.06,.2,cc,9,6,.8) for q,a in enumerate(np.arange(0,6.28,1.26))];S.ball(x,y-.25,z+.56,.16,cc,8,6)
    lantern(-9.6,-5,9.6,.86,top=24,tone='#2f9a5f');lantern(11.4,-6,11.6,.9,top=24,tone='#2f9a5f')
    pt(6,1.5,3,320,'#ffd08a',1);pt(6,1,9.4,260,'#e9ffd9',1.2);pt(-2.4,5,8,110,'#ffd59a',.6);pt(12,5,9,110,'#ffd59a',.6);LK='dusk';SKY=('#06283a','#0f5a55','#6fae86')
for b,m_,sm in((B,V,False),(S,VS,True),(G,gold,True),(L,glow,False),(SG,soft,True),(MO,moonm,False)):
    if b.v:ob=b.obj('h',m_,sm);ob.lightgroup='lamp' if m_ in(glow,soft,moonm) else ''
print('LOOK',LK,SKY);render(out,SPP)

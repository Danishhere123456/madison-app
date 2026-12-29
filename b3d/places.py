from spotkit import *
def gable(s,b,x,y,z,w,d,h,c,roofc,rot=0,over=.5,wallb=None):# a pitched roof with its ridge towards the viewer, and the wall that fills the gable
    q,n=math.cos(rot),math.sin(rot);P=lambda a,o,k:(x+a*q-o*n,y+a*n+o*q,z+k);W=w/2+over;D=d/2+over;k=h*W/(w/2);t=.28;y0=-over*h/(w/2)
    s.R.add([P(-W,-D,y0),P(0,-D,h),P(0,D,h),P(-W,D,y0)],[(0,1,2,3)[::-1]],rf(roofc));s.R.add([P(W,-D,y0),P(0,-D,h),P(0,D,h),P(W,D,y0)],[(0,1,2,3)],rf(roofc))
    s.V.add([P(-W,-D-.02,y0-t),P(0,-D-.02,h-t),P(W,-D-.02,y0-t),P(W,-D-.02,y0+.05),P(0,-D-.02,h+.05),P(-W,-D-.02,y0+.05)],[(0,1,4,5),(1,2,3,4)],'#fbf6ea')
    g=[P(-w/2,-d/2,0),P(w/2,-d/2,0),P(0,-d/2,h)];b.add(g,[(0,1,2)],c,[[(0,0),(w,0),(w/2,h)]],NW)
def hip(s,x,y,z,w,d,h,c,rot=0,over=.6,ridge=None):s.R.prism(x,y,z,w+2*over,d+2*over,h,rf(c),rot,(d+2*over)/2 if ridge is None else (w+2*over-ridge)/2)
def cone(b,x,y,z,r,h,c,n=24,flare=.12):b.lathe(x,y,z,[(r,0),(r*(.56+flare*0),h*.40),(.02,h)],n,c)
def steps(b,x,y,z,w,n,run,rise,c='#efe6d2',c2='#dccfb4'):
    for i in range(n):b.box(x,y-run*(n-i-.5),z,w+(n-i)*.0,run,rise*(i+1),c if i%2 else c2)
    if S.snow:
        for i in range(n):b.box(x,y-run*(n-i-.5)+run*.25,z+rise*(i+1),w,run*.45,.05,'#ffffff')
def column(b,x,y,z,r,h,c,n=16):b.lathe(x,y,z,[(r*1.35,0),(r*1.35,.12*r*4),(r*1.05,r*.8),(r,r*1.2),(r*.86,h-r*1.8),(r*1.0,h-r*1.5),(r*1.4,h-r*.8),(r*1.45,h)],n,c)
# ---------- the Capitol, from its published heights in feet ----------
def capitol(lit=.55):
    s=Site();ft=.3048;K='#f6f3ec';K2='#e6e1d5';K3='#fbf9f3';w=(3.1,4.8,.40,.62);TP='#ffffff' if S.snow else '#cfcabd'
    def cb(x,y,z,a,b,h,c=K,win=NW,bag=None):bx(bag or s.A,x*ft,y*ft,z*ft,a*ft,b*ft,h*ft,c,0,win,abs(x)+y+5,TP)
    for a in((428,96),(96,428)):
        cb(0,0,0,a[0],a[1],18,K2);cb(0,0,18,a[0]-3,a[1]-3,48,K,w);cb(0,0,17,a[0]+3,a[1]+3,2.2,K3);cb(0,0,64,a[0]+6,a[1]+6,5,K3);cb(0,0,69,a[0]-4,a[1]-4,13,K);cb(0,0,82,a[0]+2,a[1]+2,2.6,K3)
    for q in range(-9,10):
        if abs(q)>1:s.V.box(q*21.4*ft,-49.4*ft,19*ft,3*ft,2.6*ft,46*ft,K3)   # flat pilasters along the wings
    for dx,dy in((-186,0),(186,0),(0,-186),(0,186)):
        a,b=((52,112) if dx else(112,52));cb(dx,dy,0,a,b,20,K2);cb(dx,dy,20,a-2,b-2,54,K,w);cb(dx,dy,74,a+7,b+7,6,K3)
        if dy:gable_cap(s,dx*ft,dy*ft,80*ft,(a+6)*ft,(b+8)*ft,17*ft,K3,0)
        else:s.SM.prism(dx*ft,0,80*ft,(b+6)*ft,(a+6)*ft,16*ft,TP,math.pi/2)
    for dx in(-186,186):# colonnades at the ends of the wings
        for i in range(6):column(s.SM,(dx-20+i*8)*ft,-60*ft,20*ft,2.0*ft,52*ft,K3,12)
        cb(dx,-60,72,56,8,4,K3)
    for i in range(8):column(s.SM,(-45.5+i*13)*ft,-218*ft,20*ft,2.9*ft,54*ft,K3,16)
    cb(0,-216,73.6,104,14,6.5,K3);cb(0,-216,0,112,20,20,K2);gable_cap(s,0,-216*ft,80*ft,108*ft,16*ft,17*ft,K3,0)
    for i in range(12):s.V.box(0,(-228-i*3.2)*ft,0,(96+(3 if i%2 else 0))*ft,3.4*ft,(20-i*1.65)*ft,'#ffffff' if S.snow and i%2 else (K3 if i%2 else '#d9d3c4'))
    for q in(-1,1):cb(q*56,-246,0,13,40,16,K3);s.SM.ball(q*56*ft,-262*ft,20*ft,2.6*ft,'#6f7f78',10,8,1.7);s.BU.ball(q*56*ft,-234*ft,24*ft,1.5*ft,'#ffffff',10,8)
    cb(0,0,0,168,168,98,K,(3.4,5.4,.36,.5));cb(0,0,97,176,176,4,K3);cb(0,0,101,150,150,9,K)
    for sx in(-1,1):
        for sy in(-1,1):
            u,v=sx*66*ft,sy*66*ft;s.SM.lathe(u,v,102*ft,[(12*ft,0),(12*ft,3*ft),(9*ft,3.4*ft),(9*ft,16*ft),(12.6*ft,17*ft),(12.4*ft,20*ft),(11*ft,22*ft),(9.2*ft,26*ft),(5.4*ft,30*ft),(1.6*ft,32*ft),(1.4*ft,35*ft),(.05,38*ft)],24,TP if S.snow else K3)
            for i in range(10):a=i*.628;column(s.SM,u+math.cos(a)*10.6*ft,v+math.sin(a)*10.6*ft,105*ft,.95*ft,12.4*ft,K3,8);s.V.box(u+math.cos(a+.314)*9.1*ft,v+math.sin(a+.314)*9.1*ft,107*ft,.25,2.8*ft,8*ft,'#6e7f88',a+.314)
    L_=lambda p,c=K,n=64,b=None:(b or s.SM).lathe(0,0,0,[(r*ft,h*ft) for r,h in p],n,c)
    L_([(68,108),(68,113),(65,115),(65,118),(50,118)],K3);L_([(46,117),(46,163)],'#d3cdbf')
    for i in range(36):
        a=2*math.pi*(i+.5)/36;column(s.SM,math.cos(a)*57*ft,math.sin(a)*57*ft,118*ft,2.25*ft,43*ft,K3,12);a2=a+math.pi/36;archp(s.GL,math.sin(a2)*46.4*ft,-math.cos(a2)*46.4*ft,123*ft,4.4*ft,24*ft,'#6e7f88',a2,8)
    L_([(46,160),(61.5,160),(61.5,162),(63.5,164),(63.5,167.5),(61,168.5),(61,170.5),(50,170.5)],K3)
    for i in range(72):a=2*math.pi*i/72;s.V.box(math.cos(a)*60.4*ft,math.sin(a)*60.4*ft,170*ft,1.0*ft,1.0*ft,3.8*ft,K3,a)
    L_([(61.2,173.6),(61.2,174.8),(59.4,174.8),(59.4,173.6)],K3);L_([(48.6,170),(48.6,190),(51.4,191.2),(51.4,194),(47.6,195.6)],K)
    for i in range(24):a=2*math.pi*(i+.5)/24;archp(s.GL,math.sin(a)*48.8*ft,-math.cos(a)*48.8*ft,175*ft,4.2*ft,9*ft,'#74858d',a,8);archring(s.V,math.sin(a)*48.8*ft,-math.cos(a)*48.8*ft,174*ft,4.2*ft,10*ft,1.1*ft,.9*ft,K3,a,8)
    dome=[(47.4*math.cos(t)**.94 if t<1.5 else 6,195.4+46.5*math.sin(t)) for t in np.linspace(0,1.42,22)];L_(dome,'#ffffff' if S.snow else '#efece4',96)
    for i in range(24):
        a=2*math.pi*i/24
        for (r0,h0),(r1,h1) in zip(dome[:-1],dome[1:]):s.SM.tube((math.cos(a)*r0*ft,math.sin(a)*r0*ft,h0*ft),(math.cos(a)*r1*ft,math.sin(a)*r1*ft,h1*ft),1.3*ft,1.15*ft,'#dcd7ca',6)
        for t in(.30,.62):r,h=47.9*math.cos(t)**.94,195.4+46.5*math.sin(t);s.SM.ball(math.cos(a+.131)*r*ft,math.sin(a+.131)*r*ft,h*ft,1.35*ft,'#c9c3b4',8,6)
    L_([(12.6,239.5),(13,243.5),(9,244),(6.6,244.4),(6.6,259)],K3,28)
    for a in np.linspace(0,2*math.pi,12,endpoint=False):column(s.SM,math.cos(a)*9*ft,math.sin(a)*9*ft,243.6*ft,.9*ft,15.6*ft,K3,8)
    for a in np.linspace(.26,2*math.pi+.26,12,endpoint=False):archp(s.GL,math.sin(a)*6.75*ft,-math.cos(a)*6.75*ft,246*ft,2.2*ft,9*ft,'#ffe1a0',a,6)
    L_([(10.6,259),(10.8,262),(7,265),(3.2,268.5),(2.5,270.4)],K3,24)
    g=s.GO;g.lathe(0,0,270*ft,[(2.7*ft,0),(2.3*ft,3*ft),(1.7*ft,8*ft),(2*ft,10.8*ft),(.8*ft,12.4*ft),(1.15*ft,13.8*ft),(.05,15.6*ft)],12,'#f0bb35');g.tube((0,0,280*ft),(5*ft,-.6,284*ft),.7*ft,.45*ft,'#f0bb35')
    for i in range(12):a=2*math.pi*i/12+.26;s.lamp(math.cos(a)*112*ft,math.sin(a)*112*ft,140*ft,8200,'#ffe6bd',2.5);s.lamp(math.cos(a)*92*ft,math.sin(a)*92*ft,232*ft,4600,'#fff0d2',2.5)
    for x in(-190,-120,-70,70,120,190):s.lamp(x*ft,-92*ft,8*ft,4200,'#ffdfae',1.5)
    for x in(-40,0,40):s.lamp(x*ft,-300*ft,26*ft,6000,'#ffdfae',2)
    return s
def gable_cap(s,x,y,z,w,d,h,c,rot=0):# a classical pediment: raking cornice round a sunk triangle
    s.SM.add([(x-w/2,y-d/2,z),(x+w/2,y-d/2,z),(x+w/2,y+d/2,z),(x-w/2,y+d/2,z),(x,y-d/2,z+h),(x,y+d/2,z+h)],[(3,0,4,5),(1,2,5,4)],'#ffffff' if S.snow else c);t=h*.13;s.V.add([(x-w/2,y-d/2-.05,z),(x+w/2,y-d/2-.05,z),(x,y-d/2-.05,z+h),(x-w/2+t*3.6,y-d/2-.05,z+t),(x+w/2-t*3.6,y-d/2-.05,z+t),(x,y-d/2-.05,z+h-t*1.25)],[(0,1,4,3),(1,2,5,4),(2,0,3,5)],c);s.V.add([(x-w/2+t*3,y-d/2+.35,z+t*.8),(x+w/2-t*3,y-d/2+.35,z+t*.8),(x,y-d/2+.35,z+h-t)],[(0,1,2)],'#ddd6c6')
    for i in range(7):q=(i-3)/3.6;hh=(h-t*2.4)*(1-abs(q))*.62;s.SM.ball(x+q*w*.34,y-d/2+.25,z+t+hh*.5,max(.12,hh*.34),c,8,6,1.5)
# ---------- Monona Terrace: a half circle of white arches standing in the lake ----------
def terrace():
    s=Site();W='#f7f2e6';W2='#e9e0cd';R_=52;H=15.5
    ang=lambda i,n:-math.pi+math.pi*(i)/n   # from the left shore round the front to the right
    pos=lambda a,r:(math.cos(a)*r,math.sin(a)*r)
    def band(r0,r1,z,h,c,b=None,a0=-math.pi,a1=0,n=72):
        b=b or s.V;V=[]
        for i in range(n+1):
            a=a0+(a1-a0)*i/n
            for r,zz in((r1,z),(r1,z+h),(r0,z+h),(r0,z)):V.append((math.cos(a)*r,math.sin(a)*r,zz))
        b.add(V,[(i*4+j,(i+1)*4+j,(i+1)*4+j+1,i*4+j+1) for i in range(n) for j in range(3)],c)
    band(0,R_+1.6,-.8,2.6,W2);band(0,R_+2.4,1.8,.6,W);nb=11
    # piers and arches over the water
    for i in range(nb*2+1):a=ang(i,nb*2);x,y=pos(a,R_+1.7);s.V.box(x,y,-.8,1.1,1.2,3,W,a+math.pi/2)
    for i in range(nb):
        a=ang(i+.5,nb);x,y=pos(a,R_-1.0);r=a+math.pi/2;big=2.6
        archp(s.GL,x,y,2.9,9.4,4.4,'#6f9fb4',r,20);x,y=pos(a,R_-.95);archring(s.V,x,y,2.6,9.4,4.7,1.25,1.5,W,r,22)
        for q in(-.5,-.17,.17,.5):# bars of the great windows
            u,v=x+math.cos(r)*q*9.0,y+math.sin(r)*q*9.0;hh=4.5+math.sqrt(max(.05,4.7**2-(q*9.0)**2));s.V.box(u,v,2.8,.20,.30,hh,W,r)
        for h in(2.4,5.2,7.4):s.V.box(x,y,2.8+h,9.0*(1 if h<5 else .92 if h<7 else .62),.3,.18,W,r)
        # scallops of light glass along the head
        for k in range(9):t=math.pi*(k+.5)/9;u=math.cos(t)*4.05;z=7.3+math.sin(t)*4.05;s.SM.ball(x+math.cos(r)*u-math.sin(r)*-.0,y+math.sin(r)*u,z,.42,'#bfe3ea',8,6,1)
    for i in range(nb+1):a=ang(i,nb);x,y=pos(a,R_-.4);s.V.box(x,y,2.4,3.0,1.9,H-2.4,W,a+math.pi/2);s.V.box(*pos(a,R_+.75),2.4,1.5,.5,H-3.4,W2,a+math.pi/2);s.BU.ball(*pos(a,R_+1.3),H-1.6,.42,'#ffffff',10,8)
    band(R_-3,R_-.55,11.9,3.8,W);band(R_-4,R_+1.4,H,.9,W);band(R_-.2,R_+1.4,H+.9,.35,W2)
    for i in range(110):a=ang(i+.5,110);s.V.box(*pos(a,R_+.6),H+1.2,.36,.4,.95,W,a+math.pi/2)
    band(R_,R_+1.15,H+2.1,.32,W);band(0,R_-4,H-.2,1.1,'#ffffff' if S.snow else '#e5d8c0')
    # two round ramps, one at each end
    for q in(-1,1):
        cx=q*(R_+10);r=11.5
        for k in range(5):s.V.lathe(cx,5,k*3.5-.8,[(r,0),(r,1.7),(r-.7,1.7),(r-.7,.4),(3,.4)],48,W);
        for k in range(20):a=k*.314;s.V.box(cx+math.cos(a)*(r-.6),5+math.sin(a)*(r-.6),-.8,.7,.7,15.2,W2,a)
        s.V.lathe(cx,5,14.9,[(r+.8,0),(r+.8,1),(r-1,1.1),(.1,1.2)],48,'#ffffff' if S.snow else W);s.SM.lathe(cx,5,16,[(4.6,0),(4.6,2.4),(5.6,2.6),(4,4.2),(1.2,5),(.05,6)],36,'#ffffff' if S.snow else '#9fc6c4');s.lamp(cx,-9,4,3000,'#ffd7a0',1.5);s.lamp(cx,-8,10,2400,'#ffd7a0',1.5)
    # the roof garden: planters, umbrellas, a round pavilion
    s.SM.lathe(0,-14,H+.8,[(8.5,0),(8.5,3.6),(10.4,3.9),(10.4,4.7),(6,6.4),(.1,7)],48,'#ffffff' if S.snow else W);[s.GL.add([(math.sin(a)*8.56-math.cos(a)*1.1,-14-math.cos(a)*8.56-math.sin(a)*1.1,H+1.2),(math.sin(a)*8.56+math.cos(a)*1.1,-14-math.cos(a)*8.56+math.sin(a)*1.1,H+1.2),(math.sin(a)*8.56+math.cos(a)*1.1,-14-math.cos(a)*8.56+math.sin(a)*1.1,H+4),(math.sin(a)*8.56-math.cos(a)*1.1,-14-math.cos(a)*8.56-math.sin(a)*1.1,H+4)],[(0,1,2,3)],'#6f9fb4') for a in np.linspace(-1.4,1.4,9)]
    for i in range(13):
        a=ang(i+.5,13);x,y=pos(a,R_-8);s.V.lathe(x,y,H+.8,[(1.7,0),(2.1,1.2),(1.8,1.25),(.1,1.1)],20,W2);S.late.append(('oak' if i%2 else 'bloom',x,y,H+1.6,5.2))
    if not S.bare:
        for i in range(8):a=ang(i+.9,8.8);x,y=pos(a,R_-3.4);umbrella(s,x,y,H+.8,['#d8442f','#f0a92e','#ffffff'][i%3])
    for i in range(16):a=ang(i+.5,16);folk(s,*pos(a,R_-2.2),H+.8)
    for i in range(9):a=ang(i+.5,9);x,y=pos(a,R_+9);s.lamp(x,y,2.5,2600,'#ffd7a0',1.6)
    for i in range(7):a=ang(i+.5,7);x,y=pos(a,R_-9);s.lamp(x,y,H+6,1100,'#ffe2b4',1)
    return s
def umbrella(s,x,y,z,c,k=1.):
    s.V.cyl(x,y,z,.05*k,2.5*k,'#f4efe4',6);s.SM.lathe(x,y,z+1.95*k,[(1.55*k,0),(1.5*k,.08),(.75*k,.45*k),(.03,.72*k)],10,c);s.V.cyl(x,y,z,.62*k,.05,'#f4efe4',14);s.V.cyl(x,y,z+.72*k,.62*k,.06,'#f4efe4',14)
# ---------- Bascom Hall, and Lincoln in front of it ----------
def bascom():
    s=Site();W='#f5e9cf';W2='#fdf7e8';D='#e3d3b2';w=(4.3,5.6,.42,.60)
    bx(s.T,0,0,0,58,22,3.4,D);bx(s.T,0,0,3.4,56,20,17.4,W,0,w,5);s.V.box(0,0,3.2,57,21,.6,W2);s.V.box(0,0,20.6,58.4,22.4,1.3,W2);dentil(s.V,0,0,20.1,57,21.2,W2,.9,.5);s.V.box(0,0,21.9,56,20,1.4,W);s.V.box(0,0,23.2,57,21,.4,rf(W2))
    for q in(-1,1):
        x=q*44;bx(s.T,x,2,0,32,17,3.2,D);bx(s.T,x,2,3.2,31,16,14.4,W,0,w,6+q);s.V.box(x,2,3.0,32,17,.5,W2);s.V.box(x,2,17.4,33,18,1.1,W2);dentil(s.V,x,2,16.9,32,17,W2,.9,.45);s.V.box(x,2,18.5,31,16,1.1,W);s.V.box(x,2,19.5,31.6,16.6,.35,rf(W2))
        x=q*63;bx(s.T,x,0,0,11,21,20.8,W,0,w,8+q);s.V.box(x,0,3,12,22,.5,W2);s.V.box(x,0,20.2,13,23,1.3,W2);hip(s,x,0,21.4,11,21,4,'#7d8f8d')
    # the portico: six tall columns under a pediment
    s.V.box(0,-13,0,29,8,3.4,W2);[column(s.SM,-11.6+i*4.64,-15.4,3.4,.86,15.6,W2,22) for i in range(6)];[column(s.SM,-11.6+i*4.64,-11.2,3.4,.8,15.6,W2,16) for i in(0,5)];s.V.box(0,-13.2,18.9,28,7.6,1.9,W2);dentil(s.V,0,-13.2,20.3,28,7.6,W2,.8,.45);s.V.box(0,-13.2,20.8,29.4,8.8,.7,W2);gable_cap(s,0,-13.2,21.5,29.4,8.8,5.6,W2)
    for i in range(5):x=-9.3+i*4.64;archp(s.GL,x,-10.06,4.2 if i!=2 else 3.5,2.2,4.6,'#5d7684');archring(s.V,x,-10.06,3.8 if i!=2 else 3.5,2.2,5,.35,.3,W2);s.GL.add([(x-1,-10.06,12.2),(x+1,-10.06,12.2),(x+1,-10.06,16),(x-1,-10.06,16)],[(0,1,2,3)],'#5d7684')
    steps(s.V,0,-17,0,25,9,.62,.37)
    for q in(-1,1):s.V.box(q*13.6,-20,0,2,6,3.6,W2);lampost(s,q*13.6,-21.6,3.6,3.4,'#3d4a44',500)
    s.V.box(0,2,23.4,14,10,4.2,W);s.V.box(0,2,27.5,15,11,.7,rf(W2));flag(s,0,2,28,13,'#c5231f',6.4,.7)
    for q in(-56,-40,-26,-9,9,26,40,56):s.lamp(q,-19,1.4,2100,'#ffe2b4',1.2)
    for q in(-20,20):s.lamp(q,-24,14,1500,'#ffe2b4',1.6)
    return s
def lincoln(k=1.):
    s=Site();G='#e9e0cc';s.V.box(0,0,0,6.4,5.4,.5,G);s.V.box(0,0,.5,5.2,4.4,.5,'#f7f0de');s.V.box(0,0,1,3.3,2.9,2.5,G);s.V.box(0,0,3.5,3.7,3.2,.35,'#f7f0de');b=s.SM;c='#566b5c'
    b.box(0,.35,3.85,1.9,1.5,1.3,c);b.box(0,.95,3.85,2,.35,3.1,c);b.lathe(0,.35,5.0,[(.72,0),(.78,.6),(.66,1.3),(.24,1.55)],14,c);b.ball(0,.2,6.95,.40,c,12,9,1.25);b.ball(0,.12,6.74,.26,c,8,6,1.2)
    for q in(-1,1):b.tube((q*.36,.1,5.1),(q*.38,-.85,5.05),.30,.24,c,10);b.tube((q*.38,-.85,5.1),(q*.38,-.8,3.9),.23,.19,c,10);b.box(q*.38,-1.0,3.85,.3,.7,.2,c);b.tube((q*.74,.35,6.1),(q*.92,-.15,5.35),.20,.16,c,8);b.tube((q*.92,-.15,5.35),(q*.86,-.75,5.35),.16,.13,c,8);b.box(q*.95,-.1,3.85,.22,1.6,1.4,c)
    if S.snow:b.ball(0,.2,7.28,.34,'#ffffff',10,6,.5);[b.ball(q*.7,.35,6.42,.22,'#ffffff',8,5,.5) for q in(-1,1)]
    s.lamp(0,-4,1.2,260,'#ffe2b4',.5);return s
# ---------- the Carillon ----------
def carillon():
    s=Site();A='#dfbf88';B_='#efdcae';t=10.4;bx(s.T,0,0,0,t+2.6,t+2.6,8,A);s.V.box(0,0,8,t+3.4,t+3.4,.8,B_);bx(s.T,0,0,8.8,t,t,25.4,A)
    for q in(-1,-.34,.34,1):
        for r,(ux,uy) in((0,(1,0)),(1.5708,(0,1))):
            for sd in(-1,1):s.V.box(q*(t/2-.7)*ux+sd*uy*(t/2+.08),q*(t/2-.7)*uy+sd*ux*-(t/2+.08),8.8,1.15 if ux else .5,.5 if ux else 1.15,26,B_)
    for h in(11.5,17.5,23.5,29):
        for q in(-.67,0,.67):archp(s.GL,q*t/2,-t/2-.02,h,.75,2.6,'#54707e',0,8)
    archp(s.GL,0,-t/2-1.33,0,2.6,3.6,'#4a3a30');archring(s.V,0,-t/2-1.32,0,2.6,3.6,.5,.35,B_)
    s.V.box(0,0,34.2,t+1.8,t+1.8,1.2,B_);dentil(s.V,0,0,33.7,t+1.2,t+1.2,B_,.9,.5)
    for sx in(-1,1):
        for sy in(-1,1):bx(s.T,sx*(t/2-1.1),sy*(t/2-1.1),35.4,2.2,2.2,10,A);s.SM.lathe(sx*(t/2-.2),sy*(t/2-.2),48.4,[(.8,0),(.55,.6),(.9,1.3),(.25,2.4),(.02,3.4)],10,B_)
    for q in(-1,1):
        for u in(-.28,.28):s.V.box(u*t,q*(t/2-.7),35.4,.7,.7,7,B_);s.V.box(q*(t/2-.7),u*t,35.4,.7,.7,7,B_)
        for u in(-.52,0,.52):archring(s.V,u*t*.54,-t/2+.5,42,t*.26-.7,.2,.35,.4,B_)
    for r in range(3):
        for q in(-1.5,-.5,.5,1.5):s.MT.lathe(q*1.75,-1.5+r*1.4,36.8+r*2.1,[(.85-.12*r,0),(.66-.1*r,.5),(.45-.05*r,1.25),(.16,1.6),(.02,1.7)],14,'#a9793a')
    s.V.box(0,0,45.2,t+.6,t+.6,2,A);s.V.box(0,0,47.2,t+1.8,t+1.8,.9,B_);cren(s.V,0,0,48.1,t+1.8,t+1.8,B_,7,.7,1.1);s.V.box(0,0,48,t,t,.25,rf(B_))
    for a,b,h,e in((-9,-13,2,1300),(9,-13,2,1300),(0,-15,10,900),(0,0,37,900),(0,-9,33,500)):s.lamp(a,b,h,e,'#ffd9a0',1)
    return s
# ---------- Science Hall: red brick, a turret at each end, a tall tower ----------
def science():
    s=Site();B_='#b04a35';T_='#d9956c';SL='#5b6774';w=(3.4,5.2,.40,.62)
    bx(s.B,0,0,0,56,19,3,'#c98a68');bx(s.B,0,0,3,55,18,15.4,B_,0,w,51);[s.V.box(0,0,h,55.5,18.5,.4,T_) for h in(3,8.1,13.4)];s.V.box(0,0,18.2,56.6,19.6,.8,T_);dentil(s.V,0,0,17.7,55.4,18.6,T_,.8,.45);hip(s,0,0,19,55,18,9.6,SL,0,.8,36)
    for q in(-1,1):
        x=q*16.5;bx(s.B,x,-3,0,12.5,18,20.6,B_,0,w,53+q);[s.V.box(x,-3,h,13,18.5,.4,T_) for h in(3,8.1,13.4)];s.V.box(x,-3,20.4,13.6,19,.7,T_);gable(s,s.B,x,-3,21.1,12.5,18,9.4,B_,SL);archp(s.GL,x,-12.06,22.6,2.1,2.4,'#54707e');archring(s.V,x,-12.06,22.3,2.1,2.7,.4,.35,T_);[archp(s.GL,x+u,-12.06,21.9,.9,1.4,'#54707e',0,8) for u in(-2.8,2.8)]
        x=q*28.4;s.V.lathe(x,-6.4,0,[(4.9,0),(4.9,3),(4.6,3.2)],28,'#c98a68');s.SM.cyl(x,-6.4,3,4.5,19.6,B_,30)
        for h in(8.1,13.4,18.8,22.2):s.SM.lathe(x,-6.4,h,[(4.55,0),(4.85,.1),(4.85,.45),(4.5,.55)],30,T_)
        for h in(4.4,9.6,14.8):[(archp(s.GL,x+math.sin(a)*4.56,-6.4-math.cos(a)*4.56,h,1.25,2.2,'#54707e',a,8),archring(s.V,x+math.sin(a)*4.56,-6.4-math.cos(a)*4.56,h-.2,1.25,2.4,.24,.2,T_,a,8)) for a in(-1.15,-.38,.38,1.15)]
        s.R.lathe(x,-6.4,22.6,[(5.5,0),(5.2,.5),(2.9,5.6),(.05,14.4)],30,rf(SL));s.GO.tube((x,-6.4,36.6),(x,-6.4,40),.16,.04,'#d9b24a',6);s.GO.ball(x,-6.4,37.4,.36,'#d9b24a',8,6)
    bx(s.B,0,-5,0,11.6,16,33,B_,0,(3.8,5.2,.36,.6),55);[s.V.box(0,-5,h,12.1,16.5,.4,T_) for h in(3,8.1,13.4,20,26)];s.V.box(0,-5,32.6,13,17.4,1,T_);dentil(s.V,0,-5,32.0,12,16.6,T_,.8,.5)
    for q in(-1,0,1):archp(s.GL,q*3.1,-13.06,27.2,1.7,2.9,'#54707e');archring(s.V,q*3.1,-13.06,26.9,1.7,3.2,.32,.3,T_)
    for sx in(-1,1):
        for sy in(-1,1):s.SM.cyl(sx*5.6,-5+sy*7.8,20,1.15,15.4,B_,16);s.R.lathe(sx*5.6,-5+sy*7.8,35.4,[(1.5,0),(.8,2.2),(.03,5.6)],16,rf(SL))
    s.R.prism(0,-5,33.6,13,17,13.4,rf(SL),0,5.6);s.GO.tube((0,-5,46.8),(0,-5,52),.18,.05,'#d9b24a',6)
    archp(s.GL,0,-13.08,0,4,3.6,'#3c2c28');archring(s.V,0,-13.06,0,4,3.6,.9,.8,T_);steps(s.V,0,-14,0,8,4,.6,.3,'#e8d9c0','#d3c1a2')
    for q in(-11,11,-24,24):bx(s.B,q,3,22,1.7,1.7,11,B_);s.V.box(q,3,33,2.2,2.2,.6,T_);[s.V.cyl(q+e,3,33.6,.28,.9,'#c98a68',8) for e in(-.4,.4)]
    for q in(-30,-17,-6,6,17,30):s.lamp(q,-20,1.6,1500,'#ffcf94',1)
    s.lamp(0,-22,20,900,'#ffcf94',1.5);return s
# ---------- Washburn Observatory ----------
def observatory():
    s=Site();W='#efe6d2';W2='#fffaf0';D='#e8eef0' if S.snow else '#a7c1c0';w=(3.7,6.6,.36,.60)
    for q in(-1,1):
        x=q*13.6;bx(s.T,x,1,0,16.5,11,8.6,W,0,w,31+q);s.V.box(x,1,0,17,11.5,1.1,'#d9cdb3');s.V.box(x,1,8.4,17.6,12.1,.9,W2);dentil(s.V,x,1,8.0,16.8,11.4,W2,.7,.4);[s.V.box(x+u,-4.8,9.3,.32,.3,.95,W2) for u in np.linspace(-8.3,8.3,18)];s.V.box(x,-4.8,10.2,17.4,.5,.28,rf(W2));s.V.box(x,1,9.3,16,10.6,.2,rf('#d8cfbd'))
    bx(s.T,0,-1,0,14,14,10.6,W,0,(4.6,10.4,.32,.5),33);s.V.box(0,-1,0,14.5,14.5,1.1,'#d9cdb3');s.V.box(0,-1,10.4,15.4,15.4,1,W2);dentil(s.V,0,-1,9.9,14.4,14.4,W2,.7,.45);s.SM.lathe(0,-1,11.4,[(7,0),(7,2.4),(7.5,2.6),(7.5,3.2),(7.1,3.3)],48,W2);n=20;P_=[(7.2*math.cos(t),7.5*math.sin(t)) for t in np.linspace(0,1.54,n)];s.MT.lathe(0,-1,14.7,P_,56,D)
    for i in range(20):
        a=2*math.pi*i/20
        for j in range(n-2):r0,h0=P_[j];r1,h1=P_[j+1];s.SM.tube((math.cos(a)*r0*1.004,-1+math.sin(a)*r0*1.004,14.7+h0),(math.cos(a)*r1*1.004,-1+math.sin(a)*r1*1.004,14.7+h1),.075,.075,'#8fadac' if not S.snow else '#dfe7ec',4)
    q_=.28;SL=[]
    for t in np.linspace(.10,1.40,16):
        for u in(-.95,.95):r=7.42;c=math.cos(t);p=(u+.0,-r*c,r*1.03*math.sin(t));SL.append((p[0]*math.cos(q_)-p[1]*math.sin(q_)*1,-1+p[0]*math.sin(q_)+p[1]*math.cos(q_),14.72+p[2]))
    s.GL.add(SL,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(15)],'#40525c')
    for j in(0,1):[s.SM.tube(SL[2*i+j],SL[2*i+2+j],.14,.14,W2,6) for i in range(15)]
    T0=Vector((math.sin(q_)*3,-1-3.2*1,17.4));T1=T0+Vector((math.sin(q_)*3.4,-4.6,4.4));s.MT.tube(T0,T1,.52,.60,'#c9a14a',14)
    archp(s.GL,0,-8.05,0,2.3,3.4,'#5a4332');archring(s.V,0,-8.05,0,2.3,3.4,.45,.4,W2);steps(s.V,0,-8.4,0,5.4,5,.5,.22);[column(s.SM,u,-9.3,1.1,.24,3.6,W2,12) for u in(-1.9,1.9)];s.V.box(0,-9.0,4.6,5,1.6,.5,W2)
    for q in(-18,-9,9,18):s.lamp(q,-11,1.0,800,'#ffe2b4',.8)
    s.lamp(0,-15,2,1100,'#ffe2b4',1);s.lamp(-8,-12,14,700,'#dfe9ff',1);s.lamp(8,-12,14,700,'#dfe9ff',1);return s
# ---------- Chadbourne Hall ----------
def chadbourne():
    s=Site();TB='#d2ab7a';TB2='#e6cda4';GP='#9cc9bb';FL,NF=3.25,11
    def wing(x0,y0,ang,L,D,sd,caps):
        c,q=math.cos(ang),math.sin(ang);cx,cy=x0+c*L/2,y0+q*L/2;h=FL*NF+1.2;n=int(L/3.1);bx(s.P,cx,cy,0,L,D,h,GP,ang,(L/n,FL,.80,.52),sd,rf('#b9a58a'))
        for i in range(NF+1):bx(s.B,cx,cy,i*FL-.35 if i else -.2,L+.3,D+.5,1.25 if i else 2.4,TB,ang)
        s.V.box(cx,cy,h-.3,L+.7,D+.9,.9,rf(TB2),ang)
        for i in range(0,n+1,2):
            u=-L/2+i*L/n
            for sg in(-1,1):s.V.box(cx+c*u-sg*q*-(D/2+.3)*-1*-1 if 0 else cx+c*u+sg*q*(D/2+.28),cy+q*u-sg*c*(D/2+.28),0,.42,.32,h,TB2,ang)
        for e in caps:bx(s.B,cx+c*e*(L/2-1.2),cy+q*e*(L/2-1.2),0,3,D+.9,h+.8,TB,ang)
    wing(-31,8,-.24,30,11,61,(-1,));wing(3,-3,-.72,34,11,63,(1,));H=FL*NF
    bx(s.B,-.8,-6,0,11.5,13,H+9,TB,.06);s.V.box(-.8,-6,H+9,12.4,13.9,1,rf(TB2),.06);[s.V.box(-.8,-6,h,11.7,13.2,.13,'#b98f5c',.06) for h in np.arange(3.2,H+8,3.25)]
    for i in range(NF-1):s.GL.add([(-2.2,-12.72,5+i*FL),(.9,-12.55,5+i*FL),(.9,-12.55,6.7+i*FL),(-2.2,-12.72,6.7+i*FL)],[(0,1,2,3)],'#5d7684')
    s.V.box(-.8,-2,H+10,4,4,2.4,'#cfd6d8');s.MT.tube((1.6,-4,H+10),(1.6,-4,H+19),.12,.04,'#eef2f4',6)
    # a glass lobby under a red canopy, bicycles by the door
    q=-.24;c,n=math.cos(q),math.sin(q);P=lambda a,o,z:(-15+a*c+o*n,-5+a*n-o*c,z);bx(s.B,-15,-5,0,26,7.5,4,TB2,q)
    for i in range(8):a=-10.8+i*3.1;x,y,_=P(a,3.78,0);s.GL.add([P(a-1.25,3.8,.4),P(a+1.25,3.8,.4),P(a+1.25,3.8,3.4),P(a-1.25,3.8,3.4)],[(0,1,2,3)],'#6f97a6');s.V.box(*P(a+1.55,3.85,0)[:2],0,.3,.3,3.9,'#f7f0de',q)
    x,y,_=P(0,1.2,0);s.V.box(x,y,4,28.5,10.6,.5,'#ffffff' if S.snow else '#c23a2c',q);[s.V.cyl(*P(a,5.6,0)[:2],0,.12,4,'#f4efe4',10) for a in np.linspace(-12.5,12.5,7)]
    for i in range(5):bike(s,*P(-9+i*1.1,8.6,0),['#d8442f','#2f7fb8','#f0a92e','#2f8f6b','#f4f0e6'][i],1.2)
    IV=dict(spring=['#6fae4c','#8fc868'],summer=['#4c9443','#65ab55'],fall=['#c2402f','#e0633a','#a93328'],winter=['#8a7a66'],snow=['#eef3f8','#9a8f84'])[S.q];r=random.Random(5);c_,q2=math.cos(-.72),math.sin(-.72)
    for i in range(700 if not S.bare else 160):
        v=r.uniform(-5.9,5.9);hh=(r.random()**1.7)*(20-abs(v+1.5)*1.3);u=34.6;x,y=3+c_*u-q2*v,-3+q2*u+c_*v;s.L.ball(x,y,max(.2,hh),.28+r.random()*.26,r.choice(IV),5,4,.9,.3,r)
    for a in(-28,-12,6,22):s.lamp(a,-22,2.4,1900,'#ffd7a0',1.2);s.lamp(a,-27,20,1200,'#ffd7a0',2)
    s.lamp(-14,-12,3,500,'#ffd7a0',.6);return s
# ---------- Camp Randall: the arch, and the stadium behind it ----------
def arch():
    s=Site();G='#cfc7b8';G2='#e9e3d6';DK='#4d565a'
    for q in(-1,1):
        x=q*8.4;bx(s.T,x,0,0,8.4,8.6,2.4,G2);bx(s.T,x,0,2.4,7.2,7.6,17.2,G);s.V.box(x,0,2.3,8,8.4,.5,G2);s.V.box(x,0,19.4,8.2,8.6,1.1,G2);cren(s.V,x,0,20.5,8.2,8.6,G2,4,1.1,1.5);[s.SM.cyl(x+u*3.5,-3.7,2.4,.75,18.6,G,14) for u in(-1,1)];[cren(s.V,x+u*3.5,-3.7,21,1.9,1.9,G2,2,.6,.9) for u in(-1,1)]
        archp(s.GL,x,-3.83,12.4,1.7,2.8,'#54707e');archring(s.V,x,-3.82,12,1.7,3.2,.4,.4,G2);s.V.box(x,-3.95,5.2,4.2,.35,4,'#b9b0a0');s.V.box(x,-4.1,5.6,3.4,.2,3.2,'#6f6a5c')
        x=q*17;s.V.box(x,-3,0,4.4,4.4,.5,G2);bx(s.T,x,-3,.5,3.4,3.4,3.2,G);s.V.box(x,-3,3.7,3.9,3.9,.4,G2);soldier(s,x,-3,4.1)
        for k in range(4):x=q*(22.4+k*5.6);bx(s.T,x,0,0,1.4,1.4,4.4,G2);s.V.box(x,0,4.4,1.8,1.8,.35,rf(G2));s.SM.ball(x,0,5.1,.5,G2,10,8);[(s.MT.box(x+q*2.8,0,h,4.2,.12,.14,DK),) for h in(.5,3.4)] if k<3 else 0;[s.MT.cyl(x+q*(1.0+j*.45),0,.4,.05,3.5,DK,5) for j in range(9)] if k<3 else 0
    r0=4.7;V=[];n=26
    for i in range(n+1):t=math.pi*i/n;V+=[(math.cos(t)*r0,-3.4,9+math.sin(t)*r0),(math.cos(t)*r0,3.4,9+math.sin(t)*r0)]
    s.V.add(V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],'#a39b8c')
    for yy in(-3.4,3.4):
        for i in range(n):t,u=math.pi*i/n,math.pi*(i+1)/n;s.T.add([(math.cos(t)*r0,yy,9+math.sin(t)*r0),(math.cos(u)*r0,yy,9+math.sin(u)*r0),(math.cos(u)*r0,yy,17.4),(math.cos(t)*r0,yy,17.4)],[(0,1,2,3)],G,[[(math.cos(t)*r0,9+math.sin(t)*r0),(math.cos(u)*r0,9+math.sin(u)*r0),(math.cos(u)*r0,17.4),(math.cos(t)*r0,17.4)]],NW)
    [bx(s.T,q*4.75,0,0,.7,6.8,9,G) for q in(-1,1)];archring(s.V,0,-3.42,0,9.4,9,.95,.5,G2,0,22);s.V.box(0,-3.9,14.1,1.3,.8,2,G2);bx(s.T,0,0,17.2,10.6,7.2,2.6,G);s.V.box(0,0,19.7,11,7.6,.9,G2);cren(s.V,0,0,20.6,11,7.6,G2,6,1.1,1.5);s.V.box(0,-3.75,17.7,8,.3,1.5,'#6f6a5c');flag(s,0,0,21,8,'#c5231f',4.8,.6)
    for q in(-1,1):# iron gates standing open
        for i in range(9):s.MT.cyl(q*4.3-q*i*.02,-3.2-i*.44,0,.05,5.2+.12*i,DK,5)
        s.MT.box(q*4.2,-5,.5,.1,3.8,.12,DK);s.MT.box(q*4.2,-5,4.6,.1,3.8,.12,DK)
    for a,b,h,e in((-17,-9,1.4,1100),(17,-9,1.4,1100),(-8,-10,1.4,1300),(8,-10,1.4,1300),(0,0,6,700),(0,-13,3,900)):s.lamp(a,b,h,e,'#ffe2b4',1)
    return s
def soldier(s,x,y,z):
    b=s.SM;c='#5f6f58'
    for a in(-.22,.22):b.tube((x+a,y,z),(x+a*.8,y,z+1.5),.17,.20,c,8)
    b.lathe(x,y,z+1.2,[(.55,0),(.44,.7),(.48,1.3),(.36,1.75),(.14,1.9)],14,c);b.ball(x,y,z+3.35,.27,c,10,8,1.15);b.lathe(x,y,z+3.48,[(.36,0),(.28,.05),(.26,.32),(.02,.36)],10,c);b.tube((x-.45,y,z+2.7),(x-.25,y-.4,z+1.9),.12,.10,c,6);b.tube((x+.45,y,z+2.7),(x+.2,y-.42,z+2.2),.12,.10,c,6);b.tube((x+.05,y-.45,z+.1),(x+.02,y-.42,z+3.1),.06,.04,c,6)
def stadium():# the bowl seen from outside: red brick bays, ramps of seats above, light towers
    s=Site();B_='#b5523c';C_='#e4d6be';w=(7,6.6,.62,.66)
    for i in range(13):x=-78+i*13;bx(s.B,x,0,0,12.4,14,16.5,B_,0,(6.2,8.2,.52,.60),70+i);s.V.box(x+6.5,-.3,0,1.5,15,18,C_)
    s.V.box(0,0,16.4,170,15,1.2,C_);[s.V.box(0,6+i*3,17.4+i*2.1,176,3.4,2.2,['#c23a2c','#d9d2c4','#b83227'][i%3]) for i in range(6)];s.V.box(0,24.5,29.8,178,1.2,1.4,C_)
    r=random.Random(4)
    for i in range(6):
        for k in range(110):s.V.ball(-86+k*1.58+r.uniform(-.4,.4),5.2+i*3,19.7+i*2.1,.42,r.choice(['#d8342a','#ffffff','#c2281f','#f4e6da','#e8b98e','#d8342a']),5,4,1.2)
    for x in(-84,-30,34,88):
        s.MT.tube((x,20,0),(x,20,44),.75,.5,'#cfd6d8',8);s.V.box(x,19.4,42,13,.6,5.4,'#8d979b');[s.BU.ball(x-5.4+i*2.7,18.9,43.2+j*2,.55,'#ffffff',8,6) for i in range(5) for j in range(2)];s.lamp(x,12,41,3600,'#f4f7ff',2)
    bx(s.B,40,28,20,64,9,15,B_,0,(4.2,4.6,.76,.66),90);s.V.box(40,28,35,66,10.6,1.2,rf(C_));[flag(s,x,3,17.6,8.5,['#c5231f','#ffffff'][i%2],3.6,.4) for i,x in enumerate(np.linspace(-76,76,9))]
    for x in np.linspace(-72,72,9):s.lamp(x,-13,2.4,2300,'#ffd7a0',1.4)
    return s
# ---------- the Red Gym ----------
def redgym():
    s=Site();B_='#b7472f';B2='#d5714f';ST='#ecd9bd';w=(4.0,6.0,.42,.60);bx(s.B,0,0,0,46,24,2.6,ST);bx(s.B,0,0,2.6,45,23,15,B_,0,w,9);[s.V.box(0,0,h,45.6,23.6,.4,B2) for h in(2.5,8.6)];s.V.box(0,0,17.4,46.6,24.6,1.2,B2);dentil(s.V,0,0,16.7,45.2,23.4,B2,1.0,.7);cren(s.B,0,0,18.6,46.6,24.6,B_,20,1.5,1.7);[s.V.box(-23.3+.75+i*(46.6-1.5)/19,-12.3+.6,20.3,1.7,1.4,.28,rf(ST)) for i in range(20)]
    hip(s,0,2,18.2,36,16,7,'#6c737a')
    for q in(-1,1):
        x=q*23.5;s.SM.cyl(x,-10.5,0,5.4,2.8,ST,36);s.SM.cyl(x,-10.5,2.6,5.0,22.4,B_,36)
        for h,r,c in((8.6,5.2,B2),(15.4,5.2,B2)):s.SM.lathe(x,-10.5,h,[(5,0),(r,.08),(r,.4),(5,.5)],36,c)
        s.SM.lathe(x,-10.5,22.6,[(5,0),(5.9,1.3),(5.9,3.4),(5.2,3.4),(5.2,2.4)],36,B2)
        for i in range(24):a=i*.2618;s.V.box(x+math.cos(a)*5.45,-10.5+math.sin(a)*5.45,22.9,.42,.42,.9,ST,a)
        for i in range(13):a=i*.4833;bx(s.B,x+math.cos(a)*5.5,-10.5+math.sin(a)*5.5,26,1.35,.85,1.7,B_,a+1.571);s.V.box(x+math.cos(a)*5.5,-10.5+math.sin(a)*5.5,27.7,1.5,1,.24,rf(ST),a+1.571)
        for h in(4.2,10.2,17):[(archp(s.GL,x+math.sin(a)*5.04,-10.5-math.cos(a)*5.04,h,1.0,2.7,'#43545c',a,8),archring(s.V,x+math.sin(a)*5.04,-10.5-math.cos(a)*5.04,h-.2,1.0,2.9,.28,.22,ST,a,8)) for a in(-.95,0,.95)]
        flag(s,x,-10.5,26,6.6,'#c5231f' if q<0 else '#f7f3ea',5,.55);x=q*8.2;bx(s.B,x,-10.8,0,4.6,5,21.6,B_,0,(4.4,6.1,.34,.6),12);s.V.box(x,-10.8,21.4,5.6,6,.9,B2);cren(s.B,x,-10.8,22.3,5.6,6,B_,4,.9,1.4)
    archp(s.GL,0,-11.62,0,6.2,5,'#3c2c28',0,18);archring(s.V,0,-11.6,0,6.2,5,1.1,.9,ST,0,20);[archp(s.GL,u,-11.62,11,2,3.2,'#54707e') for u in(-3,0,3)];[archring(s.V,u,-11.6,10.7,2,3.5,.35,.35,ST) for u in(-3,0,3)];steps(s.V,0,-12.4,0,9,5,.6,.2,'#efe4cf','#dccbab')
    for q in(-23,-14,-5,5,14,23):s.lamp(q,-21,1.4,1500,'#ffc88a',1)
    s.lamp(0,-15,3.4,400,'#ffc88a',.6);s.lamp(-20,-22,18,700,'#ffc88a',1.4);s.lamp(20,-22,18,700,'#ffc88a',1.4);return s

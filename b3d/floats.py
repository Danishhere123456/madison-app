# One float for each kind of habit, so you can tell what it is from the picture alone. Columns are kinds; rows are water resting, water done, ice resting, ice done.
import re
src=open('craft.py').read();i=src.index("R1,B1,Y1,G1,P1,T1,O1,K1=");j=src.index('\n',i);head=src[:i].replace("NC,NR=12.0,12.5,16,4","NC,NR=12.0,12.5,18,4");exec(head+src[i:j])
TAN,WOOD,WOOD2='#e6c596','#a9713f','#7d5230';ICE=False
def base(c,L,W,col,trim=WH,h=.62,stern=.92,k=1):# what it floats on: a small round boat, or a sled when the lake is frozen
    if ICE:
        for y in(-W*.32,W*.32):c.m.tube((-L*.42,y,.08),(L*.38,y,.08),.07,.07,WOOD,8);[c.m.tube((L*.38+math.sin(a)*.42,y,.5-math.cos(a)*.42),(L*.38+math.sin(a+.4)*.42,y,.5-math.cos(a+.4)*.42),.07,.07,WOOD,8) for a in np.arange(0,2.4,.4)];[c.m.tube((x,y,.08),(x,y,.5),.05,.05,WOOD,6) for x in(-L*.32,0,L*.28)]
        c.b.box(-.04*L,0,.46,L*.82,W*.86,.2,col);c.b.box(-.04*L,0,.62,L*.86,W*.90,.07,trim);c.m.ball(-L*.44,-W*.2,.12,.5,'#ffffff',10,7,.4);c.m.ball(L*.16,-W*.46,.1,.42,'#ffffff',10,7,.4)
    else:hull(c.b,0,L,W,h,col,trim,TAN,.26,stern)
    return .70 if ICE else h*.96
def lamp_(c,x,y,z,e=10,col='#ffd9a0'):c.L+=[((x,y,z),e,col)]
def glow(c,x,y,z,r,col='#ffe6ae'):c.m.ball(x,y,z,r,col,12,8)
def tie(c,x,col):
    if not ICE:buoy(c,x,-.4,col)
def star8(b,x,y,z,r,col,yaw=0):# a flat eight-pointed star facing the viewer
    P=[(x+math.cos(a)*(r if i%2==0 else r*.70),y,z+math.sin(a)*(r if i%2==0 else r*.70)) for i,a in enumerate(np.linspace(0,2*math.pi,16,endpoint=False)+.0)];b.add(P,[tuple(range(16)),tuple(range(15,-1,-1))],col)
def ribbon(b,pts,w,col):b.add([(x,y+s*w/2,z) for x,y,z in pts for s in(-1,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pts)-1)],col)
def F_water(i,r,on):# a little tug carrying one enormous glass of water
    c=Craft(i,r,.34,1.22);z=base(c,5.6,2.3,B1,WH,.75);b=c.m;x=.35
    c.b.box(-1.75,0,z,1.15,1.25,1.15,WH);c.b.box(-1.75,0,z+1.15,1.4,1.5,.14,B1);c.b.box(-1.75,-.64,z+.45,.62,.05,.42,'#ffd88f' if on else '#54707e');b.tube((-1.9,.2,z+1.2),(-1.9,.2,z+1.8),.14,.14,Y1,10)
    G='#d6eef8';b.lathe(x,0,z,[(.02,0),(.86,0),(.92,.12)],28,'#b9dbe8')
    lv=2.75 if on else .5
    b.lathe(x,0,z+.1,[(.80,0),(.80+.28*lv/3.2,lv),(.02,lv+.01)],30,'#4fb3e8');b.lathe(x,0,z+.1+lv,[(.78+.28*lv/3.2,0),(.02,.03)],30,'#8fd6f7')
    for a in np.linspace(math.pi*1.05,math.pi*1.95,7):b.tube((x+math.cos(a)*.93,math.sin(a)*.93,z+.05),(x+math.cos(a)*1.23,math.sin(a)*1.23,z+3.3),.018,.018,'#ffffff',4)
    [b.tube((x+math.cos(a)*1.23,math.sin(a)*1.23,z+3.3),(x+math.cos(a+.23)*1.23,math.sin(a+.23)*1.23,z+3.3),.05,.05,'#ffffff',6) for a in np.arange(0,6.28,.224)]
    for k,a in enumerate((3.4,)):b.tube((x+math.cos(a)*1.0,math.sin(a)*.98,z+.7),(x+math.cos(a)*1.13,math.sin(a)*1.12,z+2.7),.05,.05,'#ffffff',6)
    b.tube((x+.2,.2,z+.4),(x+.95,.35,z+4.2),.085,.085,R1,10);b.tube((x+.95,.35,z+4.2),(x+1.5,.3,z+4.45),.085,.085,R1,10)
    if on:b.lathe(x-1.12,-.35,z+3.25,[(.02,-.05),(.52,-.05),(.52,.05),(.02,.06)],18,Y1);[b.box if 0 else None];[b.ball(x+dx,-.45+dy,z+2.95,.22,'#eaf8ff',8,6) for dx,dy in((-.3,.1),(.3,-.1),(.05,.3))];lamp_(c,x-.4,-1.6,z+2,9,'#dff2ff')
    else:tie(c,3.7,B1)
    c.done()
def F_gym(i,r,on):# a lifter on a floating platform
    c=Craft(i,r,.26,1.16);b=c.m
    if ICE:c.b.box(0,0,.0,5.4,2.7,.28,WOOD)
    else:[b.tube((-2.6,y,.12),(2.6,y,.12),.3,.3,'#c9d2d6',12) for y in(-1,1)]
    c.b.box(0,0,.36,5.6,2.9,.22,R1);c.b.box(0,0,.58,5.0,2.4,.07,'#3b4248');z=.65
    def bar(zz,y=-.35):
        b.tube((-1.9,y,zz),(1.9,y,zz),.05,.05,'#dfe5e8',8)
        for sg in(-1,1):
            for q,rr,cc in((1.32,.62,R1),(1.52,.62,DK),(1.70,.46,Y1)):b.tube((sg*q,y,zz),(sg*(q+.15),y,zz),rr,rr,cc,20);b.tube((sg*(q-.002),y,zz),(sg*(q+.152),y,zz),rr*.34,rr*.34,'#dfe5e8',12)
    if on:
        zz=z+2.62;bar(zz);fig(c,0,-.2,z,Y1,i,False,arm=((-.62,-.36,zz),(.62,-.32,zz)),legs='#2c3338',scale=1.28,face=1);b.lathe(.02,-.2,z+2.02,[(.25,0),(.25,.09)],14,R1);lamp_(c,0,-1.7,2.2,8,'#fff0cf')
    else:[c.b.box(sg*.72,-.1,z,.12,.5,1.15,'#5a666d') for sg in(-1,1)];c.b.box(0,.45,z+.45,1.7,.6,.18,R1);bar(z+1.2);tie(c,3.6,R1)
    c.done()
def F_cold(i,r,on):# an outdoor shower on an ice floe, and the penguin who loves it
    c=Craft(i,r,.3,1.2);b=c.m;R_=random.Random(4);n=11;P=[(math.cos(a)*(2.5+R_.random()*.5),math.sin(a)*(1.5+R_.random()*.3)) for a in np.linspace(0,2*math.pi,n,endpoint=False)]
    V=[(x*1.05,y*1.05,-.1) for x,y in P]+[(x,y,.5) for x,y in P];c.b.add(V,[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)],'#8fd0ee');c.b.add([(x,y,.5) for x,y in P],[tuple(range(n))],'#f3fbff');c.b.add([(x*.97,y*.97,.56) for x,y in P],[tuple(range(n))],'#ffffff')
    z=.55;c.b.box(-1.3,.35,z,1.5,.12,3.4,'#7fd0c8');[c.b.box(-1.3+q*.5,.27,z,.04,.06,3.4,WH) for q in(-1,0,1)];b.tube((-1.3,.2,z),(-1.3,.2,z+3.7),.07,.07,'#cfd8dc',10);b.tube((-1.3,.2,z+3.7),(-.35,-.05,z+3.9),.07,.07,'#cfd8dc',10);b.lathe(-.3,-.06,z+3.55,[(.5,0),(.46,.12),(.08,.34)],20,'#dfe7ea')
    px,py=(-.3,-.15) if on else(1.15,-.3);k=1.0;b.ball(px,py,z+.78,.62,DK,18,12,1.22);b.ball(px+.14,py-.16,z+.74,.53,WH,18,12,1.18);b.ball(px+.04,py-.02,z+1.68,.42,DK,16,11);b.ball(px+.2,py-.13,z+1.62,.3,WH,14,10,.8);b.tube((px+.36,py-.18,z+1.62),(px+.68,py-.26,z+1.56),.11,.02,'#f4932f',8);[b.ball(px+.38,py-.2+q*.24,z+1.78,.055,DK,8,6) for q in(-.5,.6)];[b.ball(px+.2,py+sg*.26,z+.06,.2,'#f4932f',10,6,.4) for sg in(-1,1)]
    if on:
        [b.tube((px-.05,py+sg*.5,z+1.15),(px+.1,py+sg*1.0,z+1.75),.13,.06,DK,8) for sg in(-1,1)]
        for q in range(26):a=R_.random()*6.28;d=R_.random()*.42;h0=R_.random()*2.6+.4;x_,y_=-.3+math.cos(a)*d,-.06+math.sin(a)*d;b.tube((x_,y_,z+h0+.1),(x_,y_,z+h0+.62),.028,.022,'#bfe9ff',5)
        [b.ball(-.3+math.cos(a)*.95,-.1+math.sin(a)*.7,z+.1+.12*(q%2),.09,'#d9f3ff',6,5) for q,a in enumerate(np.linspace(0,6.28,12,endpoint=False))];lamp_(c,.4,-1.6,2.4,8,'#dff2ff')
    else:b.tube((px-.1,py-.42,z+1.2),(px-.1,py+.42,z+1.2),.12,.12,Y1,8);[b.tube((px-.05,py+sg*.5,z+1.15),(px+.02,py+sg*.72,z+.6),.13,.06,DK,8) for sg in(-1,1)];tie(c,3.5,T1)
    c.done()
def tubbath(c,z,col):
    n=22;prof=[(.62,0),(.86,.28),(.98,.78),(1.06,1.08),(1.12,1.12),(1.0,1.12)]
    V=[];m=len(prof)
    for k in range(n):
        a=2*math.pi*k/n
        for rr,h in prof:V.append((math.cos(a)*rr*1.75,math.sin(a)*rr,z+.32+h*(1+.10*math.cos(a)**2)))
    c.m.add(V,[(k*m+j,((k+1)%n)*m+j,((k+1)%n)*m+j+1,k*m+j+1) for k in range(n) for j in range(m-1)],col);[c.m.ball(x,y,z+.18,.2,'#d9b24a',10,7) for x in(-1.05,1.05) for y in(-.5,.5)]
def F_skin(i,r,on,pm=False):# a bath full of bubbles: sunny in the morning, moonlit in the evening
    A,B_=('#b9a2e4','#7b62c4') if pm else('#ffb8a6','#f0803a');c=Craft(i,r,.3,1.2);b=c.m;z=base(c,5.4,2.5,B_,WH,.6);tubbath(c,z,'#fffaf6');b.lathe(0,0,z+.7,[(1,0),(1,.1)],3,A) if 0 else None
    R_=random.Random(9);k=46 if on else 12
    for q in range(k):a=R_.random()*6.28;d=math.sqrt(R_.random());b.ball(math.cos(a)*d*1.6,math.sin(a)*d*.85,z+1.40+R_.random()*(.38 if on else .1),.16+R_.random()*.18,R_.choice(['#ffffff','#ffffff','#ffeef4' if not pm else '#efe8ff','#e8f6ff']),10,7)
    # bottles on a tray
    c.b.box(1.95,-.55,z+.02,.9,.6,.5,TAN);b.tube((1.75,-.55,z+.5),(1.75,-.55,z+1.05),.15,.15,A,12);b.tube((1.75,-.55,z+1.05),(1.75,-.55,z+1.22),.05,.05,DK,8);b.tube((2.15,-.6,z+.5),(2.15,-.6,z+.8),.19,.19,WH,12);b.tube((2.15,-.6,z+.8),(2.15,-.6,z+.9),.2,.2,B_,12)
    b.tube((-1.95,.4,z),(-1.95,.4,z+3.5),.06,.06,WH,8)
    if pm:# a crescent
        t=np.linspace(.6,5.7,18);P=[(-1.95+math.cos(a+.55)*.72,.36,z+4.0+math.sin(a+.55)*.72) for a in t]+[(-1.95+.27+math.cos(a+.55)*.54,.36,z+4.0+.17+math.sin(a+.55)*.54) for a in t[::-1]];m=len(t);c.b.add(P,[(q,q+1,2*m-2-q,2*m-1-q) for q in range(m-1)],'#ffe9a8' if on else '#cfc6b4')
    else:b.ball(-1.95,.4,z+3.95,.52,'#ffcf3f' if on else '#e6d3a4',18,12);[b.tube((-1.95+math.cos(a)*.64,.4,z+3.95+math.sin(a)*.64),(-1.95+math.cos(a)*.92,.4,z+3.95+math.sin(a)*.92),.07,.03,'#ffcf3f' if on else '#e6d3a4',6) for a in np.arange(0,6.28,.785)]
    if on:
        x=-.75;b.ball(x,0,z+2.28,.38,SK[i%5],18,12,1.08);b.ball(x+.1,-.06,z+2.27,.335,'#c9efd6' if not pm else '#fff4f8',18,12,1.0);[b.ball(x+.38,-.05+sg*.15,z+2.38,.1,'#5fae5a',10,7,.9) for sg in(-1,1)];b.ball(x-.12,0,z+2.55,.4,A,16,10,.7);b.ball(x-.2,.0,z+2.86,.2,A,12,8);[b.tube((x+.05,sg*.42,z+1.75),(x+.75,sg*.86,z+1.72),.11,.09,SK[i%5],8) for sg in(-1,1)];b.tube((1.0,-.1,z+1.5),(1.3,-.2,z+2.0),.1,.09,SK[i%5],8);b.ball(1.33,-.2,z+2.08,.12,SK[i%5],8,6);lamp_(c,-.3,-1.7,2.8,10,'#fff0cf' if not pm else '#ffe9c0')
    else:tie(c,3.6,B_)
    c.done()
def F_pray(i,r,on):# a wooden dhow with a lantern and an eight-pointed star on its sail
    c=Craft(i,r,.34,1.02);b=c.m;z=base(c,6.6,2.1,'#8a5a35','#d9a860',.85,.8)
    if not ICE:b.tube((3.0,0,1.05),(4.3,0,1.75),.12,.05,'#8a5a35',8);c.b.box(-2.6,0,z,1.3,1.6,.5,'#6f4728');[b.tube((x,-1.02+abs(x)*.05,.72),(x+.55,-1.02+abs(x+.5)*.05,.74),.05,.05,'#e8c06a',6) for x in np.arange(-2.6,2.2,.8)]
    b.tube((.55,0,z),(.35,0,z+5.6),.1,.07,'#6f4728',10)
    y0=(-2.9,-.1,z+1.5);y1=(2.6,-.1,z+7.6);b.tube(y0,y1,.075,.05,'#6f4728',8) if on else b.tube((-2.6,-.1,z+1.9),(2.6,-.1,z+2.9),.075,.05,'#6f4728',8)
    if on:
        n=14;A_,B1_,C_=np.array((2.55,-.12,z+7.5)),np.array((-2.75,-.12,z+1.75)),np.array((2.35,-.15,z+1.25));G=[]
        for j in range(n+1):
            v=j/n;L_=A_+(B1_-A_)*v;Rr=A_+(C_-A_)*v;row=[]
            for q in range(n+1):u=q/n;p=L_+(Rr-L_)*u;p=p.copy();p[1]-=.8*math.sin(math.pi*u)*math.sin(math.pi*min(1,v*.95+.03));row.append(tuple(p))
            G.append(row)
        for j in range(n):
            for q in range(n):c.a.add([G[j][q],G[j][q+1],G[j+1][q+1],G[j+1][q]],[(0,1,2,3)],'#fff6e2' if j<n-3 else('#2fa7a0' if j!=n-2 else '#f0c45a'))
        sx,sz=.75,z+3.35;star8(c.b,sx,-1.02,sz,.92,'#2fa7a0');star8(c.b,sx,-1.05,sz,.62,'#fff6e2');star8(c.b,sx,-1.08,sz,.36,'#f0c45a')
        # the lantern, lit, at the stern
        lx,lz=-2.35,z+2.5;b.tube((-2.75,-.3,z+.4),(-2.75,-.3,z+3.1),.05,.05,'#6f4728',8);b.tube((-2.75,-.3,z+3.1),(lx,-.4,z+3.15),.05,.04,'#6f4728',8);b.lathe(lx,-.4,lz-.55,[(.12,0),(.34,.1),(.40,.45),(.30,.82),(.1,1.0),(.03,1.2)],8,'#ffd98a');[b.tube((lx+math.cos(a)*.36,-.4+math.sin(a)*.36,lz-.45),(lx+math.cos(a)*.31,-.4+math.sin(a)*.31,lz+.27),.03,.03,'#a9782f',5) for a in np.arange(0,6.28,.785)];b.lathe(lx,-.4,lz+.27,[(.36,0),(.1,.24),(.03,.5)],8,'#c79a3f')
        lamp_(c,lx+.2,-1.1,lz,30,'#ffc56a');lamp_(c,.6,-1.9,z+1.2,18,'#ffd08a')
        c.b.box(.0,-.2,z+.02,2.0,1.0,.05,R1);c.b.box(.0,-.2,z+.05,1.6,.7,.04,'#f0c45a');c.b.box(.0,-.2,z+.07,1.4,.55,.04,'#2f7f7a')
    else:b.tube((-2.45,-.12,z+1.95),(2.4,-.12,z+2.85),.22,.16,'#efe3c8',12);b.lathe(-2.6,-.3,z+.5,[(.12,0),(.3,.1),(.34,.4),(.26,.72),(.08,.9)],8,'#a9a18f');tie(c,4.6,T1)
    c.done()
def F_mood(i,r,on):# the big duck: quiet until you check in, then beaming
    c=Craft(i,r,.36,1.3);b=c.m;Y='#ffd23f';b.ball(-.2,0,.72,1.45,Y,26,16,.62);b.ball(.75,0,2.05,.86,Y,24,16,.96);b.tube((1.38,0,1.96),(1.92,0,1.92 if not on else 2.02),.32,.16,'#f58a2c',14);b.tube((-1.3,0,1.0),(-1.95,0,1.6),.42,.06,Y,12);[b.ball(-.35,sg*1.12,.92,.72,'#f7c21f',16,10,.62) for sg in(-1,1)]
    if on:[b.ball(1.36,sg*.37,2.32,.25,DK,14,9,.8) for sg in(-1,1)];b.tube((1.46,-.36,2.36),(1.46,.36,2.36),.05,.05,DK,6);b.tube((1.32,-.55,2.34),(.6,-.86,2.3),.04,.04,DK,6);[b.ball(1.28,sg*.62,1.86,.15,'#ff9f7d',10,7,.7) for sg in(-1,1)];b.lathe(.55,0,2.72,[(.52,0),(.5,.1),(.02,1.25)],20,K1);[b.lathe(.55,0,2.72+h,[(.50-h*.36,0),(.46-h*.36,.12)],20,'#ffffff') for h in(.28,.68)];b.ball(.55,0,4.02,.17,Y1,10,7);lamp_(c,1.6,-1.4,2.8,8,'#fff0cf')
    else:[b.tube((1.40,sg*.38-.1,2.24),(1.44,sg*.38+.1,2.24),.045,.045,DK,6) for sg in(-1,1)];tie(c,3.2,R1)
    if ICE:c.m.lathe(-.2,0,-.02,[(1.9,0),(1.7,.16),(1.2,.3)],22,'#ffffff')
    c.done()
def lotus(c,op,col,col2,z=.18,R0=1.0):
    n=9
    for k,(rr,t,cc,m) in enumerate(((2.15,.34 if op else 1.18,col,10),(1.72,.74 if op else 1.28,col2,9),(1.25,1.08 if op else 1.36,'#ffe3ee' if col!=P1 else '#efe6ff',8))):
        if op and k==2:rr=1.0
        for q in range(m):
            a=2*math.pi*(q+(k%2)*.5)/m;ca,sa=math.cos(a),math.sin(a);V=[]
            for j in range(n+1):
                v=j/n;ang=t*(.35+.65*v) if op else t*(1.0 if v<.6 else 1+.25*(v-.6));d=.42+rr*v*math.cos(ang);h=z+rr*v*math.sin(ang)*(1 if op else 1.05);w=.52*math.sin(math.pi*min(1,.12+.88*v))**.8*(1-v*.08)*(1.0 if op else .85)
                if v>.96:w=.02
                if not op:d=.42*(1-v)**.6+.62*math.sin(math.pi*min(1,v*.82))*.9
                for s in(-1,0,1):V.append((ca*d-sa*w*s,(sa*d+ca*w*s)*.92,h+(.10 if s else 0)))
            c.m.add(V,[(j*3+u,j*3+u+1,j*3+u+4,j*3+u+3) for j in range(n) for u in(0,1)],cc)
def F_calm(i,r,on):# a water lily that opens around someone sitting still
    c=Craft(i,r,.2,1.24);b=c.m;n=26;P=[(math.cos(a)*2.9,math.sin(a)*1.75,.06) for a in np.linspace(.35,2*math.pi-.05,n)];c.b.add([(0,0,.07)]+P,[(0,k+1,k+2) for k in range(n-1)],'#5fae6b');c.b.add([(0,0,.10)]+[(x*.93,y*.93,.10) for x,y,_ in P],[(0,k+1,k+2) for k in range(n-1)],'#7cc47f')
    if ICE:c.m.lathe(0,0,-.02,[(2.7,0),(2.3,.14),(1.6,.2)],24,'#ffffff')
    if on:
        lotus(c,True,'#ff9fc4','#ffc3da');z=.62;b.ball(0,0,z-.05,.75,'#ffe08a',16,9,.4);sk=SK[3];sh='#2fa7a0'
        b.tube((-.05,-.1,z+.28),(.62,-.52,z+.2),.19,.15,'#f4e6cb',10);b.tube((.62,-.52,z+.2),(-.42,-.72,z+.16),.15,.11,'#f4e6cb',10);b.tube((-.05,.1,z+.28),(-.62,-.42,z+.2),.19,.15,'#f4e6cb',10);b.tube((-.62,-.42,z+.2),(.42,-.78,z+.18),.15,.11,'#f4e6cb',10)
        b.lathe(0,0,z+.12,[(.02,0),(.3,.02),(.3,.4),(.34,.8),(.2,1.0),(.08,1.08)],16,sh);b.tube((0,0,z+1.1),(0,0,z+1.35),.1,.1,sk,8);b.ball(0,-.02,z+1.6,.28,sk,16,12,1.08);b.ball(0,.05,z+1.7,.3,HR[1],16,11,.88);b.ball(0,.06,z+2.02,.15,HR[1],10,7)
        for sg in(-1,1):b.tube((sg*.32,0,z+.98),(sg*.62,-.24,z+.52),.1,.08,sh,8);b.tube((sg*.62,-.24,z+.52),(sg*.66,-.56,z+.38),.075,.06,sk,8);b.ball(sg*.66,-.58,z+.4,.09,sk,8,6)
        lamp_(c,0,-1.8,1.8,14,'#ffd9b0')
    else:lotus(c,False,'#f08cb4','#ffb3cf');tie(c,3.6,K1)
    c.done()
def F_sleep(i,r,on):# a bed adrift under its own little moon
    c=Craft(i,r,.36,1.12);b=c.m;z=base(c,6.0,2.7,'#5f7f8c',WH,.55)
    c.b.box(-.1,0,z,4.4,2.1,.42,WOOD);c.b.box(-.1,0,z+.42,4.3,2.0,.42,WH);c.b.box(-2.4,0,z,.2,2.3,1.75,WOOD);b.tube((-2.4,-1.12,z+1.75),(-2.4,1.12,z+1.75),.14,.14,WOOD2,10);c.b.box(2.15,0,z,.18,2.2,.95,WOOD)
    b.ball(-1.75,-.05,z+1.0,.62,WH,16,10,.36);n=16
    G=[[(-1.0+3.05*u/n,-1.1+2.2*v/8,z+.86+(.34 if on else .13)*math.sin(math.pi*v/8)*(1 if u<n-1 else .6)*(1.0-.25*u/n)+.0) for v in range(9)] for u in range(n+1)]
    for u in range(n):
        for v in range(8):c.m.add([G[u][v],G[u+1][v],G[u+1][v+1],G[u][v+1]],[(0,1,2,3)],NAVY if u>1 else '#dfe9f2')
    c.b.box(.55,-1.08,z+.42,3.0,.07,.5,NAVY)
    for q,(x,y) in enumerate(((-.2,-.5),(.6,.3),(1.2,-.55),(1.7,.2),(.1,.5),(.8,-.2))):b.ball(x,y,z+(1.16 if on else 1.0)-abs(y)*.12,.09,'#ffe08a',7,5)
    [b.ball(-.4+q*.75,-1.13,z+.68,.07,'#ffe08a',7,5) for q in range(4)]
    b.tube((2.15,.7,z+.9),(2.15,.7,z+3.9),.055,.05,WH,8);b.tube((2.15,.7,z+3.9),(1.35,.55,z+4.2),.05,.04,WH,8);t=np.linspace(.75,5.55,18);cx_,cz_=1.1,z+3.35;P=[(cx_+math.cos(a+.5)*.68,.45,cz_+math.sin(a+.5)*.68) for a in t]+[(cx_+.26+math.cos(a+.5)*.5,.45,cz_+.15+math.sin(a+.5)*.5) for a in t[::-1]];m=len(t);c.b.add(P,[(q,q+1,2*m-2-q,2*m-1-q) for q in range(m-1)],'#ffe9a8' if on else '#e3dcc6');b.tube((1.35,.5,z+4.18),(1.3,.47,z+3.98),.02,.02,WH,4)
    if on:b.ball(-1.62,-.12,z+1.34,.36,SK[1],16,11);b.ball(-1.72,-.02,z+1.42,.39,HR[1],16,10,.88);b.tube((-1.42,-.40,z+1.38),(-1.28,-.36,z+1.38),.02,.02,DK,4);lamp_(c,1.0,-.9,z+3.0,20,'#ffdf9a')
    else:tie(c,4.1,NAVY)
    c.done()
def F_plan(i,r,on):# a paper boat with a pencil for a mast and tomorrow's list for a sail
    c=Craft(i,r,.32,1.28);b=c.b;P0,P1_='#ffffff','#e4ecf4';L,W_,h=2.9,1.25,1.25
    bow,stern=(L,0,h*1.15),(-L,0,h*1.15);kb,ks=(L*.62,0,0),(-L*.62,0,0);sl,sr=(0,-W_,h*.82),(0,W_,h*.82);bl_,br_=(0,-W_*.42,0),(0,W_*.42,0)
    for sg,m1,m2,cc in((-1,sl,bl_,P0),(1,sr,br_,P1_)):b.add([bow,m1,m2,kb],[(0,1,2,3),(3,2,1,0)],cc);b.add([stern,m1,m2,ks],[(0,1,2,3),(3,2,1,0)],'#f2f6fa' if sg<0 else P1_)
    pk=(0,0,2.35);b.add([(1.5,0,h*.86),pk,(0,-.62,h*.55)],[(0,1,2),(2,1,0)],P0);b.add([(-1.5,0,h*.86),pk,(0,-.62,h*.55)],[(0,1,2),(2,1,0)],'#e9f0f6')
    for q in range(3):zz=.42+q*.22;c.m.tube((-1.9+q*-.12,-.62-q*.12,zz),(1.9+q*.12,-.62-q*.12,zz),.016,.016,'#8fc0e8',4)
    if ICE:c.m.lathe(0,0,-.02,[(2.4,0),(2.0,.14),(1.2,.22)],22,'#ffffff')
    top=6.6 if on else 5.0;c.m.tube((0,.1,1.2),(0,.1,top),.17,.17,Y1,6);c.m.tube((0,.1,top),(0,.1,top+.5),.17,.03,'#f0d3a4',6);c.m.tube((0,.1,top+.38),(0,.1,top+.52),.06,.02,DK,6);c.m.tube((0,.1,1.2),(0,.1,1.0),.18,.18,K1,8)
    if on:
        y=-.12;b.add([(-1.75,y,2.7),(1.75,y,2.7),(1.75,y,6.3),(-1.75,y,6.3)],[(0,1,2,3),(3,2,1,0)],'#fffdf4');b.box(0,y,6.2,3.6,.12,.34,R1)
        for q in range(3):zz=5.35-q*1.0;b.box(-1.15,y-.05,zz-.26,.56,.06,.56,'#4fae74');c.m.tube((-1.34,y-.12,zz+.02),(-1.19,y-.12,zz-.14),.05,.05,WH,6);c.m.tube((-1.19,y-.12,zz-.14),(-.94,y-.12,zz+.2),.05,.05,WH,6);b.box(.45,y-.04,zz-.08,1.9-q*.35,.05,.16,'#9fb1c0')
        lamp_(c,.2,-1.8,3.4,10,'#fff0cf')
    else:tie(c,3.9,Y1)
    c.done()
def F_save(i,r,on):# a piggy bank afloat; coins drop in on a no-spend day
    c=Craft(i,r,.34,1.22);b=c.m;PK,PK2='#ff9fb8','#f07f9f';z=base(c,5.0,2.4,G1,WH,.55);zz=z+1.55
    b.ball(-.1,0,zz,1.32,PK,28,18,.90);b.ball(1.12,0,zz+.12,.66,PK,20,13,.95);b.tube((1.62,0,zz+.08),(1.98,0,zz+.08),.36,.34,PK2,18);[b.ball(1.99,sg*.13,zz+.1,.06,'#a34a66',7,5) for sg in(-1,1)];[b.ball(1.55,sg*.36,zz+.42,.08,DK,9,7) for sg in(-1,1)];[b.tube((1.0,sg*.42,zz+.62),(1.18,sg*.62,zz+1.1),.2,.03,PK2,8) for sg in(-1,1)];[b.tube((x,y,z),(x,y,z+.6),.22,.26,PK2,12) for x in(-.8,.7) for y in(-.5,.5)];pts=[(-1.4,0,zz+.2),(-1.62,0,zz+.42),(-1.5,.06,zz+.62),(-1.72,.02,zz+.74)];[b.tube(p,q,.07,.06,PK2,8) for p,q in zip(pts[:-1],pts[1:])]
    c.b.box(-.1,0,zz+1.13,.72,.16,.1,'#a34a66')
    def coin(x,y,zc,a,R_=.44):
        d=Vector((math.sin(a),math.cos(a)*.98,.12))*.06;p=Vector((x,y,zc));b.tube(p-d,p+d,R_,R_,'#f7c63e',22);b.tube(p-d*1.25,p+d*1.25,R_*.68,R_*.68,'#ffe08a',18);b.add([tuple(p-d*1.02+Vector((math.cos(t)*R_*math.cos(a),-math.sin(a)*math.cos(t)*R_,math.sin(t)*R_))) for t in np.linspace(0,6.28,20,endpoint=False)],[tuple(range(20))],'#f7c63e')
    if on:coin(-.1,-.02,zz+1.62,.25);coin(.15,-.1,zz+2.75,.6);coin(-.45,.05,zz+3.7,-.35);[b.tube((-1.9+q*.03,-.55+q*.05,z+q*.13),(-1.9+q*.03,-.55+q*.05,z+.11+q*.13),.36,.36,'#f7c63e' if q%2 else '#e9b02f',16) for q in range(5)];[b.ball(1.42,sg*.5,zz-.05,.13,'#ff7fa0',9,6,.7) for sg in(-1,1)];lamp_(c,.4,-1.8,3.0,10,'#fff0cf')
    else:tie(c,3.5,G1)
    c.done()
def bubble(b,x,y,z,w,h,col,left=True):# a speech bubble
    n=7;rr=.34;P=[]
    for cx_,cz_,a0 in((w/2-rr,h/2-rr,0),(-w/2+rr,h/2-rr,1.571),(-w/2+rr,-h/2+rr,3.142),(w/2-rr,-h/2+rr,4.712)):P+=[(x+cx_+math.cos(a0+t)*rr,z+cz_+math.sin(a0+t)*rr) for t in np.linspace(0,1.571,n)]
    m=len(P);V=[(a,y-.09,q) for a,q in P]+[(a,y+.09,q) for a,q in P];b.add(V,[tuple(range(m-1,-1,-1)),tuple(range(m,2*m))]+[(k,(k+1)%m,(k+1)%m+m,k+m) for k in range(m)],col);s=-1 if left else 1;b.add([(x+s*w*.30,y-.09,z-h/2+.05),(x+s*w*.08,y-.09,z-h/2+.05),(x+s*w*.34,y-.09,z-h/2-.55)],[(0,1,2),(2,1,0)],col)
def strokes(m,x,y,z,k,L,col,r=.055):[m.tube((x+a*k,y,z+b*k),(x+p*k,y,z+q*k),r,r,col,6) for a,b,p,q in L]
GA=[(-.5,-.6,0,.65),(0,.65,.5,-.6),(-.3,-.12,.3,-.12)];GH=[(-.6,.32,.6,.32),(0,.7,0,.32),(-.12,.32,-.6,-.6),(.0,.05,.55,-.62)]
def F_talk(i,r,on):# two languages in one little boat
    c=Craft(i,r,.30,1.14);b=c.m;z=base(c,6.0,2.1,T1,WH,.66)
    [b.tube((-2.6+q*.0,-.0,z),(-2.6,0,z+1.0),.04,.04,DK,6) for q in(0,)]
    if on:
        b.tube((-1.15,.05,z),(-1.15,.05,z+2.6),.05,.05,WOOD,6);b.tube((1.2,.05,z),(1.2,.05,z+3.4),.05,.05,WOOD,6);bubble(c.b,-1.15,-.1,z+3.3,2.3,1.9,O1,True);bubble(c.b,1.2,-.1,z+4.3,2.3,1.9,B1,False);strokes(b,-1.15,-.24,z+3.3,.95,GA,WH,.085);strokes(b,1.2,-.24,z+4.3,.95,GH,WH,.085);fig(c,-.75,-.25,z,Y1,i,True,scale=1.05);fig(c,.95,-.25,z,P1,i+2,True,scale=1.05,face=-1);lamp_(c,0,-1.8,2.6,12,'#fff0cf')
    else:b.tube((0,.05,z),(0,.05,z+2.0),.05,.05,WOOD,6);bubble(c.b,0,-.1,z+2.5,2.2,1.6,'#e9eef2',True);[b.ball(q*.5,-.24,z+2.5,.12,'#9fb1c0',9,7) for q in(-1,0,1)];tie(c,3.9,T1)
    c.done()
def F_book(i,r,on):# a stack of books under a reading lamp
    c=Craft(i,r,.34,1.2);b=c.b;zz=.0
    if ICE:c.m.lathe(0,0,-.02,[(2.7,0),(2.3,.14),(1.6,.2)],24,'#ffffff')
    for q,(w,d,cc,dx,ro) in enumerate(((5.2,2.6,B1,0,0),(4.6,2.4,R1,.12,.05),(4.0,2.2,Y1,-.12,-.06))):b.box(dx,0,zz,w,d,.12,cc,ro);b.box(dx+.06,0,zz+.12,w-.24,d-.16,.42,'#fff6e4',ro);b.box(dx,0,zz+.54,w,d,.12,cc,ro);b.box(dx-w/2+.05,0,zz,.14,d,.66,cc,ro);zz+=.66
    m=c.m;m.tube((1.6,.7,zz),(1.6,.7,zz+.1),.42,.42,DK,16);m.tube((1.6,.7,zz+.1),(1.75,.65,zz+2.1),.05,.05,DK,8);m.tube((1.75,.65,zz+2.1),(.95,.25,zz+2.9),.05,.05,DK,8);m.lathe(.85,.2,zz+2.35,[(.55,0),(.2,.55),(.05,.68)],18,G1)
    if on:
        m.ball(.85,.2,zz+2.36,.2,'#fff3c4',10,7);n=8
        for sg in(-1,1):
            G=[[(sg*(.02+1.15*u/n),-.55-.45+.9*v,zz+.62+.22*math.sin(math.pi*u/n*.9)+v*.35) for v in(0,1)] for u in range(n+1)]
            for u in range(n):b.add([G[u][0],G[u+1][0],G[u+1][1],G[u][1]],[(0,1,2,3),(3,2,1,0)],'#fffdf4');b.add([(p[0],p[1]-.02,p[2]-.07) for p in(G[u][0],G[u+1][0],G[u+1][1],G[u][1])],[(0,1,2,3),(3,2,1,0)],P1)
        fig(c,-.15,.35,zz,O1,i,True,arm=((-.72,-.45,zz+.86),(.72,-.45,zz+.86)),scale=1.5);lamp_(c,.8,-.7,zz+2.1,26,'#ffdf9a')
    else:b.box(-.4,-.1,zz,1.9,1.5,.1,P1,.2);b.box(-.4,-.1,zz+.1,1.8,1.4,.26,'#fff6e4',.2);b.box(-.4,-.1,zz+.36,1.9,1.5,.1,P1,.2);tie(c,3.6,B1)
    c.done()
def F_food(i,r,on):# the farmers market boat
    c=Craft(i,r,.34,1.12);b=c.m;z=base(c,6.2,2.5,G1,WH,.66);R_=random.Random(3)
    [b.tube((x,y,z),(x,y,z+3.0),.05,.05,WH,8) for x in(-1.9,1.6) for y in(-1.0,1.0)]
    for q in range(8):x=-2.1+q*.52;h=3.0;c.b.add([(x,-1.35,z+h-.05),(x+.52,-1.35,z+h-.05),(x+.52,0,z+h+.75),(x,0,z+h+.75)],[(0,1,2,3),(3,2,1,0)],R1 if q%2==0 else WH);c.b.add([(x,1.35,z+h-.05),(x+.52,1.35,z+h-.05),(x+.52,0,z+h+.75),(x,0,z+h+.75)],[(0,1,2,3),(3,2,1,0)],R1 if q%2==0 else WH);c.b.add([(x,-1.36,z+h-.38),(x+.52,-1.36,z+h-.38),(x+.52,-1.35,z+h-.05),(x,-1.35,z+h-.05)],[(0,1,2,3),(3,2,1,0)],R1 if q%2==0 else WH)
    for k,(x,cs) in enumerate(((-1.45,['#e2503a','#ef6a4a']),(-.15,['#f4a02f','#f7b84a']),(1.15,['#6fb552','#8ccf66']))):
        c.b.box(x,-.72,z+.45,1.15,.8,.42,WOOD);c.b.box(x,-.4,z,1.2,.9,.5,WOOD2)
        if on:[b.ball(x+R_.uniform(-.42,.42),-.72+R_.uniform(-.28,.28),z+.95+R_.uniform(0,.2),.17,R_.choice(cs),9,7) for _ in range(16)]
    if on:fig(c,-.2,.45,z,'#ffffff',i,False,scale=1.12,hat='#e6c596',vest=G1);b.ball(2.35,-.2,z+.35,.42,'#f0803a',14,10,.8);b.tube((2.35,-.2,z+.62),(2.4,-.2,z+.86),.06,.04,'#5fae5a',6);lamp_(c,-.2,-1.8,z+2,12,'#ffe2b4')
    else:tie(c,3.9,G1)
    c.done()
def F_clean(i,r,on):# laundry day
    c=Craft(i,r,.32,1.14);b=c.m;z=base(c,6.2,2.2,'#7fc4e0',WH,.62);[b.tube((x,0,z),(x,0,z+3.5),.06,.05,WH,8) for x in(-2.3,2.2)];b.tube((-2.3,0,z+3.35),(2.2,0,z+3.35),.025,.025,DK,4)
    b.lathe(-.1,-.2,z,[(.62,0),(.86,.75),(.92,.8),(.80,.8)],18,Y1)
    if on:
        def shirt(x,col):c.b.add([(x-.42,-.02,z+1.9),(x+.42,-.02,z+1.9),(x+.42,-.02,z+2.9),(x+.78,-.02,z+2.65),(x+.92,-.02,z+2.95),(x+.42,-.02,z+3.35),(x-.42,-.02,z+3.35),(x-.92,-.02,z+2.95),(x-.78,-.02,z+2.65),(x-.42,-.02,z+2.9)],[tuple(range(10)),tuple(range(9,-1,-1))],col)
        shirt(-1.3,R1);shirt(.55,WH);c.b.box(1.6,0,z+1.9,.62,.04,1.45,T1);R_=random.Random(2);[b.ball(-.1+R_.uniform(-.6,.6),-.2+R_.uniform(-.4,.4),z+.85+R_.uniform(0,.45),.12+R_.random()*.16,R_.choice(['#ffffff','#e4f5ff']),9,7) for _ in range(20)];[b.ball(.4+q*.35,-.9,z+1.4+q*.5,.12+.03*q,'#e4f5ff',10,7) for q in range(3)];lamp_(c,0,-1.8,2.6,10,'#fff0cf')
    else:tie(c,3.9,B1)
    c.done()
def F_music(i,r,on):# a small concert on the water
    c=Craft(i,r,.34,1.14);b=c.m;z=base(c,6.0,2.4,P1,WH,.62);x=-1.6
    b.tube((x,.3,z),(x+.2,.3,z+.1),.5,.5,DK,16);c.b.box(x,.35,z+.1,1.1,.7,1.5,DK);[b.tube((x,-.02,z+h),(x,-.06,z+h),rr,rr,'#8f9aa1',16) for h,rr in((.55,.28),(1.2,.18))]
    gx=1.6 if not on else .55;gz=z+.95 if not on else z+1.15;yy=-.45;b.ball(gx,yy,gz-.12,.44,'#c9743a',16,10,1.0);b.ball(gx+(.16 if on else 0),yy,gz+.42,.33,'#c9743a',14,9,1.0);b.tube((gx,yy-.4,gz),(gx,yy-.46,gz),.14,.14,'#5a3323',12);e=(gx+(1.35 if on else .1),yy-.1,gz+(1.35 if on else 2.0));b.tube((gx+.1,yy-.2,gz+.4),e,.075,.06,'#5a3323',8);b.ball(*e,.13,'#5a3323',8,6)
    if on:
        fig(c,.3,.05,z+.45,Y1,i,True,arm=((.35,-.75,z+1.3),(1.35,-.55,z+2.0)),scale=1.15);c.b.box(.3,.05,z,.7,.7,.46,WOOD)
        def note(px_,pz,k,cc):b.ball(px_,-.4,pz,.17*k,cc,10,7,.8);b.tube((px_+.14*k,-.4,pz),(px_+.14*k,-.4,pz+.72*k),.035*k,.035*k,cc,6);b.tube((px_+.14*k,-.4,pz+.72*k),(px_+.44*k,-.4,pz+.5*k),.05*k,.03*k,cc,6)
        note(-.8,z+3.0,1.4,K1);note(1.5,z+3.5,1.2,Y1);note(.4,z+4.3,1.5,'#ffffff');lamp_(c,.2,-1.8,2.8,14,'#ffd9a0')
    else:tie(c,3.9,P1)
    c.done()
def F_pill(i,r,on):# vitamins, on a tidy little launch
    c=Craft(i,r,.34,1.18);b=c.m;z=base(c,5.4,2.2,WH,R1,.66);x=-.5;b.tube((x,0,z),(x,0,z+1.9),.82,.82,O1,26);b.tube((x,0,z+.45),(x,0,z+1.4),.835,.835,WH,26);b.tube((x,0,z+1.9),(x,0,z+2.5),.9,.9,WH,26)
    c.b.box(x+.0,-.83,z+.76,.52,.06,.17,R1);c.b.box(x+.0,-.83,z+.59,.17,.06,.52,R1)
    def cap(px_,py,pz,a,c1,c2):d=Vector((math.cos(a),0,math.sin(a)))*.36;p=Vector((px_,py,pz));b.tube(p-d,p,.2,.2,c1,14);b.tube(p,p+d,.2,.2,c2,14);b.ball(*(p-d),.2,c1,12,8);b.ball(*(p+d),.2,c2,12,8)
    if on:cap(1.2,-.3,z+.3,.1,Y1,WH);cap(1.45,.25,z+.32,.5,G1,WH);cap(1.1,-.1,z+1.0,1.1,R1,WH);cap(.5,-.4,z+3.2,.7,B1,WH);b.lathe(-1.75,-.2,z,[(.0,0),(.3,0),(.36,.9),(.3,.9)],14,'#bfe4f4');b.ball(1.6,-.2,z+1.7,.34,Y1,14,10);b.ball(1.6,-.2,z+2.05,.09,G1,8,6);lamp_(c,0,-1.8,2.4,9,'#fff0cf')
    else:tie(c,3.6,R1)
    c.done()
def F_art(i,r,on):# an easel on deck, for anything creative
    c=Craft(i,r,.34,1.16);b=c.m;z=base(c,5.8,2.3,O1,WH,.62);x=.9;[b.tube((x+dx,.0,z),(x+dx*.2,.12,z+3.7),.05,.05,WOOD,6) for dx in(-.75,.75)];b.tube((x,.9,z),(x,.12,z+3.5),.05,.05,WOOD,6);c.b.box(x,-.05,z+1.25,1.9,.12,.1,WOOD);c.b.box(x,-.06,z+1.35,2.3,.1,1.75,'#fffdf6')
    if on:y=-.13;c.b.box(x,y,z+1.42,2.14,.03,.62,'#5fb0d8');c.b.box(x,y,z+2.04,2.14,.03,.98,'#ffd9b0');b.ball(x+.45,y+.02,z+2.35,.24,R1,14,9);c.b.add([(x-.95,y-.04,z+2.04),(x+.1,y-.04,z+2.04),(x-.45,y-.04,z+2.62)],[(0,1,2),(2,1,0)],G1);fig(c,-.85,-.1,z,B1,i,False,arm=((.05,-.35,z+1.95),(-.45,.35,z+1.15)),scale=1.18,hat=R1,vest='#fffaf0');b.tube((.02,-.38,z+1.9),(.4,-.4,z+2.15),.03,.02,WOOD,6);lamp_(c,.2,-1.8,2.8,11,'#fff0cf')
    else:tie(c,3.7,O1)
    b.lathe(-1.9,.2,z,[(.24,0),(.28,.5),(.25,.5)],12,T1);[b.tube((-1.9,.2,z+.4),(-1.9+a,.2,z+1.1),.03,.03,WOOD2,5) or b.ball(-1.9+a,.2,z+1.15,.08,cc,7,5) for a,cc in((-.2,R1),(0,Y1),(.2,B1))]
    c.done()
KINDS=[F_water,F_gym,F_cold,F_skin,lambda i,r,on:F_skin(i,r,on,True),F_pray,F_mood,F_calm,F_sleep,F_plan,F_save,F_talk,F_book,F_food,F_clean,F_music,F_pill,F_art]
for ice in(False,True):
    ICE=ice
    for on in(0,1):
        for k,f in enumerate(KINDS):f(k,(2 if ice else 0)+on,on)
render(out,SPP)

import sys;from kit import *
SPP=int(sys.argv[1]);PPM=float(sys.argv[2]);out=sys.argv[3];CW,CH,NC,NR=12.0,12.5,16,4;s=reset();lights();P_=.16;V=vcol();VS=vcol('smooth',.45,.45);CL=vcol('cloth',.75,.1,.35)
UP=Vector((0,math.sin(P_),math.cos(P_)));FW=Vector((0,math.cos(P_),-math.sin(P_)))
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o;c.type='ORTHO';c.ortho_scale=NC*CW;ctr=Vector((NC*CW/2-CW/2,0,0))+UP*(NR*CH/2-1.5);o.location=ctr-FW*300;o.rotation_euler=(math.pi/2-P_,0,0);c.clip_end=2000;s.render.resolution_x=int(NC*CW*PPM);s.render.resolution_y=int(NR*CH*PPM)
WH='#fbfaf6';NAVY='#24405e';DK='#2c3338';SK=['#f0c49c','#c98e63','#8d5a3b','#e0ab80','#6f4630'];HR=['#3a2a22','#1f1a1c','#a9703a','#d9b36a','#5a3a28']
class Craft:# builds in its own space, bow toward +x, then turns a little toward the viewer
    def __init__(s,i,r,yaw=.30,k=1):s.i,s.r,s.yaw,s.k=i,r,yaw,k;s.b=Bag();s.m=Bag();s.a=Bag();s.L=[]
    def done(s):
        M=Matrix.Translation(Vector((s.i*CW,0,0))+UP*(s.r*CH))@Matrix.Rotation(-s.yaw,4,'Z')@Matrix.Scale(s.k,4)
        for b,mt,sm in((s.b,V,False),(s.m,VS,True),(s.a,CL,True)):
            if b.v:ob=b.obj('c',mt,sm);ob.matrix_world=M
        for p,e,col in s.L:
            l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin(col)[:3];l.shadow_soft_size=.12;q=link(bpy.data.objects.new('p',l));q.location=M@Vector(p);q.lightgroup='lamp'
def hull(b,x,L,w,h,c1,c2,deck='#ecd9b6',rise=.32,stern=.86,z=0,y=0):
    n=22;R=[]
    for i in range(n+1):
        t=i/n;u=x-L/2+L*t;k=(1-max(0,(t-.45)/.55)**2.3*.985)*(stern+(1-stern)*min(1,t*3.2));sh=h*(1+rise*t*t);R.append([(u,y-w/2*k,z+sh),(u,y-w/2*k*.98,z+sh*.72),(u-.02*L*t,y-w/2*k*.84,z+sh*.22),(u-.05*L*t,y-w/2*k*.5,z-.22),(u-.05*L*t,y+w/2*k*.5,z-.22),(u-.02*L*t,y+w/2*k*.84,z+sh*.22),(u,y+w/2*k*.98,z+sh*.72),(u,y+w/2*k,z+sh)])
    for i in range(n):
        for j,cc in enumerate((c1,c2,c1,c1,c1,c2,c1)):b.add([R[i][j],R[i+1][j],R[i+1][j+1],R[i][j+1]],[(0,1,2,3)],cc)
    b.add([p for r in R for p in(r[0],r[7])],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],deck);b.add(R[0],[tuple(range(7,-1,-1))],c1)
    for i in range(n):# rubbing strake
        for a in(0,7):b.tube(R[i][a],R[i+1][a],.045,.045,WH if c1!=WH else c2,5)
def sail(b,x0,z0,x1,x2,z2,bel,cols,n=18,m=26,roach=0,vert=False,y0=0):
    G=[[None]*(n+1) for _ in range(m+1)]
    for j in range(m+1):
        v=j/m
        for i in range(n+1):u=i/n;xl=x0+(x2-x0)*v;xr=x1+(x2-x1)*v+(x1-x0)*roach*math.sin(math.pi*v);G[j][i]=(xl+(xr-xl)*u,y0-bel*math.sin(math.pi*min(1,u*.9+.05))*(1-v*.5),z0+(z2-z0)*v)
    for j in range(m):
        for i in range(n):b.add([G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i]],[(0,1,2,3)],cols[int((i/n if vert else j/m)*len(cols))])
def fig(c,x,y,z,top,i=0,sit=False,arm=None,hat=None,vest=None,legs=NAVY,scale=1.0,face=1):
    b=c.m;q=scale;sk,h=SK[i%5],HR[i%5];hp=z+(.42 if sit else .86)*q
    if sit:b.tube((x,y-.12*q,hp),(x+.46*q*face,y-.13*q,hp+.03),.1*q,.09*q,legs,8);b.tube((x+.46*q*face,y-.13*q,hp+.03),(x+.52*q*face,y-.13*q,z+.02),.085*q,.07*q,legs,8);b.tube((x,y+.12*q,hp),(x+.46*q*face,y+.13*q,hp+.03),.1*q,.09*q,legs,8)
    else:b.tube((x-.03,y-.1*q,z),(x,y-.1*q,hp),.075*q,.1*q,legs,8);b.tube((x+.06,y+.12*q,z),(x,y+.1*q,hp),.075*q,.1*q,legs,8)
    b.lathe(x,y,hp-.06*q,[(.02,0),(.17*q,.02),(.2*q,.3*q),(.235*q,.55*q),(.14*q,.68*q),(.06*q,.74*q)],14,vest or top);b.tube((x,y,hp+.62*q),(x,y,hp+.8*q),.07*q,.07*q,sk,8);b.ball(x+.02*face,y-.01,hp+.96*q,.185*q,sk,14,10,1.08);b.ball(x-.03*face,y+.03,hp+1.03*q,.2*q,h,14,9,.86)
    if hat:b.ball(x,y,hp+1.06*q,.215*q,hat,14,9,.72);b.lathe(x+.05*face,y,hp+1.03*q,[(.3*q,0),(.18*q,.04)],14,hat)
    ar=arm or((x+.36*face,y-.22,hp+.25),(x+.3*face,y+.24,hp+.22))
    for sg,e in zip((-1,1),ar):b.tube((x,y+sg*.21*q,hp+.53*q),e,.07*q,.055*q,top,8);b.ball(*e,.065*q,sk,8,6)
def tarp(c,x0,x1,w,z,h,col):# a snug cover over a resting boat
    n=14;G=[]
    for i in range(n+1):
        t=i/n;u=x0+(x1-x0)*t;hh=h*(.35+.65*math.sin(math.pi*min(1,t*.9+.12)));ww=w*(1-.55*max(0,(t-.6)/.4)**2);G.append([(u,-ww/2,z),(u,-ww*.36,z+hh*.72),(u,0,z+hh),(u,ww*.36,z+hh*.72),(u,ww/2,z)])
    for i in range(n):
        for j in range(4):c.m.add([G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]],[(0,1,2,3)],col)
    c.m.add(G[0],[(0,1,2,3,4)],col)
def buoy(c,x,y,col):c.m.ball(x,y,.12,.26,WH,12,9);c.m.lathe(x,y,.1,[(.27,-.05),(.275,.05)],14,col);c.m.tube((x,y,.3),(x,y,.7),.03,.03,DK,6);c.m.ball(x,y,.74,.07,col,8,6)
def sloop(i,r,on,col,cols,L=7.4,H=9.6,jib=[WH],spin=None,k=1):
    c=Craft(i,r,.34,k);hull(c.b,0,L,2.2,.82,WH,col);c.b.box(.35,0,.86,2.5,1.2,.44,WH);c.b.box(.35,-.61,1.0,1.9,.03,.18,'#35566a');c.b.box(1.62,0,1.0,.03,.9,.2,'#35566a');mx=.75
    c.m.tube((mx,0,.8),(mx,0,H),.075,.05,'#e6eaec',10);c.m.tube((mx,0,1.72),(-L*.42,-.35 if on else 0,1.66),.06,.05,'#e6eaec',8);[c.m.tube((mx,sg*.02,H*.7),(mx-.1,sg*.95,.95),.012,.012,'#aeb8bd',4) for sg in(-1,1)];c.m.tube((L*.5-.1,0,1.1),(mx,0,H*.93),.014,.014,'#aeb8bd',4)
    if on:
        sail(c.a,mx-.1,1.85,-L*.41,mx-.03,H-.15,.8,cols,roach=.17)
        if spin:
            G=[];n,m=16,18
            for j in range(m+1):
                v=j/m;wd=math.sin(math.pi*(.13+.80*(1-v)**.85))*3.0
                G.append([(mx+.32+.75*math.sin(math.pi*v)*(1-v*.2)+q/n*wd,-.35-1.25*math.sin(math.pi*q/n)*math.sin(math.pi*(.12+.76*(1-v))),1.7+(H-2.1)*v+.5*math.sin(math.pi*q/n)*(1-v)*-.6) for q in range(n+1)])
            for j in range(m):
                for q in range(n):c.a.add([G[j][q],G[j][q+1],G[j+1][q+1],G[j+1][q]],[(0,1,2,3)],spin[int(q/n*len(spin))])
        else:sail(c.a,L*.48,1.2,mx-.2,mx+.08,H*.9,.6,jib,y0=-.05)
        fig(c,-1.9,-.25,.62,col if col!=WH else NAVY,i,True);fig(c,-2.7,.2,.62,WH,i+2,True,hat=col);c.L+=[((-.4,0,1.6),14,'#ffd9a0')]
    else:c.m.tube((mx-.05,-.02,1.9),(-L*.40,-.02,1.82),.21,.16,col,12);buoy(c,L*.5+.9,-.3,col)
    c.done()
def jetski(i,r,on,c1,c2):
    c=Craft(i,r,.42,1.62);hull(c.b,0,3.1,1.05,.42,c1,c2,WH,.6,.8);c.m.ball(.55,0,.5,.52,c1,14,9,.62);c.m.lathe(0,0,0,[(.01,0),(.012,.01)],3,c1);c.m.tube((-.95,0,.62),(.1,0,.66),.24,.2,DK,12);c.m.tube((.55,0,.7),(.38,0,1.12),.07,.06,c2,8);c.m.tube((.36,-.36,1.14),(.36,.36,1.14),.035,.035,DK,8);c.b.add([(.62,-.3,.82),(.62,.3,.82),(.5,.22,1.12),(.5,-.22,1.12)],[(0,1,2,3)],'#8fc4d8')
    if on:fig(c,-.38,0,.44,c2,i,True,arm=((.34,-.32,1.13),(.34,.32,1.13)),vest=c1,hat=None);c.L+=[((1.5,-.2,.7),10,'#fff0cf')]
    else:tarp(c,-1.2,.95,.8,.52,.62,'#54707e');buoy(c,2.3,-.2,c1)
    c.done()
def cat(i,r,on,col,cols):
    c=Craft(i,r,.36,1)
    for y in(-1.35,1.35):hull(c.b,0,6.6,.62,.72,WH,col,WH,.3,.7,0,y)
    c.b.box(-.2,0,.72,3.4,2.5,.12,'#3b4a52');[c.m.tube((x,-1.35,.78),(x,1.35,.78),.07,.07,'#dfe4e6',8) for x in(-1.9,1.5)];c.m.tube((1.3,0,.8),(1.1,0,10),.08,.05,'#30404a',10);c.m.tube((1.25,0,1.4),(-2.9,-.3,1.35),.055,.05,'#30404a',8)
    if on:sail(c.a,1.2,1.55,-2.85,1.12,9.9,.85,cols,roach=.34);sail(c.a,3.1,1,1.5,1.25,7.8,.5,[WH],y0=-.05);fig(c,-1.1,-.9,.84,'#f4b92f',i,True);fig(c,-1.9,-.7,.84,col,i+1,True,hat='#ffffff')
    else:c.m.tube((1.2,0,1.62),(-2.7,0,1.55),.2,.15,col,12);buoy(c,4,-.6,col)
    c.done()
def kayak(i,r,on,c1,c2):
    c=Craft(i,r,.3,1.5);b=c.m;n=20;R=[]
    for q in range(n+1):
        t=q/n*2-1;k=(1-abs(t)**2.4);u=t*2.4;w=.36*k+.01;h=.34+.16*abs(t)**3;R.append([(u,-w,h*.62),(u,-w*.6,h),(u,0,h+.05*k),(u,w*.6,h),(u,w,h*.62),(u,w*.55,-.08),(u,-w*.55,-.08)])
    for q in range(n):
        for j in range(7):b.add([R[q][j],R[q+1][j],R[q+1][(j+1)%7],R[q][(j+1)%7]],[(0,1,2,3)],c2 if j in(1,2) and abs(q-n/2)<4 else c1)
    b.lathe(-.1,0,.36,[(.34,0),(.3,.1),(.24,.04)],16,DK)
    if on:fig(c,-.15,0,.12,c2,i,True,arm=((.35,-.46,.9),(.35,.46,1.1)),vest='#e8503a',hat='#f4b92f');b.tube((.36,-1.35,.42),(.36,1.35,1.55),.03,.03,DK,6);b.ball(.36,-1.42,.38,.19,c2,8,6,1.5);b.ball(.36,1.42,1.6,.19,c2,8,6,1.5)
    else:b.tube((-1.3,-.18,.5),(1.4,.12,.52),.03,.03,DK,6);b.ball(-1.4,-.2,.5,.16,c2,8,6,.5);b.ball(1.5,.13,.52,.16,c2,8,6,.5);buoy(c,3,-.2,c1)
    c.done()
def speed(i,r,on,c1,c2):
    c=Craft(i,r,.4,1.16);hull(c.b,0,6.4,2.2,.92,c1,c2,'#f3ead8',.34,.92);c.b.add([(1.15,-.92,1.1),(1.15,.92,1.1),(.62,.8,1.72),(.62,-.8,1.72)],[(0,1,2,3)],'#9fd0e4');c.b.add([(1.15,-.92,1.1),(.62,-.8,1.72),(-.1,-.9,1.1)],[(0,1,2)],'#9fd0e4');c.b.box(-1.1,0,.95,.7,1.5,.5,WH);c.b.box(-2.1,0,.95,.7,1.6,.45,c2);c.b.box(-3.35,0,.35,.36,.5,.95,DK)
    if on:fig(c,-.2,-.35,.62,'#e8503a',i,True,arm=((.42,-.45,1.35),(.42,-.15,1.35)));fig(c,-1.3,.35,.62,'#f4b92f',i+1,True);fig(c,-1.5,-.4,.62,WH,i+3,True,hat=c2);c.m.tube((-2.7,.9,1),(-2.7,.9,2.5),.025,.025,WH,6);c.b.add([(-2.7,.9,2.5),(-3.5,.95,2.4),(-3.5,.95,2.0),(-2.7,.9,2.05)],[(0,1,2,3),(3,2,1,0)],'#e8503a');c.L+=[((3.2,-.3,1.2),12,'#fff0cf')]
    else:tarp(c,-3.1,2.2,2.2,.95,.75,c2 if c2!=WH else NAVY);buoy(c,4.3,-.3,c1)
    c.done()
def swan(i,r,on,col):
    c=Craft(i,r,.34,1.24);b=c.m;b.ball(-.2,0,.62,1.5,WH,22,14,.52);b.lathe(-.2,0,.05,[(1.35,0),(1.52,.28),(1.4,.42)],24,col);pts=[(1.05,0,.9),(1.5,0,1.5),(1.55,0,2.15),(1.28,0,2.72),(1.38,0,3.2),(1.72,0,3.34)]
    for p,q in zip(pts[:-1],pts[1:]):b.tube(p,q,.27,.23,WH,14);b.ball(*q,.245,WH,14,10)
    b.ball(1.74,0,3.32,.31,WH,14,10);b.tube((1.96,0,3.28),(2.42,0,3.1),.13,.05,'#f4932f',10);[b.ball(1.9,sg*.24,3.42,.05,DK,8,6) for sg in(-1,1)];[b.ball(-.75,sg*1.15,.95,.85,WH,16,10,.72) for sg in(-1,1)];b.tube((-1.6,0,1.05),(-2.15,0,1.62),.34,.05,WH,12)
    if on:fig(c,-.25,-.38,.72,col,i,True);fig(c,-.25,.4,.72,'#7fc4e0',i+1,True);b.lathe(1.3,0,2.62,[(.3,-.05),(.32,.05)],14,col);b.ball(1.3,-.34,2.6,.12,col,8,6);c.L+=[((.4,-.6,1.8),8,'#ffd9a0')]
    else:tarp(c,-1.0,.55,1.5,1.05,.35,'#9fb4bd');buoy(c,3.4,-.4,col)
    c.done()
def pontoon(i,r,on,col):
    c=Craft(i,r,.36,1.02);[(c.m.tube((-3.3,y,.28),(3.1,y,.28),.36,.36,'#c3cdd2',16),c.m.ball(3.1,y,.28,.36,'#c3cdd2',14,9),c.m.ball(-3.3,y,.28,.36,'#c3cdd2',14,9)) for y in(-.95,.95)];c.b.box(-.1,0,.62,6.8,2.6,.16,'#e9dcc2')
    for y in(-1.25,1.25):c.b.box(-.1,y,.78,6.4,.08,.75,WH);c.b.box(-.1,y*1.03,1.0,6.4,.05,.28,col)
    c.b.box(-3.3,0,.78,.08,2.5,.75,WH);c.b.box(3.1,0,.78,.08,2.5,.75,WH);c.b.box(-2.5,.7,.78,1.2,.8,.5,col);c.b.box(1.8,.7,.78,1.6,.8,.5,col)
    if on:
        [c.m.tube((x,y,.8),(x,y,3.0),.045,.045,'#dfe4e6',8) for x in(-2.2,1.3) for y in(-1.1,1.1)]
        for q in range(8):c.b.box(-2.55+q*.6,0,3.0+.12*math.sin(math.pi*(q+.5)/8),.6,2.9,.1,col if q%2 else WH)
        fig(c,-2.4,.3,.78,'#f4b92f',i,True);fig(c,1.6,.4,.78,'#e8503a',i+1,True);fig(c,.2,-.4,.78,WH,i+2);fig(c,2.2,-.5,.78,'#7fc4e0',i+3,True,hat=WH);[c.m.ball(-2.6+q*.66,-1.42,2.86-.14*(q%2),.07,'#fff0c8',8,6) for q in range(8)];c.L+=[((-1.2,-1,2.6),16,'#ffd08a'),((1.2,-1,2.6),16,'#ffd08a')]
    else:c.b.box(-.4,0,1.55,4.6,2.0,.16,'#7d929c');buoy(c,4.2,-.6,col)
    c.done()
def sup(i,r,on,c1,c2):
    c=Craft(i,r,.3,1.55);n=20;b=c.m;R=[]
    for q in range(n+1):t=q/n*2-1;w=.42*(1-abs(t)**3.2)+.01;R.append([(t*1.9,-w,.14+.12*max(0,t)**4),(t*1.9,w,.14+.12*max(0,t)**4),(t*1.9,w*.9,.0),(t*1.9,-w*.9,.0)])
    for q in range(n):
        for j in range(4):b.add([R[q][j],R[q+1][j],R[q+1][(j+1)%4],R[q][(j+1)%4]],[(0,1,2,3)],(c2 if 7<q<12 else c1) if j==0 else WH)
    if on:fig(c,-.1,0,.15,c2,i,False,arm=((.42,-.3,1.42),(.4,.1,1.1)),legs='#35566a');b.tube((.46,-.42,1.6),(.62,-.55,.05),.025,.025,DK,6);b.ball(.63,-.56,.0,.13,c1,8,6,1.7);b.ball(1.0,.05,.32,.2,'#c98f55',10,7,.8);b.ball(1.22,.05,.5,.13,'#c98f55',10,7);b.ball(1.33,.03,.47,.07,'#5a3a28',8,6);b.tube((.82,.05,.35),(.62,.05,.55),.035,.02,'#c98f55',6)
    else:b.tube((-1.0,-.1,.2),(1.1,.1,.2),.025,.025,DK,6);b.ball(1.2,.11,.2,.13,c2,8,6,.4);buoy(c,2.5,-.2,c1)
    c.done()
def windsurf(i,r,on,cols,c1):
    c=Craft(i,r,.3,1.32);b=c.m;hull(c.b,0,3.4,.8,.2,c1,WH,c1,.4,.5)
    if on:b.tube((.2,0,.2),(.55,-.2,5.4),.045,.03,DK,8);sail(c.a,.24,.7,-2.15,.55,5.35,.5,cols,roach=.22,y0=-.1);b.tube((.28,-.05,1.7),(-1.9,-.5,1.75),.03,.03,DK,6);fig(c,-.75,.42,.2,'#33485a',i,False,arm=((-.2,-.1,1.7),(-.6,-.05,1.72)),legs='#33485a')
    else:G=Bag();sail(c.a,1.2,.26,-1.6,1.5,1.0,.9,cols,roach=.1,y0=-.4);b.tube((1.3,-.4,.3),(-1.7,-1.1,.28),.04,.03,DK,6);buoy(c,2.4,.1,c1)
    c.done()
def rowboat(i,r,on,c1,c2):
    c=Craft(i,r,.34,1.42);hull(c.b,0,3.9,1.35,.52,c1,c2,'#8a5f38',.42,.7);[c.b.box(x,0,.46,.3,1.15,.07,'#e0b67c') for x in(-1.1,0,1.0)]
    if on:fig(c,-.05,0,.12,WH,i,True,arm=((-.1,-.5,.85),(-.1,.5,.85)),hat='#e0b67c',legs='#7a6a4a',face=-1);[c.m.tube((-.1,sg*.45,.85),(.75,sg*1.75,.05),.035,.035,'#e0b67c',6) for sg in(-1,1)];[c.m.ball(.82,sg*1.82,.02,.14,'#e0b67c',8,6,.5) for sg in(-1,1)];c.m.tube((1.55,0,.6),(1.55,0,1.5),.03,.03,DK,6);c.m.lathe(1.55,0,1.32,[(.1,0),(.13,.12),(.1,.26),(.02,.32)],10,'#ffe3a0');c.L+=[((1.55,-.25,1.5),9,'#ffc56a')]
    else:[c.m.tube((-1.4,sg*.28,.58),(1.3,sg*.2,.6),.035,.035,'#e0b67c',6) for sg in(-1,1)];buoy(c,2.9,-.2,c2)
    c.done()
def trawler(i,r,on,c1,c2):
    c=Craft(i,r,.38,1.12);hull(c.b,0,6.2,2.3,1.15,c1,WH,'#d9b98a',.42,.9);c.b.box(-.3,0,1.2,2.1,1.6,1.65,WH);c.b.box(-.3,0,2.85,2.5,1.95,.16,c2);[c.b.box(-.3+q,-.82,1.95,.55,.05,.55,'#ffd88f' if on else '#54707e') for q in(-.62,.12,.78)];c.b.box(.77,0,1.95,.05,1.2,.55,'#ffd88f' if on else '#54707e');c.m.tube((-1.0,0,3),(-1.0,0,3.75),.2,.2,c1,12);c.m.tube((-1.9,0,1.2),(-1.9,0,4.3),.05,.04,'#c9a16b',8);c.m.tube((-1.9,0,1.9),(-3.2,-.2,3.4),.04,.03,'#c9a16b',6);[c.m.ball(1.4+q*.5,-1.1,.9,.17,'#f4b92f',10,7) for q in range(3)]
    if on:fig(c,1.9,-.1,1.35,'#f4b92f',i,False,hat='#f4b92f');c.b.add([(-1.9,0,4.3),(-2.75,.05,4.15),(-1.9,0,3.85)],[(0,1,2),(2,1,0)],'#e8503a');c.L+=[((1.1,-1,2.3),16,'#ffd08a')]
    else:buoy(c,4.2,-.4,c1)
    c.done()
def houseboat(i,r,on,c1,c2):
    c=Craft(i,r,.36,1.0);c.b.box(0,0,.05,6.6,2.8,.6,'#a97a4c');c.b.box(0,0,.65,6.8,3,.14,'#e0c091');c.b.box(-.35,0,.79,4.2,2.2,1.9,c1);c.b.prism(-.35,0,2.69,4.8,2.8,1.05,c2);wl='#ffd88f' if on else '#54707e';[c.b.box(-.35+q,-1.12,1.35,.75,.05,.75,WH) or c.b.box(-.35+q,-1.15,1.42,.6,.05,.6,wl) for q in(-1.35,.15)];c.b.box(1.15,-1.12,.79,.7,.05,1.45,c2);c.m.tube((-1.5,.2,3),(-1.5,.2,4.1),.14,.14,'#8c8f92',10);[(c.b.box(q,-1.32,.79,.45,.3,.26,'#8a5a38'),c.m.ball(q,-1.32,1.12,.24,'#6fae5a',9,6,.8),c.m.ball(q+.1,-1.44,1.2,.08,'#ff7fa8',6,5),c.m.ball(q-.1,-1.42,1.26,.08,'#ffd166',6,5)) for q in(-2.6,-.95)]
    if on:c.m.tube((2.6,.2,.8),(2.6,.2,3),.04,.04,WH,8);c.m.lathe(2.6,.2,2.7,[(1.0,0),(.02,.55)],12,'#e8503a');fig(c,2.5,-.5,.79,'#7fc4e0',i,True);[c.m.ball(-2.6+q*.56,-1.45,2.62-.16*(q%2),.075,'#fff0c8',8,6) for q in range(9)];c.L+=[((-.6,-1.7,1.9),16,'#ffd08a'),((2,-1.3,1.8),10,'#ffd08a')]
    else:buoy(c,4.4,-.5,c2)
    c.done()
def duck(i,r,on):
    c=Craft(i,r,.36,1.3);b=c.m;Y='#ffd23f';b.ball(-.2,0,.72,1.45,Y,24,15,.62);b.ball(.75,0,2.05,.82,Y,22,14,.96);b.tube((1.35,0,1.98),(1.85,0,1.92),.3,.16,'#f58a2c',14);b.tube((-1.3,0,1.0),(-1.95,0,1.6),.42,.06,Y,12);[b.ball(-.35,sg*1.12,.92,.72,'#f7c21f',16,10,.62) for sg in(-1,1)]
    if on:[(b.ball(1.33,sg*.36,2.28,.24,DK,12,8,.8)) for sg in(-1,1)];b.tube((1.42,-.36,2.32),(1.42,.36,2.32),.05,.05,DK,6);fig(c,-.55,0,1.28,'#e8503a',i,True);b.ball(.62,0,2.86,.42,'#e8503a',14,8,.4)
    else:[(b.ball(1.36,sg*.38,2.28,.1,DK,10,7)) for sg in(-1,1)];buoy(c,3.2,-.4,'#e8503a')
    c.done()
R1,B1,Y1,G1,P1,T1,O1,K1='#e2503a','#2f7fb8','#f4b32f','#3f9f74','#8c6cc8','#2fa7a0','#f0803a','#e86f9e'
for on in(0,1):
    r=on;sloop(0,r,on,R1,[WH,WH,R1,WH,R1,WH,WH,WH]);jetski(1,r,on,Y1,DK);cat(2,r,on,T1,[T1,T1,'#7fd0c8',WH,WH,WH]);kayak(3,r,on,O1,WH);speed(4,r,on,NAVY,WH);swan(5,r,on,K1);pontoon(6,r,on,G1);windsurf(7,r,on,[K1,Y1,O1],'#fdf2dc');sup(8,r,on,T1,Y1);trawler(9,r,on,R1,B1);sloop(10,r,on,P1,[P1,'#b9a2e4',WH,WH,WH],6.2,7.6,k=1.02);jetski(11,r,on,K1,WH);sloop(12,r,on,B1,[WH],7.4,9.4,spin=[R1,O1,Y1,G1,B1,P1]);duck(13,r,on);houseboat(14,r,on,'#9fd4c2','#5f7f8c');rowboat(15,r,on,B1,'#f4e6cb')
# ---------- the winter fleet, for when the lake is ice
def iceboat(i,r,on,col,cols):
    c=Craft(i,r,.34,1.05);hull(c.b,.4,6.4,.85,.46,col,WH,col,.2,.5,.3);c.m.tube((-1.5,-1.9,.42),(-1.5,1.9,.42),.09,.09,'#d9a766',8);[(c.b.box(x,y,0,1.2,.06,.3,'#9aa9b0')) for x,y in((-1.5,-1.9),(-1.5,1.9),(3.1,0))];c.m.tube((1.3,0,.7),(.75,0,8.6),.075,.05,DK,10);c.m.tube((1.2,0,1.3),(-2.8,-.25,1.25),.055,.05,DK,8)
    if on:sail(c.a,1.15,1.42,-2.75,.78,8.4,.6,cols,roach=.22);fig(c,-.9,0,.42,col,i,True,hat=WH)
    else:c.m.tube((1.1,0,1.5),(-2.5,0,1.42),.18,.13,col,12)
    c.done()
def snowmobile(i,r,on,c1,c2):
    c=Craft(i,r,.42,1.55);b=c.m;[c.b.box(1.0,y,.0,1.3,.2,.08,DK) for y in(-.5,.5)];[b.tube((1.0,y,.1),(.8,y*.6,.5),.05,.05,'#9aa9b0',6) for y in(-.5,.5)];c.b.box(-.6,0,.02,2.0,.5,.38,DK);b.ball(.65,0,.62,.68,c1,16,10,.62);b.tube((-1.35,0,.78),(.1,0,.74),.25,.22,DK,12);c.b.box(-1.0,0,.4,1.1,.6,.24,c1);c.b.add([(.72,-.34,.95),(.72,.34,.95),(.5,.26,1.42),(.5,-.26,1.42)],[(0,1,2,3)],'#9fd0e4');b.tube((.3,-.36,1.18),(.3,.36,1.18),.035,.035,DK,6);b.ball(1.24,-.18,.66,.1,'#fff3c8',8,6);b.ball(1.24,.18,.66,.1,'#fff3c8',8,6)
    if on:fig(c,-.45,0,.58,c2,i,True,arm=((.28,-.32,1.18),(.28,.32,1.18)),hat=c1);c.L+=[((1.7,-.2,.8),16,'#fff0cf')]
    else:b.ball(-.6,0,1.02,.5,'#ffffff',12,8,.24);b.ball(.65,0,1.0,.5,'#ffffff',12,8,.2)
    c.done()
def hut(i,r,on,c1,c2):
    c=Craft(i,r,.45,1.12);c.b.box(0,0,.12,3.2,2.4,2.5,c1);c.b.prism(0,0,2.62,3.8,2.9,1.15,'#ffffff');c.b.box(-1.0,0,0,.3,2.6,.14,'#8a5f38');c.b.box(1.0,0,0,.3,2.6,.14,'#8a5f38');c.b.box(-.75,-1.22,.14,.85,.06,1.8,c2);c.b.box(.75,-1.22,1.1,.95,.06,.85,WH);c.b.box(.75,-1.26,1.2,.75,.06,.65,'#ffd88f' if on else '#54707e');c.m.tube((1,.3,3.1),(1,.3,4.4),.12,.12,'#6d7377',10)
    if on:fig(c,2.7,-1.0,.1,c2,i,True,hat=c1,arm=((3.2,-1.2,.75),(3.15,-.8,.7)));c.b.box(2.62,-1,0,.6,.6,.42,WH);c.m.tube((3.2,-1.1,.72),(4.2,-1.4,1.25),.025,.02,DK,5);c.m.tube((4.2,-1.4,1.25),(4.2,-1.4,.0),.008,.008,WH,4);c.m.lathe(4.2,-1.4,.0,[(.34,.03),(.3,.05),(.02,.03)],14,'#2c5870');c.L+=[((.75,-1.8,1.6),18,'#ffc873')]
    c.done()
def sled(i,r,on,c1,c2):
    c=Craft(i,r,.36,1.6)
    for y in(-.36,.36):c.m.tube((-1.3,y,.08),(1.1,y,.08),.05,.05,'#b9793f',8);[c.m.tube((1.1+math.sin(a)*.36,y,.44-math.cos(a)*.36),(1.1+math.sin(a+.4)*.36,y,.44-math.cos(a+.4)*.36),.05,.05,'#b9793f',8) for a in np.arange(0,2.6,.4)];[c.m.tube((x,y,.08),(x,y,.4),.04,.04,'#b9793f',6) for x in(-1,0,.8)]
    [c.b.box(-.1,y,.4,2.4,.17,.07,c1) for y in(-.32,-.1,.12,.34)]
    if on:fig(c,-.6,0,.47,c2,i,True,hat=c1,scale=.95);fig(c,.15,0,.47,'#f4b92f',i+1,True,hat='#e8503a',scale=.72);c.m.tube((-.55,0,1.32),(-.95,-.3,1.25),.09,.05,'#e8503a',8)
    else:c.m.ball(-.1,0,.5,.8,'#ffffff',12,8,.22)
    c.done()
def snowman(i,r,on):
    c=Craft(i,r,.3,1.45);b=c.m;b.ball(0,0,.72,.95,'#ffffff',22,14,.9)
    if on:b.ball(0,0,1.95,.68,'#ffffff',20,13,.94);b.ball(0,0,2.92,.48,'#ffffff',18,12);b.tube((.42,-.12,2.92),(.92,-.22,2.86),.1,.02,'#f4872f',10);[b.ball(.36,y-.1,3.06,.055,DK,8,6) for y in(-.2,.16)];b.lathe(0,0,2.42,[(.5,0),(.54,.1),(.48,.2)],18,R1);b.tube((.32,-.36,2.48),(.42,-.5,1.8),.13,.1,R1,8);b.lathe(0,0,3.24,[(.6,0),(.6,.06),(.36,.07),(.35,.62),(.02,.63)],18,DK);b.lathe(0,0,3.31,[(.37,0),(.37,.12)],18,R1);[b.tube((0,sg*.55,2.1),(.25,sg*1.35,2.65),.045,.03,'#6b4f38',6) for sg in(-1,1)];[b.ball(.62,-.1,1.7+q*.26,.06,DK,8,6) for q in range(3)]
    else:b.ball(1.3,-.3,.34,.42,'#ffffff',14,9,.85)
    c.done()
def skater(i,r,on,c1,c2):
    c=Craft(i,r,.2,2.1)
    if on:fig(c,0,0,.12,c1,i,False,arm=((-.55,-.5,1.35),(.6,.45,1.5)),hat=c2);c.b.box(.03,-.1,0,.42,.03,.12,'#9aa9b0');c.b.box(.1,.12,0,.42,.03,.12,'#9aa9b0')
    else:c.b.box(0,0,0,1.3,.4,.42,'#b9793f');[(c.b.box(-.25+q,-.02,.42,.34,.16,.3,WH),c.b.box(-.25+q,-.02,.36,.42,.03,.08,'#9aa9b0')) for q in(0,.5)]
    c.done()
for on in(0,1):
    r=2+on;iceboat(0,r,on,R1,[WH,R1,WH,WH,WH]);snowmobile(1,r,on,Y1,DK);hut(2,r,on,B1,WH);sled(3,r,on,O1,B1);iceboat(4,r,on,T1,[T1,'#7fd0c8',WH,WH]);snowmobile(5,r,on,K1,'#6a4f9a');hut(6,r,on,G1,'#f4e6cb');skater(7,r,on,P1,Y1);snowman(8,r,on);hut(9,r,on,R1,WH);iceboat(10,r,on,P1,[P1,WH,'#b9a2e4',WH]);snowmobile(11,r,on,B1,R1);sled(12,r,on,G1,K1);iceboat(13,r,on,Y1,[WH,Y1,Y1,WH,WH]);hut(14,r,on,'#9fd4c2','#5f7f8c');skater(15,r,on,R1,WH)
render(out,SPP)

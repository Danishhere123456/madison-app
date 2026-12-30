import sys;from kit import *
SPP=int(sys.argv[1]);scale=float(sys.argv[2]);out=sys.argv[3];CW,CHT=150,150;N_=12;s=reset();lights()
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o;c.type='ORTHO';c.ortho_scale=N_*15.0;o.location=(N_*7.5-7.5,-120,6.4+8);o.rotation_euler=(math.pi/2-.0665,0,0);s.render.resolution_x=int(N_*CW*scale);s.render.resolution_y=int(CHT*scale);V=vcol();VS=vcol('smooth',.5,.4)
def hull(b,x,L,w,h,c,c2,bow=1.0):# fine modern bow to the right
    n=18;rows=[]
    for i in range(n+1):
        t=i/n;u=x-L/2+L*t;k=(1-t**3.2*.97)*(.82+.18*min(1,t*4));sh=h*(1+.28*t*t);rows.append([(u,-w/2*k,sh),(u+(.02*L if i==n else 0),-w/2*k*.93,sh*.52),(u,-w/2*k*.55,-.18),(u,w/2*k*.55,-.18),(u,w/2*k*.93,sh*.52),(u,w/2*k,sh)])
    P=[p for r in rows for p in r]
    for i in range(n):
        for j,cc in((0,c),(1,c2),(2,c2),(3,c2),(4,c)):b.add([rows[i][j],rows[i][j+1],rows[i+1][j+1],rows[i+1][j]],[(0,3,2,1)],cc)
    b.add([p for r in rows for p in(r[0],r[5])],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],'#f3ead8');b.add(rows[0],[(0,1,2,3,4,5)],c)
def sail(b,x0,z0,x1,x2,z2,bel,cols,n=16,m=22,roach=.0):# luff at x0, foot out to x1, head at x2,z2
    G=[[None]*(n+1) for _ in range(m+1)]
    for j in range(m+1):
        v=j/m
        for i in range(n+1):
            u=i/n;xl=x0+(x2-x0)*v;xr=x1+(x2-x1)*v+(x1-x0)*roach*math.sin(math.pi*v)*(1 if u>0 else 0);G[j][i]=(xl+(xr-xl)*u,-bel*math.sin(math.pi*min(1,u*.92+.04))*(1-v*.55),z0+(z2-z0)*v+(.12*math.sin(math.pi*u) if j==0 else 0))
    for j in range(m):
        cc=cols[int(j/m*len(cols))]
        for i in range(n):b.add([G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i]],[(0,1,2,3)],cc)
def person(b,x,z,c,sk='#c98e63',h='#3a2a22'):b.ball(x,-.1,z+.42,.3,c,8,6,1.35);b.ball(x,-.12,z+1.02,.2,sk,8,6);b.ball(x,-.06,z+1.1,.2,h,8,6,.8)
WH='#fbfaf6'
def sloop(i,c,stripes,up=True,spin=None):
    x=i*15.0;b=Bag();a=Bag();hull(b,x,7.6,2.2,.86,WH,c);b.box(x+.5,0,.92,2.6,1.15,.42,'#ffffff');b.box(x+.5,-.59,1.02,2.0,.02,.2,'#33505f');b.tube((x+.9,0,.8),(x+.9,0,10.8),.075,.05,'#dfe4e6',8);b.tube((x+.9,0,1.75),(x-3.1,-.25 if up else 0,1.7),.06,.05,'#dfe4e6',6);b.tube((x+3.75,0,1.1),(x+.95,0,9.6),.015,.015,'#b9c2c6',4);b.tube((x-3.75,0,1),(x+.9,0,10.7),.012,.012,'#b9c2c6',4)
    if up:sail(a,x+.78,1.85,x-3.05,x+.82,10.5,.75,stripes,roach=.16);sail(a,x+3.68,1.25,x+.35,x+1.02,9.2,.6,[WH]);person(b,x-1.9,.95,c);person(b,x-2.7,.95,'#2f4a66','#8d5a3b')
    else:b.tube((x+.8,-.02,1.92),(x-2.9,-.02,1.86),.2,.15,c,8)
    if up and spin:pass
    b.obj('b',VS,False);a.v and a.obj('s',cloth,True)
cloth=vcol('cloth',.75,.1,.35)
sloop(0,'#d9503a',[WH,WH,'#d9503a',WH,'#d9503a',WH,WH,WH]);sloop(1,'#2f7fb0',['#2f7fb0','#2f7fb0',WH,WH,'#9cc9de',WH,WH,WH]);sloop(2,'#f0ad2c',[WH,'#f0ad2c',WH,'#f0ad2c',WH,'#f0ad2c',WH,WH]);sloop(3,'#3f9a78',['#3f9a78',WH,WH,WH,WH,'#3f9a78',WH,WH]);sloop(4,'#8a6fc0',[WH,WH,'#b9a4e0','#8a6fc0','#b9a4e0',WH,WH,WH])
sloop(5,'#d9503a',None,False);sloop(6,'#2f7fb0',None,False)
x=7*15.0;b=Bag();# pontoon boat with a canopy
for q in(-1,1):b.tube((x-3.4,q*.8,.25),(x+3.3,q*.8,.25),.34,.34,'#b9c4c9',12);b.lathe(x+3.3,q*.8,.25,[(.34,0),(.1,.01)],8,'#b9c4c9')
b.box(x,0,.55,7,2.5,.16,'#e9e3d6');b.box(x,-1.2,.7,6.8,.08,.75,WH);b.box(x,-1.25,.92,6.8,.05,.2,'#2f86b8');b.box(x-3.4,0,.7,.08,2.4,.75,WH);b.box(x+3.4,0,.7,.08,2.4,.75,WH)
for u in(-1.9,1.5):
    for q in(-1,1):b.tube((x+u,q*1.1,.7),(x+u,q*1.1,3.1),.04,.04,'#cfd6d9',6)
b.box(x-.2,0,3.1,4.3,2.6,.14,'#2f86b8');[person(b,x+u,.9,k) for u,k in((-2.4,'#e8503a'),(-1,'#f2b632'),(.4,'#3f9a6b'),(1.9,'#8a6fc0'))];b.obj('pon',VS)
def ice(i,c,stripes,up=True):
    x=i*15.0;b=Bag();a=Bag();b.lathe(0,0,0,[(.01,0),(.01,.01)],3,WH);hull(b,x+.4,6.6,.8,.42,c,c);[b.tube((x+u,q,.05),(x+u,0 if u>0 else q*.0,.5),.05,.05,'#4a5860',5) for u,q in((3.2,0),(-1.6,-1.5),(-1.6,1.5))];b.box(x-1.6,0,.42,.35,3.4,.09,'#c9a16b')
    for u,q in((3.2,0),(-1.6,-1.6),(-1.6,1.6)):b.box(x+u,q,-.18,1.1,.05,.24,'#93a3ab')
    b.tube((x+1.3,0,.4),(x+.7,0,8.6),.07,.05,'#30404a',8);b.tube((x+1.2,0,1.05),(x-2.9,-.2,.98),.055,.05,'#30404a',6)
    if up:sail(a,x+1.16,1.15,x-2.8,x+.72,8.3,.5,stripes,roach=.2);person(b,x-.9,.4,'#c8412f');a.obj('s',cloth,True)
    else:b.tube((x+1.1,0,1.2),(x-2.6,0,1.15),.17,.13,c,8)
    b.obj('i',VS)
ice(8,'#d9503a',[WH,'#d9503a',WH,WH,WH,WH]);ice(9,'#2f7fb0',['#2f7fb0',WH,WH,'#9cc9de',WH,WH]);ice(10,'#f0ad2c',[WH,WH,'#f0ad2c','#f0ad2c',WH,WH])
x=11*15.0;b=Bag();# a wooden rowing boat
hull(b,x,4.6,1.5,.55,'#b9793f','#8f5a2e');b.box(x-.6,0,.5,.35,1.2,.08,'#d9a766');b.box(x+.7,0,.5,.35,1.2,.08,'#d9a766');b.tube((x-.2,-.7,.7),(x-1.7,-1.5,.15),.035,.035,'#e0b67c',5);person(b,x-.6,.55,'#e8503a');b.obj('row',VS)
render(out,SPP)

# Three places made anew: Bascom Hill, Tenney Park, Observatory Hill.
import inspect as _i
def lantern(s,x,y,z,h=3.6,e=300,k=1.,c='#1d2224'):# the hill's black lantern: a fluted post, a tapered cage of frosted glass, a crown and a finial
    m=s.MT;m.lathe(x,y,z,[(.24*k,0),(.24*k,.10),(.18*k,.16),(.19*k,.42),(.13*k,.52),(.10*k,.60),(.075*k,.80),(.065*k,h-.34),(.10*k,h-.30),(.12*k,h-.20),(.07*k,h-.14),(.15*k,h-.04),(.17*k,h)],14,c)
    for i in range(8):a=i*.785;m.tube((x+math.cos(a)*.068*k,y+math.sin(a)*.068*k,z+.85),(x+math.cos(a)*.060*k,y+math.sin(a)*.060*k,z+h-.40),.014*k,.012*k,c,4)
    r0,r1,H=.155*k,.245*k,.60*k;P=[(math.cos(i*math.pi/3+.52),math.sin(i*math.pi/3+.52)) for i in range(6)]
    s.BU.add([(x+a*r0*.93,y+b*r0*.93,z+h+.02) for a,b in P]+[(x+a*r1*.93,y+b*r1*.93,z+h+H) for a,b in P],[(i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6)],'#fff4de')
    for i,(a,b) in enumerate(P):
        m.tube((x+a*r0,y+b*r0,z+h),(x+a*r1,y+b*r1,z+h+H),.017*k,.017*k,c,5);a2,b2=P[(i+1)%6];m.tube((x+a*r1,y+b*r1,z+h+H),(x+a2*r1,y+b2*r1,z+h+H),.022*k,.022*k,c,5);u,v=(r0+r1)/2,z+h+H*.5;m.tube((x+a*u,y+b*u,v),(x+a2*u,y+b2*u,v),.010*k,.010*k,c,4);m.ball(x+a*r1,y+b*r1,z+h+H+.05*k,.035*k,c,6,5)
    m.lathe(x,y,z+h+H,[(r1*1.10,0),(r1*1.04,.05*k),(r1*.62,.17*k),(r1*.40,.24*k),(r1*.42,.30*k),(.05*k,.40*k),(.055*k,.45*k),(.03*k,.50*k),(.045*k,.55*k),(.004,.74*k)],12,'#ffffff' if S.snow else c);s.lamp(x,y-.35*k,z+h+H*.5,e,'#ffc983',.25)
def cloth(b,x0,y,z1,w,h,c,wave=.05,ph=0,nx=10,nz=16,art=None,rot=0):# a hanging cloth with soft folds; art: polygons in its own 0..1 by 0..1, colour
    f=lambda u,v:wave*(math.sin(u*5.2+ph+v*1.3)*.55+math.sin(u*2.3-v*2.6+ph*2)*.45)*(.35+.65*(1-abs(2*v-1)**2));q,n=math.cos(rot),math.sin(rot)
    P=lambda u,v,o=0:(x0+(u-.5)*w*q+(f(u,v)-o)*n,y+(u-.5)*w*n+(f(u,v)-o)*q,z1-v*h)
    V=[P(i/nx,j/nz) for j in range(nz+1) for i in range(nx+1)];b.add(V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)],c)
    for poly,cc in(art or []):b.add([P(u,v,.012) for u,v in poly],[tuple(range(len(poly)))],cc)
def motif(cx,cy,r,asp):# the season on the cloth: a tulip, a sun, a maple leaf, a snowflake. asp: how much wider than high the cloth is
    W_='#fbf7ee';T=lambda P:([(cx+a*r/asp,cy+b*r) for a,b in P],W_);out=[]
    if S.q in('winter','snow'):
        for i in range(6):
            a=i*math.pi/3+math.pi/2;c,n=math.cos(a),math.sin(a);R=lambda u,v:(u*c-v*n,u*n+v*c);out.append(T([R(0,-.055),R(1,-.055),R(1,.055),R(0,.055)]))
            for k in(.42,.70):
                for q in(-1,1):e=q*1.0;d=(math.cos(e),math.sin(e));L_=.34*(1.25-k);out.append(T([R(k-.04,0),R(k+.05,0),R(k+.05+d[0]*L_,d[1]*L_),R(k-.04+d[0]*L_,d[1]*L_)]))
    elif S.q=='summer':
        out.append(T([(math.cos(a)*.46,math.sin(a)*.46) for a in np.linspace(0,6.283,28,endpoint=False)]))
        for i in range(12):a=i*math.pi/6;c,n=math.cos(a),math.sin(a);out.append(T([(.60*c+.09*n,.60*n-.09*c),(1.0*c,1.0*n),(.60*c-.09*n,.60*n+.09*c)]))
    elif S.q=='spring':
        out+=[T([(-.42,-.62),(-.20,-.36),(0,-.78),(.20,-.36),(.42,-.62),(.44,-.05),(.24,.22),(0,.30),(-.24,.22),(-.44,-.05)]),T([(-.04,.28),(.04,.28),(.04,1.0),(-.04,1.0)]),T([(.03,.86),(.16,.46),(.46,.26),(.40,.62)]),T([(-.03,.86),(-.16,.46),(-.46,.26),(-.40,.62)])]
    else:
        H=[(0,-1),(.17,-.62),(.36,-.72),(.30,-.34),(.62,-.52),(.68,-.34),(.98,-.30),(.80,-.06),(.92,.06),(.44,.40),(.50,.56),(.06,.50),(.05,1.0)];out.append(T(H+[(-a,b) for a,b in H[::-1]]))
    return out
def bascom2():# the hall with what the photographs show: seams in the roof, scrollwork in the gable, great cloths between the columns, no flag in the model (the app lets it fly)
    src=_i.getsource(__import__('places3').bascom);a=src.index("    s.MT.tube((0,0,24),(0,0,36.5)");b=src.index("    for q in(-56,-44");src=src[:a]+src[b:];src=src.replace("s.SM.ball(0,-17.6,19.3,.72,'#8fb0c4',16,10,.72)","None");g=dict(globals());exec(src,g);s=g['bascom']();T_='#f8f5ec';SR='#8b978f'
    s.MT.tube((0,0,24),(0,0,36.0),.15,.07,'#e9e9e6',8);s.GO.ball(0,0,36.1,.26,'#f0bb35',10,8)
    [s.V.tube((x,-10.5,20.88),(x*.42 if abs(x)>9 else x,-.1,25.02),.05,.05,'#7d8a83' if not S.snow else '#ffffff',4) for x in np.linspace(-19.8,19.8,57)]
    # the gable: an oval window in a carved wreath, scrolls on both sides
    P=[(math.cos(t)*1.05,19.35+math.sin(t)*.68) for t in np.linspace(0,6.283,29)];s.GL.add([(x,-17.98,z) for x,z in P[:-1]],[tuple(range(28))],'#46606e');[s.V.tube((P[i][0],-18.0,P[i][1]),(P[i+1][0],-18.0,P[i+1][1]),.13,.13,T_,6) for i in range(28)];s.V.box(0,-18.0,18.66,.05,.05,1.4,T_);s.V.box(0,-18.0,19.32,2.0,.05,.05,T_)
    for q in(-1,1):
        for x0,z0,k in((q*2.0,18.75,1.),(q*3.9,18.35,.8),(q*5.6,18.05,.6)):
            A=[(x0+q*math.cos(t*2.6)*.75*k*(1-t*.62)+q*.55*k,z0+math.sin(t*2.6)*.52*k*(1-t*.62)+.25*k) for t in np.linspace(0,1.9,18)];[s.V.tube((A[i][0],-17.95,A[i][1]),(A[i+1][0],-17.95,A[i+1][1]),.085*k,.085*k,T_,5) for i in range(17)];s.V.ball(A[-1][0],-17.98,A[-1][1],.16*k,T_,8,6)
    # flutes and leaves on the columns
    for u in(-9.9,-7.7,-3.1,3.1,7.7,9.9):
        for i in range(12):a=math.pi+i*math.pi/11;s.V.tube((u+math.cos(a)*.50,-16.2+math.sin(a)*.50,7.4),(u+math.cos(a)*.45,-16.2+math.sin(a)*.45,13.6),.028,.026,'#dcd7ca',4)
        for q in(-1,1):s.V.lathe(u+q*.52,-16.72,14.52,[(.01,-.17),(.17,0),(.01,.17)],10,T_)
    # keystones, sills and doors of the arcade
    for u in(-6.6,0,6.6):s.V.box(u,-17.35,4.35,.7,.4,1.1,'#ecd9ae');[s.MT.cyl(u+e*.55,-17.0,.3,.03,3.0,'#2b2f30',5) for e in(-1,0,1)]
    # three cloths behind the columns
    RED='#b81f26';B=Site('banner')
    for i,u in enumerate((-5.4,0,5.4)):
        w=4.1;h=7.3;asp=w/h;art=[([(.05,.028),(.95,.028),(.95,.040),(.05,.040)],'#fbf7ee'),([(.05,.960),(.95,.960),(.95,.972),(.05,.972)],'#fbf7ee')]+motif(.5,.40,.20,asp);cloth(B.FL,u,-15.2,14.5,w,h,RED,.10,i*1.7,14,20,art)
    s.banner_=B;[s.lamp(u,-23.5,2.2,1500,'#ffe6bd',.9) for u in(-9,-3,3,9)];[s.lamp(u,-12.4,8.5,360,'#ffe9c4',.7) for u in(-7.6,-2.6,2.6,7.6)];return s
def bascom_front():
    GC['winter']='#a3a068';start(S.q,S.sc,7.4,140,pu=850,f=1900.);r=random.Random(7);by=226;WY=87.;ly=196.;hb=15.2;side=lambda x:.55+.45*math.exp(-(x/105)**2)
    fn=lambda x,y:1.2 if y<WY else (3.55+.7*sm((y-WY)/8)+(hb-4.25)*sm((y-100)/92)**.92*side(x))
    ground(fn,21,900);hills(1500,.6);z=1.2;hall=bascom2();hz=fn(0,by-20)-.5;hall.put(0,by,hz);hall.banner_.put(0,by,hz,name='banner');pos('flag',0,by,hz+35.6,1.);S.pole=(0,by,hz)
    l=lincoln();gz=fn(0,ly);l.put(0,ly,gz+.5,0,.86)
    # the terrace of the statue: steps, stone seats, clipped hedges
    T=Site('lincoln')
    for i in range(5):T.V.box(0,ly-5.4+i*.45,gz-1.0+i*.32,13-(i*.5),7-i*.4,.34,'#ffffff' if S.snow and i%2 else('#e6dcc6' if i%2 else '#cfc3aa'))
    [(T.V.box(q*8.6,ly-2.4,gz-.6,4.4,1.0,1.4,'#e3dac6'),T.V.box(q*8.6,ly-2.4,gz+.78,4.8,1.3,.16,rf('#f1e9d6'))) for q in(-1,1)];T.put();[plant('box',q*(11.6+i*.95),ly-1.4,1.25) for q in(-1,1) for i in range(9)]
    # South Hall and North Hall between the trees, one on each side of the green
    for q in(-1,1):
        s=Site();W='#c2a06b';x,y=q*61,172;bx(s.T,0,0,0,26,13,1.4,'#b08d5a');bx(s.T,0,0,1.4,25.4,12.4,12.8,W,0,(3.17,3.2,.36,.58),20+q);s.V.box(0,0,14.1,26.6,13.6,.6,'#d9c090');dentil(s.V,0,0,13.7,25.6,12.6,'#d9c090',.8,.4);hip(s,0,0,14.7,25.4,12.4,3.4,'#7b7f80');[(bx(s.B,e*8,1,16.0,1.6,1.4,3.6,'#b08d5a'),s.V.box(e*8,1,19.5,2.0,1.8,.3,'#d9c090')) for e in(-1,1)];[[s.V.box(e*12.6,-6.3,1.4+k*.62,1.0 if k%2 else .7,.4,.55,'#d3b987') for k in range(20)] for e in(-1,1)];archp(s.GL,0,-6.26,1.2,1.6,2.4,'#4a3426');archring(s.V,0,-6.24,1.2,1.6,2.4,.35,.3,'#e3d2ae');steps(s.V,0,-6.4,0,3.4,6,.4,.2);s.lamp(0,-11,1.5,700,'#ffe2b4',1);s.put(x,y,fn(x,y-6)-.5,q*-.62,.92,name='southhall' if q<0 else 'northhall')
    # the wall of limestone at the foot of the green, and the broad stairs
    s=Site('hillstairs');r=random.Random(4);SW=11.4;x=-60.
    while x<60:
        w=r.uniform(1.3,2.3)
        for q in range(4):
            xx=x+(q%2)*.6
            if abs(xx+w/2)>SW/2+.9+w/2-.3:s.V.box(xx+w/2,WY+r.uniform(-.05,.05),1.1+q*.62,w-.06,1.0,.58,r.choice(('#cdbf9f','#c1b290','#d8ccae','#b9a986','#c9b793')))
        if abs(x+w/2)>SW/2+w/2+.4:s.V.box(x+w/2,WY,3.58,w-.03,1.35,.24,'#ffffff' if S.snow else '#e4dac0')
        x+=w
    stairs(s.V,0,WY-3.6,1.2,SW,14,.32,.176,mt=s.MT)
    for q in(-1,1):x=q*(SW/2+1.3);s.V.box(x,WY,1.1,1.8,1.8,2.75,'#d3c6a6');s.V.box(x,WY,3.80,2.1,2.1,.22,rf('#ece2c9'));lantern(s,x,WY,4.0,1.0,460,1.7)
    s.put()
    # two walks climb the sides of the green, with flights of stairs where it is steep
    def sd(y):return 8.5+(y-90)*.150
    path([(0,WY+.9),(0,WY+4.6)],12.5,'#e6d8bd',kerb=False)
    for q in(-1,1):
        path([(q*1.5,WY+3.0),(q*7.2,WY+4.4),(q*sd(94),94),(q*sd(120),120),(q*sd(150),150),(q*sd(178),178),(q*sd(196),196),(q*17.,206)],2.9,'#e6d8bd');st=Site('hillstairs')
        for d,n in((104,6),(118,8),(132,8),(147,8),(162,7),(177,5)):x=q*sd(d);g=fn(x,d);sl=(fn(x,d+3)-g)/3;run=max(.36,min(.9,.16/max(sl,.05)));stairs(st.V,x,d,g-.05,3.1,n,run,.165,mt=st.MT)
        st.put();s=Site('lamp');[lantern(s,q*(sd(d)+2.6),d,fn(q*(sd(d)+2.6),d),3.0,360,1.35) for d in(96,112,127,142,157,172,188)];s.put()
    # red cloths on white poles before the hall
    s=Site('banner')
    for q in(-1,1):
        for x in(15.5,23.5,33,45):y=by-21.5;g=fn(q*x,y);s.MT.tube((q*x,y,g),(q*x,y,g+6.4),.08,.06,'#e4e6e4',7);s.MT.tube((q*x,y,g+6.1),(q*x+1.9,y,g+6.1),.045,.045,'#e4e6e4',5);cloth(s.FL,q*x+1.0,y,g+6.0,1.55,3.7,'#b81f26',.12,x,8,12,motif(.5,.36,.20,1.55/3.7))
    s.put()
    # Park Street with its crossing, and the end of Library Mall in brick with pale bands
    road(64.4,79.0,wet=WET);kerb(64.25,-60,60,z);kerb(79.2,-60,60,z);zebra(0,7.4,65.0,78.6);strip(-60,60,60.4,64.1,'#d8d0bf',lift=.05,mat='PV',n=8);strip(-60,60,79.4,83.2,'#d8d0bf',lift=.05,mat='PV',n=4);strip(-60,60,21.2,60.4,'#b27a62',lift=.04,mat='PB',n=40,m=2)
    for y in np.arange(22.8,60,5.2):strip(-60,60,y,y+.5,'#ded4c0',lift=.055,mat='PV',n=2)
    for q in(-1,1):strip(q*3.3-.26,q*3.3+.26,21.2,60.4,'#ded4c0',lift=.06,mat='PV',n=24)
    s=Site('street');ST='#d3c8b2';r=random.Random(9)
    for q in(-1,1):
        for y0,y1 in((29.5,41.5),(46.2,58.4)):
            x0,x1=4.3,13.6
            for cx,cy,w,d in((q*(x0+x1)/2,y0,x1-x0,.5),(q*(x0+x1)/2,y1,x1-x0,.5),(q*x0,(y0+y1)/2,.5,y1-y0-.5),(q*x1,(y0+y1)/2,.5,y1-y0-.5)):lo=d<w;s.V.box(cx,cy,z,w+(.5 if lo else 0),d,.46,ST);s.V.box(cx,cy,z+.46,w+(.64 if lo else .14),d+(.14 if lo else -.14),.09,'#ffffff' if S.snow else '#e6dcc7')
            b=Bag();b.box(q*(x0+x1)/2,(y0+y1)/2,z,x1-x0-.4,y1-y0-.4,.42,GC[S.q]);tag('lawn');b.obj('bedlawn',S.M['GR'])
            for i in range(330):
                e=i%4;x=q*(x0+.5+r.random()**1.4*1.7) if e else q*r.uniform(x0+.5,x1-.5);y=r.uniform(y0+.5,y1-.5) if e else y0+.42+r.random()*.9;plant('flower' if not S.bare else 'grass',x,y,r.uniform(.40,.70),z+.40,i=(0,3)[i%2] if S.q=='summer' else None)
            for i in range(70):plant('reed' if i%3==0 else 'grass',q*(x0+2.4+r.random()*1.4),r.uniform(y0+.8,y1-.6),r.uniform(.55,1.0),z+.40)
            for i in range(170):plant('grass',q*r.uniform(x0+2.6,x1-.5),r.uniform(y0+1.2,y1-.5),r.uniform(.16,.30),z+.42)
            for i in range(5):plant('box',q*(x0+4.6+i*.95),y0+1.3,.95,z+.40)
    s.put();s=Site('lamp');b2=Site('banner')
    for q in(-1,1):
        for y,k in((31.6,1.),(43.9,1.),(59.4,1.)):
            lantern(s,q*3.95,y,z,3.35,400,1.12)
            if y<50:x=q*3.95;s.MT.tube((x,y,z+3.02),(x+q*.86,y,z+3.02),.022,.022,'#1d2224',6);s.MT.tube((x,y,z+1.52),(x+q*.86,y,z+1.52),.022,.022,'#1d2224',6);s.MT.ball(x+q*.88,y,z+3.02,.04,'#1d2224',6,5);cloth(b2.FL,x+q*.47,y,z+2.99,.70,1.44,'#b81f26',.035,q+y,10,16,[([(.07,.03),(.93,.03),(.93,.045),(.07,.045)],'#fbf7ee'),([(.07,.955),(.93,.955),(.93,.97),(.07,.97)],'#fbf7ee')]+motif(.5,.40,.18,.70/1.44));text(b2.V,'1848',x+q*.47,y-.045,z+1.72,.20,'#fbf7ee',serif=True,thick=.012)
    s.put();b2.put();s=Site('bench');[bench(s,q*3.75,y,z+.04,-q*math.pi/2,'#7f5236') for q in(-1,1) for y in(37.5,52.0)];s.put()
    bk=Site('bike');[bike(bk,6+i*.7,62.0,z+.05,COAT[(i*3+1)%8],math.pi/2+.1) for i in range(6)];bk.put()
    # trees: tall old elms along both sides of the green, finer ones close by that reach into the picture
    ok=lambda x,y:abs(x)>sd(y)+6.5 and not(abs(abs(x)-61)<17 and 152<y<186)
    R_=random.Random(21)
    for q in(-1,1):
        for y,o,h in((95,17,13.5),(104,27,15.5),(113,14,13),(121,30,17),(131,16,15),(140,33,18),(151,17,15.5),(160,36,18),(170,20,15),(181,38,18),(190,24,14.5),(200,42,17)):plant('elm',q*(sd(y)+o*.62+3.5+R_.uniform(-1,1)),y+R_.uniform(-2,2),h*R_.uniform(.92,1.08))
        for y in range(96,215,9):plant('elm',q*(sd(y)+46+R_.uniform(-6,14)),y,R_.uniform(14,19))
        plant('elmn',q*11.4,52.4,12.6,z+.4,i=0 if q<0 else 1,rot=1.3 if q<0 else 4.4);plant('elmn',q*9.2,36.0,10.5,z+.4,i=1 if q<0 else 2)
    sprinkle('elm',36,-80,1580,262,330,15,20,seed=24)
    for q in(-25,-18.6,18.6,25):plant('fir',q,by-19,4.4)
    for q in(-1,1):
        for i in range(14):plant('box',q*(12.6+i*1.3),by-19.8,1.4)
        for i in range(12):plant('bush',q*(33+i*2.6),by-11,2.0)
    for i in range(60):
        x=-40+i*1.36
        if abs(x)>SW/2+2.4:plant('bush' if i%3 else 'reed',x,WY+1.5,.8+.3*(i%2))
    s=Site();[bench(s,x,84.4,1.2,0) for x in(-24,-14.5,14.5,24)];s.put(name='bench')
    near(WY);turf(lambda x,d:d>WY+1.2,2.0,1.1);litter(2600,-16,16,30,62,seed=3,k=.10);litter(3200,-34,34,88,170,ok=lambda x,y:abs(x)>3,seed=5,k=.15)
    # in spring a ribbon of tulips on both sides of the green, in snow the tracks of sleds
    if S.q in('spring','summer'):[plant('flower',q*(sd(y)-3.0-r.random()*1.0),y,r.uniform(.7,1.0),i=(0,3)[int(r.random()*2)] if S.q=='summer' else None) for q in(-1,1) for y in np.linspace(93,176,230)]
    if S.snow:
        b=Bag()
        for i in range(16):
            x0=r.uniform(-8,8);dx=r.uniform(-.05,.05);a,c=r.uniform(100,130),r.uniform(150,188)
            for o in(-.32,.32):Y=np.linspace(a,c,20);V=[(x0+dx*(y-a)+o+e+.25*math.sin(y*.13+i),y,fn(x0,y)+.045) for y in Y for e in(-.07,.07)];b.add(V,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(19)],'#c6d4e6')
        tag('lawn');b.obj('sleds',S.M['V'])
FRONT['bascom']=bascom_front
# ---------- Tenney Park: the lagoon under the steel arches, the pavilion with its fire ----------
def lit(name,c='#ffc877',es=1.25,base='#5a7480'):# glass with a lit room behind it
    if name in MATS:return MATS[name]
    m,N,L,b,M=nodes(name);b.inputs['Base Color'].default_value=lin(base);b.inputs['Roughness'].default_value=.08;b.inputs['Specular IOR Level'].default_value=.6;geo=N.new('ShaderNodeNewGeometry');sx=N.new('ShaderNodeSeparateXYZ');L.new(geo.outputs['Position'],sx.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.55;n.inputs['Detail'].default_value=2;L.new(geo.outputs['Position'],n.inputs['Vector']);r=N.new('ShaderNodeMapRange');L.new(n.outputs[0],r.inputs['Value']);[setattr(r.inputs[k],'default_value',v) for k,v in(('From Min',.3),('From Max',.7),('To Min',es*.62),('To Max',es*1.25))];b.inputs['Emission Color'].default_value=lin(c);L.new(r.outputs[0],b.inputs['Emission Strength']);MATS[name]=m;return m
def archbridge(cx,cy,rot,z0=1.35,rise=1.15,L_=31.,span=25.4,crown=8.7):# two ribs of dark steel that lean towards each other, a deck hung from them on rods, rails of upright bars
    s=Site('stonebridge');C1='#4a3b33';C2='#5d4c41';D='#8a7a68';top=lambda x:z0+rise*(1-(2*x/L_)**2);hw=1.55;n=62;q,k=math.cos(rot),math.sin(rot);W=lambda a,b:(cx+a*q-b*k,cy+a*k+b*q)
    P=lambda a,b,z:(*W(a,b),z)
    for i in range(n):
        a,b=-L_/2+i*L_/n,-L_/2+(i+1)*L_/n;s.V.add([P(a,-hw,top(a)),P(b,-hw,top(b)),P(b,hw,top(b)),P(a,hw,top(a))],[(0,1,2,3)],'#ffffff' if S.snow else D if i%2 else '#94836f')
        for e in(-1,1):s.V.add([P(a,e*hw,top(a)-.42),P(b,e*hw,top(b)-.42),P(b,e*hw,top(b)+.05),P(a,e*hw,top(a)+.05),P(a,e*(hw+.16),top(a)-.42),P(b,e*(hw+.16),top(b)-.42),P(b,e*(hw+.16),top(b)+.05),P(a,e*(hw+.16),top(a)+.05)],[(4,5,6,7),(3,2,6,7),(0,1,5,4)],C2);s.MT.tube(P(a,e*hw,top(a)+1.12),P(b,e*hw,top(b)+1.12),.050,.050,C1,6);s.MT.tube(P(a,e*hw,top(a)+.16),P(b,e*hw,top(b)+.16),.028,.028,C1,5);S.snow and s.V.tube(P(a,e*hw,top(a)+1.18),P(b,e*hw,top(b)+1.18),.045,.045,'#ffffff',5)
    m=int(L_/.17)
    for i in range(m):
        a=-L_/2+(i+.5)*L_/m
        for e in(-1,1):s.MT.tube(P(a,e*hw,top(a)+.16),P(a,e*hw,top(a)+1.12),.055 if i%12==0 else .015,.055 if i%12==0 else .015,C1,6 if i%12==0 else 4)
    def rib(t,e):x=-span/2+span*t;z=-.35+(crown+.35)*(1-(2*t-1)**2)**.86;w=2.5-1.35*(max(0,z)/crown);return x,e*w,z
    N_=60
    for e in(-1,1):
        for i in range(N_):
            A=rib(i/N_,e);B=rib((i+1)/N_,e);dx,dz=B[0]-A[0],B[2]-A[2];l=math.hypot(dx,dz);nx,nz=-dz/l*.23,dx/l*.23;V=[P(A[0]+o*nx,A[1]+w_,A[2]+o*nz) for o,w_ in((-1,-.17),(-1,.17),(1,.17),(1,-.17))]+[P(B[0]+o*nx,B[1]+w_,B[2]+o*nz) for o,w_ in((-1,-.17),(-1,.17),(1,.17),(1,-.17))];s.V.add(V,[(0,1,5,4),(1,2,6,5),(3,0,4,7)],C1);s.V.add(V,[(2,3,7,6)],'#ffffff' if S.snow and dz/l<.80 and dz/l>-.80 else C2)
        for i in range(1,24):
            t=i/24;x,y,z=rib(t,e)
            if z>top(x)+1.3:s.MT.tube(P(x,y,z-.2),P(x,e*(hw+.08),top(x)),.020,.020,'#6a5a4e',5)
        for t in(0,1):x,y,z=rib(t,e);s.V.box(*W(x,y),-.55,1.7,1.5,1.0,'#cfc6b4',rot);S.snow and s.V.box(*W(x,y),.45,1.75,1.55,.12,'#ffffff',rot)
    for t in(.36,.44,.5,.56,.64):A=rib(t,-1);B=rib(t,1);s.MT.tube(P(*A),P(*B),.09,.09,C1,7)
    s.put();s=Site('lamp')
    for i in range(9):# small lights along the deck
        a=-L_/2+1.6+i*(L_-3.2)/8;x,y=W(a,-hw+.05);s.BU.ball(x,y-.06,top(a)+.98,.055,'#fff1d2',8,6);s.lamp(x,y-.35,top(a)+.8,36,'#ffcf94',.15)
    s.put();return top
def pavilion(cx,cy,g,rot=0.):# the park's warming house: piers of pale limestone, tall glass between them, a broad low roof, a chimney for the fire
    s=Site('shelter');ST='#d2c3a0';WL_='#b9a65c';RF='#6f7a68';EV='#4d4438';w,d,h=19.,11.,3.5;q,k=math.cos(rot),math.sin(rot);gl=Bag();W=lambda a,b:(cx+a*q-b*k,cy+a*k+b*q)
    s.V.box(0,-1.2,-.5,w+5.5,d+6,.62,'#ffffff' if S.snow else '#d8cfbc');bx(s.T,0,.6,0,w,d-1.2,1.0,ST);s.V.box(0,.6,1.0,w-.1,d-1.4,h-1.0,WL_)
    n=7
    for i in range(n+1):# piers of rough blocks that carry the eaves
        a=-w/2+i*w/n;r=random.Random(i)
        for y in(-d/2-1.5,):
            for j in range(8):s.V.box(a+r.uniform(-.02,.02),y,j*.435,.86-.02*j,.86-.02*j,.42,r.choice(('#d9caa6','#cbbb95','#e1d4b4','#c3b28b')))
        s.V.box(a,-d/2-1.5,h-.02,1.0,1.0,.16,'#e6dcc4')
        if i<n:
            u=a+w/n/2;z0,z1=.18,h-.35;p=w/n-.75
            gl.add([(*W(u-p/2,-d/2+.58),g+z0),(*W(u+p/2,-d/2+.58),g+z0),(*W(u+p/2,-d/2+.58),g+z1),(*W(u-p/2,-d/2+.58),g+z1)],[(0,1,2,3)],'#ffffff')
            for e in(-.5,-.17,.17,.5):s.V.box(u+e*p,-d/2+.50,z0,.07,.09,z1-z0,EV)
            for zz in(z0,z0+.95,z1-.62,z1):s.V.box(u,-d/2+.50,zz-.03,p,.09,.07,EV)
    for e in(-1,1):# the sides
        for i in range(3):b=-d/2+2.2+i*3.0;x0=e*(w/2+.02);gl.add([(*W(x0,b-1),g+1.1),(*W(x0,b+1),g+1.1),(*W(x0,b+1),g+h-.4),(*W(x0,b-1),g+h-.4)],[(0,1,2,3)],'#ffffff')
    s.V.box(0,-.6,h+.08,w+3.4,d+4.6,.30,EV);[s.V.box(-w/2-1.4+i*.62,-.6,h-.06,.10,d+4.2,.18,'#7a6852') for i in range(int((w+2.8)/.62)+1)];s.R.prism(0,-.6,h+.36,w+4.0,d+5.2,2.5,rf(RF),0,(d+5.2)/2)
    # the raised middle with its band of windows, and the smaller hall behind
    s.V.box(1.2,.4,h+1.3,8.2,5.0,2.05,WL_);s.V.box(1.2,.4,h+3.3,9.8,6.6,.24,EV);s.R.prism(1.2,.4,h+3.52,10.4,7.2,1.65,rf(RF),0,3.6)
    for i in range(6):u=1.2-3.35+i*1.34;gl.add([(*W(u-.52,-2.13),g+h+2.35),(*W(u+.52,-2.13),g+h+2.35),(*W(u+.52,-2.13),g+h+3.15),(*W(u-.52,-2.13),g+h+3.15)],[(0,1,2,3)],'#ffffff');s.V.box(u+.67,-2.12,h+2.3,.14,.1,.9,EV)
    r=random.Random(7)
    for j in range(17):s.V.box(-5.4+r.uniform(-.03,.03),1.4,h-.4+j*.40,1.5,1.2,.385,r.choice(('#d9caa6','#cbbb95','#e1d4b4','#c3b28b')))
    s.V.box(-5.4,1.4,h+6.4,1.8,1.5,.22,rf('#e6dcc4'));[s.lamp(-w/2+(i+.5)*w/n,-d/2-.6,h-.5,130,'#ffcf94',.35) for i in range(n)];[s.lamp(a,-d/2-3.4,1.6,190,'#ffbf74',.5) for a in(-6,0,6)];s.put(cx,cy,g,rot);tag('shelter');o=gl.obj('paneslit',lit('paneslit'));o.lightgroup='lamp';x,y=W(-5.4,1.4);pos('smoke',x,y,g+h+6.7,1.);x,y=W(-5.4+2.714*1.0,-d/2+.5);pos('fire',*W(-w/2+1.5*w/n,-d/2+.5),g+1.0,.9)
def house(s,x,y,z,w,d,h,c,rc,rot=0,seed=1):# a small gabled home far off, some of its windows lit
    bx(s.P,x,y,z,w,d,h,c,rot,(2.6,2.9,.36,.50),seed);q,k=math.cos(rot),math.sin(rot);R=lambda a,b,zz:(x+a*q-b*k,y+a*k+b*q,z+zz);o=.5;H=w*.42;s.R.add([R(-w/2-o,-d/2-o,h-.25),R(0,-d/2-o,h+H),R(0,d/2+o,h+H),R(-w/2-o,d/2+o,h-.25),R(w/2+o,-d/2-o,h-.25),R(w/2+o,d/2+o,h-.25)],[(0,1,2,3),(1,4,5,2)],rf(rc));s.V.add([R(-w/2,-d/2,h),R(w/2,-d/2,h),R(0,-d/2,h+H*.94)],[(0,1,2)],c);s.V.box(x+w*.2,y,z+h+H*.4,.8,.8,H*.9,'#8a5a48')
def tenney_front():
    GC['winter']='#a3a068';start(S.q,S.sc,3.9,42.25,pu=880,f=1300.);r=random.Random(4);wz=-.12;RA=2.2;BX,BY,RT=-3.7,50.,.13
    def fn(x,y):
        if y<32:return bank(x,y)
        n=1.1*math.sin(x*.31+1)+.6*math.sin(x*.83);dx=x-BX-.13*(y-BY);a=abs(dx);hw=9.6+(13*sm((y-57)/12) if dx<0 else -7.5*sm((y-55)/7));ch=1-sm((a-hw)/3.4);ch*=1-sm((y-86-n)/5);land=sm((y-44.6-n-1.6*sm((x-6)/8))/3.0)*(1-ch);return -.75+land*(1.75+.55*sm((y-60)/40)+.5*sm((abs(x-BX)-14)/12))+.10*math.sin(x*.37+y*.23)*land+1.2*sm((y-100)/60)
    ground(fn,5.2,560);hills(900,.9)
    if S.bare and not OPEN:
        m=water_mat('lagoon','#dfeaf3' if S.snow else '#b4ccd9','#ffffff',.30,.012,.8,.10 if not S.snow else .16)
    else:water_mat('lagoon','#1f3f38','#f2fbf6',.76,.045,.6,.015)
    sheet([(-90,9),(90,9),(130,104),(-130,104)],wz,'lagoon');archbridge(BX,BY,RT);pavilion(13.4,73.,fn(14,66)+.1,-.10)
    P='#cfc7b6' if not S.snow else '#ffffff';path([(BX+15.2,BY+2.1),(BX+17.5,BY+3.4),(13.2,57),(13.0,63.5)],2.4,P);path([(BX-15.2,BY-2.0),(BX-19,BY-1.4),(-31,BY+6),(-36,80)],2.4,P);path([(13,63),(24,61),(40,63)],2.4,P)
    s=Site('lamp')
    for x,y in((10.6,52.4),(-24.4,49.6),(21.5,58.4),(30,59.6),(-31.5,60),(4.9,66),(-14,90.5),(-2,92.5)):lampost(s,x,y,fn(x,y),3.7,'#2b3134',420)
    s.put()
    # homes across the park, with a lamp in the window
    s=Site('town')
    for i,(x,y,w,h,c,rc) in enumerate(((-47,142,8,5.6,'#e8dcc4','#6d5d55'),(-34,150,9,6.2,'#a8563f','#5a5552'),(-19,146,8,5.8,'#c7d0c4','#5f6a6a'),(-5,152,9,6,'#d9b98f','#6d5d55'),(8,148,8,6,'#efe9dc','#56605f'),(52,140,9,6,'#b9704f','#5a5552'),(66,144,8,5.6,'#e3dac6','#6d5d55'))):house(s,x,y,fn(x,y)-.1,w,9,h,c,rc,r.uniform(-.2,.2),i+3)
    s.put()
    # near us: a bench under the old tree, a lantern, the bank with its reeds
    s=Site('bench');bench(s,-2.35,14.3,S.gf(-2.35,14.3),math.pi+.16,'#8a5a3a');s.put()
    st=Site('lamp');x,y=-1.0,14.5;st.MT.lathe(x,y,S.gf(x,y)+.02,[(.12,0),(.12,.05),(.10,.06),(.10,.30),(.135,.32),(.02,.43)],12,'#2f3537');st.MT.tube((x-.10,y,S.gf(x,y)+.36),(x,y,S.gf(x,y)+.56),.008,.008,'#2f3537',5);st.MT.tube((x+.10,y,S.gf(x,y)+.36),(x,y,S.gf(x,y)+.56),.008,.008,'#2f3537',5);st.BU.ball(x,y,S.gf(x,y)+.19,.08,'#fff1d2',9,7);st.lamp(x,y-.3,S.gf(x,y)+.38,34,'#ffb765',.08);pos('candle',x,y,S.gf(x,y)+.2,.10);st.put()
    if not S.bare:s=Site('boat');canoe2(s,2.9,16.2,S.gf(2.9,16.2)+.02,'#b8322a',.35);canoe2(s,3.8,15.0,S.gf(3.8,15.0)+.02,'#2f6f5c',.28);s.put()
    pads([(x_,ys_(x_)+2.4+abs(r.gauss(0,1.3))) for x_ in [r.uniform(-6.5,-1.2) for _ in range(44)]]+[(r.uniform(3.4,7.5),ys_(4)+3+abs(r.gauss(0,1.5))) for _ in range(28)]+[(r.uniform(-17,-9),r.uniform(36,42)) for _ in range(40)],wz,4)
    for i in range(120):
        x=r.uniform(-9,9);y=ys_(x)+r.uniform(-.7,.5)
        if math.sin(x*1.15+.4)>.05:plant('reed',x,y,r.uniform(.7,1.35),max(wz-.05,S.gf(x,y)-.05))
    for i in range(150):
        x=r.uniform(-34,34);y=44.4+1.1*math.sin(x*.31+1)+.6*math.sin(x*.83)+1.6*sm((x-6)/8)+r.uniform(-.2,.9)
        if abs(x-BX)>11.5 and math.sin(x*.7)>-.35 and fn(x,y)>-.3:plant('reed',x,y,r.uniform(.8,1.6),max(wz-.05,fn(x,y)-.05))
    for i in range(460):
        y=r.uniform(8.6,18.2);x=r.uniform(-.5,.5)*y*1.05
        if S.gf(x,y)>-.02:plant('grass',x,y,r.uniform(.14,.34))
    for i in range(150 if not S.bare else 0):
        y=r.uniform(9.2,16.8);x=r.uniform(-.5,.5)*y*1.05
        if S.gf(x,y)>.1 and math.sin(x*1.4+y*.9+2)>.15:plant('flower',x,y,r.uniform(.35,.6),i=(3,1)[i%2] if S.q=='summer' else None)
    near(8.4);turf(lambda x,d:S.gf(x,d)>0,2.1,.9);litter(900,-7,7,9,18,ok=lambda x,y:S.gf(x,y)>.05,seed=2,k=.07)
    # the old trees that lean over the water close by, willows at the water, the wood behind
    plant('oldtree',*((-5.2,16.2,8.0) if S.bare else (-9.1,16.4,8.1)),i=0,rot=RA,wide=1.22);plant('oldtree',7.6 if S.bare else 9.7,16.4,7.6,i=1,rot=3.6,wide=1.15)
    plant('willow',-24.5,46.6,10.5);plant('willow',20.8,50.6,9.0);plant('willow',-33,62,12)
    ok=lambda x,d:fn(x,d)>.6 and not(1<x<30 and d<86) and math.hypot(x-BX,d-BY)>17
    for x,y,h in((-28,52,13),(27,54,12),(-36,56,14),(32,66,13),(-26,96,13),(-12,98,14),(1,97,12.5),(37,80,14),(29,88,15),(12,92,15)):plant('elm',x,y,h)
    sprinkle('elm',30,-60,1560,98,136,12,17,ok=ok,seed=31);sprinkle('fir',9,-60,1560,92,130,9,14,ok=ok,seed=32);sprinkle('elm',26,-80,1580,160,210,14,19,seed=36);sprinkle('bloom',5,200,1500,92,104,4,7,ok=ok,seed=33);sprinkle('bush',40,-30,1530,47,70,.8,1.6,ok=ok,seed=34);sprinkle('grass',420,-30,1530,46,70,.22,.5,ok=ok,seed=36,pw=1.4);sprinkle('flower',90,-20,1520,46,60,.45,.85,ok=ok,seed=37)
    [plant('box',13.4-10.5+i*1.05,64.6,1.0) for i in range(5)];[plant('box',13.4+5+i*1.05,64.2,1.0) for i in range(5)]
    if S.bare and not OPEN:# the ice has been swept for skating
        b=Bag()
        for i in range(90):
            x,y=r.uniform(-12,12),r.uniform(21,43);R_=r.uniform(1.5,6);a0=r.random()*6.283;L_=r.uniform(.5,1.5);w=.020
            for j in range(12):t,u=a0+L_*j/12,a0+L_*(j+1)/12;b.add([(x+math.cos(t)*R_,y+math.sin(t)*R_*.8,wz+.012),(x+math.cos(u)*R_,y+math.sin(u)*R_*.8,wz+.012),(x+math.cos(u)*(R_+w),y+math.sin(u)*(R_+w)*.8,wz+.012),(x+math.cos(t)*(R_+w),y+math.sin(t)*(R_+w)*.8,wz+.012)],[(0,1,2,3)],'#ffffff')
        tag('pond');b.obj('marks',S.M['V'])
        if S.snow:# what the shovels pushed aside
            b=Bag()
            for i in range(70):x=r.uniform(-20,20);y=43.2+1.1*math.sin(x*.31+1)+1.6*sm((x-6)/8)+r.uniform(-.3,.3);abs(x-BX)>9 and b.ball(x,y,wz,r.uniform(.4,.9),'#ffffff',10,6,.55,.2,r)
            tag('lawn');b.obj('drifts',S.M['GR'],True)
        # posts for the strings of light (the app hangs them, so that the wind can have them), and their glow on the ice
        st=Site('lamp');Pp=[(-7.6,24.0),(-10.6,41.5),(8.6,24.4),(12.6,42.6)];[(st.MT.tube((x,y,-.2),(x,y,4.5),.05,.04,'#3a3f42',8),S.snow and st.V.ball(x,y,4.52,.09,'#ffffff',8,5,.6)) for x,y in Pp];[pos('post',x,y,4.45,.1) for x,y in Pp];[st.lamp(x,y,3.3,170,'#ffc983',.6) for x,y in((-4,25),(4,25),(-5,39),(5,39),(0,31))]
        bz=S.gf(-2.35,14.3)
        for q,(x,a) in enumerate(((-1.95,.2),(-1.68,-.15))):
            z=bz+.60;k=Bag();k.box(0,-.02,.05,.10,.27,.09,'#f7f5ef');k.box(0,.07,.13,.10,.11,.17,'#f7f5ef');k.box(0,-.02,.0,.012,.32,.045,'#aeb7bd');k.box(0,.07,.29,.11,.12,.025,'#c23a2c');[k.box(0,.005,.15+i*.04,.075,.02,.012,'#c23a2c') for i in range(3)];turn(k,st.V,x,14.12,z-.05,a+1.3)
        st.put()
FRONT['tenney']=tenney_front

# ---------- Observatory Hill, over Lake Mendota ----------
def observatory2():# the dome as the photographs show it: sheets of old copper, brown, slate and green, between raised seams; a pale ring below it; iron brackets under the balcony
    src=_i.getsource(__import__('places3').observatory);a=src.index("    n=24;P_=[(6.55");b=src.index("    q_=.42;SL=[]");src=src[:a]+"""    r_=random.Random(5);M_=('#4c4a4e','#554b47','#485452','#5f5148','#434649','#50605e','#544d4d','#495a58') if not S.snow else('#eef3f7','#e3ebf2','#f7fafd','#dfe8f0');G_=40;K_=11;n=24;P_=[(6.55*math.cos(t),6.5*math.sin(t)) for t in np.linspace(0,1.55,n)]
    for i in range(G_):
        a0,a1=2*math.pi*i/G_,2*math.pi*(i+1)/G_;o=(i%2)*.5
        for j in range(K_+1):
            t0,t1=max(0,(j-o)/K_)*1.55,min(1,(j+1-o)/K_)*1.55
            if t1<=t0:continue
            V=[(cx+math.cos(a)*6.55*math.cos(t),cy+math.sin(a)*6.55*math.cos(t),10.6+6.5*math.sin(t)) for t in(t0,(t0+t1)/2,t1) for a in(a0,(a0+a1)/2,a1)];s.V.add(V,[(0,1,4,3),(1,2,5,4),(3,4,7,6),(4,5,8,7)],r_.choice(M_) if not S.snow or t0>.18 else r_.choice(('#4c4a4e','#5b4c45','#475653')))
        for j in range(n-2):r0,h0=P_[j];r1,h1=P_[j+1];s.V.tube((cx+math.cos(a0)*r0*1.004,cy+math.sin(a0)*r0*1.004,10.6+h0),(cx+math.cos(a0)*r1*1.004,cy+math.sin(a0)*r1*1.004,10.6+h1),.045,.045,'#3a3739' if not S.snow else '#c3cfda',4)
    s.V.lathe(cx,cy,9.7,[(6.4,0),(7.05,.35),(7.15,.55),(7.15,.72),(6.8,.86),(6.6,.95)],56,'#c9bfa8' if not S.snow else '#ffffff')
    for i in range(26):a=2*math.pi*i/26;s.MT.tube((cx+math.cos(a)*7.4,cy+math.sin(a)*7.4,5.2),(cx+math.cos(a)*6.25,cy+math.sin(a)*6.25,4.1),.045,.045,'#2f2c2b',5)
    s.MT.lathe(cx,cy,16.95,[(.55,0),(.55,.18),(.12,.30),(.05,.55),(.10,.65),(.004,.80)],14,'#3f3a3c')
"""+src[b:];src=src.replace("return s","s.slit=SL;return s");g=dict(globals());exec(src,g);return g['observatory']()
def hill_front():
    GC['winter']='#a3a068';start(S.q,S.sc,5.6,68,pu=850);r=random.Random(8);ox,oy=-6.,150.;cx,cy=50.,214.
    fn=lambda x,y:1.2+1.5*sm((y-74)/9)+15.8*sm((y-86)/50)*(.16+.84*bump(x,ox,44))+(8.5+6.5*bump(x,cx,46))*sm((y-138)/62)*(1-bump(x,ox,36)*.75)+.32*math.sin(x*.07+y*.05)*sm((y-80)/20)
    land(fn,900,shore='none');hills(1500,.8);s=Site('shore');rr=random.Random(3);x=X(-70,68)
    while x<X(1570,68):# stones of every size along the water, grass between them
        big=rr.random()<.16;w=rr.uniform(.75,1.15) if big else rr.uniform(.22,.62);c=rr.choice(('#a8a095','#8f887e','#bdb5a8','#9a9084','#b8a894','#87817a'));y=68+rr.uniform(-.7,1.5);s.V.ball(x,y,-.10+.32*(y-67.3)*.45,w,c,10,7,rr.uniform(.5,.72),.30,rr)
        for j in range(3):s.V.ball(x+rr.uniform(-.7,.7),67.3+rr.uniform(-.3,1.7),-.08+rr.random()*.35,rr.uniform(.16,.42),rr.choice(('#a8a095','#8f887e','#bdb5a8','#9a9084')),8,6,.6,.3,rr)
        if S.snow and rr.random()<.9:s.V.ball(x,y+.1,-.10+.32*(y-67.3)*.45+w*.42,w*.86,'#ffffff',9,6,.42,.15,rr)
        x+=w*rr.uniform(.7,1.3)
    s.put();gz=fn(ox,oy-8)-.4;o=observatory2();RO,KO=.10,1.16;o.put(ox,oy,gz,RO,KO,name='observatory');c=carillon();c.put(cx,cy,fn(cx,cy-5)-.6,.12,1.14,name='carillon')
    for x,y,z in o.slit:a,b=x*math.cos(RO)-y*math.sin(RO),x*math.sin(RO)+y*math.cos(RO);pos('slit',ox+a*KO,oy+b*KO,gz+z*KO)
    # the hedge and the shrubs round its foot, as they are
    for i in range(26):a=-2.75+i*.085;x,y=ox+(-6.0+math.sin(a+1.6)*8.6)*KO,oy+(-1.5-math.cos(a+1.6)*8.6)*KO;plant('box',x,y,2.0,wide=1.25)
    for i in range(22):plant('bush',ox-24+i*2.2,oy-10.5+1.2*math.sin(i*1.7)-(4 if 7<i<13 else 0),1.5+.5*(i%3==0))
    # the lakeshore path, and one that winds up the hill between lanterns
    path([(X(-40,79),79.4),(X(300,79),79.8),(X(700,79),79.0),(X(1100,79),79.8),(X(1540,79),79.2)],2.6,'#dccba8')
    W_=[(X(1130,80),80.6),(33,88),(31,97),(20,104),(4,109),(-13,114),(-25,121),(-26,129),(-17,136),(0,139.0),(1.5,oy-9.5)];path(W_,2.4,'#e2d2b2');Q,_w=S.walks[-1];s=Site('lamp');L_=np.r_[0,np.cumsum(np.hypot(*np.diff(Q[:,:2],axis=0).T))]
    for i,d in enumerate(np.arange(5,L_[-1]-3,8.6)):
        j=int(np.searchsorted(L_,d));p=Q[j,:2];t=Q[min(j+1,len(Q)-1),:2]-Q[max(j-1,0),:2];t=t/(np.hypot(*t)+1e-6);x,y=p[0]-t[1]*1.9,p[1]+t[0]*1.9;lantern(s,x,y,fn(x,y),2.7,420,1.35)
    for u in(150,330,520,705,890,1075,1260,1440):x=X(u,81.4);lantern(s,x,81.4,fn(x,81.4),3.0,520,1.25)
    s.put();path([(33,88),(43,104),(47,130),(45,160),(48,190),(cx,cy-6)],2.0,'#e2d2b2');s=Site('bench');[bench(s,X(u,82.6),82.6,fn(X(u,82.6),82.6),0) for u in(430,800,985,1350)];s.put()
    s=Site('path')# the last steps up to the door
    s.put()
    # trees: willows and old elms that lean over the water on both sides, a wood on the shoulders of the hill
    V_=lambda x,d,h=0:not(abs(x-ox)<30 and 118<d<172) and not(X(610,d)<x<X(1080,d) and d<150) and not(abs(x-X(1200,d))<9*d/150 and d<206) and not onwalk(x,d,1.2)
    for u,d,h,k in((455,77.6,13.5,'willow'),(1345,77.8,13.0,'willow'),(330,83,16,'elmn'),(1470,82,15,'elmn'),(210,79,14,'willow'),(560,92,10.5,'elm'),(1265,95,10.0,'elm'),(20,82,15,'elm')):plant(k,X(u,d),d,h)
    sprinkle('elm',34,-60,600,90,190,12,17,ok=V_,seed=91);sprinkle('elm',30,1080,1560,96,196,11,16,ok=V_,seed=92);sprinkle('fir',16,-60,1560,100,205,10,16,ok=lambda x,d:V_(x,d) and(x<X(560,d) or x>X(1290,d)),seed=93);sprinkle('elm',44,-60,1560,218,300,14,19,ok=lambda x,d:abs(x-cx)>10,seed=94);sprinkle('bloom',7,100,1500,90,108,5,7.5,ok=V_,seed=95)
    [plant('fir',ox+q,oy+8,h) for q,h in((-34,13),(-29,11),(26,12),(31,14))];plant('elm',ox-27,oy+14,17);plant('elm',ox+22,oy+16,16);plant('elm',ox+3,oy+22,19);plant('elm',cx-12,cy-8,12);plant('elm',cx+12,cy-4,13)
    for u,d,h in((1012,106,8.6),(705,98,7.4),(1105,124,9.4)):plant('elm',X(u,d),d,h)
    for u,d in((742,97),(990,109),(1050,107),(1085,126)):plant('bush',X(u,d),d,1.6)
    # the slope: drifts of prairie flowers and tall grass along the walk and the shore
    for i in range(420):
        j=int(r.random()*len(Q));x,y=Q[j,0]+r.gauss(0,1)*2.2,Q[j,1]+r.gauss(0,1)*1.5
        if not onwalk(x,y,.35) and y<138 and math.sin(x*.35+y*.2)>-.3:plant('flower' if not S.bare else 'reed',x,y,r.uniform(.8,1.3),i=(1,3,1,4)[i%4] if S.q=='summer' else None)
    sprinkle('bush',56,-20,1520,69.6,72.6,.8,1.7,seed=96);sprinkle('reed',130,-20,1520,68.6,71.2,1.0,2.1,seed=97);sprinkle('grass',560,-20,1520,70,112,.30,.7,ok=lambda x,d:not onwalk(x,d,.3),seed=98,pw=1.5);sprinkle('flower',230,-20,1520,70.2,75.5,.8,1.4,seed=99)
    turf(lambda x,d:d>70.4,2.1,1.1);litter(2600,-40,40,72,130,seed=5,k=.12)
FRONT['hill']=hill_front;VIEW['hill']=(850,820)

# State Street and the Red Gym keep their pictures, but in winter their trees get real twigs, and State Street's strings of light are left to the app, which hangs them in the wind
_st=state_front;_mt3=make_trees;FINEBARE=False
def make_trees():
    _mt3()
    if FINEBARE and S.bare:S.T['oak']=elms;S.T['oakn']=nearelms
def state_front2():
    global FINEBARE,sbulbs;FINEBARE=True;keep=sbulbs
    def sbulbs(s,A,B_,n=16,sag=.6,r=.055):[pos('str',*q,r) for q in(A,B_)]
    _st();sbulbs=keep
_gy=gym_front
def gym_front2():
    global FINEBARE;FINEBARE=True;_gy()
FRONT['state']=state_front2;FRONT['gym']=gym_front2

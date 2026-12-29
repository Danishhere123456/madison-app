import sys;from places3 import *
sm=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t)));bump=lambda x,c,w:math.exp(-((x-c)/w)**2)
def late(ox,oy,oz,k=1):[plant(a,ox+x*k,oy+y*k,h*k,oz+z*k) for a,x,y,z,h in S.late]
def lamps_along(n,u0,u1,d,h=4.4,e=700):
    s=Site();[lampost(s,X(u0+(u1-u0)*i/(n-1),d),d,S.gf(X(u0+(u1-u0)*i/(n-1),d),d),h,'#2f3c3a',e) for i in range(n)];s.put(name='lamp')
def people(*a,**k):return
def bed(x0,y0,w,d,cols,n,h=(.55,.95),seed=1,edge=True):# a flower bed with a clipped edge; under snow only its shape is left
    r=random.Random(seed);g=S.gf
    if edge:
        for i in range(int(w/.62)):
            for q in(0,1):plant('box',x0-w/2+(i+.5)*.62,y0-d/2+q*d,.62,wide=.95)
        for i in range(int(d/.62)):
            for q in(-1,1):plant('box',x0+q*w/2,y0-d/2+(i+.5)*.62,.62,wide=.95)
    if S.bare:
        for i in range(n//3):x=x0+r.uniform(-.44,.44)*w;y=y0+r.uniform(-.4,.4)*d;plant('reed',x,y,r.uniform(.4,.8))
        return
    for i in range(n):x=x0+r.uniform(-.45,.45)*w;y=y0+r.uniform(-.40,.40)*d;c=cols[int((x-x0+w/2)/w*len(cols)*.999)];plant('flower',x,y,r.uniform(*h),i=c)
def tufts(n,seed=7,d1=1.5,h=.55):sprinkle('grass',n,-40,1540,S.sh*1.012,S.sh*d1,h*.6,h*1.2,seed=seed,pw=1.6)
# ---------- 2: Monona Terrace and the Capitol, over Lake Monona ----------
def terrace_scene():
    start(S.q,S.sc,10.5,216);fn=lambda x,y:1.4+13*sm((y-262)/60)*(.35+.65*bump(x,X(900,340),90));land(fn,1200,top=1.6,wallc=('#d9d4c6','#cfc9ba','#e0dbce'));hills(1300,.6)
    c=capitol();cx,cy=X(905,346),346;c.put(cx,cy,fn(cx,cy)-1,0,.93);t=terrace();tx,ty=X(905,224),224;t.put(tx,ty,1.2)
    # the grey state office building on the left, the hotel on the right, the city's blocks further off
    s=Site('stateoffice');x=X(560,316);bx(s.A,x,316,fn(x,316)-2,34,16,40,'#cfd2cf',0,(3.0,3.5,.42,.62),4);s.V.box(x,316,fn(x,316)+38,35,17,1,rf('#e4e5e0'));bx(s.A,x,318,fn(x,316)+38,22,12,7,'#cfd2cf',0,(3.0,3.5,.42,.62),5);s.put();s=Site('hotel');x=X(1255,322);bx(s.P,x,322,fn(x,322)-2,38,16,38,'#efe9dc',0,(3.4,3.3,.62,.46),6);s.V.box(x,322,fn(x,322)+36,39,17,1,rf('#ffffff'));bx(s.P,x+3,324,fn(x,322)+36,26,12,6,'#efe9dc',0,(3.4,3.3,.62,.46),7);s.put()
    town(300,-60,410,(11,24),3,('#c9b18a','#a9694f','#d9cfbd','#b9bfbf'));town(304,1400,1560,(14,28),5,('#8f5a48','#c9b18a','#d9cfbd'))
    ok=lambda x,d:abs(x-tx)>(68 if d<262 else 0);sprinkle('oak',34,-60,480,219,262,7,12,ok=ok,seed=1);sprinkle('oak',18,1320,1560,219,262,7,12,ok=ok,seed=2);sprinkle('oak',26,330,1480,276,300,8,13,seed=4);sprinkle('fir',7,-60,1560,222,262,8,13,ok=ok,seed=3)
    for q in(-1,1):plant('oak',tx+q*36.5,220.5,9.5);plant('bush',tx+q*41,219.5,2.2);plant('bush',tx+q*46,219.5,1.8);plant('oak',tx+q*58,219.6,5.5)
    turf(lambda x,d:abs(x-tx)>40 or d<221,1.5);lamps_along(13,-20,1520,217.6,5.2,1500);s=Site();[bench(s,X(u,217.5),217.5,1.6,0) for u in range(60,1500,120)];s.put(name='bench')
# ---------- 3: Bascom Hill ----------
def bascom_scene():
    start(S.q,S.sc,9,82);bx_,by=X(850,300),300;hx,hy=X(1330,258),258;WY=90.
    fn=lambda x,y:1.2 if y<WY else (3.7+.9*sm((y-WY)/10)+20.6*sm((y-122)/148)*(.45+.55*bump(x,bx_,110)))*(1-.30*sm((x-X(1130,y))/50));land(fn,900);hills(1500,.6)
    b=bascom();b.put(bx_,by,fn(bx_,by-20)-.6);l=lincoln();lx,ly=X(850,270),270;l.put(lx,ly,fn(lx,ly),0,.92)
    c=science();c.put(hx,hy,fn(hx,hy-10)-2.5,-.26,.74)
    # South Hall and North Hall, the two oldest, one on each side of the green near the top
    for q,u in((-1,470),(1,1118)):
        s=Site();W='#c2a06b';x,y=X(u,250),250;bx(s.T,0,0,0,26,13,1.4,'#b08d5a');bx(s.T,0,0,1.4,25.4,12.4,12.8,W,0,(3.17,3.2,.36,.58),20+q);s.V.box(0,0,14.1,26.6,13.6,.6,'#d9c090');dentil(s.V,0,0,13.7,25.6,12.6,'#d9c090',.8,.4);hip(s,0,0,14.7,25.4,12.4,3.4,'#7b7f80');[(bx(s.B,e*8,1,16.0,1.6,1.4,3.6,'#b08d5a'),s.V.box(e*8,1,19.5,2.0,1.8,.3,'#d9c090')) for e in(-1,1)];[[s.V.box(e*12.6,-6.3,1.4+k*.62,1.0 if k%2 else .7,.4,.55,'#d3b987') for k in range(20)] for e in(-1,1)];archp(s.GL,0,-6.26,1.2,1.6,2.4,'#4a3426');archring(s.V,0,-6.24,1.2,1.6,2.4,.35,.3,'#e3d2ae');steps(s.V,0,-6.4,0,3.4,6,.4,.2);s.lamp(0,-11,1.5,700,'#ffe2b4',1);s.put(x,y,fn(x,y-6)-.5,q*-.16,.92,name='southhall' if q<0 else 'northhall')
    # the foot of the hill: a long wall of limestone blocks and the broad stairs up from the walk, with their iron rails
    s=Site('hillstairs');r=random.Random(4);sx=X(850,WY);SW=11.
    x=X(-80,WY)
    while x<X(1580,WY):
        w=r.uniform(1.5,2.6)
        for q in range(4):
            xx=x+(q%2)*.7
            if abs(xx+w/2-sx)>SW/2+.9+w/2-.3:s.V.box(xx+w/2,WY,1.1+q*.66,w-.06,1.0,.62,r.choice(('#cdbf9f','#c1b290','#d8ccae','#b9a986')))
        if abs(x+w/2-sx)>SW/2+w/2+.4:s.V.box(x+w/2,WY,3.72,w-.03,1.3,.26,'#ffffff' if S.snow else '#e4dac0')
        x+=w
    stairs(s.V,sx,WY-3.3,1.2,SW,15,.30,.178,mt=s.MT);[lampost(s,sx+q*(SW/2+1.5),WY+.1,3.9,2.4,'#2f3c3a',420) for q in(-1,1)]
    for q in(-1,1):s.V.box(sx+q*(SW/2+1.5),WY,1.1,1.7,1.7,2.95,'#d3c6a6');s.V.box(sx+q*(SW/2+1.5),WY,3.95,2.0,2.0,.22,rf('#ece2c9'))
    s.put()
    # from the landing two long walks climb the sides of the green; where it is steep they turn into little flights of stairs
    def side(d):return 640+(d-94)*(775-640)/172.
    path([(sx,WY+1.0),(sx,WY+5.4)],11.6,'#e6d8bd',kerb=False)
    for q in(0,1):
        f=lambda u:u if q==0 else 1700-u
        path([(sx+(-1 if q==0 else 1)*1.5,WY+3.2),(X(f(745),97),97),(X(f(684),106),106),(X(f(side(126)),126),126),(X(f(side(160)),160),160),(X(f(side(205)),205),205),(X(f(side(262)),262),262)],3.3)
        st=Site('hillstairs')
        for d,n in((124,7),(141,8),(159,8),(178,8),(198,7),(220,6)):
            x=X(f(side(d)),d);g=fn(x,d);slope=(fn(x,d+3)-g)/3;run=max(.36,min(.9,.16/max(slope,.05)));stairs(st.V,x,d,g-.05,3.7,n,run,.165,mt=st.MT)
        for d in(134,168,209):x=X(f(side(d)-26),d);lampost(st,x,d,fn(x,d),3.6,'#2f3c3a',420)
        st.put()
    path([(X(-20,86),86),(X(250,86),86),(X(850,85.6),85.6),(X(1420,86),86),(X(1540,86),86)],2.7);path([(X(f_,126),126) for f_ in(660,760,850,940,1040)],2.3)
    # the terrace round Lincoln, brick, with its own steps and stone seats, hedges behind
    T=Site('lincoln');g=fn(lx,ly-6)
    for i in range(5):T.V.box(lx,ly-7.6-(4-i)*.5+3,g-.6+i*.17,13-(i*.5),7,.18,'#ffffff' if S.snow and i%2 else ('#e6dcc6' if i%2 else '#cfc3aa'))
    [T.V.box(lx+q*8.3,ly-3.2,g-.4,4.4,1.0,1.35,'#e3dac6') for q in(-1,1)];[T.V.box(lx+q*8.3,ly-3.2,g+.92,4.8,1.3,.16,rf('#f1e9d6')) for q in(-1,1)];[T.V.box(X(850,270)+q*15,ly+2,g-.4,7,.8,1.1,'#d9cdb4') for q in(-1,1)];T.put();path([(X(775,262),262),(X(790,276),276),(X(850,279),279),(X(910,276),276),(X(925,262),262)],4)
    # plain red banners on tall poles along the green
    B=Site('banner')
    for u,d in((722,170),(978,170),(752,225),(948,225)):
        x=X(u,d);z=fn(x,d);B.MT.tube((x,d,z),(x,d,z+8.6),.09,.06,'#cfd3d4',6);B.MT.tube((x,d,z+8.3),(x+1.9,d,z+8.3),.05,.05,'#cfd3d4',5);V=[(x+.12+a*1.7/6,d+.10*math.sin(a*1.3+k),z+8.2-k*.62) for k in range(9) for a in range(7)];B.FL.add(V,[(k*7+a,k*7+a+1,k*7+a+8,k*7+a+7) for k in range(8) for a in range(6)],'#c5202a')
    B.put()
    def ok(x,d):
        u=850+(x-X(850,d))*1500/d;sd_=side(d);return d>WY+2.5 and (u<sd_-34 or u>1700-sd_+34) and not(hx-30<x<hx+30 and 200<d<hy+14) and not(abs(x-X(470,250))<17 and 215<d<262) and not(abs(x-X(1118,250))<17 and 215<d<262)
    sprinkle('oak',42,20,700,100,285,11,18,ok=ok,seed=21);sprinkle('oak',32,1000,1560,104,290,10,16,ok=ok,seed=22);sprinkle('fir',9,40,1500,150,290,9,15,ok=ok,seed=23);sprinkle('oak',30,-80,1580,322,360,12,18,seed=24)
    for q in(-34,-24,24,34):plant('fir',bx_+q,by-20,4.6)
    for q in(-1,1):
        for i in range(9):plant('box',lx+q*(10+i*1.0),ly+4,1.2)
        for i in range(14):plant('box',bx_+q*(13+i*1.3),by-19.5,1.5)
        for i in range(12):plant('bush',bx_+q*(33+i*2.6),by-11,2.0)
    s=Site();[bench(s,X(u,88.2),88.2,1.2,0) for u in(300,460,600,1100,1240,1400)];s.put(name='bench')
    for i in range(46):# low planting on top of the wall
        u=-10+i*34
        if abs(u-850)>125:plant('bush' if i%3 else 'reed',X(u,WY+1.6),WY+1.6,.9+.3*(i%2))
    turf(lambda x,d:d>WY+1.2,2.2);lamps_along(9,120,1400,86.9+0,3.6,520)
# ---------- 4: State Street ----------
def state_scene():
    start(S.q,S.sc,4.2,34,pu=900);fn=lambda x,y:1.0+9*sm((y-160)/260);land(fn,1300,c='#edf2f7' if S.snow else '#cdbfa6',top=1.0,wallc=('#cbbfa8','#beb198','#d6cab4'));hills(1500,.6)
    c=capitol();c.put(0,520,11,0,1.0);s=Site('cornerblock');HW=10.;L,Rr=math.pi/2,-math.pi/2;z=0
    # ---- left, the north side: the brick corner block at Henry Street, the jeweller's, the Orpheum, the white bays, on to the clock at Dayton Street
    P=stfront(s,-HW,62.5,L,13,10.4,'B','#a5452f','#e3cfa8',30,21,(2.0,3.2,.44,.60),'#5a2f26',None,0,'#7d2f24');[s.V.box(-HW-15,55.95,h,30.2,.35,.28,'#e3cfa8') for h in(4.1,7.2,10.1)];[(s.GL.add([(-HW-3.1-i*3-1.15,55.82,.6),(-HW-3.1-i*3+1.15,55.82,.6),(-HW-3.1-i*3+1.15,55.82,2.9),(-HW-3.1-i*3-1.15,55.82,2.9)],[(0,1,2,3)],'#6f97a6'),s.V.box(-HW-3.1-i*3,55.75,1.7,2.3,.1,.09,'#e3cfa8'),s.V.box(-HW-3.1-i*3,55.75,.6,.10,.1,2.3,'#e3cfa8'),s.V.box(-HW-1.6-i*3,55.8,0,.34,.3,4,'#8a3a2a')) for i in range(9)];[s.V.add([(-HW-3-i*6-2.6,55.8,3.5),(-HW-3-i*6+2.6,55.8,3.5),(-HW-3-i*6+2.6,54.5,2.8),(-HW-3-i*6-2.6,54.5,2.8),(-HW-3-i*6+2.6,54.5,2.5),(-HW-3-i*6-2.6,54.5,2.5)],[(0,3,2,1),(3,5,4,2)],rf(['#2f5f4c','#e9ddc2','#9c2f2a'][i%3])) for i in range(4)];s.R.lathe(-HW-.2,56.2,10.6,[(1.5,0),(1.5,.6),(1.8,.7),(.03,3.0)],10,rf('#6f5a50'));bricks_round(s,-HW-.2,56.2,4.1,1.5,6.5,'#a5452f',20);[(s.GL.add([(-HW-.2+math.sin(a+e)*1.55,56.2-math.cos(a+e)*1.55,h+k) for e,k in((-.28,0),(.28,0),(.28,1.9),(-.28,1.9))],[(0,1,2,3)],'#7f98a4'),[s.V.tube((-HW-.2+math.sin(a+e)*1.58,56.2-math.cos(a+e)*1.58,h),(-HW-.2+math.sin(a+e)*1.58,56.2-math.cos(a+e)*1.58,h+1.9),.05,.05,'#f3ead6',4) for e in(-.30,0,.30)],[s.V.tube((-HW-.2+math.sin(a-.30)*1.58,56.2-math.cos(a-.30)*1.58,h+k),(-HW-.2+math.sin(a+.30)*1.58,56.2-math.cos(a+.30)*1.58,h+k),w,w,'#f3ead6',4) for k,w in((0,.09),(.95,.045),(1.9,.09))]) for a in(-.62,.18,.98,1.7) for h in(4.8,7.8)];[s.V.lathe(-HW-.2,56.2,h,[(1.5,0),(1.66,.05),(1.66,.26),(1.5,.3)],24,'#e3cfa8') for h in(4.1,7.2,10.1)]
    s.put();s=Site('shops');stfront(s,-HW,74.8,L,11.4,8.4,'B','#b0784a','#8f5f3a',15,22,(3.8,3.7,.56,.52),'#3f4a46',None,1,'#33524a');s.put();s=Site('orpheum');orpheum(s,-HW,92.0,L);s.put();s=Site('bays');baywhite(s,-HW,103.4,L);s.put();s=Site('shops');stfront(s,-HW,114.0,L,11.4,10.8,'B','#8a5a45','#5f4a40',15,23,(2.2,3.4,.56,.6),'#3a4a4c','#9c2f2a');stfront(s,-HW,126.8,L,14,12.4,'B','#d2b98e','#e9ddc2',15,24,(3.4,4.0,.40,.74),'#2f3a3c');s.put();s=Site('paras');paras(s,-HW-5.4,141,-1);s.put()
    # ---- right, the south side: the museum's glass prow, the arts centre, the old theatre with its great window, the glass dome
    s=Site('mmoca');mmoca(s,HW,74,1);s.put();s=Site('overture');overture(s,HW,88,Rr,1);s.put();s=Site('shops')
    PAL=[('B','#c9a57c','#f1e4cb'),('T','#e0d3b8','#fbf6ea'),('B','#9c4a38','#e4cfa9'),('P','#e6d7b6','#ffffff'),('B','#b98a62','#f7ecd6'),('T','#cdb894','#f7efdc'),('B','#a2563f','#e4cfa9')];r=random.Random(8)
    for sd in(-1,1):# the blocks beyond, up to the square
        y=157. if sd<0 else 150.;i=0
        while y<420:
            w=r.uniform(9,14);h=r.uniform(9.5,14);k,c_,t=PAL[(i*3+(2 if sd>0 else 0))%7];stfront(s,sd*HW,y+w/2,-sd*math.pi/2,w,h,k,c_,t,14,i*7+(50 if sd>0 else 0),(2.4,3.4,.46,.6),['#33423f','#5a3d30','#2f4a5c'][i%3],[None,'#9c2f2a','#2f5f4c',None][i%4],i%5==3);y+=w+(11 if i==7 else .1);i+=1
    bx(s.A,-30,300,8,26,40,34,'#d2a86a',0,(3.4,3.6,.44,.86),71);bx(s.A,34,330,8,26,40,24,'#cfc6b4',0,(3.0,3.4,.44,.6),72);s.put(0,0,0)
    # ---- the street: pale concrete with bands of brick, walks of paving, honey locusts, black lamps with a bell, planters, bicycle racks
    plaza(-60,-4.7,34.6,56,'#d5c8b0');plaza(4.7,60,34.6,72,'#d5c8b0');st=Site('street');A=st.V.add;ys=np.linspace(35.2,470,110);A([(q*4.6,y,fn(0,y)+.03) for y in ys for q in(-1,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(109)],'#d3dde8' if S.snow else '#b9b1a3')
    for q in(-1,1):A([(q*4.6+e,y,fn(0,y)+.09) for y in ys for e in(-.14,.14)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(109)],'#e6dfd0');A([(q*(5.0+e),y,fn(0,y)+.05) for y in ys for e in(0,1.5)],[(2*i,2*i+1,2*i+3,2*i+2)[::q] for i in range(109)],'#e9eff5' if S.snow else '#a8694f')
    if not S.snow:
        for y in(60.5,63.5,122,125):A([(-4.5,y,.045+1),(4.5,y,.045+1),(4.5,y+.9,.045+1),(-4.5,y+.9,.045+1)],[(0,1,2,3)],'#a8694f')
        for y in np.arange(37,160,4.2):A([(-4.5,y,fn(0,y)+.04),(4.5,y,fn(0,y)+.04),(4.5,y+.05,fn(0,y)+.04),(-4.5,y+.05,fn(0,y)+.04)],[(0,1,2,3)],'#958d80')
    for i in range(16):
        y=50+i*9.5+i*i*.25
        for q in(-1,1):
            if y<(66 if q>0 else 58):continue
            slamp(st,q*5.6,y+4,fn(0,y),-q,4.8,300 if i<9 else 0);plant('oak',q*6.6,y,(4.7 if y<96 else 5.8) if q<0 else 6.2,fn(0,y),i=(i*2+(q>0))%5)
            if i%2==0:st.V.lathe(q*6.0,y+6.4,fn(0,y),[(.55,0),(.70,.7),(.60,.72),(.1,.6)],14,'#6d6a63');plant('flower' if not S.bare else 'reed',q*6.0,y+6.4,.9,fn(0,y)+.66)
            if i%3==1:bench(st,q*6.9,y+3,fn(0,y),q*math.pi/2)
    # the open corner in front of the museum: trees, beds, bicycles, a glass bus shelter
    for u,d,h in((1290,56,7.2),(1395,50,7.0),(1215,62,6.6),(1475,58,7.4),(120,48,6.8),(305,52,6.6),(-10,53,7.2)):plant('oak',X(u,d),d,h)
    for i,(u,d) in enumerate(((1240,48.5),(1385,45.5),(215,45.5),(60,46.5))):x=X(u,d);st.V.box(x,d,1.0,5.2,1.8,.55,'#cfc6b4');[plant('flower' if not S.bare else 'reed',x-2.2+j*.55,d+(j%2-.5)*.7,.85,1.5) for j in range(9)]
    bk=Site('bike');[bike(bk,X(1118+i*34,50.5),50.5,1.0,COAT[i],.30) for i in range(5)];[bk.MT.tube((X(1112+i*34,50.9),50.9,1.0),(X(1112+i*34,50.9),50.9,1.8),.03,.03,'#2f3537',5) for i in range(6)];bk.put();x,y=X(1150,56),56;st.put();st=Site('busstop');[st.MT.cyl(x+a,y+b,1,.05,2.5,'#2f3537',6) for a in(-2,2) for b in(-.7,.7)];st.GL.add([(x-2,y+.72,1.3),(x+2,y+.72,1.3),(x+2,y+.72,3.3),(x-2,y+.72,3.3)],[(0,1,2,3)],'#a9cfd6');V_=[(x+a,y+math.cos(t)*1.0,3.5+math.sin(t)*.7) for t in np.linspace(0,math.pi,9) for a in(-2.3,2.3)];st.V.add(V_,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(8)],rf('#8fb7be'))
    st.put();st=Site('lamp')
    for u in(300,600,1010,1330):slamp(st,X(u,36),36,1.0,1 if u<800 else -1,4.6,300)
    st.put();st=Site('shore')
    for i in range(2):st.V.box(0,34.5+i*.4,.35+i*.33,60,.45,.33,'#ffffff' if S.snow else '#ddd3bf')
    st.put()
# ---------- 5: Tenney Park ----------
def tenney_scene():
    start(S.q,S.sc,4.4,40);bx_,by=X(880,43),43.0;W_=7.2
    def fn(x,y):
        a=abs(x-bx_);side=sm((a-W_)/5.0);far=sm((y-72-4*math.sin(x*.10))/6);return -.35+max(side*(.95+1.15*sm((a-9)/6)*bump(y,43,9)),far*1.5)+1.0*sm((y-84)/60)+.16*math.sin(x*.33+y*.21)*max(side,far)
    land(fn,500,shore='rocks',skip=lambda x:abs(x-bx_)<8.6);hills(900,.9);p=Bag();p.add([(bx_-40,39.4,-.12),(bx_+40,39.4,-.12),(bx_+40,100,-.12),(bx_-40,100,-.12)],[(0,1,2,3)],'#dfeaf2' if S.snow else '#4f8fb0');m=mat('pond','#dfeaf2' if S.snow else '#3f7f9f',.5 if S.snow else .08,.6);tag('pond');p.obj('pond',m)
    b=stonebridge();b.put(bx_,by,0);s=shelter();s.put(X(1290,96),96,fn(X(1290,96),96)-.2,-.18,1.0)
    path([(bx_-13,by),(bx_-18,by+2),(bx_-24,by+8),(bx_-20,by+24)],2.2,'#cfc7b6');path([(bx_+13,by),(bx_+18,by+3),(bx_+17,by+14),(bx_+13,by+34)],2.2,'#cfc7b6')
    ok=lambda x,d:abs(x-bx_)>10 or d>80
    for u,d,h in((470,60,12.0),(1345,56,11.5),(650,86,13),(1130,98,13)):plant('willow',X(u,d),d,h)
    sprinkle('oak',38,-60,1560,86,150,9,15,ok=ok,seed=31);sprinkle('fir',9,-60,1560,92,150,8,14,ok=ok,seed=32);sprinkle('oak',5,-20,430,56,76,8,12,seed=30);sprinkle('bloom',6,200,1500,78,100,4,7,ok=ok,seed=33);sprinkle('bush',44,-30,1530,46,78,.7,1.6,ok=lambda x,d:abs(x-bx_)>17,seed=34)
    sprinkle('reed',90,-20,1520,40.3,42.2,.8,1.6,ok=lambda x,d:abs(x-bx_)>15 and math.sin(x*.8)>-.3,seed=35);sprinkle('grass',560,-30,1530,41,58,.22,.5,ok=lambda x,d:abs(x-bx_)>13.5,seed=36,pw=1.4);sprinkle('flower',110,-20,1520,41.5,52,.45,.85,ok=lambda x,d:abs(x-bx_)>16,seed=37)
    s=Site();bench(s,X(330,46.5),46.5,fn(X(330,46.5),46.5),.25);lampost(s,X(275,48),48,fn(X(275,48),48),3.4,e=380);lampost(s,X(1465,47),47,fn(X(1465,47),47),3.4,e=380);s.put(name='bench')
    turf(lambda x,d:(abs(x-bx_)>9.5 or d>74) and not(abs(x-bx_)<16 and d<47),2.1)
# ---------- 6: the Thai Pavilion ----------
def thai_scene():
    start(S.q,S.sc,4.6,34);tx,ty=X(890,46.5),46.5;fn=lambda x,y:.8+.5*sm((y-58)/14)+1.6*sm((y-75)/60);land(fn,420,shore='wall',top=.8,wallc=('#bdb9b0','#b0aca2','#c8c4bb'));hills(800,.8)
    s=Site();st='#cfcabd' if not S.snow else '#eef3f8';s.V.box(tx,45.6,.78,25,20.4,.10,st);[s.V.box(tx-12+i*2,45.6,.885,.03,20.3,.01,'#a9a59a') for i in range(13)] if not S.snow else 0;[s.V.box(tx,35.8+i*2,.885,25,.03,.01,'#a9a59a') for i in range(11)] if not S.snow else 0
    t=thai();t.put(tx,ty,.86,-.36,.90)
    path([(X(-20,41),41),(X(200,41.5),41.5),(tx-12,41.5)],2.2,'#cfcabd');path([(tx+12,41.5),(X(1400,41),41),(X(1540,41.5),41.5)],2.2,'#cfcabd');path([(tx,56),(tx-1,64),(tx-9,76),(tx-22,88)],2.4,'#cfcabd')
    r=random.Random(5)
    for x,y in((-10.6,37.4),(10.6,37.4),(-10.6,43),(11,44)):# bowls of flowers on the terrace
        s.V.lathe(tx+x,y,.88,[(.5,0),(.85,.35),(1.0,.7),(.9,.72),(.1,.6)],24,'#8f8a80');[plant('flower' if not S.bare else 'reed',tx+x+r.uniform(-.5,.5),y+r.uniform(-.5,.5),r.uniform(.8,1.2),1.5) for _ in range(6)]
    for q in(-1,1):# low black handrails by the steps
        a=[(tx+q*3.6,36.0),(tx+q*3.6,38.4)];[s.MT.cyl(x,y,.88,.035,.95,'#2b2f30',6) for x,y in a];s.MT.tube((a[0][0],a[0][1],1.8),(a[1][0],a[1][1],1.86),.035,.035,'#2b2f30',6)
    [bench(s,tx+q*12.4,49,.9,-q*1.2) for q in(-1,1)];s.put(name='plaza');ok=lambda x,d:abs(x-tx)>13.4 and not(40.0<d<42.8) or d>57 and not(abs(x-(tx-(d-58)*.75))<2)
    sprinkle('box',44,-20,1520,36.5,60,.8,1.6,ok=ok,seed=49);sprinkle('bush',60,-20,1520,50,74,1.4,3.6,ok=ok,seed=41);sprinkle('flower',230,-20,1520,35.6,50,.6,1.1,ok=ok,seed=47);sprinkle('reed',70,-20,1520,35.4,60,1.0,2.3,ok=ok,seed=48);sprinkle('grass',360,-20,1520,35.4,48,.2,.4,ok=ok,seed=52)
    sprinkle('oak',36,-60,1560,72,130,9,15,ok=ok,seed=43);sprinkle('fir',16,-60,1560,70,120,8,14,ok=ok,seed=44);sprinkle('bloom',5,60,520,52,72,4.5,7,ok=ok,seed=45);sprinkle('bloom',4,1290,1500,52,72,4.5,7,ok=ok,seed=46)
    s=Site();[s.lamp(X(u,40),39,1.6,220,'#ffcf94',.5) for u in(250,470,1330,1450)];s.put()
    turf(lambda x,d:abs(x-tx)>13.2 or d>57,2.4)
# ---------- 7: Allen Centennial Garden ----------
def allen_scene():
    start(S.q,S.sc,5,36);hx,hy=X(985,82),82;px,py=X(470,41),41.5
    def fn(x,y):
        d=math.hypot((x-px)/5.2,(y-41)/6.5);return .7+.6*sm((y-39)/10)+1.0*sm((y-60)/30)-1.5*(1-sm((d-.62)/.5))
    land(fn,420,shore='rocks',skip=lambda x:abs(x-px)<3.6);hills(800,.8);p=Bag();p.add([(px-9,35.2,-.10),(px+9,35.2,-.10),(px+9,50,-.10),(px-9,50,-.10)],[(0,1,2,3)],'#dfeaf2' if S.snow else '#3f7f9f');tag('pond');p.obj('pond',mat('pond','#dfeaf2' if S.snow else '#3a7288',.5 if S.snow else .07,.6))
    h=deanhouse();h.put(hx,hy,fn(hx,hy)-.1,.10,1.0);s=Site();r=random.Random(6);redbridge(s,px,py,.95,12.2,2.2,.05);s.put(name='redbridge');s=Site('pergola')
    cx=X(900,52);cy=52.
    path([(px+6.2,py+.3),(X(690,42.5),42.5),(X(840,42),42),(cx,43)],2.0,'#dccdb0');path([(px-6.2,py-.3),(X(180,42),42),(X(-20,43),43)],2.0,'#dccdb0');path([(cx,43),(X(1150,42.5),42.5),(X(1540,43),43)],2.0,'#dccdb0');path([(cx,43),(cx,50),(cx,58),(cx+1,66),(hx-6.5,72)],2.4,'#dccdb0');path([(cx-9,52),(cx,52),(cx+9,52)],1.8,'#dccdb0')
    pergola(s,X(250,60),60,fn(X(250,60),60),8,.06,'#eef0ee');pergola(s,X(470,68),68,fn(X(470,68),68),6,-.05,'#eef0ee');pergola(s,X(1400,62),62,fn(X(1400,62),62),7,-.08,'#eef0ee');s.put();s=Site('urn')
    # the great stone urn before the house, and two smaller ones
    for x,y,k in((hx-1.2,69,1.5),(cx-3.4,44.6,.9),(cx+3.4,44.6,.9)):g=fn(x,y);s.SM.lathe(x,y,g,[(.62*k,0),(.62*k,.18*k),(.34*k,.32*k),(.30*k,.55*k),(.62*k,.8*k),(.84*k,1.2*k),(.95*k,1.35*k),(.80*k,1.34*k),(.1,1.1*k)],24,'#d6ccb8');[plant('flower' if not S.bare else 'reed',x+r.uniform(-.4,.4)*k,y+r.uniform(-.4,.4)*k,.9*k,g+1.1*k) for _ in range(5)]
    s.put();s=Site('bench');[bench(s,X(u,d),d,fn(X(u,d),d),q) for u,d,q in((640,47,.1),(1230,47,-.1))];[lampost(s,X(u,45),45,fn(X(u,45),45),2.8,e=240,globe=.8) for u in(330,720,1075,1330)];s.put()
    # the French garden: clipped hedges in squares, cones at the corners; mixed borders round about
    for i,(u,d,w,dd,c) in enumerate(((760,48,7.6,3.4,[0,1,2]),(1055,48,7.6,3.4,[2,3,0]),(760,56.5,7.6,3.2,[1,3]),(1055,56.5,7.6,3.2,[0,2]),(1330,40,9,2.6,[1,0,3]),(1150,39.3,8,2.0,[3,1]),(800,39.2,8,2.0,[0,2]),(180,38.8,8,2.0,[2,0]))):
        bed(X(u,d),d,w,dd,c,150,(.55,1.0),60+i)
        if d>45:[plant('fir',X(u,d)+a*w/2,d+b*dd/2,1.7,wide=1.1) for a in(-1,1) for b in(-1,1)]
    ok=lambda x,d:abs(x-cx)>2.6 and not(40.9<d<44.2) and not(abs(x-px)<7.5 and d<49) and not(abs(x-cx)<10.6 and 45<d<59) and not(hx-13<x<hx+13 and d>70)
    sprinkle('box',22,-20,1520,58,74,1.0,1.9,ok=ok,seed=71);sprinkle('bush',56,-20,1520,48,80,1.1,2.6,ok=ok,seed=72);sprinkle('flower',210,-20,1520,45,72,.6,1.1,ok=ok,seed=73);sprinkle('reed',44,-20,1520,48,74,1.0,2.0,ok=ok,seed=74)
    for i in range(26):plant('bush' if i%3 else 'flower' if not S.bare else 'reed',hx-8+i*.66,hy-11.6-(i%2)*.8,1.0+.5*(i%4==0))
    okh=lambda x,d:not(hx-15<x<hx+14 and d<104);plant('oak',X(640,80),80,11);plant('oak',X(1310,84),84,10.5);plant('bloom',X(1215,72),72,5.2);plant('bloom',X(335,76),76,6);plant('fir',X(80,56),56,8.5);plant('fir',X(30,62),62,10)
    sprinkle('oak',34,-60,1560,96,150,10,16,ok=okh,seed=75);sprinkle('fir',14,-60,1560,92,140,9,15,ok=okh,seed=76)
    sprinkle('reed',46,px*1500/36+750-150,px*1500/36+750+150,36.3,39.5,.7,1.5,ok=lambda x,d:abs(x-px)>3.4,seed=70);sprinkle('reed',60,-20,1520,36.4,37.6,.6,1.3,ok=lambda x,d:abs(x-px)>4.5,seed=77);sprinkle('grass',420,-20,1520,37,48,.2,.42,ok=lambda x,d:abs(x-cx)>2 and abs(x-px)>6,seed=78)
    turf(lambda x,d:not(abs(x-px)<6.4 and d<50),2.1)
# ---------- 8: Camp Randall ----------
def randall_scene():
    start(S.q,S.sc,5,44);ax,ay=X(895,57),57;fn=lambda x,y:1.1+.9*sm((y-46)/12)+2.5*sm((y-120)/60);land(fn,900);hills(1500,.5);a=arch();a.put(ax,ay,fn(ax,ay-3)-.05,-.10,1.0);t=stadium();t.put(X(830,236),236,fn(0,236)-.5)
    path([(ax-.2,44.8),(ax-.2,50),(ax,56),(ax+.9,70),(ax+2.4,100),(ax+4.5,150),(ax+7,215)],4.6,'#b0745c',kind='PB');path([(X(-20,47),47),(X(420,47.4),47.4),(ax,47.2),(X(1540,47),47)],2.6,'#d6cbb6')
    s=Site('path');ok=lambda x,d:abs(x-(ax+3))>(8 if d<62 else 7) and not(45.6<d<48.6)
    if not S.snow:
        for i in range(12):y=45+i*.95;s.V.box(ax-.15,y,fn(ax,y)+.075,4.4,.12,.02,'#d9cdb8')
    # the old gun and the lanterns of the memorial park
    s.put();s=Site('gun');x,y=X(560,56),56;z=fn(x,y);[[s.MT.tube((x+q,y+.7*math.cos(i*.448),z+.72+.7*math.sin(i*.448)),(x+q,y+.7*math.cos((i+1)*.448),z+.72+.7*math.sin((i+1)*.448)),.06,.06,'#5a4632',5) for i in range(14)] for q in(-.62,.62)];[s.MT.tube((x+q,y,z+.72),(x+q,y+.62*math.cos(a),z+.72+.62*math.sin(a)),.035,.03,'#5a4632',4) for q in(-.62,.62) for a in np.linspace(0,6.283,8,endpoint=False)];s.MT.tube((x+.0,y+.9,z+.85),(x-.1,y-1.5,z+1.25),.22,.14,'#4f5f52',12);s.V.box(x,y+.1,z,2.6,2.8,.16,'#cfc8b8');s.MT.tube((x,y+.4,z+.7),(x,y+2.0,z+.15),.10,.08,'#5a4632',6)
    s.put();s=Site('lamp')
    for u,d in((690,50.5),(1095,50.5),(420,52),(1340,52)):x,y=X(u,d),d;z=fn(x,y);s.MT.lathe(x,y,z,[(.16,0),(.10,.4),(.06,.6),(.06,3.2)],8,'#23282a');s.MT.lathe(x,y,z+3.2,[(.12,0),(.26,.5),(.30,.52),(.05,.8)],6,'#23282a');s.BU.ball(x,y,z+3.45,.16,'#ffffff',8,6);s.lamp(x,y-.4,z+3.4,330,'#ffc983',.4)
    s.put();s=Site('bench');[bench(s,X(u,49.4),49.4,fn(X(u,49.4),49.4),0) for u in(300,1210)];s.put()
    for u,d,h in((300,66,14),(120,60,13),(480,84,14),(1190,70,14),(1330,62,13),(1480,72,14),(1050,96,13),(640,100,13)):plant('oak',X(u,d),d,h)
    sprinkle('oak',26,-60,620,96,196,11,16,ok=ok,seed=81);sprinkle('oak',24,1060,1560,96,196,11,16,ok=ok,seed=82);sprinkle('fir',6,-40,1540,80,190,9,14,ok=ok,seed=83)
    sprinkle('bush',60,430,1360,53,60,.8,1.5,ok=ok,seed=84);sprinkle('bush',46,-20,1520,44.8,45.6,.5,.9,ok=lambda x,d:abs(x-ax)>4,seed=85);sprinkle('grass',420,-20,1520,48.6,66,.18,.36,ok=ok,seed=86,pw=1.4)
    [bed(X(u,d),d,5,1.8,c,80,(.45,.8),90+i) for i,(u,d,c) in enumerate(((735,50.2,[0,2]),(1050,50.2,[0,2])))]
    turf(None,2.2)
# ---------- 9: Observatory Hill and the Carillon ----------
def hill_scene():
    ox,oy=X(800,146),146;cx,cy=X(1195,196),196
    fn=lambda x,y:1.2+1.6*sm((y-82)/14)+10.0*sm((y-90)/46)*(.25+.75*bump(x,ox,52))+8*sm((y-150)/60)*(.45+.55*bump(x,cx,70))*(1-bump(x,ox,30)*.6)+.35*math.sin(x*.06+y*.05);land(fn,900,shore='rocks');hills(1500,.8);o=observatory();o.put(ox,oy,fn(ox,oy-7)-.6,.12,1.08);c=carillon();c.put(cx,cy,fn(cx,cy-5)-.6,.12,1.12)
    path([(X(-20,86),86),(X(400,87),87),(X(800,86.2),86.2),(X(1200,87),87),(X(1540,86),86)],2.4,'#d9c7a3');path([(X(560,87),87),(X(520,99),99),(X(640,114),114),(X(840,124),124),(X(862,134),134)],2.0);path([(X(1230,87),87),(X(1290,108),108),(X(1210,140),140),(X(1215,170),170),(cx,cy-5)],2.0)
    ok=lambda x,d:not(-26<x-ox<20 and 126<d<162) and not(abs(x-X(800,d))<(150-d)*.32+8 and d<150) and not(abs(x-X(1195,d))<7 and 120<d<204)
    sprinkle('oak',40,-60,600,98,260,11,17,ok=ok,seed=91);sprinkle('oak',34,990,1560,100,260,10,15,ok=ok,seed=92);sprinkle('fir',16,-60,1560,104,260,9,15,ok=ok,seed=93);sprinkle('oak',40,-60,1560,262,320,13,18,seed=94);sprinkle('bloom',7,100,1500,92,112,5,7.5,ok=ok,seed=95)
    for q in(-24,-20,17,21):plant('bush',ox+q,oy-7,3)
    for i in range(16):plant('bush',ox-20+i*2.2,oy-9.6,1.5)
    sprinkle('bush',50,-20,1520,82.5,84.6,.8,1.6,seed=96);sprinkle('reed',90,-20,1520,80.6,82.6,1.0,2.0,seed=97);sprinkle('grass',480,-20,1520,82,112,.35,.7,seed=98,pw=1.5);sprinkle('flower',150,-20,1520,82.8,85.2,.8,1.4,seed=99)
    lamps_along(8,100,1420,88.4,3.8,520);s=Site();[bench(s,X(u,89),89,fn(X(u,89),89),0) for u in(300,680,980,1330)];s.put(name='bench')
    turf(lambda x,d:d>82.4,1.8)
# ---------- 10: the Red Gym and the pier ----------
def gym_scene():
    start(S.q,S.sc,7,62);gx,gy=X(905,180),180;fn=lambda x,y:1.5+2.0*sm((y-70)/40)+1.5*sm((y-170)/60);land(fn,900);hills(1500,.6);g=redgym();g.put(gx,gy,fn(gx,gy-14)-.1,.16,1.0)
    path([(gx,63.4),(gx,90),(gx-1,140),(gx-2,163)],4.4,'#dfd2b6');path([(X(-20,66),66),(X(500,67),67),(X(930,66.6),66.6),(X(1540,66),66)],3,'#dfd2b6');path([(X(480,67),67),(X(560,92),92),(gx-2,112)],2.4);path([(X(1350,67),67),(X(1270,92),92),(gx+2,112)],2.4)
    ok=lambda x,d:abs(x-gx)>(6 if d<128 else 33) and not(64<d<69)
    sprinkle('oak',32,-60,640,84,215,10,16,ok=ok,seed=101);sprinkle('oak',26,1180,1560,84,215,10,16,ok=ok,seed=102);sprinkle('fir',9,-60,1560,110,205,8,13,ok=lambda x,d:abs(x-gx)>40,seed=103);sprinkle('oak',30,-60,1560,220,262,12,18,seed=107)
    for q in(-1,1):plant('oak',gx+q*23,136,8.5);plant('bloom',gx+q*13,118,5.5);[plant('box',gx+q*3.4,72+i*2.2,1.0) for i in range(24)];plant('oak',gx+q*8,158,5.5);plant('oak',gx+q*4.5,160,4.6)
    for i,(u,d,c) in enumerate(((760,82,[1,0]),(1050,82,[1,0]),(700,100,[3,2]),(1110,100,[3,2]))):bed(X(u,d),d,9,3,c,130,seed=110+i)
    s=Site('lamp');[lampost(s,X(u,69.4),69.4,fn(X(u,69.4),69.4),3.9,'#2f3c3a',460) for u in range(80,1460,190)];s.put();s=Site('bench');[bench(s,X(u,69.8),69.8,fn(X(u,69.8),69.8),0) for u in(175,365,555,1125,1315)]
    s.put();s=Site('shore')
    for u in range(60,1500,120):s.V.cyl(X(u,62.6),62.6,1.45,.16,.8,'#7d7a72',10);s.V.cyl(X(u,62.6),62.6,2.2,.19,.12,rf('#d9d4c8'),10)
    s.put();s=Site('boat')
    if not S.bare:
        for u,c,st,rr in((150,'#ffffff','#2f7fb8',.10),(330,'#ffffff','#c23a2c',-.08),(520,'#ffffff','#2f8f6b',.06),(1215,'#ffffff','#31404f',.12),(1390,'#ffffff','#f0a92e',-.10)):sailboat(s,X(u,62.1),61.95,c,st,1.0,rr,None,-.35)
    s.put();tufts(220,h=.4);sprinkle('bush',34,-20,1520,70.5,74,.8,1.4,ok=lambda x,d:abs(x-gx)>4,seed=104)
    turf(None,2.4)
# ---------- 1: the skyline, the picture the widget has had from the start, with the real buildings ----------
def skyline_scene():
    start(S.q,S.sc,11,250);cx,cy=X(872,350),350
    fn=lambda x,y:1.5+1.6*sm((y-256)/12)+11*sm((y-262)/44)*(.10+.90*sm((104-abs(x-cx))/56))+13*sm((y-280)/60)*bump(x,X(60,y),60);land(fn,1200,top=1.7,wallc=('#d5cdbc','#c9c0ae','#e0d8c8'));hills(1300,.75)
    c=capitol();c.put(cx,cy,fn(cx,cy)-.5,0,.53)
    b=bascom();b.put(X(40,345),345,fn(X(40,345),330)-1,.10,.60);c=carillon();c.put(X(172,292),292,fn(X(172,292),290)-.4,.1,.92)
    c=science();c.put(X(308,312),312,fn(X(308,312),305)-.6,.10,.56);c=chadbourne();c.put(X(540,318),318,fn(X(540,318),306)-.6,-.06,.74)
    a=arch();a.put(X(1138,272),272,fn(X(1138,272),268)-.1,-.06,1.35);g=redgym();g.put(X(1290,300),300,fn(X(1290,300),290)-.2,-.10,.74)
    # the boathouse and the long pier, with its strings of light
    s=Site('boathouse');x,y=X(462,262),262;bx(s.C,x,y,1.4,15,8,4.6,'#f4eddc',0,NW,3);s.R.prism(x,y,6,17,10,3.8,rf('#b0483a'));gable(s,s.C,x+3.6,y-3.4,6,4.4,3.4,2.4,'#f4eddc','#b0483a')
    for i in range(3):s.V.box(x-4.8+i*4.8,y-4.06,1.5,3.6,.2,3.5,['#a8402f','#2f6f8f','#a8402f'][i]);[s.V.box(x-4.8+i*4.8+k,y-4.2,1.5,.08,.1,3.5,'#e8dcc2') for k in(-.9,0,.9)];s.V.box(x-4.8+i*4.8,y-4.2,5.0,3.9,.16,.24,'#fffaf0')
    px=X(545,250);PC='#ffffff' if S.snow else '#cfa877'
    for i in range(20):s.V.box(px-9+i*.95,251.5,1.25,.88,4.2,.16,PC if i%3 else ('#ffffff' if S.snow else '#c0986a'))
    for i in range(7):[s.V.cyl(px-9+i*3,yy,-1.0,.16,2.6,'#8a6a48',7) for yy in(249.6,)]
    P_=[(px-9,249.8,6.2),(px-2.8,249.8,6.2),(px+3.4,249.8,6.2),(px+9.6,249.8,6.2)];[s.MT.tube((a,b_,1.3),(a,b_,6.3),.09,.07,'#3a3f42',6) for a,b_,_ in P_];[lights_on(s,P_[i],P_[i+1],16,.9) for i in range(3)];[s.lamp(a+3,b_-2,4.6,900,'#ffd28a',1) for a,b_,_ in P_[:3]]
    if not S.bare:[umbrella(s,px-7+i*4.4,252,1.4,['#e8542f','#f2b63a','#2f86b8','#f2b63a'][i],1.5) for i in range(4)]
    s.put()
    path([(X(-40,257.5),257.5),(X(400,257.5),257.5),(X(872,257.2),257.2),(X(1540,257.5),257.5)],3.4,'#dfd3ba');path([(cx,258),(cx,272),(cx,290),(cx,309)],6,'#e6dabf');path([(X(1138,272),259),(X(1138,272),269)],5,'#b0745c',kind='PB');path([(X(1290,300)+1,259),(X(1290,300)+1,284)],4,'#dfd3ba')
    def ok(x,d):
        u=750+x*1500/d;return not(abs(u-872)<(48 if d<306 else 150)) and not(395<u<690 and d>255) and not(abs(u-1138)<62 and d<285) and not(1195<u<1385 and d>274) and not(200<u<415 and d>280) and not(abs(u-172)<26)
    sprinkle('oak',34,-60,420,262,300,7,11,ok=ok,seed=121);sprinkle('oak',30,640,1130,262,322,6,10,ok=ok,seed=122);sprinkle('oak',22,1080,1560,276,318,7,11,ok=ok,seed=123);sprinkle('fir',14,-60,1560,264,330,6,10,ok=ok,seed=124);sprinkle('oak',60,-60,1560,372,420,10,15,seed=125);sprinkle('bloom',8,120,1500,262,276,4,6,ok=ok,seed=126)
    town(430,-60,1560,(10,17),7,('#c9b18a','#b07a5c','#d9cfbd','#b9bfbf'))
    for q in(-1,1):
        for i in range(12):plant('box',cx+q*4.0,262+i*3.8,1.2)
    turf(lambda x,d:True,1.35);lamps_along(12,-20,1520,254.6,4.6,1500);s=Site('bench');[bench(s,X(u,255.4),255.4,1.7,0) for u in range(40,1500,130)];s.put()
SCENES=dict(skyline=skyline_scene,terrace=terrace_scene,bascom=bascom_scene,state=state_scene,tenney=tenney_scene,thai=thai_scene,allen=allen_scene,randall=randall_scene,hill=hill_scene,gym=gym_scene);FIRST={}
def build(name,season,scale):S.q=season;S.sc=scale;S.late=[];start(season,scale,*FIRST.get(name,(9,80)));SCENES[name]()
_start=start
def start(season,scale,h=9.,sh=80.,pu=750,f=1500.):_start(season,scale,h,sh,pu,f);make_trees()
if __name__=='__main__':
    name,season,spp,scale,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),sys.argv[5];build(name,season,scale);finish(out,spp)

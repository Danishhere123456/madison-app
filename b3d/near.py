import sys;from kit import *
season=sys.argv[1];SPP=int(sys.argv[2]);scale=float(sys.argv[3]);out=sys.argv[4]
snow=season=='snow';bare=season in('snow','winter');R=random.Random(11);random.seed(11);MATS.clear();s=reset();lights();cam(sc=scale);border(140,477);s.cycles.sample_clamp_indirect=4;N=np.random.default_rng(5)
V=vcol();VS=vcol('smooth',.92,.1);LF=vcol('leaf',.8,.12,.28)
wx=lambda px,d:(px-820)*d/900# picture column to metres at a distance
def shore(x):return 67.5+1.6*math.sin(x*.075+.6)+.7*math.sin(x*.19+2)+.35*math.sin(x*.47)
def path_d(x):return 55.5-5.5*math.tanh((x-6)/22)+1.1*math.sin(x*.09+.4)
def hgt(x,y):
    e=shore(x)-y;k=max(0,min(1,(e+.6)/2.2));z=-.35+k*.95+.012*max(0,e)+.34*noise.noise((x*.05,y*.06,3))+.05*noise.noise((x*.21,y*.21,9))
    if snow and e>.6:z+=.16+.17*noise.noise((x*.13,y*.09,5))+.05*noise.noise((x*.5,y*.35,7))
    p=abs(y-path_d(x))
    if p<2.4:z-=.07*(1-p/2.4)*(2.2 if snow else 1)
    return z
# lawn
GREEN={'spring':('#7dba55','#5fa045','#9ccc6c'),'summer':('#6cab4c','#4f8f3d','#8dc163'),'fall':('#7fae45','#639538','#9fbf58'),'winter':('#72a554','#598b43','#8fb868'),'snow':('#f7fafd','#eef4fa','#ffffff')}[season]
g0,g1,g2=[np.array(lin(c)[:3]) for c in GREEN];pc=np.array(lin('#d3dfec' if snow else '#dcc9a0')[:3])
xs=np.linspace(-75,75,601);ys=np.concatenate([np.linspace(17,40,90,endpoint=False),np.linspace(40,72,190)]);V_=[];C_=[]
for y in ys:
    for x in xs:
        V_.append((x,y,hgt(x,y)));q=.5+.5*noise.noise((x*.09,y*.13,1));r=.5+.5*noise.noise((x*.4,y*.6,4));q=max(0,min(1,(q-.22)*1.75));c=g0*(1-q*.8)+g1*q*.8+(g2-g0)*r*.25;p=abs(y-path_d(x))
        k=max(0,min(1,(2.1-p)/.35));c=c*(1-k)+pc*(.94+.12*r)*k;e=shore(x)-y
        if e<.9 and not snow:t=min(1,(.9-e)/.6);c=c*(1-t)+np.array(lin('#9c8f73')[:3])*t
        C_.append((*c,1))
n=len(xs);F_=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(ys)-1) for i in range(n-1)];me=bpy.data.meshes.new('lawn');me.from_pydata(V_,[],F_);a=me.color_attributes.new('col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.array(C_,np.float32).ravel());me.materials.append(VS);me.shade_smooth();link(bpy.data.objects.new('lawn',me))
# grass blades, all in one mesh
def blades(cnt,cols,h0,h1,wd,keep,lean=.5,dmin=19,clump=1):
    P=[];C=[]
    while len(P)<cnt:
        y=dmin+(67-dmin)*R.random()**.8;x=(R.random()*2-1)*(y*.93+2)
        if abs(y-path_d(x))<2.25 or y>shore(x)-.7 or not keep(x,y):continue
        for _ in range(clump):P.append((x+R.gauss(0,.09)*clump**.4,y+R.gauss(0,.09)*clump**.4));C.append(R.random())
    m=len(P);A=np.zeros((m*3,3),np.float32);K=np.zeros((m*3,4),np.float32);cl=[np.array(lin(c)[:3]) for c in cols]
    for i,(x,y) in enumerate(P):
        z=hgt(x,y);h=R.uniform(h0,h1);an=R.random()*6.28;l=h*R.uniform(.05,lean);w=wd*R.uniform(.7,1.3);ca,sa=math.cos(an),math.sin(an);A[i*3]=(x-w,y,z-.02);A[i*3+1]=(x+w,y,z-.02);A[i*3+2]=(x+ca*l,y+sa*l,z+h);c=cl[int(C[i]*len(cl))]*R.uniform(.85,1.15);q=.5+.5*noise.noise((x*.09,y*.13,1));q=max(0,min(1,(q-.22)*1.75));c=c*(1.12-.36*q);K[i*3,:3]=K[i*3+1,:3]=c*.72;K[i*3+2,:3]=c*1.22;K[i*3:i*3+3,3]=1
    me=bpy.data.meshes.new('grass');me.vertices.add(m*3);me.vertices.foreach_set('co',A.ravel());me.loops.add(m*3);me.loops.foreach_set('vertex_index',np.arange(m*3));me.polygons.add(m);me.polygons.foreach_set('loop_start',np.arange(m)*3);me.update(calc_edges=True);a=me.color_attributes.new('col','FLOAT_COLOR','POINT');a.data.foreach_set('color',K.ravel());me.materials.append(LF);link(bpy.data.objects.new('grass',me))
if not snow:
    blades(150000,GREEN,.10,.24,.022,lambda x,y:True,.6);blades(26000,GREEN[1:]+GREEN[2:],.26,.46,.028,lambda x,y:noise.noise((x*.16,y*.22,21))>.12,.55,clump=6)
else:blades(2600,['#b7a273','#9c8a5e','#8fa066'],.3,.62,.022,lambda x,y:noise.noise((x*.16,y*.22,21))>.2,.45,clump=9)
FL=Bag()
def bloom(x,y,c,h,r):
    z=hgt(x,y);FL.tube((x,y,z),(x,y,z+h),.012,.01,'#5f9443',3)
    for i in range(5):a=i*1.257;FL.ball(x+math.cos(a)*r,y+math.sin(a)*r*.6,z+h+math.sin(a)*r*.75,r*.62,c,5,3,.8)
    FL.ball(x,y-.02,z+h,r*.5,'#f6d04d' if c!='#f6d04d' else '#8a5a2c',5,3)
if season in('spring','summer'):
    for k in range(20):
        cy=R.uniform(26,56);cx=(R.random()*2-1)*cy*.9;c=R.choice(['#ffffff','#f6d04d','#c98ae0','#ff9db8','#ffffff','#8fa8ff'] if season=='spring' else ['#ffffff','#f6d04d','#e58ac4','#f0854f','#b08ae6','#ffffff'])
        for i in range(R.randint(9,24)):
            x,y=cx+R.gauss(0,1.7),cy+R.gauss(0,1.2)
            if abs(y-path_d(x))>2 and y<shore(x)-1:bloom(x,y,c,R.uniform(.26,.46),R.uniform(.085,.125))
FL.obj('blooms',V) if FL.v else 0
if season in('fall','winter'):
    L_=Bag();
    for i in range(5200 if season=='fall' else 420):
        y=R.uniform(22,66);x=(R.random()*2-1)*y*.95
        if season=='fall' and R.random()<.55:x=wx(330,56)+R.gauss(0,8);y=54+R.gauss(0,6)
        if y>shore(x)-1:continue
        z=hgt(x,y)+R.uniform(.03,.17);a=R.random()*6.28;r=R.uniform(.05,.085);L_.add([(x+math.cos(a+q)*r*(1 if q in(0,3.14) else .55),y+math.sin(a+q)*r,z+R.uniform(0,.05)) for q in(0,1.57,3.14,4.71)],[(0,1,2,3)],R.choice(['#e08a35','#cf5530','#eab23f','#b8432c','#d8772c']))
    L_.obj('leaves',LF)
# stones at the waterline
ST=Bag();x=-66
while x<66:
    r=R.uniform(.28,.62)+(R.random()<.16)*R.uniform(.25,.5);y=shore(x)+R.uniform(-.5,.55);ST.ball(x,y,.02+r*.12,r,R.choice(['#a7a197','#8f8c87','#bdb5a6','#99948d','#b3a58f']),9,6,.66,.24,R)
    if snow:ST.ball(x,y+.04,.1+r*.36,r*.92,'#ffffff',9,6,.42,.1,R)
    x+=r*R.uniform(.9,1.5)
ST.obj('stones',V,True)
# ---- trees
def branch(b,tips,p,d,l,w,k,r,col,sn=0,spread=.62,sag=0):
    q=p+d*l;b.tube(p,q,w,w*.74,col,7)
    if sn and w>.02 and abs(d.z)<.93:b.tube(p+Vector((0,-.02,w*.75)),q+Vector((0,-.02,w*.55)),w*.85,w*.55,'#ffffff',5)
    if k<=2:tips.append((q,l))
    if k==0:return
    for i in range(3 if k>2 else 2+(r.random()<.55)):
        ax=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized();v=(d+ax*spread*r.uniform(.7,1.25)+Vector((0,0,.10-sag))).normalized();v.z=max(v.z,-.12);v.normalize();branch(b,tips,q,v,l*r.uniform(.68,.86),w*.66,k-1,r,col,sn,spread,sag)
def leaves(tips,cols,n,sz,spr,r,name,floor=0):
    m=len(tips)*n;A=np.zeros((m*4,3),np.float32);K=np.zeros((m*4,4),np.float32);cl=[np.array(lin(c)[:3]) for c in cols];i=0;zs=[t[0].z for t in tips];z0,z1=min(zs),max(zs)
    for t,l in tips:
        tc=cl[int(r.random()*len(cl))]
        for _ in range(n):
            o=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,.8)))*spr;c=t+o;c.z=max(c.z,floor);u=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized();v=u.cross(Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1)))).normalized();s_=sz*r.uniform(.7,1.3)
            for j,(e,f) in enumerate(((1,0),(0,.62),(-1,0),(0,-.62))):A[i*4+j]=c+u*e*s_+v*f*s_
            k=(tc if r.random()<.7 else cl[int(r.random()*len(cl))])*r.uniform(.82,1.18)*(.80+.34*(c.z-z0)/(z1-z0+.01));K[i*4:i*4+4,:3]=k;K[i*4:i*4+4,3]=1;i+=1
    me=bpy.data.meshes.new(name);me.vertices.add(m*4);me.vertices.foreach_set('co',A.ravel());me.loops.add(m*4);me.loops.foreach_set('vertex_index',np.arange(m*4));me.polygons.add(m);me.polygons.foreach_set('loop_start',np.arange(m)*4);me.update(calc_edges=True);a=me.color_attributes.new('col','FLOAT_COLOR','POINT');a.data.foreach_set('color',K.ravel());me.materials.append(LF);link(bpy.data.objects.new(name,me))
OAK={'spring':['#a4d066','#8cc055','#bfe07c'],'summer':['#5fa84c','#4c9440','#78bd58','#69ad50'],'fall':['#e58a30','#d4632c','#f0b13a','#c94a2a','#e8a03a'],'winter':None,'snow':None}[season]
MAP={'spring':['#ffd3e0','#ffb9d0','#fff0f4','#f7a8c4'],'summer':['#6fb558','#5aa24a','#8ac768'],'fall':['#d8432b','#ee6a2e','#b7322a','#f08a35'],'winter':None,'snow':None}[season]
def tree(px,d,h,seed,cols,bark='#6b5345',k=5,sz=.17,n=None,spread=.62,w=None):
    r=random.Random(seed);k=k+1 if bare else k;x=wx(px,d);z=hgt(x,d);b=Bag();tips=[];w=w or h*.034;t=h*.23;b.tube((x,d,z-.3),(x+.02*h,d,z+t),w*1.35,w,bark,10)
    for i in range(6):a=i*1.047+r.random();b.tube((x+math.cos(a)*w*2.1,d+math.sin(a)*w*2.1,z-.12),(x,d,z+t*.35),w*.32,w*.7,bark,6)
    p=Vector((x+.02*h,d,z+t))
    for i in range(4 if k>4 else 3):a=i*(6.283/(4 if k>4 else 3))+r.uniform(-.4,.4);v=Vector((math.cos(a)*.72,math.sin(a)*.5,1.05)).normalized();branch(b,tips,p,v,h*.2,w*.72,k-1,r,bark,snow,spread)
    b.obj('wood',V,True)
    if cols:leaves(tips,cols,n or 70,sz,h*.052,r,'lv',z+h*.24)
    elif snow:
        q=Bag();[q.ball(t_.x+r.gauss(0,.1),t_.y,t_.z+.04,r.uniform(.05,.12),'#ffffff',6,4,.6,.2,r) for t_,l in tips if r.random()<.55];q.obj('sn',VS,True)
def pine(px,d,h,seed,lit=False):
    r=random.Random(seed);x=wx(px,d);z=hgt(x,d);b=Bag();b.tube((x,d,z-.2),(x,d,z+h),h*.022,.01,'#6a4f3f',8);sn=Bag();T=[];lay=int(h*3.4)
    for i in range(lay):
        f=i/lay;zz=z+h*(.1+.88*f);rad=h*.245*(1-f)**.86+.06;m=int(9+13*(1-f))
        for j in range(m):
            a=6.283*j/m+i*.7+r.uniform(-.12,.12);L=rad*r.uniform(.82,1.1);e=Vector((x+math.cos(a)*L,d+math.sin(a)*L,zz-L*.34));T.append((Vector((x,d,zz)),e,L,a))
    m=len(T);A=[];K=[]
    for p,e,L,a in T:
        dirv=(e-p);side=Vector((-math.sin(a),math.cos(a),0))
        for q in range(64):
            t=r.random()**.7;c=p+dirv*t;ln=(.12+.15*(1-t))*h*.135;sd=1 if q%2 else -1;tip=c+side*sd*ln*r.uniform(.5,1)+dirv.normalized()*ln*.7+Vector((0,0,-ln*.32));w_=.03*h*.16+.016;up=Vector((0,0,1))*w_
            A+= [c-up,c+up,tip];g=np.array(lin(r.choice(['#2f6b4a','#3a7a55','#28603f','#478a5e']))[:3])*r.uniform(.8,1.2)*(.72+.5*t);K+=[(*g*.8,1),(*g*.8,1),(*g*1.25,1)]
        if snow and r.random()<.86:c=p+dirv*r.uniform(.5,.86);sn.ball(c.x,c.y,c.z+.05*h*.12+.03,L*.3*r.uniform(.8,1.15),'#ffffff',8,5,.34,.12,r)
    n_=len(A)//3;me=bpy.data.meshes.new('pn');me.vertices.add(n_*3);me.vertices.foreach_set('co',np.array([tuple(v) for v in A],np.float32).ravel());me.loops.add(n_*3);me.loops.foreach_set('vertex_index',np.arange(n_*3));me.polygons.add(n_);me.polygons.foreach_set('loop_start',np.arange(n_)*3);me.update(calc_edges=True);a_=me.color_attributes.new('col','FLOAT_COLOR','POINT');a_.data.foreach_set('color',np.array(K,np.float32).ravel());me.materials.append(LF);link(bpy.data.objects.new('pn',me));b.obj('pt',V,True)
    if snow:sn.obj('ps',VS,True)
tree(322,55,11.4,4,OAK,n=78,sz=.19)
pine(418,63.6,5.2,3);pine(1312,60,6.6,9);pine(1372,57,8.6,12);tree(1262,62.5,4.6,21,MAP,'#6f5a50',4,.12,60,.55)
tree(150,58,10,31,OAK,n=66,sz=.19);pine(40,60,8,33);pine(232,62,6,35);tree(1500,57,10.2,41,OAK,n=70,sz=.19);tree(1610,60,6,43,MAP,'#6f5a50',4,.14,60);pine(1448,62,6.2,47)
# shrubs and reeds along the edge
RD=Bag()
for c0,n in((468,30),(1180,34),(1120,14),(250,26),(700,12),(1560,30)):
    for i in range(n):
        d=67.6+R.uniform(-.9,1.6);x=wx(c0,d)+R.gauss(0,1.7);d=shore(x)+R.uniform(-.5,1.1);h=R.uniform(1,2);l=R.gauss(0,.12);cg=R.choice(['#7aa34c','#8fb65a','#6b9344'] if not bare else ['#c2a870','#b0955f','#cdb682']);RD.tube((x,d,-.2),(x+l,d,h),.035,.012,cg,4)
        for q in range(2):a=R.gauss(0,.5);RD.tube((x,d,0),(x+a*.6,d,h*R.uniform(.55,.9)),.04,.006,cg,3)
        if i%2==0:RD.tube((x+l,d,h-.05),(x+l*1.1,d,h+.34),.07,.07,'#7a4a2b',6);
        if snow and i%2==0:RD.ball(x+l*1.1,d,h+.4,.09,'#ffffff',5,4,.8)
RD.obj('reeds',V)
# ---- dock with a T at the end
D=Bag();dx=wx(640,72);y0=shore(dx)-1.6;wd='#f8fbff' if snow else '#c9a877'
for i in range(38):
    y=y0+i*.42;D.box(dx,y,.86,2.3,.38,.1,'#ffffff' if snow else R.choice(['#cfae7c','#c3a06f','#d6b788','#bb9866']),0)
for i in range(26):D.box(dx-4.6+i*.37,y0+16.6,.86,.34,2.4,.1,'#ffffff' if snow else R.choice(['#cfae7c','#c3a06f','#d6b788','#bb9866']))
D.box(dx,y0+8,.72,2.1,16,.12,'#8f7350');D.box(dx,y0+16.6,.72,9.4,2.2,.12,'#8f7350')
LP=[]
for yy in(1.5,6.5,11.5,15.4):
    for sx in(-1,1):D.cyl(dx+sx*1.2,y0+yy,-.6,.11,2.5,'#8b7255',8);LP.append((dx+sx*1.2,y0+yy,1.98))
for sx in(-1,1):
    for q in(15.5,17.7):D.cyl(dx+sx*4.6,y0+q,-.6,.11,2.5,'#8b7255',8)
    LP.append((dx+sx*4.6,y0+15.5,1.98))
if snow:[D.ball(p[0],p[1],p[2]-.04,.16,'#ffffff',7,5,.6) for p in LP]
D.obj('dock',V)
# ---- lakeside chairs, a bench, lamps along the path, and a few plastic flamingos
def chair3(px,d,c,rot):
    b=Bag();f=1.5
    for i in range(5):b.add([(-.34+i*.15,.28,.36),(-.22+i*.15,.28,.36),(-.23+i*.158,.62,1.12-abs(i-2)*.05),(-.37+i*.158,.62,1.12-abs(i-2)*.05),(-.34+i*.15,.32,.36),(-.22+i*.15,.32,.36),(-.23+i*.158,.66,1.12-abs(i-2)*.05),(-.37+i*.158,.66,1.12-abs(i-2)*.05)],[(0,1,2,3),(7,6,5,4),(3,2,6,7),(0,3,7,4),(1,5,6,2)],c)
    for i in range(5):b.add([(-.36,-.42+i*.155,.44-i*.02),(.36,-.42+i*.155,.44-i*.02),(.36,-.30+i*.155,.425-i*.02),(-.36,-.30+i*.155,.425-i*.02),(-.36,-.42+i*.155,.40-i*.02),(.36,-.42+i*.155,.40-i*.02),(.36,-.30+i*.155,.385-i*.02),(-.36,-.30+i*.155,.385-i*.02)],[(0,1,2,3),(4,5,1,0),(5,6,2,1),(3,7,4,0)],c)
    for sx in(-1,1):b.box(sx*.43,-.02,.62,.15,.86,.045,c);b.box(sx*.40,-.36,0,.07,.1,.62,c);b.box(sx*.40,.42,0,.07,.1,.62,c)
    if snow:b.ball(0,-.08,.44,.4,'#ffffff',10,6,.26,.05);b.ball(-.43,0,.66,.17,'#ffffff',7,5,.3);b.ball(.43,0,.66,.17,'#ffffff',7,5,.3);b.ball(0,.62,1.13,.32,'#ffffff',9,5,.2)
    o=b.obj('chair',V);x=wx(px,d);o.location=(x,d,hgt(x,d));o.scale=(f,f,f);o.rotation_euler=(0,0,rot)
chair3(772,63.6,'#d9482f',2.75);chair3(804,63.2,'#f2b42c',3.35);chair3(1040,60.6,'#3f8f5a',2.9);chair3(1070,60.2,'#d9482f',3.5)
def lamp3(px,d):
    x=wx(px,d);z=hgt(x,d);b=Bag();b.cyl(x,d,z,.13,.5,'#2f3b40',10);b.cyl(x,d,z+.4,.055,3.1,'#2f3b40',8);b.cyl(x,d,z+3.42,.16,.08,'#2f3b40',10,.2);b.lathe(x,d,z+3.95,[(.27,0),(.05,.22),(.001,.26)],10,'#2f3b40')
    if snow:b.ball(x,d,z+4.1,.24,'#ffffff',9,5,.45)
    b.obj('lp',V,True);g=Bag();g.lathe(x,d,z+3.5,[(.15,0),(.23,.45),(.001,.46)],10,'#fff4d8');g.obj('gl',mat('gl','#fff1d0',.4,.3,0,'#ffcf86',7),True,group='lamp');pt(x,d-.32,z+3.6,1500);LAMPS.append((x,d,z+3.72))
LAMPS=[]
def pt(x,y,z,e,c='#ffcb86',r=.22):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin(c)[:3];l.shadow_soft_size=r;o=link(bpy.data.objects.new('p',l));o.location=(x,y,z);o.lightgroup='lamp'
for px in(95,232,470,585,722,868,1004,1134,1240,1395,1560):lamp3(px,min(65.4,path_d(wx(px,57))+2.9))
gb=Bag()
for x,y,z in LP:gb.ball(x,y,z+.12,.13,'#fff4d8',8,6);pt(x,y-.2,z+.25,90,r=.1)
gb.obj('dl',mat('gl','#fff1d0'),True,group='lamp')
def flam(px,d,rot,k=1):
    b=Bag();P='#ff6f9f';P2='#ff94b8';b.ball(0,0,.95,.3,P,10,8,.72);b.add([(-.62,0,1.02),(-.2,.12,1.08),(-.2,-.12,1.08),(-.2,0,.86)],[(0,2,1),(0,3,2),(0,1,3)],P2);pts=[(.22,0,1.05),(.4,0,1.22),(.36,0,1.42),(.24,0,1.58),(.28,0,1.74),(.42,0,1.78)]
    for p,q in zip(pts[:-1],pts[1:]):b.tube(p,q,.065,.06,P,7)
    b.ball(.42,0,1.77,.095,P,8,6);b.tube((.49,0,1.76),(.62,0,1.66),.05,.02,'#2b2326',6);[b.tube((sx*.07,0,0),(sx*.07,0,.75),.018,.018,'#8d9499',5) for sx in(-1,1)]
    if snow:b.ball(-.05,0,1.14,.22,'#ffffff',8,5,.35)
    o=b.obj('fl',V,True);x=wx(px,d);o.location=(x,d,hgt(x,d));o.scale=(k,k,k);o.rotation_euler=(0,0,rot)
for px,d,r_ in((1150,55.5,.3),(1176,53.6,2.7),(1197,56.2,-.2),(1220,54.2,3.4)):flam(px,d,r_,1.12)
import json
if len(sys.argv)>5:
    pj=lambda x,y,z:[round(820+900*x/y,1),round(HZ+900*(CAMH-z)/y,1)]
    json.dump({'shore':[pj(x,shore(x)+.35,-.05) for x in np.linspace(-66,66,133)],'path':[pj(x,path_d(x),hgt(x,path_d(x))) for x in np.linspace(-60,60,121)],'lamps':[pj(*l) for l in LAMPS],'dock':[pj(x,y,z+.12) for x,y,z in LP]},open(sys.argv[5],'w'))
render(out,SPP)

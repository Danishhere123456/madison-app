import sys;from kit import *
season=sys.argv[1];SPP=int(sys.argv[2]);scale=float(sys.argv[3]);out=sys.argv[4]
snow=season=='snow';bare=season in('snow','winter');R=random.Random(11);random.seed(11);MATS.clear();s=reset();lights();cam(sc=scale,h=620);border(96,612,340/1640,1300/1640,620);s.cycles.sample_clamp_indirect=4;N=np.random.default_rng(5)
V=vcol();VS=vcol('smooth',.92,.1);LF=vcol('leaf',.8,.12,.28)
wx=lambda px,d:(px-820)*d/900# picture column to metres at a distance
FP=(wx(905,49.5),49.5);BL=(wx(985,33),33)
def shore(x):return 67.5+1.6*math.sin(x*.075+.6)+.7*math.sin(x*.19+2)+.35*math.sin(x*.47)
def path_d(x):return 55.5-5.5*math.tanh((x-6)/22)+1.1*math.sin(x*.09+.4)
def x2(y):
    t=max(0,min(1,(y-17)/37.5));return -.6-9.6*(t*t*(3-2*t))+.5*math.sin(y*.21)
def near2(x,y):return abs(x-x2(y)) if y<56.5 else 99
def clear(x,y,m=0):# keep grass and flowers off the paths, the fire circle and the blanket
    return abs(y-path_d(x))>2.2+m and near2(x,y)>.95+m and math.hypot(x-FP[0],(y-FP[1])*.8)>2.6+m and not(season in('spring','summer') and abs(x-BL[0])<1.5+m and abs(y-BL[1])<1.3+m)
def hgt(x,y):
    e=shore(x)-y;k=max(0,min(1,(e+.6)/2.2));z=-.35+k*.95+.012*max(0,e)+.34*noise.noise((x*.05,y*.06,3))+.05*noise.noise((x*.21,y*.21,9))
    if snow and e>.6:z+=.16+.17*noise.noise((x*.13,y*.09,5))+.05*noise.noise((x*.5,y*.35,7))
    p=abs(y-path_d(x))
    if p<2.4:z-=.07*(1-p/2.4)*(2.2 if snow else 1)
    p=near2(x,y)
    if p<1.1:z-=.05*(1-p/1.1)*(3 if snow else 1)
    p=math.hypot(x-FP[0],(y-FP[1])*.8)
    if p<3:z-=.04*(1-p/3)*(3 if snow else 1)
    # the lawn rises a little towards the front, so it fills the foot of the picture
    return z+max(0,(30-y)/13)**2*.12
# lawn
GREEN={'spring':('#7dba55','#5fa045','#9ccc6c'),'summer':('#6cab4c','#4f8f3d','#8dc163'),'fall':('#7fae45','#639538','#9fbf58'),'winter':('#72a554','#598b43','#8fb868'),'snow':('#f7fafd','#eef4fa','#ffffff')}[season]
g0,g1,g2=[np.array(lin(c)[:3]) for c in GREEN];pc=np.array(lin('#d3dfec' if snow else '#dcc9a0')[:3])
xs=np.linspace(-46,46,521);ys=np.concatenate([np.linspace(11.3,40,196,endpoint=False),np.linspace(40,72,200)]);V_=[];C_=[]
for y in ys:
    for x in xs:
        V_.append((x,y,hgt(x,y)));q=.5+.5*noise.noise((x*.09,y*.13,1));r=.5+.5*noise.noise((x*.4,y*.6,4));q=max(0,min(1,(q-.22)*1.75));c=g0*(1-q*.8)+g1*q*.8+(g2-g0)*r*.25;p=abs(y-path_d(x))
        k=max(0,min(1,(2.1-p)/.35));c=c*(1-k)+pc*(.94+.12*r)*k;k=.8*max(0,min(1,(1.05-near2(x,y))/.3));c=c*(1-k)+pc*(.80+.12*r)*k;k=max(0,min(1,(2.7-math.hypot(x-FP[0],(y-FP[1])*.8))/.5));c=c*(1-k)+pc*(.90+.12*r)*k;e=shore(x)-y
        if e<.9 and not snow:t=min(1,(.9-e)/.6);c=c*(1-t)+np.array(lin('#9c8f73')[:3])*t
        C_.append((*c,1))
n=len(xs);F_=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(ys)-1) for i in range(n-1)];me=bpy.data.meshes.new('lawn');me.from_pydata(V_,[],F_);a=me.color_attributes.new('col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.array(C_,np.float32).ravel());me.materials.append(VS);me.shade_smooth();link(bpy.data.objects.new('lawn',me))
# grass blades, all in one mesh
def blades(cnt,cols,h0,h1,wd,keep,lean=.5,dmin=12.4,clump=1):
    P=[];C=[]
    while len(P)<cnt:
        y=dmin+(67-dmin)*R.random()**.8;x=(R.random()*2-1)*(y*.56+1.5)
        if not clear(x,y) or y>shore(x)-.7 or not keep(x,y):continue
        for _ in range(clump):P.append((x+R.gauss(0,.09)*clump**.4,y+R.gauss(0,.09)*clump**.4));C.append(R.random())
    m=len(P);A=np.zeros((m*3,3),np.float32);K=np.zeros((m*3,4),np.float32);cl=[np.array(lin(c)[:3]) for c in cols]
    for i,(x,y) in enumerate(P):
        z=hgt(x,y);h=R.uniform(h0,h1);an=R.random()*6.28;l=h*R.uniform(.05,lean);w=wd*R.uniform(.7,1.3);ca,sa=math.cos(an),math.sin(an);A[i*3]=(x-w,y,z-.02);A[i*3+1]=(x+w,y,z-.02);A[i*3+2]=(x+ca*l,y+sa*l,z+h);c=cl[int(C[i]*len(cl))]*R.uniform(.85,1.15);q=.5+.5*noise.noise((x*.09,y*.13,1));q=max(0,min(1,(q-.22)*1.75));c=c*(1.12-.36*q);K[i*3,:3]=K[i*3+1,:3]=c*.72;K[i*3+2,:3]=c*1.22;K[i*3:i*3+3,3]=1
    me=bpy.data.meshes.new('grass');me.vertices.add(m*3);me.vertices.foreach_set('co',A.ravel());me.loops.add(m*3);me.loops.foreach_set('vertex_index',np.arange(m*3));me.polygons.add(m);me.polygons.foreach_set('loop_start',np.arange(m)*3);me.update(calc_edges=True);a=me.color_attributes.new('col','FLOAT_COLOR','POINT');a.data.foreach_set('color',K.ravel());me.materials.append(LF);link(bpy.data.objects.new('grass',me))
if not snow:
    blades(190000,GREEN,.10,.24,.022,lambda x,y:True,.6);blades(26000,GREEN[1:]+GREEN[2:],.26,.46,.028,lambda x,y:noise.noise((x*.16,y*.22,21))>.12,.55,clump=6)
else:blades(2600,['#b7a273','#9c8a5e','#8fa066'],.3,.62,.022,lambda x,y:noise.noise((x*.16,y*.22,21))>.2,.45,clump=9)
FL=Bag()
def bloom(x,y,c,h,r):
    z=hgt(x,y);FL.tube((x,y,z),(x,y,z+h),.012,.01,'#5f9443',3)
    for i in range(5):a=i*1.257;FL.ball(x+math.cos(a)*r,y+math.sin(a)*r*.6,z+h+math.sin(a)*r*.75,r*.62,c,5,3,.8)
    FL.ball(x,y-.02,z+h,r*.5,'#f6d04d' if c!='#f6d04d' else '#8a5a2c',5,3)
def tulip(x,y,c,h):
    z=hgt(x,y);FL.tube((x,y,z),(x,y,z+h),.016,.014,'#5f9443',4);FL.ball(x,y,z+h+.07,.085,c,7,5,1.35)
    for i in range(3):a=i*2.09;FL.tube((x+math.cos(a)*.05,y+math.sin(a)*.05,z+h+.10),(x+math.cos(a)*.075,y+math.sin(a)*.075,z+h+.22),.045,.004,c,5)
    for q in(-1,1):FL.add([(x,y,z),(x+q*.16,y-.02,z+h*.62),(x+q*.05,y,z+h*.2)],[(0,1,2)],'#6ba552')
def daisy(x,y,c,h,r):
    z=hgt(x,y);FL.tube((x,y,z),(x,y,z+h),.014,.012,'#5f9443',3);up=.35
    for i in range(9):a=i*.698;FL.ball(x+math.cos(a)*r,y-.02+math.sin(a)*r*.45,z+h+math.sin(a)*r*.9,r*.46,c,6,4,.6)
    FL.ball(x,y-.05,z+h,r*.46,'#f4b93a',7,5)
def spire(x,y,c,h):
    z=hgt(x,y);FL.tube((x,y,z),(x,y,z+h),.016,.01,'#5f9443',4)
    for i in range(15):t=i/14;a=i*2.4;q=.085*(1-t*.7);FL.ball(x+math.cos(a)*q,y+math.sin(a)*q,z+h*(.38+.62*t),.052*(1-t*.55),c,5,4)
def bush(px,d,rr,c,dots,n=420):
    x,b=wx(px,d),Bag();q=Bag()
    for i in range(16):a=i*2.4;t=(i/16)**.5;b.ball(x+math.cos(a)*rr*t*.95,d+math.sin(a)*rr*t*.7,hgt(x,d)+rr*(.62-.34*t),rr*(.52-.12*t),c[i%len(c)],10,7,.9,.12,R)
    b.obj('bush',VS,True)
    for i in range(n):
        a,t=R.random()*6.28,R.random()**.5;u,v=x+math.cos(a)*rr*1.25*t,d-rr*.35+math.sin(a)*rr*.75*t;zz=hgt(x,d)+rr*(1.15-.72*t*t)+R.gauss(0,.03)
        if dots:q.ball(u,v,zz,R.uniform(.045,.075)*(1.5 if rr>1 else 1),R.choice(dots),6,4,.9)
    q.obj('bd',V) if dots else 0
SPR=['#ff8fb1','#ffd34d','#ffffff','#e8586f','#b98ae8','#ff9f5a'];SUM=['#ffffff','#f6c93d','#e96aa8','#f0774a','#8f7be8','#ffffff']
if season in('spring','summer'):
    kinds=[(tulip,.42,.6),(daisy,.36,.55),(spire,.6,.85)] if season=='spring' else [(daisy,.4,.66),(spire,.62,.95),(daisy,.36,.55)]
    def bed(cx,cy,sx,sy,n,k,cs):
        for i in range(n):
            x,y=cx+R.gauss(0,sx),cy+R.gauss(0,sy)
            if clear(x,y,.12) and y<shore(x)-1.2:
                f,h0,h1=kinds[k%3];c=R.choice(cs);h=R.uniform(h0,h1);f(x,y,c,h,R.uniform(.085,.115)) if f is daisy else f(x,y,c,h)
    P_=SPR if season=='spring' else SUM
    for q,y in enumerate(np.linspace(18,52,15)):# along the stone path
        for sd in(-1,1):bed(x2(y)+sd*(1.75+.2*R.random()),y,.34,.75,15,q+(sd>0),[P_[(q+(sd>0)*2)%6],P_[(q+3)%6]])
    for px,d,n,k in((470,21,30,1),(560,27,26,0),(520,39,20,2),(930,20,34,2),(1060,24,34,0),(1150,29,30,1),(880,27,24,1),(1120,41,20,2),(1020,45,16,0)):bed(wx(px,d),d,.9 if d<30 else 1.4,.8,n,k,[P_[(k*2+int(px)%5)%6],P_[(k+int(px)%3)%6]])
    for k in range(16):
        cy=R.uniform(24,58);cx=(R.random()*2-1)*cy*.5;c=R.choice(P_)
        for i in range(R.randint(6,16)):
            x,y=cx+R.gauss(0,1.5),cy+R.gauss(0,1.1)
            if clear(x,y,.1) and y<shore(x)-1:bloom(x,y,c,R.uniform(.22,.40),R.uniform(.07,.10))
    bush(410,22,1.0,['#4f9443','#5ea450','#478a3d'],['#ff9ec0','#ffc4d8','#f884ad'] if season=='spring' else ['#8fb0f2','#b7c8fa','#a48fee'],520);bush(1245,23.5,1.05,['#4f9443','#5ea450','#478a3d'],['#fff2f6','#ffd6e4'] if season=='spring' else ['#f28db4','#ffc0d6','#e8689a'],520)
if season=='fall':
    PK=Bag()
    def pumpkin(x,y,r,c):
        z=hgt(x,y)+r*.72
        for i in range(9):a=i*.698;PK.ball(x+math.cos(a)*r*.40,y+math.sin(a)*r*.40,z,r*.66,c,10,8,1.12)
        PK.tube((x,y,z+r*.6),(x+r*.12,y,z+r*1.02),r*.13,r*.08,'#6d7a3a',6)
    for px,d,r_,c in((585,21,.52,'#e8782a'),(622,20,.36,'#f09a3e'),(560,22.4,.30,'#f4e3c4'),(1012,26,.55,'#e8782a'),(1052,25,.40,'#d9601f'),(1085,26.4,.31,'#f4e3c4'),(985,27.5,.33,'#f09a3e'),(855,44,.5,'#e8782a'),(838,43.3,.36,'#f09a3e'),(700,53,.45,'#d9601f')):pumpkin(wx(px,d),d,r_,c)
    PK.obj('pumpkins',VS,True);HB=Bag()
    for px,d,zz in((1120,33,0),(1163,33.6,0),(1140,33.4,.82)):
        x=wx(px,d);HB.box(x,d,hgt(x,d)+zz,1.35,.8,.8,'#d9b257',.12)
        for i in range(120):u,v,w_=R.uniform(-.7,.7),R.uniform(-.42,.42),R.uniform(0,.85);HB.tube((x+u,d-.4+v*.1,hgt(x,d)+zz+w_),(x+u+R.gauss(0,.13),d-.46,hgt(x,d)+zz+w_+R.gauss(0,.06)),.012,.006,R.choice(['#e8c76a','#c99f46','#f0d684']),3)
    HB.obj('hay',V)
    for px,d,rr,c in((410,22,.85,['#c9432c','#e2662f','#b13426']),(470,24,.6,['#e6a32e','#f2bd45','#d98c22']),(1245,23.5,.9,['#e6a32e','#f2bd45','#d98c22']),(1190,25,.6,['#a13a6b','#c25486','#8c2f5b']),(690,20,.5,['#c9432c','#e2662f','#b13426'])):bush(px,d,rr,['#5c8a3f','#6b9a48'],c,900)
if season in('winter','snow'):# winterberries, golden grasses and evergreen domes keep the cold months warm
    G=['#3f7050','#4a7d59','#366348']
    for px,d,rr in((410,22,.95),(1245,23.5,1.0),(500,40,.75),(1190,39,.8),(655,26,.42),(850,24,.46)):bush(px,d,rr,G,['#d8342c','#e8483a','#c42a26'],170 if rr>.9 else 90)
    if snow:
        q=Bag()
        for px,d,rr in((410,22,.95),(1245,23.5,1.0),(500,40,.75),(1190,39,.8),(655,26,.42),(850,24,.46)):
            x=wx(px,d)
            for i in range(9):a=i*2.4;t=(i/9)**.5;q.ball(x+math.cos(a)*rr*t*.8,d+math.sin(a)*rr*t*.5,hgt(x,d)+rr*(1.10-.36*t),rr*.40,'#ffffff',10,6,.42,.1,R)
        q.obj('bsn',VS,True)
    OG=Bag()
    for px,d in((495,24),(1165,26),(640,18.5),(1030,19.5),(930,34),(585,31),(1105,15.5),(520,15)):
        x=wx(px,d)
        for i in range(150):a=R.gauss(0,.42);b_=R.gauss(0,.3);h=R.uniform(.7,1.35);u=x+R.gauss(0,.16);OG.tube((u,d+b_*.3,hgt(x,d)),(u+a*.35,d+b_*.35,hgt(x,d)+h*.72),.014,.010,R.choice(['#d8b66a','#c9a557','#e6cb86']),3);OG.tube((u+a*.35,d+b_*.35,hgt(x,d)+h*.72),(u+a*.75,d+b_*.5,hgt(x,d)+h),.013,.004,R.choice(['#e6cb86','#f0dca4']),3)
    OG.obj('ogr',V)
    if snow:# a snowman by the path, and a sled
        x,y=wx(1062,31),31;z=hgt(x,y);SM=Bag();[SM.ball(x,y,z+h,r,'#ffffff',18,12,.94,.03,R) for h,r in((.48,.62),(1.28,.44),(1.88,.30))]
        SM.obj('sm',VS,True);q=Bag();[q.ball(x+dx,y-.28,z+1.96,.035,'#23262b',6,4) for dx in(-.10,.10)];[q.ball(x,y-.43,z+h,.04,'#23262b',6,4) for h in(1.12,1.30,1.48)];q.tube((x,y-.27,z+1.86),(x+.03,y-.58,z+1.82),.05,.006,'#f08030',7)
        [q.ball(x+math.cos(a*.314)*.31,y+math.sin(a*.314)*.31,z+1.62,.085,'#c5202a',7,5,.8) for a in range(20)];q.tube((x+.17,y-.30,z+1.60),(x+.24,y-.36,z+1.14),.075,.085,'#c5202a',6);q.cyl(x,y,z+2.09,.34,.05,'#2b2f38',14);q.cyl(x,y,z+2.12,.21,.34,'#2b2f38',14);q.cyl(x,y,z+2.13,.218,.08,'#c5202a',14)
        for sd in(-1,1):q.tube((x+sd*.36,y,z+1.38),(x+sd*.95,y-.1,z+1.72),.028,.014,'#6b4a35',5);q.tube((x+sd*.78,y-.07,z+1.62),(x+sd*.98,y-.1,z+1.56),.014,.008,'#6b4a35',4)
        q.obj('smd',V);SL=Bag();x,y=wx(588,34),34;z=hgt(x,y)+.12;[SL.box(x+dx,y,z+.2,.13,1.3,.04,'#b9814b',.5) for dx in(-.26,-.09,.09,.26)];[SL.tube((x+dx-.3,y-.55,z),(x+dx+.3,y+.55,z),.03,.03,'#a8322c',5) for dx in(-.24,.24)];SL.obj('sled',V)
FL.obj('blooms',V) if FL.v else 0
if season in('fall','winter'):
    L_=Bag();
    for i in range(5600 if season=='fall' else 260):
        y=R.uniform(16,66);x=(R.random()*2-1)*y*.55
        if season=='fall' and R.random()<.55:x=wx(470,54)+R.gauss(0,5.5);y=51+R.gauss(0,7)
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
tree(447,54,8.4,4,OAK,n=78,sz=.16);pine(366,61,4.6,33);pine(520,63.4,3.4,3);pine(1214,58.5,4.5,12);pine(1283,61,3.5,9);tree(1150,61.5,4.5,21,MAP,'#6f5a50',4,.12,60,.55)
# shrubs and reeds along the edge
RD=Bag()
for c0,n in((545,22),(1085,16),(1190,26),(715,12),(395,26),(985,12)):
    for i in range(n):
        d=67.6+R.uniform(-.9,1.6);x=wx(c0,d)+R.gauss(0,1.7);d=shore(x)+R.uniform(-.5,1.1);h=R.uniform(1,2);l=R.gauss(0,.12);cg=R.choice(['#7aa34c','#8fb65a','#6b9344'] if not bare else ['#c2a870','#b0955f','#cdb682']);RD.tube((x,d,-.2),(x+l,d,h),.035,.012,cg,4)
        for q in range(2):a=R.gauss(0,.5);RD.tube((x,d,0),(x+a*.6,d,h*R.uniform(.55,.9)),.04,.006,cg,3)
        if i%2==0:RD.tube((x+l,d,h-.05),(x+l*1.1,d,h+.34),.07,.07,'#7a4a2b',6);
        if snow and i%2==0:RD.ball(x+l*1.1,d,h+.4,.09,'#ffffff',5,4,.8)
RD.obj('reeds',V)
def pt(x,y,z,e,c='#ffcb86',r=.22):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin(c)[:3];l.shadow_soft_size=r;o=link(bpy.data.objects.new('p',l));o.location=(x,y,z);o.lightgroup='lamp'
# ---- dock with a T at the end
D=Bag();dx=wx(628,72);y0=shore(dx)-1.6;wd='#f8fbff' if snow else '#c9a877'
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
for px,d,c,ro in((850,50.4,'#d9482f',1.15),(868,53.2,'#f2b42c',2.35),(944,53.4,'#3f8f5a',-2.3),(961,50.2,'#3b7fc4',-1.1)):chair3(px,d,c,ro+3.14159 if 0 else ro)
# the fire pit: a ring of stones and crossed logs. The flames themselves are painted live.
FR=Bag();fz=hgt(*FP)
for i in range(13):a=i*.4833;FR.ball(FP[0]+math.cos(a)*.86,FP[1]+math.sin(a)*.86,fz+.12,.25,R.choice(['#9b948b','#84807b','#b0a89b','#8f8880']),9,6,.78,.18,R)
if snow:[FR.ball(FP[0]+math.cos(i*.4833)*.9,FP[1]+math.sin(i*.4833)*.9,fz+.29,.19,'#ffffff',8,5,.4) for i in range(13) if i%3]
for i in range(5):a=i*1.257+.3;FR.tube((FP[0]+math.cos(a)*.55,FP[1]+math.sin(a)*.55,fz+.05),(FP[0]-math.cos(a)*.06,FP[1]-math.sin(a)*.06,fz+.52),.085,.07,'#6a4a34',7)
FR.obj('firepit',V,True)
# string lights between posts, over the chairs
SB=Bag();SW=Bag();PO=[(778,56.5),(905,59.5),(1040,56.5)];PT=[]
for px,d in PO:x=wx(px,d);z=hgt(x,d);SW.cyl(x,d,z,.075,3.55,'#6b5340',8);PT.append(Vector((x,d,z+3.5)))
def strand(a,b,sag,n):
    L=None
    for i in range(n*2+1):
        t=i/(n*2);p=a.lerp(b,t);p.z-=sag*4*t*(1-t)
        if L is not None:SW.tube(L,p,.014,.014,'#4a4038',4)
        if i%2:SB.ball(p.x,p.y,p.z-.12,.105,'#fff1cf',8,6,1.15);BULB.append((p.x,p.y,p.z-.12))
        L=p
BULB=[]
strand(PT[0],PT[1],.62,8);strand(PT[1],PT[2],.62,8)
if snow:[SW.ball(p.x,p.y,p.z+.08,.13,'#ffffff',8,5,.6) for p in PT]
SW.obj('posts',V);
# a bench beside the stone path, a blanket and basket in the warm months
BN=Bag();x,y=wx(560,48.5),48.5;z=hgt(x,y)
for i in range(4):BN.box(x,y-.24+i*.15,z+.62,2.3,.12,.05,'#b9814b' if not snow else '#ffffff')
for i in range(3):BN.box(x,y+.36,z+.84+i*.19,2.3,.05,.13,'#b9814b')
for q in(-1,1):BN.box(x+q*.95,y,z,.09,.62,.62,'#3a4247');BN.box(x+q*.95,y+.34,z+.5,.09,.08,.85,'#3a4247')
BN.obj('bench',V)
if season in('spring','summer'):
    PB=Bag();u,v=BL;n=10
    for i in range(n):
        for j in range(n):a,b=u-1.25+i*.25,v-1.05+j*.21;c='#ffffff' if (i+j)%2 else ('#e4574f' if season=='summer' else '#5f9fd8');PB.add([(a,b,hgt(a,b)+.10),(a+.25,b,hgt(a+.25,b)+.10),(a+.25,b+.21,hgt(a+.25,b+.21)+.10),(a,b+.21,hgt(a,b+.21)+.10)],[(0,1,2,3)],c)
    z=hgt(u,v)+.12;PB.box(u+.55,v+.3,z,.72,.46,.36,'#c89552',.25,top='#b07f40');[PB.tube((u+.55+math.cos(a*.35)*.32,v+.3,z+.36+math.sin(a*.35)*.32),(u+.55+math.cos((a+1)*.35)*.32,v+.3,z+.36+math.sin((a+1)*.35)*.32),.03,.03,'#a8763a',5) for a in range(9)]
    PB.ball(u-.5,v-.2,z+.12,.14,'#d8342c',9,6);PB.ball(u-.25,v-.32,z+.12,.13,'#f0a32e',9,6);PB.ball(u-.62,v-.42,z+.12,.13,'#8cc04a',9,6);PB.obj('picnic',V)
# stepping stones up to the shore path
PL=[];SS=Bag();y=12.6;k=0
while y<54:
    x=x2(y)+(.16 if k%2 else -.16);r_=R.uniform(.40,.50);z=hgt(x,y);n=9;pr=[(x+math.cos(a*6.283/n)*r_*R.uniform(.86,1.12)*1.15,y+math.sin(a*6.283/n)*r_*R.uniform(.86,1.12)*.92) for a in range(n)];c=R.choice(['#d6cdbd','#c6bcab','#dfd7c8','#b9b1a4'] if not snow else ['#cfd8e2','#c3ccd8','#dbe3ec']);V__=[(a,b,z-.05) for a,b in pr]+[(a,b,z+.09) for a,b in pr]+[(x,y,z+.10)];SS.add(V__,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[(i+n,(i+1)%n+n,2*n) for i in range(n)],c);y+=1.12;k+=1
SS.obj('steps',V)
# small lanterns along both sides of the stone path
LA=Bag();LG=Bag()
for i,y in enumerate((15.5,20,25.5,32,39.5,48)):
    for sd in(-1,1):
        x=x2(y+ (1.2 if sd>0 else 0))+sd*1.5;yy=y+(1.2 if sd>0 else 0);z=hgt(x,yy);LA.box(x,yy,z,.24,.24,.05,'#2f3b40');[LA.box(x+a*.10,yy+b*.10,z+.05,.025,.025,.34,'#2f3b40') for a in(-1,1) for b in(-1,1)];LA.prism(x,yy,z+.38,.30,.30,.13,'#2f3b40' if not snow else '#ffffff',0,.14);LG.cyl(x,yy,z+.06,.065,.22,'#fff4d8',9);pt(x,yy-.1,z+.36,46,r=.08);PL.append((x,yy,z+.18))
LA.obj('lanterns',V)
def lamp3(px,d):
    x=wx(px,d);z=hgt(x,d);b=Bag();b.cyl(x,d,z,.13,.5,'#2f3b40',10);b.cyl(x,d,z+.4,.055,3.1,'#2f3b40',8);b.cyl(x,d,z+3.42,.16,.08,'#2f3b40',10,.2);b.lathe(x,d,z+3.95,[(.27,0),(.05,.22),(.001,.26)],10,'#2f3b40')
    if snow:b.ball(x,d,z+4.1,.24,'#ffffff',9,5,.45)
    b.obj('lp',V,True);g=Bag();g.lathe(x,d,z+3.5,[(.15,0),(.23,.45),(.001,.46)],10,'#fff4d8');g.obj('gl',mat('gl','#fff1d0',.4,.3,0,'#ffcf86',7),True,group='lamp');pt(x,d-.32,z+3.6,1500);LAMPS.append((x,d,z+3.72))
LAMPS=[]
for px in(405,590,712,1100,1262):lamp3(px,min(65.4,path_d(wx(px,57))+2.9))
for px,d in((690,31),(615,44)):lamp3(px,d) if 0 else 0
LG.obj('lanternglow',mat('gl','#fff1d0',.4,.3,0,'#ffcf86',7),True,group='lamp');SB.obj('bulbs',mat('gl','#fff1d0',.4,.3,0,'#ffcf86',7),True,group='lamp');[pt(*b,55,r=.12) for b in BULB[::2]];pt(FP[0],FP[1],hgt(*FP)+.55,900,'#ff9a48',.3)
gb=Bag()
for x,y,z in LP:gb.ball(x,y,z+.12,.13,'#fff4d8',8,6);pt(x,y-.2,z+.25,90,r=.1)
gb.obj('dl',mat('gl','#fff1d0'),True,group='lamp')
def flam(px,d,rot,k=1):
    b=Bag();P='#ff6f9f';P2='#ff94b8';b.ball(0,0,.95,.3,P,10,8,.72);b.add([(-.62,0,1.02),(-.2,.12,1.08),(-.2,-.12,1.08),(-.2,0,.86)],[(0,2,1),(0,3,2),(0,1,3)],P2);pts=[(.22,0,1.05),(.4,0,1.22),(.36,0,1.42),(.24,0,1.58),(.28,0,1.74),(.42,0,1.78)]
    for p,q in zip(pts[:-1],pts[1:]):b.tube(p,q,.065,.06,P,7)
    b.ball(.42,0,1.77,.095,P,8,6);b.tube((.49,0,1.76),(.62,0,1.66),.05,.02,'#2b2326',6);[b.tube((sx*.07,0,0),(sx*.07,0,.75),.018,.018,'#8d9499',5) for sx in(-1,1)]
    if snow:b.ball(-.05,0,1.14,.22,'#ffffff',8,5,.35)
    o=b.obj('fl',V,True);x=wx(px,d);o.location=(x,d,hgt(x,d));o.scale=(k,k,k);o.rotation_euler=(0,0,rot)
for px,d,r_ in((1052,42.5,.3),(1085,40.5,2.7),(1108,43.5,-.2),(1134,41.5,3.4)):flam(px,d,r_,1.05)
import json
if len(sys.argv)>5:
    pj=lambda x,y,z:[round(820+900*x/y,1),round(HZ+900*(CAMH-z)/y,1)]
    json.dump({'shore':[pj(x,shore(x)+.35,-.05) for x in np.linspace(-66,66,133)],'path':[pj(x,path_d(x),hgt(x,path_d(x))) for x in np.linspace(-60,60,121)],'lamps':[pj(*l) for l in LAMPS],'dock':[pj(x,y,z+.12) for x,y,z in LP],'bulbs':[pj(*b) for b in BULB],'lanterns':[pj(*b) for b in PL],'fire':pj(FP[0],FP[1],hgt(*FP)+.18),'steps':[pj(x2(y)+sd*1.5,y,hgt(x2(y)+sd*1.5,y)) for y in np.linspace(17,52,14) for sd in(-1,1)]},open(sys.argv[5],'w'))

RX,RY=int(1640*scale),int(620*scale);X0=int(340/1640*RX);Y1=int((1-96/620)*RY);J=[]
for k,(a,b,c,d) in enumerate([(1160,1300,235,440),(340,408,265,410),(490,552,300,400)]):
    xa,xb=int(a/1640*RX)if a>340 else X0,int(b/1640*RX);ya,yb=int((1-d/620)*RY),int((1-c/620)*RY);r=bpy.context.scene.render;r.border_min_x=(xa+.02)/RX;r.border_max_x=(xb+.02)/RX;r.border_min_y=(ya+.02)/RY;r.border_max_y=(yb+.02)/RY
    render(out.replace('.exr',f'_{k}.exr'),SPP);J.append([xa-X0,Y1-yb])
json.dump(J,open(out.replace('.exr','.json'),'w'))

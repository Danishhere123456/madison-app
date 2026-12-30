# Bascom Hall, close up: seen square on from the top of the green, after the photographs. The hall is the picture; before it only Lincoln on his terrace, two flights of steps and the grass.
STN='#c6a672';STN2='#b39364';PALE='#dcc394';WHT='#f8f5ec'
BAN='ban' in sys.argv;BNR=[]# the cloths between the columns are a sheet of their own: in the app they hang in the wind
def pane_mats():
    lit('LT','#ffca7e',1.15,'#6d8a99');lit('LB','#f7b96a',.62,'#efe4c8')
    m=solid('DK',.07,.65,.10,.10);S.M['LT']=MATS['LT'];S.M['LB']=MATS['LB'];S.M['DK']=m
    # bronze that has stood in the weather: dark brown where it is touched, green where the rain runs
    m,N,L,b,M=nodes('bronze');geo=N.new('ShaderNodeNewGeometry');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.6;n.inputs['Detail'].default_value=6;mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.35);L.new(geo.outputs['Position'],mp.inputs['Vector']);L.new(mp.outputs[0],n.inputs['Vector']);sx=N.new('ShaderNodeSeparateXYZ');L.new(geo.outputs['Normal'],sx.inputs[0]);k=N.new('ShaderNodeMapRange');L.new(M('ADD',n.outputs[0],M('MULTIPLY',sx.outputs[2],.22)),k.inputs['Value']);[setattr(k.inputs[a],'default_value',v) for a,v in(('From Min',.42),('From Max',.72))]
    q=N.new('ShaderNodeMix');q.data_type='RGBA';L.new(k.outputs[0],q.inputs[0]);q.inputs[6].default_value=lin('#4a4234');q.inputs[7].default_value=lin('#6f9482');L.new(q.outputs[2],b.inputs['Base Color']);b.inputs['Metallic'].default_value=.55;b.inputs['Roughness'].default_value=.42;S.M['bronze']=m
def facade(b,x0,x1,z0,z1,y,c,holes=(),dp=.40,rb=None,rc=PALE):# a wall of courses with real openings in it; holes: middle, foot, width, height, round head or not
    E=lambda *p:b.add([(a,y,h) for a,h in p],[tuple(range(len(p)))],c,[[(a+90,h) for a,h in p]],NW+(3,));H=[(xc-w/2,xc+w/2,z,z+h+(w/2 if a else 0)) for xc,z,w,h,a in holes];xs=sorted({x0,x1}|{q for h in H for q in h[:2] if x0<q<x1})
    for a,e in zip(xs,xs[1:]):
        m=(a+e)/2;z=z0
        for _,_,p,q in sorted((h for h in H if h[0]<m<h[1]),key=lambda h:h[2]):
            if p>z+1e-4:E((a,z),(e,z),(e,p),(a,p))
            z=max(z,q)
        if z<z1-1e-4:E((a,z),(e,z),(e,z1),(a,z1))
    rb=rb or b
    for xc,z,w,h,ar in holes:
        P=[(xc-w/2,z)]+([(xc-w/2*math.cos(t),z+h+w/2*math.sin(t)) for t in np.linspace(0,math.pi,17)] if ar else[(xc-w/2,z+h),(xc+w/2,z+h)])+[(xc+w/2,z)]
        if ar:
            t=z+h+w/2
            for p,q in zip(P[1:-1],P[2:-1]):E((p[0],p[1]),(q[0],q[1]),(q[0],t),(p[0],t))
        P=P+[P[0]];l=0
        for p,q in zip(P,P[1:]):d=math.hypot(q[0]-p[0],q[1]-p[1]);rb.add([(p[0],y,p[1]),(p[0],y+dp,p[1]),(q[0],y+dp,q[1]),(q[0],y,q[1])],[(0,1,2,3)],rc,[[(0,l),(dp,l),(dp,l+d),(0,l+d)]],NW+(3,));l+=d
WR=random.Random(5);WLIT=[]# which windows are lit, for the app: there they go dark and light again
def sash(s,xc,z,w,h,y,arch=False,on=None,cols=3,lt=True,sill=True):# a white window of two sashes, thin bars, sometimes a blind, and a room behind it that may be lit
    on=(WR.random()<.62) if on is None else on;on and WLIT.append((id(s),xc,z,w,h+(w/2 if arch else 0),y));g=s.b['LT' if on else'DK'];gc='#7d9aa8' if WR.random()<.5 else'#6c8997';F='#f5f1e6';yy=y;top=z+h;P=[(xc-w/2,z),(xc+w/2,z)]+([(xc+w/2*math.cos(t),top+w/2*math.sin(t)) for t in np.linspace(0,math.pi,17)] if arch else[(xc+w/2,top),(xc-w/2,top)]);g.add([(a,yy,k) for a,k in P],[tuple(range(len(P)))],gc)
    bl=WR.random();full=h+(w/2 if arch else 0)
    if not arch and bl<.55:d=h*WR.uniform(.18,.62);(s.b['LB'] if on else s.V).add([(xc-w/2,yy-.012,top-d),(xc+w/2,yy-.012,top-d),(xc+w/2,yy-.012,top),(xc-w/2,yy-.012,top)],[(0,1,2,3)],'#efe6d0')
    [s.V.box(xc+q*(w/2-.05),yy-.06,z,.11,.12,h,F) for q in(-1,1)];s.V.box(xc,yy-.06,z,w,.13,.12,F);T=lambda a,k,b_,k2,r=.022:s.V.tube((a,yy-.03,k),(b_,yy-.03,k2),r,r,F,4)
    if arch:
        A=[(xc+(w/2-.04)*math.cos(t),top+(w/2-.04)*math.sin(t)) for t in np.linspace(0,math.pi,15)];[T(p[0],p[1],q[0],q[1],.07) for p,q in zip(A,A[1:])];s.V.box(xc,yy-.06,top-.05,w,.11,.10,F);[T(xc,top,xc+w*.47*math.cos(t),top+w*.47*math.sin(t),.024) for t in np.linspace(0,math.pi,cols+2)[1:-1]];B=[(xc+w*.2*math.cos(t),top+w*.2*math.sin(t)) for t in np.linspace(0,math.pi,9)];[T(p[0],p[1],q[0],q[1],.022) for p,q in zip(B,B[1:])]
    else:s.V.box(xc,yy-.06,top-.12,w,.12,.12,F)
    mid=z+h*.5;s.V.box(xc,yy-.08,mid-.045,w,.10,.09,F)
    for i in range(1,cols):a=xc-w/2+w*i/cols;T(a,z+.1,a,top-.08)
    for k in((z+mid)/2,(mid+top)/2):T(xc-w/2+.08,k,xc+w/2-.08,k)
    if sill:s.V.box(xc,y-.42,z-.20,w+.42,.62,.20,rf('#e6d3a8'))
    if lt and not arch:n=5;[s.V.box(xc+(i-2)*(w+.62)/n,y-.40-.03*(i==2),top+.0,(w+.62)/n-.03,.10,.52+.08*(i==2),('#d9be8a','#cfb27c','#e0c795','#cfb27c','#d9be8a')[i]) for i in range(n)]
def voussoirs(s,xc,zs,r,y,n=11,seed=1,out=(.62,.98),proud=.07,step=True):# the cut stones of an arch, long and short in turn, the middle one a keystone
    rr=random.Random(seed);C=('#d8bb82','#cdae72','#dfc48f','#c7a669','#d3b67c')
    for i in range(n):
        a0,a1=math.pi*i/n+.006,math.pi*(i+1)/n-.006;k=i==n//2;R=r+(out[1]+.10 if k else out[i%2]);yy=y-proud-(.08 if k else 0);p=lambda a,q:(xc+q*math.cos(a),zs+q*math.sin(a))
        L_=[p(a0,r),p(a0,R),p((a0+a1)/2,R*1.0),p(a1,R),p(a1,r),p((a0+a1)/2,r)];V=[(a,yy,h) for a,h in L_]+[(a,y+.02,h) for a,h in L_];s.V.add(V,[tuple(range(6))]+[(j,j+6,(j+1)%6+6,(j+1)%6) for j in range(6)],rr.choice(C))
def quoins(s,x,y,z0,z1,q,seed=1):# corner stones, long and short
    rr=random.Random(seed);n=int((z1-z0)/.52);[s.V.box(x-q*(.50 if i%2 else .36),y-.03,z0+i*.52,1.0 if i%2 else .72,.14,.495,rr.choice(('#d6b981','#caab6f','#dec38d','#c4a468'))) for i in range(n)]
def ionic(s,x,y,z,r,h,back=False):# a fluted column with its Attic base and the two scrolls of an Ionic capital
    b=s.SM;b.box(x,y,z,2.72*r,2.72*r,.26*r,WHT);b.lathe(x,y,z+.26*r,[(1.30*r,0),(1.36*r,.09*r),(1.30*r,.20*r),(1.16*r,.24*r),(1.10*r,.30*r),(1.13*r,.38*r),(1.22*r,.42*r),(1.25*r,.50*r),(1.20*r,.58*r),(1.04*r,.62*r)],40,WHT)
    z0=z+.88*r;z1=z+h-1.02*r;n=22;m=n*5;V=[];rings=[0,.012,.03,.12,.25,.4,.55,.7,.85,.965,.985,1]
    for t in rings:
        R=r*(1-.155*t**1.7);e=1 if t in(0,.012,.985,1) else 0
        for i in range(m):k=1 if e else(1,.925,.885,.925,1)[i%5];a=2*math.pi*(i+(0,.35,0,-.35,0)[i%5]*0)/m;V.append((x+math.cos(a)*R*k,y+math.sin(a)*R*k,z0+(z1-z0)*t))
    b.add(V,[(j*m+i,j*m+(i+1)%m,(j+1)*m+(i+1)%m,(j+1)*m+i) for j in range(len(rings)-1) for i in range(m)],WHT)
    u=r*.845;b.lathe(x,y,z1,[(u,0),(u*1.10,.05*r),(u*1.02,.11*r),(u*1.02,.20*r),(u*1.30,.42*r),(u*1.36,.52*r)],36,WHT);[b.ball(x+math.cos(a)*u*1.24,y+math.sin(a)*u*1.24,z1+.40*r,.085*r,WHT,6,5,1.5) for a in np.linspace(0,2*math.pi,18,endpoint=False)]
    zt=z1+.78*r;s.SM.box(x,y,zt-.02,2.36*r,2.30*r,.10*r,WHT);s.SM.box(x,y,zt+.08*r,2.52*r,2.46*r,.14*r,WHT)
    for f in((-1,1) if back else(-1,)):
        yy=y+f*1.02*r;s.SM.box(x,yy+.03*r*-f,zt-.22*r,1.7*r,.10*r,.20*r,WHT)
        for q in(-1,1):
            cx,cz=x+q*1.02*r,zt-.44*r;b.lathe  # the eye, the scroll that winds out of it, and the bolster behind
            A=[(cx-q*math.sin(t)*(.46*r*(1-t/15.2)),cz+math.cos(t)*(.46*r*(1-t/15.2))) for t in np.linspace(0,13.4,46)];w0=.085*r
            for i,(p,k) in enumerate(zip(A,A[1:])):w=w0*(1-.55*i/45);b.tube((p[0],yy-.02*r,p[1]),(k[0],yy-.02*r,k[1]),w,w,WHT,6)
            b.ball(cx,yy-.03*r,cz,.09*r,WHT,9,7)
            n=20;D=[(cx+math.cos(a)*.47*r,cz+math.sin(a)*.47*r) for a in np.linspace(0,2*math.pi,n,endpoint=False)];b.add([(a,yy+.05*r,h) for a,h in D],[tuple(range(n))],'#ebe6d8')
            if f<0:
                R_=lambda t:.47*r*(.80+.20*abs(2*t-1)**1.5);K=9;V=[(cx+math.cos(a)*R_(j/K),yy+.05*r+(2.0*r-.05*r)*j/K,cz+math.sin(a)*R_(j/K)) for j in range(K+1) for a in np.linspace(0,2*math.pi,n,endpoint=False)];b.add(V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(K) for i in range(n)],WHT)
def balustrade(s,x0,x1,y,z,h=1.12,gap=.40,r=.115,ends=True):
    n=max(2,int((x1-x0)/gap+.5));w=x1-x0;s.V.box((x0+x1)/2,y,z,w,.36,.13,WHT);s.V.box((x0+x1)/2,y,z+h-.17,w,.42,.10,WHT);s.V.box((x0+x1)/2,y,z+h-.07,w,.50,.09,rf(WHT));k=h-.30
    for i in range(n):s.SM.lathe(x0+(i+.5)*w/n,y,z+.13,[(r*.95,0),(r*.95,.05),(r*.45,.10),(r*.55,.14),(r*1.02,k*.32),(r*.92,k*.44),(r*.46,k*.72),(r*.50,k*.86),(r*.85,k*.90),(r*.90,k)],12,WHT)
def entablature(s,x,y,w,d,z,side=False,fr='#f4f0e4'):# three steps of architrave, a frieze, teeth, blocks, and the cornice; w and d are those of the wall below
    B=lambda e,zz,h,c=WHT:s.V.box(x,y,z+zz,w+2*e,d+2*e,h,c);B(.02,0,.24);B(.06,.24,.26);B(.10,.50,.24);B(.18,.74,.09);B(.06,.83,.68,fr);B(.14,1.51,.10);B(.16,1.61,.20,'#e9e4d6');B(.30,1.81,.10)
    n=int((w+.4)/.30);[s.V.box(x-(w+.4)/2+(i+.5)*(w+.4)/n,y-d/2-.27,z+1.61,.17,.22,.19,WHT) for i in range(n)]
    n=int((w+1.1)/.82);[s.V.box(x-(w+1.1)/2+(i+.5)*(w+1.1)/n,y-d/2-.55,z+1.91,.30,.62,.17,WHT) for i in range(n)]
    n=int((d+.4)/.30);[s.V.box(x-w/2-.27,y-d/2-.2+(i+.5)*(d+.4)/n,z+1.61,.22,.17,.19,WHT) for i in range(n)];n=int((d+1.1)/.82);[s.V.box(x-w/2-.55,y-d/2-.55+(i+.5)*(d+1.1)/n,z+1.91,.62,.30,.17,WHT) for i in range(n)]
    B(.28,1.91,.17,'#e4dfd0');B(.88,2.08,.17);B(.96,2.25,.08)
    P=[(w/2+.96,2.33),(w/2+1.12,2.52),(w/2+1.12,2.60)]
    for (e0,h0),(e1,h1) in(((.98,2.33),(1.04,2.38)),((1.04,2.38),(1.10,2.50)),((1.10,2.50),(1.16,2.62))):
        V=[(x+q*(w/2+e),y+t*(d/2+e),z+h) for e,h in((e0,h0),(e1,h1)) for q,t in((-1,-1),(1,-1),(1,1),(-1,1))];s.V.add(V,[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],WHT)
    s.V.box(x,y,z+2.60,w+2.32,d+2.32,.05,rf(WHT))
def curl(s,x,y,z,k,q,a0=0,turns=1.35,w=.10,c=WHT):# a leaf of plaster that rolls up at its end
    A=[];n=26
    for i in range(n):t=i/(n-1);R=k*(1-t*.80);a=a0+t*turns*2*math.pi;A.append((x+q*(math.cos(a)*R),z+math.sin(a)*R))
    for i,(p,u) in enumerate(zip(A,A[1:])):r=w*k*(1.5-1.0*i/n);s.SM.tube((p[0],y,p[1]),(u[0],y,u[1]),r,r,c,7)
    s.SM.ball(A[-1][0],y-.02,A[-1][1],w*k*1.7,c,9,7)
def smallporch(s,x,y):# the little white doorways of the wings
    for e in(-1,1):
        for o in(0,.62):column(s.SM,x+e*(1.62+o),y-2.0,.35,.19,2.95,WHT,18)
        s.V.box(x+e*1.95,y-.15,.3,1.0,.3,3.05,WHT)
    s.V.box(x,y-1.1,0,5.4,2.6,.35,'#d9ccb0');s.V.box(x,y-1.1,3.30,5.0,2.3,.55,WHT);s.V.box(x,y-1.1,3.85,5.4,2.7,.16,WHT);n=17;[s.V.box(x-2.5+(i+.5)*5.0/n,y-2.32,3.72,.15,.14,.12,WHT) for i in range(n)]
    s.V.add([(x-2.75,y-2.40,4.0),(x+2.75,y-2.40,4.0),(x,y-2.40,5.15),(x-2.75,y+.1,4.0),(x+2.75,y+.1,4.0),(x,y+.1,5.15)],[(0,1,2),(0,2,5,3),(1,4,5,2)],rf(WHT));s.V.add([(x-2.0,y-2.43,4.13),(x+2.0,y-2.43,4.13),(x,y-2.43,4.95)],[(0,1,2)],'#dcd6c6')
    s.b['LT'].add([(x-1.3,y-.02,.35),(x+1.3,y-.02,.35),(x+1.3,y-.02,3.1),(x-1.3,y-.02,3.1)],[(0,1,2,3)],'#e9c98a');[s.V.box(x+a,y-.10,.35,.13,.12,2.75,'#7a4a2c') for a in(-1.28,-.64,0,.64,1.28)];[s.V.box(x,y-.10,z,2.6,.12,.14,'#7a4a2c') for z in(.35,1.2,2.45,3.0)];s.lamp(x,y-1.4,2.8,190,'#ffbf78',.35)
def ironlamp(s,x,y,z):# the two tall lamps by the steps: a pedestal of stone, a richly turned iron post, a white globe
    s.V.box(x,y,z,1.15,1.15,.95,'#d8ccb6');s.V.box(x,y,z+.95,1.32,1.32,.16,rf('#ece3d0'));c='#23282a';m=s.MT;m.lathe(x,y,z+1.1,[(.40,0),(.40,.10),(.30,.18),(.33,.30),(.24,.46),(.20,.60),(.28,.74),(.30,.86),(.17,1.0),(.145,1.2),(.12,2.1),(.17,2.2),(.12,2.3),(.20,2.5),(.27,2.62),(.27,2.70),(.12,2.74)],20,c)
    [m.tube((x+math.cos(a)*.15,y+math.sin(a)*.15,z+2.15),(x+math.cos(a)*.125,y+math.sin(a)*.125,z+3.2),.018,.016,c,4) for a in np.linspace(0,2*math.pi,10,endpoint=False)];s.BU.ball(x,y,z+4.18,.36,'#ffffff',20,14);m.lathe(x,y,z+4.50,[(.13,0),(.10,.06),(.03,.10),(.045,.15),(.004,.26)],10,'#ffffff' if S.snow else c);s.lamp(x,y-.5,z+4.1,420,'#ffcf92',.35)
def ventilator(s,x,y,z):
    C='#a9b0a8';s.SM.lathe(x,y,z,[(.95,0),(.95,1.05),(1.0,1.1),(1.42,1.22),(1.46,1.30),(1.46,1.72),(1.40,1.80),(.75,2.25),(.10,2.62),(.01,2.66)],28,rf(C) if False else C);[s.V.tube((x+math.cos(a)*1.47,y+math.sin(a)*1.47,z+1.30),(x+math.cos(a)*1.47,y+math.sin(a)*1.47,z+1.72),.03,.03,'#7f8780',4) for a in np.linspace(0,6.283,20,endpoint=False)]
    if S.snow:s.SM.lathe(x,y,z+1.80,[(1.42,0),(.8,.52),(.1,.92),(.01,.95)],20,'#ffffff')
def side(s,fn,x,y,rot):
    t=Site('bascom');[t.b.__setitem__(k,Bag()) for k in('LT','LB','DK')];fn(t)
    for k,b in t.b.items():
        if b.f:turn(b,s.b[k],x,y,0,rot)
    c,q=math.cos(rot),math.sin(rot);[s.p.append((x+a*c-b_*q,y+a*q+b_*c,h,e,cl,r)) for a,b_,h,e,cl,r in t.p]
def stoneblocks(s,rr,y,spans,z0=.42,n=11,free=lambda x,z:True):
    for i in range(n):
        z=z0+i*.50
        for a,e in spans:
            x=a
            while x<e-.05:
                w=min(e-x,rr.uniform(.9,1.5));w=e-x if e-x-w<.45 else w
                if free(x+w/2,z):s.V.box(x+w/2,y-.03,z+.012,w-.03,.12,.476,rr.choice(('#d3b27b','#c8a76d','#dcbe8a','#c29f64','#cfad75')))
                x+=w
HALL=[0]
def hall3():
    s=Site('bascom');HALL[:]=[id(s)];WLIT.clear();[s.b.__setitem__(k,Bag()) for k in('LT','LB','DK')];WR.seed(5);X2=(11.55,15.25)
    # ---- the middle block: three storeys and an attic
    G=[(q*x,1.05,1.55,2.05,True) for q in(-1,1) for x in X2];A=[(q*x,7.25,1.62,3.0,False) for q in(-1,1) for x in X2];B_=[(q*x,12.05,1.62,3.05,False) for q in(-1,1) for x in X2]
    C2=[(0,6.5,1.9,2.55,True)]+[(q*4.3,7.25,1.5,2.75,False) for q in(-1,1)];C3=[(0,12.15,1.75,2.55,False)]+[(q*1.62,12.15,.85,2.55,False) for q in(-1,1)]+[(q*4.3,12.15,1.5,2.55,False) for q in(-1,1)]
    facade(s.T,-18,18,0,15.85,0,STN,G+A+B_+C2+C3);s.T.box(0,9.7,0,36,18.6,15.8,STN,0,STN,NW,3)
    for h in G+A+B_+C2+C3:sash(s,h[0],h[1],h[2],h[3],.30,h[4],lt=abs(h[0])>9)
    [voussoirs(s,h[0],h[1]+h[3],h[2]/2,0,9,i,(.36,.52),.05) for i,h in enumerate(G)]
    # white surrounds of the windows behind the columns
    for xc,w in((0,4.55),(-4.3,2.1),(4.3,2.1)):[s.V.box(xc,-.08,z,w,.18,h,WHT) for z,h in((14.72,.26),(11.86,.28))];[s.V.box(xc+q*(w/2-.13),-.08,12.1,.26,.18,2.7,WHT) for q in(-1,1)]
    [s.V.box(q*1.03,-.08,12.1,.30,.18,2.7,WHT) for q in(-1,1)];archring(s.V,0,-.0,6.5,1.95,2.55,.34,.22,WHT);s.V.box(0,-.16,10.0,.44,.3,.62,WHT);[s.V.box(q*4.3,-.18,10.15,2.3,.4,.18,WHT) for q in(-1,1)]
    s.V.box(0,9.5,0,36.3,19.3,.62,'#a98650');s.V.box(0,9.5,.62,36.18,19.18,.10,'#d0b27a');s.V.box(0,9.5,6.12,36.36,19.36,.30,'#d9be88');s.V.box(0,9.5,6.42,36.18,19.18,.12,'#c3a266');s.V.box(0,9.5,11.10,36.14,19.14,.20,'#d3b67e')
    for q in(-1,1):quoins(s,q*18.05,-.02,.72,15.8,q,3+q);quoins(s,q*10.15,-.02,.72,15.8,-q,6+q)
    entablature(s,0,9.5,36,19,15.8)
    AT=[(q*x,19.55,1.55,1.55,False) for q in(-1,1) for x in X2];facade(s.T,-17.4,17.4,18.4,22.05,.45,STN2,AT);s.T.box(0,9.9,18.4,34.8,18.4,3.6,STN2,0,STN2,NW,3);[sash(s,h[0],h[1],h[2],h[3],.75,False,None,3) for h in AT]
    side(s,lambda t:(facade(t.T,-9.1,9.1,18.4,22.05,0,STN2,[(a,19.55,1.55,1.55,False) for a in(-6,-2,2,6)],.3),[sash(t,a,19.55,1.55,1.55,.28) for a in(-6,-2,2,6)]),-17.45,9.6,-math.pi/2)
    s.V.box(0,9.7,21.95,35.3,18.9,.20,WHT);s.V.box(0,9.7,22.15,35.7,19.3,.14,WHT);n=100;[s.V.box(-17.6+(i+.5)*35.2/n,.12,21.99,.16,.2,.14,WHT) for i in range(n)];s.V.box(0,9.7,22.29,36.3,19.9,.24,rf(WHT))
    # the roof of grey-green metal with its standing seams, two broad ventilators, the pole for the flags
    RC='#97a39b';z=22.5;y0,y1=-.3,19.7;yr=9.7;xr=6.6;zr=27.0;W_=18.2;s.SM.add([(-W_,y0,z),(W_,y0,z),(W_,y1,z),(-W_,y1,z),(-xr,yr,zr),(xr,yr,zr)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],'#ffffff' if S.snow else RC)
    for x in np.arange(-W_+.3,W_,.62):
        t=1. if abs(x)<=xr else(W_-abs(x))/(W_-xr);s.V.tube((x,y0,z+.03),(x,y0+(yr-y0)*t,z+(zr-z)*t+.03),.035,.035,'#7f8c84' if not S.snow else '#e9eff5',4)
    s.V.tube((-xr,yr,zr),(xr,yr,zr),.10,.10,rf('#b4beb6'),6);[s.V.tube((q*W_,y0,z),(q*xr,yr,zr),.09,.09,rf('#b4beb6'),6) for q in(-1,1)];[ventilator(s,x,5.6,24.4) for x in(-7.6,7.6)]
    s.MT.lathe(0,yr,zr-.1,[(.34,0),(.30,.35),(.17,.55),(.15,.8)],14,'#d8dcda');s.MT.tube((0,yr,zr),(0,yr,36.4),.13,.06,'#eceeec',10);s.GO.ball(0,yr,36.55,.21,'#f0bb35',12,9)
    # ---- the porch: an arcade of three arches in deeply cut stone
    PY=-8.;AR=[(x,.42,2.72,2.45,True) for x in(-4.35,0,4.35)];facade(s.T,-9.2,9.2,0,5.95,PY,'#d2ae72',AR,1.0);s.T.box(8.95,-4,0,.5,8,5.95,'#c9a56a',0,'#c9a56a',NW,3);s.V.box(0,-4.0,0,18.4,8,.42,'#cdbfa4')
    [voussoirs(s,a[0],a[1]+a[3],a[2]/2,PY,13,20+i,(.62,1.02),.09) for i,a in enumerate(AR)]
    rr=random.Random(8);stoneblocks(s,rr,PY,((-9.26,-5.78),(-2.92,-1.43),(1.43,2.92),(5.78,9.26)),free=lambda x,z:z<2.85 or abs(x)>7.55)
    def flank(t):
        facade(t.T,-4,4,0,5.95,0,'#cfab70',[(0,.42,2.72,2.45,True)],.9);voussoirs(t,0,2.87,1.36,0,13,31,(.62,1.02),.09);stoneblocks(t,random.Random(12),0,((-4.03,-1.43),(1.43,4.0)),free=lambda x,z:z<2.85 or abs(x)>3.1)
    side(s,flank,-9.2,-4,-math.pi/2)
    s.V.box(0,-4.05,5.90,18.75,8.35,.20,'#d9be88');s.V.box(0,-4.1,6.10,19.1,8.7,.22,rf('#efe4cc'));s.V.box(0,-4.0,6.30,18.7,8.3,.10,rf(WHT))
    # inside it: a wall of brick with doors, a coffered ceiling, a lantern on a chain
    s.B.box(0,-1.2,.42,17.4,.4,5.4,'#b98a5a',0,'#b98a5a',NW,3);s.V.box(0,-4,5.5,17.6,7.6,.3,'#ece4d0')
    for x,w in((0,2.5),(-4.35,1.9),(4.35,1.9)):
        W0='#f3eee0';s.b['LT'].add([(x-w/2,-1.42,.42),(x+w/2,-1.42,.42)]+[(x+w/2*math.cos(t),-1.42,3.0+w/2*math.sin(t)*.8) for t in np.linspace(0,math.pi,15)],[tuple(range(17))],'#e6c58c');A=[(x+w/2*math.cos(t),3.0+w/2*math.sin(t)*.8) for t in np.linspace(0,math.pi,15)];[s.V.tube((p[0],-1.46,p[1]),(k[0],-1.46,k[1]),.08,.08,W0,5) for p,k in zip(A,A[1:])];[s.V.tube((x,-1.46,3.0),(p[0],-1.46,p[1]),.03,.03,W0,4) for p in A[2:-2:2]];s.V.box(x,-1.46,2.92,w,.14,.16,W0);[s.V.box(x+a*w,-1.46,.42,.13 if abs(a)>.4 else .10,.14,2.5,W0) for a in(-.48,-.24,0,.24,.48)];s.V.box(x,-1.46,.42,w,.12,.55,W0);s.V.box(x,-1.46,1.55,w,.10,.10,W0)
    s.MT.tube((0,-5.6,5.5),(0,-5.6,4.45),.02,.02,'#1d2224',4);s.MT.lathe(0,-5.6,3.75,[(.02,0),(.16,.08),(.20,.62),(.24,.66),(.05,.86)],8,'#1d2224');s.BU.ball(0,-5.6,4.1,.15,'#ffffff',8,6);[s.lamp(x,-4.6,4.6,260,'#ffc27a',.45) for x in(-4.35,0,4.35)]
    # ---- six columns, the balustrade between them, and what they carry
    UX=(-8.42,-6.50,-2.15,2.15,6.50,8.42);R=.60;[ionic(s,u,-7.45,6.38,R,9.42) for u in UX];[ionic(s,q*8.42,-1.05,6.38,R*.98,9.42) for q in(-1,1)];[s.V.box(q*8.42,-.28,6.38,1.1,.5,9.42,WHT) for q in(-1,1)]
    for a,e in((-6.5,-2.15),(-2.15,2.15),(2.15,6.5)):balustrade(s,a+.80,e-.80,-7.45,6.38)
    for q in(-1,1):balustrade(s,min(q*7.62,q*7.30),max(q*7.62,q*7.30),-7.45,6.38,gap=.3);side(s,lambda t:balustrade(t,-2.45,2.45,0,6.38),q*8.42,-4.25,-math.pi/2)
    s.V.box(0,-3.95,15.64,18.05,8.05,.18,'#efeadc');[s.V.box(x,-3.9,15.32,.42,7.6,.34,WHT) for x in UX];[s.V.box(x,-3.9,15.45,.16,7.6,.18,WHT) for x in np.linspace(-5.7,5.7,9)];[s.V.box(0,y,15.40,17.4,.22,.24,WHT) for y in(-6.2,-4.6,-3.0,-1.4)]
    entablature(s,0,-3.95,18.05,8.05,15.8);LX=0;W_=[('BASCOM',-2.62),('HALL',2.42)]
    for t,c in W_:
        a=.735;[text(s.V,ch,c+(i-(len(t)-1)/2)*a,-8.055,16.74,.56,'#4a3a26',serif=True,thick=.03) for i,ch in enumerate(t)]
    # ---- the gable: raking cornices with teeth and blocks, and in its field an oval window in a wreath of leaves
    zb=18.44;hw=10.15;zp=23.35;yf=-9.05;L_=math.hypot(hw,zp-zb);nx,nz=(zp-zb)/L_,hw/L_
    def rake(q,o0,o1,y0,y1,c,t0=0,t1=1):# a strip along the slope, o below its upper edge
        P=lambda t,o:(q*(hw*(1-t))-q*nx*o*(1 if t<1 else 0),zb+(zp-zb)*t-(nz*o if t<1 else o/nz));V=[(P(t,o)[0],y,P(t,o)[1]) for y in(y0,y1) for t,o in((t0,o0),(t1,o0),(t1,o1),(t0,o1))];s.V.add(V,[(0,1,2,3),(0,4,5,1),(3,2,6,7),(4,7,6,5)],c)
    TY=-8.25
    for q in(-1,1):
        rake(q,0,.10,yf-.10,2,rf(WHT));rake(q,.10,.24,yf-.02,2,WHT);rake(q,.24,.42,yf+.10,2,WHT);rake(q,.42,.60,TY-.32,TY+.2,'#e4dfd0');rake(q,.60,.80,TY-.14,TY+.2,'#ebe6d8');rake(q,.80,.90,TY-.20,TY+.2,WHT)
        n=36;sl=math.atan2(zp-zb,hw)
        for i in range(n):
            t=(i+.6)/(n+.8);o=.68;s.V.box(q*hw*(1-t)-q*nx*o,TY-.20,zb+(zp-zb)*t-nz*o-.09,.16,.22,.17,WHT)
        n=13
        for i in range(n):t=(i+.7)/(n+.6);o=.50;s.V.box(q*hw*(1-t)-q*nx*o,TY-.45,zb+(zp-zb)*t-nz*o-.08,.32,.62,.15,WHT)
        s.SM.add([(q*(hw+.1),yf-.1,zb),(0,yf-.1,zp),(0,6.0,zp),(q*(hw+.1),6.0,zb)],[(0,1,2,3)],'#ffffff' if S.snow else '#a6b1a9');[s.V.tube((q*(hw+.1)*(1-t),y_,zb+(zp-zb)*t+.03),(0,y_,zp+.03),.03,.03,'#86928a' if not S.snow else '#e9eff5',4) for t in(0,) for y_ in np.arange(-8.4,1,.75)]
    s.V.add([(-hw+1.2,TY,zb+.02),(hw-1.2,TY,zb+.02),(0,TY,zp-.55)],[(0,1,2)],'#ece8dc');cz=20.02
    O=[(math.cos(t)*1.0,cz+math.sin(t)*.60) for t in np.linspace(0,2*math.pi,37)];s.b['DK'].add([(a,TY-.03,h) for a,h in O[:-1]],[tuple(range(36))],'#33434c')
    for k,r_ in((1.0,.085),(1.18,.055)):[s.SM.tube((p[0]*k,TY-.08,cz+(p[1]-cz)*k*1.03),(u[0]*k,TY-.08,cz+(u[1]-cz)*k*1.03),r_,r_,WHT,7) for p,u in zip(O,O[1:])]
    s.V.box(0,TY-.06,cz-.58,.055,.06,1.16,WHT);s.V.box(0,TY-.06,cz-.03,1.96,.06,.055,WHT);[s.V.tube((math.cos(a)*.34,TY-.06,cz+math.sin(a)*.22),(math.cos(a+.45)*.34,TY-.06,cz+math.sin(a+.45)*.22),.028,.028,WHT,4) for a in np.arange(0,6.28,.449)]
    for q in(-1,1):
        curl(s,q*1.75,TY-.07,cz+.10,.46,q,2.4,1.3,.11);curl(s,q*2.45,TY-.07,cz-.18,.36,q,.4,1.25,.11);curl(s,q*3.10,TY-.07,cz-.42,.25,q,2.6,1.2,.12);curl(s,q*1.22,TY-.07,cz+.62,.24,q,3.4,1.2,.12);curl(s,q*1.40,TY-.07,cz-.55,.22,q,1.2,1.2,.12)
        for (a,b_),(c,d) in(((1.15,.30),(2.2,.36)),((2.0,.0),(2.9,-.10)),((2.7,-.32),(3.6,-.62)),((1.0,-.48),(2.0,-.62))):m=9;Q=[(q*(a+(c-a)*t),cz+b_+(d-b_)*t+.12*math.sin(t*math.pi)) for t in np.linspace(0,1,m)];[s.SM.tube((p[0],TY-.05,p[1]),(u[0],TY-.05,u[1]),.075*(1-.6*i/m),.07*(1-.6*(i+1)/m),WHT,6) for i,(p,u) in enumerate(zip(Q,Q[1:]))]
    s.V.box(0,TY-.14,cz+.60,.34,.22,.52,WHT);s.SM.ball(0,TY-.18,cz+1.22,.20,WHT,10,8,1.3);[s.SM.tube((0,TY-.12,cz+1.0),(math.sin(a)*.42,TY-.12,cz+1.0+math.cos(a)*.42),.06,.03,WHT,6) for a in(-1.1,-.55,.55,1.1)]
    # ---- the wings, three storeys under a white balustrade, each with its little doorway; and the pavilions at their ends
    for q in(-1,1):
        y=2.6;x0,x1=sorted((q*18.0,q*44.5));xs=[q*(20.1+3.42*i) for i in range(8)];pd=q*31.0;g=[(x,1.05,1.45,1.95,True) for x in xs if abs(x-pd)>2.9];a=[(x,7.15,1.5,2.8,False) for x in xs];b=[(x,11.9,1.5,2.8,False) for x in xs];facade(s.T,x0,x1,0,14.75,y,STN,g+a+b);s.T.box((x0+x1)/2,y+6.7,0,x1-x0,12.6,14.6,STN,0,STN,NW,3);[sash(s,*h[:4],y+.30,h[4]) for h in g+a+b];[voussoirs(s,h[0],h[1]+h[3],h[2]/2,y,9,40+i,(.34,.50),.05) for i,h in enumerate(g)]
        xm=(x0+x1)/2;w=x1-x0;s.V.box(xm,y+6.5,0,w,13.2,.62,'#a98650');s.V.box(xm,y+6.5,6.02,w,13.4,.28,'#d9be88');s.V.box(xm,y+6.5,10.9,w,13.2,.18,'#d3b67e');s.V.box(xm,y+6.5,14.7,w,13.1,.9,WHT);s.V.box(xm,y+6.5,15.6,w,13.3,.70,'#f4f0e4');s.V.box(xm,y+6.5,16.3,w,13.8,.14,WHT);n=int(w/.34);[s.V.box(x0+(i+.5)*w/n,y-.32,16.12,.18,.24,.18,WHT) for i in range(n)];s.V.box(xm,y+6.5,16.44,w,14.6,.22,WHT);s.V.box(xm,y+6.5,16.66,w,15.0,.16,rf(WHT))
        n=7;st=w/n
        for i in range(n):balustrade(s,x0+i*st+.42,x0+(i+1)*st-.42,y-.1,16.82,1.30,.42,.12)
        [(s.V.box(x0+i*st,y-.1,16.82,.80,.56,1.32,WHT),s.V.box(x0+i*st,y-.1,18.14,.94,.70,.12,rf(WHT))) for i in range(n+1)];smallporch(s,pd,y)
        y=-3.;x0,x1=sorted((q*44.5,q*57));xs=[q*(46.7+3.6*i) for i in range(3)];g=[(x,1.0,1.6,2.2,True) for x in xs];a=[(x,7.15,1.5,2.8,False) for x in xs];b=[(x,11.9,1.5,2.8,False) for x in xs];facade(s.T,x0,x1,0,14.75,y,STN,g+a+b);s.T.box((x0+x1)/2,y+9.9,0,x1-x0,19,14.6,STN,0,STN,NW,3);[sash(s,*h[:4],y+.30,h[4]) for h in g+a+b];xm=(x0+x1)/2;w=x1-x0;[s.V.box(xm,y+9.7,z,w+e,19.4+e,h,c) for z,h,e,c in((0,.62,.3,'#a98650'),(6.02,.28,.3,'#d9be88'),(14.7,1.6,.1,WHT),(16.3,.14,.7,WHT),(16.44,.38,1.5,WHT))];quoins(s,q*44.4,y-.02,.6,14.7,-q,9)
        for i in range(3):balustrade(s,x0+i*w/3+.42,x0+(i+1)*w/3-.42,y-.1,16.82,1.30,.42,.12)
        [s.V.box(x0+i*w/3,y-.1,16.82,.80,.56,1.38,WHT) for i in range(4)]
    # three great cloths between the columns, the season drawn on them
    RED='#b81f26';CR='#fbf7ee'
    BNR[:]=[]
    for i,u in enumerate((-4.33,0,4.33)):
        BNR.append((u-1.43,u+1.43,-6.95,15.1,8.4))
        if not BAN:continue
        w=2.86;h=6.7;asp=w/h;fr=lambda e,t:[([(e+(1-2*e)*q/10,v),(e+(1-2*e)*(q+1)/10,v),(e+(1-2*e)*(q+1)/10,v+.006),(e+(1-2*e)*q/10,v+.006)],CR) for v in(t,1-t-.006) for q in range(10)]+[([(u_,t+(1-2*t)*q/24),(u_+.013,t+(1-2*t)*q/24),(u_+.013,t+(1-2*t)*(q+1)/24),(u_,t+(1-2*t)*(q+1)/24)],CR) for u_ in(e,1-e-.013) for q in range(24)];art=fr(.06,.03)
        if i==1:
            art+=[([(.5+math.cos(a)*.335,.36+math.sin(a)*.335*asp),(.5+math.cos(a+.18)*.335,.36+math.sin(a+.18)*.335*asp),(.5+math.cos(a+.18)*.350,.36+math.sin(a+.18)*.350*asp),(.5+math.cos(a)*.350,.36+math.sin(a)*.350*asp)],CR) for a in np.linspace(0,2*math.pi,35,endpoint=False)]+motif(.5,.36,.118,asp)+motif(.5,.66,.075,asp)+motif(.5,.83,.050,asp)+motif(.5,.12,.050,asp)
        else:
            for a,b_,r in((.5,.20,.125),(.5,.50,.125),(.5,.80,.125)):art+=motif(a,b_,r,asp)
        cloth(s.FL,u,-6.95,15.1,w,h,RED,.13,i*1.7,16,30,art)
    for k in('T','V'):# sandstone is warmer than straw
        for i,c in enumerate(s.b[k].c):
            a,g,b_=c[:3]
            if a>g>b_ and b_<.62*a:s.b[k].c[i]=(a*1.0,g*.93,b_*1.14)+tuple(c[3:])
    [s.lamp(u,-12.6,.7,760,'#ffeccb',.8) for u in(-6.4,-2.2,2.2,6.4)];[s.lamp(u,-4.6,7.2,330,'#ffe6bf',.6) for u in(-5.8,-2.0,2.0,5.8)];[s.lamp(q*x,-7.5,.7,520,'#ffdba6',.9) for q in(-1,1) for x in(13.4,24.,37.)];[s.lamp(q*5.5,-19.5,9.5,2300,'#fff1dc',1.2) for q in(-1,1)];return s
def bronze_lincoln(x,y,z,k=1.,rot=0):
    d=np.load('/home/claude/b3d/lincoln.npz');me=bpy.data.meshes.new('lincoln');me.from_pydata(d['v'].tolist(),[],d['f'].tolist());me.materials.append(S.M['bronze']);me.shade_smooth();S.ob=TAGS.index('lincoln');o=link(bpy.data.objects.new('lincoln',me));o.location=(x,y,z);o.scale=(k,k,k);o.rotation_euler=(0,0,rot)
    if S.snow:b=Bag();b.ball(0,.26*k,3.10*k,.17*k,'#ffffff',14,9,.42);[b.ball(q*.44*k,.46*k,2.53*k,.15*k,'#ffffff',12,8,.42) for q in(-1,1)];b.ball(0,-.28*k,1.60*k,.30*k,'#ffffff',12,8,.25);b.tube((-.82*k,.92*k,2.45*k),(.82*k,.92*k,2.45*k),.09*k,.09*k,'#ffffff',8);tag('lincoln');o2=b.obj('snowcap',S.M['V'],True);o2.rotation_euler=(0,0,rot);o2.location=(x,y,z)
def yews():# low spreading evergreens: feathered sprays that arch out of the middle
    out=[]
    for i in range(3):
        rr=np.random.default_rng(300+i);V=[];C=[];cols=[np.array(lin(c)[:3]) for c in(('#2f6b46','#3c7d50','#285d40') if S.q!='winter' else('#3a6446','#4a7350','#33583f'))];tip=np.array(lin('#7fb56a' if S.q in('spring','summer') else '#5f8a58')[:3]);sn=np.array([.93,.96,1.])
        for k in range(210):
            a=rr.random()*6.283;e=rr.uniform(.12,1.15);L_=rr.uniform(.34,.62);o=np.array([rr.normal()*.10,rr.normal()*.10,.05]);c=cols[rr.integers(0,3)]*rr.uniform(.75,1.2);n=9;w0=S.snow and rr.random()<.55
            for j in range(1,n+1):
                t=j/n;x=L_*t;z=x*math.tan(min(1.2,e))*.62-.9*x*x;p_=o+np.array([math.cos(a)*x,math.sin(a)*x,max(.01,z)]);sd=np.array([-math.sin(a),math.cos(a),0]);fw=np.array([math.cos(a),math.sin(a),.25]);l=.070*(1-.45*t)+.018
                for q in(-1,1):d=(sd*q*.80+fw*.75);nn=sd*q*.30-fw*.30;tw=np.array([0,0,rr.uniform(-.25,.35)]);d=d+tw;V+=[p_,p_+d*l*.5+nn*l*.30,p_+d*l,p_+d*l*.5-nn*l*.30];cc=c*(1-t*.45)+tip*t*.45;C.append(np.clip(sn if w0 and t>.35 and rr.random()<.7 else cc*(.62+.6*t),0,1))
        me=bpy.data.meshes.new('yew');me.from_pydata([v.tolist() for v in V],[],np.arange(len(V)).reshape(-1,4).tolist());a=me.color_attributes.new('col','FLOAT_COLOR','CORNER');a.data.foreach_set('color',np.repeat(np.hstack([np.array(C),np.ones((len(C),1))]),4,axis=0).astype(np.float32).ravel());me.materials.append(S.M['L']);out.append([me])
    S.T['yew']=out;ALIAS['yew']='hedge'
def bascom_front():
    # the view of the photograph: from beside the walk, at an angle, the low sun on the stone and the ground before it in the shade
    GC['winter']='#a3a068';f=1230.;start(S.q,S.sc,10.5,60,pu=850,f=f);HR=692;S.yh=HR+144;bpy.context.scene.camera.data.shift_y=(S.yh-K.FH/2)/FW;pane_mats();yews();ZP=9.0;ZT=10.3;r=random.Random(7)
    th=math.radians(36);ct,st=math.cos(th),math.sin(th);PX,PY_=-2.9,56.;CX,CY=PX-8*st,PY_+8*ct;W=lambda x,y:(CX+x*ct-y*st,CY+x*st+y*ct);LO=lambda x,y:((x-CX)*ct+(y-CY)*st,-(x-CX)*st+(y-CY)*ct)
    def fn(x,y):
        a,b=LO(x,y);z=ZP-.05-max(0,-33-b)*.040+(ZT-ZP+.03)*sm((b+23.5)/9.0)
        if abs(a)<14.2 and b<-17:z=min(z,ZP-.03-max(0,-33-b)*.040)
        if abs(a)<12.6 and -21<b<-13.6:z=ZP-.12
        if b>=-13.6 and abs(a)<14:z=ZT-.02
        return z+.05*math.sin(x*.7)*math.sin(y*.5)*(1 if b<-20 and abs(a)>17.5 else 0)
    ground(fn,10.5,900,rows=300,cols=260);hills(1500,.6);out=hall3().put(CX,CY,ZT,th)
    for o in out:
        if o.data.materials[0].name.split('.')[0] in('LT','LB'):o.lightgroup='lamp'
    for i_,xc,z,w,h,y in WLIT:
        if i_==HALL[0] and abs(xc)>9.5 and not 9<xc<13:q=[(S.pu+f*a/b,S.yh-144-(ZT+k-S.h)*f/b) for e in(-1,1) for a,b in(W(xc+e*w/2,y),) for k in(z,z+h)];u=[p_[0] for p_ in q];v=[p_[1] for p_ in q];POS.setdefault('win',[]).append([round(min(u),1),round(min(v),1),round(max(u)-min(u),1),round(max(v)-min(v),1)])
    pos('flag',*W(0,9.7),ZT+35.9,1.);S.pole=(*W(0,9.7),ZT)
    for a,b,y,z1,z0 in BNR:
        for q in(a,b):
            for h in(z1,z0):pos('ban',*W(q,y),ZT+h,1.)
    def put(s,name=None):return s.put(CX,CY,0,th,1.,name)
    def slab(x0,x1,y0,y1,z,c,m,t='plaza',nx=6,ny=6,zf=None):# a paved sheet in the hall's own directions
        if S.snow and m in('PB','PV'):c='#dccbc4' if m=='PB' else'#e8eef4'
        b=Bag();xs=np.linspace(x0,x1,nx+1);ys=np.linspace(y0,y1,ny+1);V=[(*W(x,y),z if zf is None else zf(x,y)) for y in ys for x in xs];b.add(V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],c,[[(xs[i],ys[j]),(xs[i+1],ys[j]),(xs[i+1],ys[j+1]),(xs[i],ys[j+1])] for j in range(ny) for i in range(nx)]);tag(t);return b.obj('slab',S.M[m])
    zc=lambda x,y:ZP+.015-max(0,-33-y)*.040;S.sh=60
    slab(-14,14,-13.9,-7.9,ZT+.015,'#dccfb4','PV');slab(-13.4,13.4,-52,-16.9,0,'#ad6a53','PB',ny=30,zf=zc);PB_='#d9cdb8'
    for x0,x1,y0,y1 in((-14.1,-13.3,-52,-16.9),(13.3,14.1,-52,-16.9),(-13.4,13.4,-28.6,-28.0),(-13.4,13.4,-21.6,-21.2),(-5.4,-5.0,-52,-28.6),(5.0,5.4,-52,-28.6)):slab(x0,x1,y0,y1,0,PB_,'PV',ny=20,zf=lambda x,y:zc(x,y)+.012)
    # the walk of pale concrete that comes up from the hill beside the court
    slab(-17.6,-14.1,-62,-17.0,0,'#d6cbb8','PV','path',ny=40,zf=lambda x,y:zc(x,y)+.004);sk=Bag();ys=np.linspace(-62,-17,41);sk.add([(*W(-17.6,y),zc(0,y)+h) for y in ys for h in(.004,-.35)],[(2*j,2*j+1,2*j+3,2*j+2) for j in range(40)],'#c9bda8' if not S.snow else '#e8eef4');tag('path');sk.obj('edge',S.M['V'])
    s=Site('hillstairs')
    for q in(-1,1):stairs(s.V,q*8.75,-17.0,ZP,7.3,8,.38,(ZT-ZP)/8,c='#ddd3c0',c2='#cabfa9',mt=s.MT,cheek='#d3c7b3')
    [s.V.box(0,-9.05-i*.42,ZT,14.4,.44+.42*2,.14*(3-i),'#e2d8c4' if not S.snow else '#ffffff') for i in range(3)];put(s)
    s=Site('lincoln')
    # the long planter of pinkish granite between the two flights, a clipped hedge on it, tablets of bronze at its corners
    G3=('#cdbcae','#c5b2a3','#d3c3b5');rr=random.Random(3)
    def course(x0,x1,y,rot=False,x=None):
        n=max(1,int((x1-x0)/1.75+.5));w=(x1-x0)/n
        for i in range(n):
            for k in range(3):
                u=x0+(i+.5)*w
                if rot:s.V.box(x,u,ZP+k*.45,.50,w-.02,.435,rr.choice(G3))
                else:s.V.box(u,y,ZP+k*.45,w-.02,.50,.435,rr.choice(G3))
    course(-4.75,4.75,-21.2);course(-21.0,-13.9,0,True,-4.55);course(-21.0,-13.9,0,True,4.55);s.V.box(0,-17.5,ZP,8.8,7.0,1.22,'#6b5a45');cap=rf('#ddcfc2');s.V.box(0,-21.2,ZP+1.35,9.9,.78,.16,cap);[s.V.box(q*4.6,-17.4,ZP+1.35,.78,7.4,.16,cap) for q in(-1,1)]
    for q in(-1,1):s.MT.box(q*3.7,-21.47,ZP+.50,.80,.06,.52,'#5a4a34');s.MT.box(q*4.83,-20.3,ZP+.50,.06,.80,.52,'#5a4a34')
    Y0=-25.6;[s.V.box(0,Y0,ZP+i*.20,5.2-i*.74,5.2-i*.74,.20,rf(('#c9b9aa','#c0afa0','#cdbeb0')[i]) if i else '#c9b9aa') for i in range(3)];s.V.box(0,Y0,ZP+.60,3.0,3.2,.20,'#c6b4a5');s.V.box(0,Y0,ZP+.80,2.76,2.96,.10,'#bda99a')
    a,b=1.30,1.40;a2,b2=1.20,1.30;V=[(q*a,Y0+t*b,ZP+.90) for q,t in((-1,-1),(1,-1),(1,1),(-1,1))]+[(q*a2,Y0+t*b2,ZP+2.35) for q,t in((-1,-1),(1,-1),(1,1),(-1,1))];s.V.add(V,[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]+[(4,5,6,7)],'#c6b2a2')
    s.V.box(0,Y0,ZP+2.35,2.66,2.86,.10,'#d0bfb1');s.V.box(0,Y0,ZP+2.45,2.86,3.06,.17,rf('#d8c9bc'));[s.lamp(e,Y0+d,ZP+.5,60,'#ffe6bf',.3) for e,d in((-2.8,-2.4),(2.8,-2.4))];put(s);bronze_lincoln(*W(0,Y0+.05),ZP+2.62+.20*.92,.92,th)
    s=Site('lamp');[ironlamp(s,q*7.4,-11.4,ZT) for q in(-1,1)];[lantern(s,q*x,-4.2,ZT,3.0,230,1.0) for q in(-1,1) for x in(13.4,24.6,37.6)];lantern(s,-16.6,-24.0,ZP+.1,3.2,300,1.05);put(s)
    P=lambda k,x,y,h,z=None,**o:plant(k,*W(x,y),h,z,**o)
    for i in range(17):
        for j in range(8):
            if j in(0,7) or i in(0,16) or (i+j)%2==0:P('box',-3.75+i*.47,-20.5+j*.83,1.05+.10*r.random(),ZP+1.12)
    # yews spreading down the bank beside the steps, clipped green along the walls, a ribbon of flowers at their feet
    for q in(-1,1):
        for i in range(52):a,b=r.random(),r.random();x=13.9+a*8.2;y=-21.4+b*8.6;P('yew',q*x,y,1.15+.75*math.sin(math.pi*min(1,max(0,b)))*(1-.35*a)+.25*r.random(),None)
        for i in range(12):P('box',q*(11.0+i*.62),-1.35,1.15,ZT)
        for i in range(46):
            x=18.8+i*.62
            if abs(x-31)>3.0:P('box',q*x,1.2,1.25+.1*(i%3==0),ZT)
        for i in range(260):P('flower' if not S.bare else 'grass',q*(17.9+r.random()*6.4),-23.2+r.random()*1.3,r.uniform(.36,.58),None,i=(0,3)[i%2] if S.q=='summer' else None)
        for i in range(60):P('grass' if i%3 else 'reed',q*(17.9+r.random()*6.4),-22.2+r.random()*.6,r.uniform(.45,.8),None)
    # one old elm reaches in from the left; more stand beyond the hall, and some behind us throw their long shade over the court
    plant('oldtree',-12.7,23.0,11.7,i=0,rot=.6,wide=1.0)
    for x,y,h in((-27,4,13),(-36,13,14),(-22,-6,13),(24,6,13),(33,14,14),(20,-8,13),(41,24,14)):plant('elm',x,y,h)
    for a,b,h in((61,-12,13),(66,-24,13.5),(60,-34,12.5),(72,-6,14),(76,-18,14),(64,4,14)):P('elmn' if b<-20 else'elm',a,b,h)
    sprinkle('elm',16,900,1580,120,190,17,22,seed=24)
    paved=lambda x,y:(lambda a,b:-17.8<a<14.4 and b<-13)(*LO(x,y));near(10.5);turf(lambda x,d:not paved(x,d) and LO(x,d)[1]<-23.4,4.2,1.15);litter(1500,-15,13,12.5,40,seed=3,k=.055)
FRONT['bascom']=bascom_front

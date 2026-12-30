# The habit boats: one family, four shapes. White or oak hulls; the band and the big sail take the habit's colour and icon live. Row 0 afloat, row 1 on runners for the ice. argv: SPP PPM OUT [mask]
import sys
MASK=len(sys.argv)>4;src=open('craft.py').read();i=src.index("WH='#fbfaf6'");head=src[:i].replace("CW,CH,NC,NR=12.0,12.5,16,4","CW,CH,NC,NR=12.0,12.5,10,2");exec(head);j=src.index('class Craft');k=src.index('def hull(');exec(src[i:k])
def emis(col):
    m=bpy.data.materials.new('e');m.use_nodes=True;n=m.node_tree;n.nodes.clear();e=n.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);o=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(e.outputs[0],o.inputs[0]);return m
if MASK:R_,G_,B_=emis((1,0,0)),emis((0,1,0)),emis((0,0,0))
else:GEL=vcol('gel',.30,.5)
RED='#c5050c';OAK='#c98f55';TRIM='#d9ae78';SAILW='#fdfcf9';S=math.sin;pi=math.pi
def shell(bd,band,wd,x0,L,W,h,rise,col,y=0,deck=TRIM,full=.62,b0=1,b1=5,rail=.065):
    n,m=60,16
    def prof(t):return (1-max(0,(t-.38)/.62)**2.1)**full*(.78+.22*min(1,t*3))
    def pt(t,a):sh=h+rise*t**2.2;return x0+L*t-.42*a*t**3*(h/.92)-.10*a*(1-t),W*prof(t)*math.cos(max(0,a-.05)*pi/2)**.55,sh-(sh+.30)*a
    G=[[pt(i/n,a/m) for a in range(m+1)] for i in range(n+1)]
    for sg in(-1,1):
        for q in range(n):
            for a in range(m):P=[G[q][a],G[q+1][a],G[q+1][a+1],G[q][a+1]];(band if b0<=a<b1 else bd).add([(x,y+sg*yy,z) for x,yy,z in P],[(0,1,2,3) if sg<0 else(3,2,1,0)],WH if b0<=a<b1 else col)
    T=G[0];bd.add([(x,y-yy,z) for x,yy,z in T]+[(x,y+yy,z) for x,yy,z in reversed(T)],[tuple(range(2*m+2))],col)
    wd.add([(G[q][0][0],y+s_*G[q][0][1]*.93,G[q][0][2]-.05) for q in range(n+1) for s_ in(-1,1)],[(2*q,2*q+1,2*q+3,2*q+2) for q in range(n)],deck)
    for q in range(n):
        for s_ in(-1,1):a,b=G[q][0],G[q+1][0];wd.tube((a[0],y+s_*a[1],a[2]+.01),(b[0],y+s_*b[1],b[2]+.01),rail,rail,TRIM,8)
def sheet(bag,xl,xr,z0,z1,bel,y0=-.03,nn=44,mm=64,red=()):# z0(u), z1(u): foot and head; xl(v), xr(v): the two edges
    g=[]
    for j in range(mm+1):
        v=j/mm;row=[]
        for q in range(nn+1):u=q/nn;a,b=xl(v),xr(v);row.append((a+(b-a)*u,y0-bel*S(pi*(u*.94+.03))*(.55+.45*S(pi*min(1,v+.18))),z0(u)+(z1(u)-z0(u))*v))
        g.append(row)
    for a in range(mm):
        for q in range(nn):bag.add([g[a][q],g[a][q+1],g[a+1][q+1],g[a+1][q]],[(0,1,2,3)],RED if any(p<=a/mm<q_ for p,q_ in red) else SAILW)
def spar(wd,a,b,r0,r1):wd.tube(a,b,r0,r1,TRIM,14)
STEEL='#8c97a0';SNOW='#ffffff'
def quad(bag,P,col):bag.add(P,[tuple(range(len(P)))],col)
def plank(bag,P0,P1,P2,P3,col):bag.add([P0,P1,P2,P3],[(0,1,2,3)],col)
def slab(bag,x0,z0,x1,z1,y0,y1,t,col):# a sloping board from (x0,z0) to (x1,z1), seen end on, thickness t upward
    d=math.hypot(x1-x0,z1-z0);nx,nz=-(z1-z0)/d*t,(x1-x0)/d*t
    if nz<0:nx,nz=-nx,-nz
    V=[(x,y,z) for y in(y0,y1) for x,z in((x0,z0),(x1,z1),(x1+nx,z1+nz),(x0+nx,z0+nz))];bag.add(V,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],col)
def snowcap(bag,x0,z0,x1,z1,y0,y1,t,n=26):# soft snow lying along a slope
    d=math.hypot(x1-x0,z1-z0);nx,nz=-(z1-z0)/d,(x1-x0)/d
    if nz<0:nx,nz=-nx,-nz
    m=10;G=[]
    for i in range(n+1):
        u=i/n;e=(1-(2*u-1)**6)**.5;row=[]
        for j in range(m+1):v=j/m;f=(1-(2*v-1)**6)**.5;h=t*e*f*(1+.10*S(u*9+j*.6));row.append((x0+(x1-x0)*u+nx*h,y0+(y1-y0)*v,z0+(z1-z0)*u+nz*h))
        G.append(row)
    for i in range(n):
        for j in range(m):bag.add([G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]],[(0,1,2,3)],SNOW)
def blade(wd,x,y,L=1.1,z=0):
    wd.box(x,y,z+.06,L,.05,.20,STEEL);wd.tube((x+L/2,y,z+.10),(x+L/2+.22,y,z+.30),.035,.03,STEEL,8);wd.tube((x,y,z+.22),(x,y,z+.50),.05,.05,STEEL,8)
def tipup(wd,x,y):# an ice fisher's tip-up with its little red flag
    wd.box(x,y,.03,.62,.10,.06,TRIM);wd.box(x,y,.03,.10,.62,.06,TRIM);wd.tube((x,y,.05),(x,y,1.05),.025,.02,TRIM,8);wd.box(x-.20,y,.78,.38,.02,.24,RED)
LIT='#ffe2a6'
def win(wd,x,y,z,w,h):# a small lit window
    wd.box(x,y-.02,z,w,.08,h,WH);wd.box(x,y-.07,z+.07,w-.14,.03,h-.14,LIT);wd.box(x,y-.10,z+.07,.05,.03,h-.14,WH);wd.box(x,y-.10,z+h/2-.025,w-.14,.03,.05,WH);WIN.append((x,y-.55,z+h/2))
WIN=[]
def petal(bag,x,y,z,az,tilt,L,W,col,cup=.35,n=9,m=6):
    ca,sa,ct,st=math.cos(az),math.sin(az),math.cos(tilt),math.sin(tilt);G=[]
    for i in range(n+1):
        t=i/n;w=W*S(pi*min(1,t*.93+.05))**.75*(1-.25*t);row=[]
        for j in range(m+1):u=2*j/m-1;a=u*w/2;b=L*t;c=cup*W*(u*u-.5)+.16*L*S(pi*t)*-1*0;q=b*ct-c*st-.10*L*t*t*0;h=b*st+c*ct+.10*L*t*t;row.append((x+q*ca-a*sa,y+q*sa+a*ca,z+h))
        G.append(row)
    for i in range(n):
        for j in range(m):bag.add([G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]],[(0,1,2,3)],col)
def pad(bag,x,y,r,rot,col='#4f9a57',n=30):
    P=[(x,y,.07)]+[(x+math.cos(a)*r,y+math.sin(a)*r,.07+.014*(1+S(a*5))) for a in np.linspace(rot+.16,rot+2*pi-.16,n)];bag.add(P,[(0,k,k+1) for k in range(1,n)],col);Q=[(px,py,pz-.09) for px,py,pz in P[1:]];bag.add(P[1:]+Q,[(k,k+n,k+n+1,k+1) for k in range(n-1)],'#3c7d46')
def rower(wd,x,z,i):# an oarsman: leaning back on the stroke, cardinal shirt
    sk=SKIN[i%4];wd.tube((x,0,z),(x-.30,0,z+.72),.20,.23,RED,12);wd.ball(x-.30,0,z+.74,.225,RED,12,9);wd.tube((x-.32,0,z+.85),(x-.36,0,z+1.0),.075,.075,sk,8);wd.ball(x-.38,-.01,z+1.18,.185,sk,14,10,1.08);wd.ball(x-.39,.0,z+1.26,.195,WH,14,9,.72)
    for s_ in(-1,1):wd.tube((x-.24,s_*.22,z+.66),(x+.34,s_*.30,z+.46),.065,.055,RED if 0 else sk,8);wd.tube((x,s_*.10,z+.05),(x+.55,s_*.12,z+.34),.095,.08,'#2b2f36',8);wd.tube((x+.55,s_*.12,z+.34),(x+.92,s_*.12,z+.06),.075,.06,sk,8)
SKIN=['#f0c49c','#8d5a3b','#e0ab80','#c98e63']
def water(kind,bd,band,sl,wd,jb):# the rest of the lake: things you really see on Mendota
    if kind==4:# rowing shell
        shell(sl,band,wd,-4.6,9.0,.36,.42,.10,WH,0,WH,.8,1,3,.025);y=-1.0
        for q,x in enumerate((-2.6,-.9,.8,2.5)):
            rower(wd,x,.46,q);s_=-1 if q%2 else 1;wd.tube((x+.34,s_*.28,.94),(x+.05,s_*2.55,.30),.035,.03,TRIM,8);wd.tube((x+.05,s_*2.55,.30),(x-.03,s_*3.15,.13),.035,.03,TRIM,8);band.box(x-.03,s_*3.05,.05,.42,.85,.06,WH,rot=.1*s_)
    if kind==5:# swim raft
        for x in(-1.35,0,1.35):sl.tube((x,-1.45,.18),(x,1.35,.18),.42,.42,WH,22);sl.lathe(0,0,0,[(.01,0),(.011,0)],4,WH) if 0 else None;[sl.add([(x+math.cos(a)*.42,-1.45,.18+S(a)*.42) for a in np.linspace(0,2*pi,24,endpoint=False)],[tuple(range(24))],WH)]
        wd.box(0,0,.58,4.6,3.0,.14,OAK);[wd.box(x,-.02,.72,.40,3.12,.08,TRIM) for x in np.arange(-2.07,2.1,.46)];band.box(0,-1.54,.58,4.66,.07,.20,WH)
        for x in(1.35,1.95):wd.tube((x,-1.62,-.25),(x,-1.62,1.55),.05,.05,STEEL,10);wd.tube((x,-1.62,1.55),(x,-1.05,1.68),.05,.05,STEEL,10);wd.tube((x,-1.05,1.68),(x,-.85,.80),.05,.05,STEEL,10)
        [wd.tube((1.35,-1.62,z),(1.95,-1.62,z),.045,.045,STEEL,8) for z in(.10,.45)]
        wd.tube((-1.75,.6,.8),(-1.75,.6,3.0),.055,.05,TRIM,10)
        for k in range(26):a0,a1=2*pi*k/26,2*pi*(k+1)/26;wd.tube((-1.75+math.cos(a0)*.52,.46,2.05+S(a0)*.52),(-1.75+math.cos(a1)*.52,.46,2.05+S(a1)*.52),.15,.15,RED if (k%26)//3%2==0 and k<24 else WH,10)
        for k in range(8):sl.box(-.35+.0*k,-1.60,.10+.09*k,.95,.04,.09,WH);sl.box(-.35,-1.2,.80,.95,.85,.05,WH)
    if kind==6:# lotus on lily pads
        for x,y,r,o in((0,0,2.0,1.0),(-2.35,.7,1.15,2.4),(2.25,-.55,1.25,.3),(1.55,1.5,.9,4)):pad(wd,x,y,r,o)
        for N,t,L_,W_2,o in((9,.36,1.95,1.12,0),(8,.78,1.85,1.05,.35),(6,1.14,1.68,.95,.1)):[petal(sl,0,-.1,.18,o+2*pi*q/N,t,L_,W_2,WH) for q in range(N)]
        wd.ball(0,-.1,.65,.34,'#f2c230',14,10,.9);wd.tube((2.35,-.6,.1),(2.45,-.6,1.05),.05,.05,'#4f9a57',8);[petal(sl,2.45,-.6,1.0,2*pi*q/5,1.36,.85,.46,WH) for q in range(5)]
    if kind==7:# little cabin boat
        shell(sl,band,wd,-3.0,5.9,1.30,1.05,.40,WH);z=1.05;bd.box(-.75,0,z,3.2,1.75,1.55,WH);wd.box(-.75,0,z+1.55,3.65,2.15,.14,OAK);wd.box(-.75,0,z+1.69,3.45,1.95,.05,TRIM);[win(wd,x,-.88,z+.50,.72,.70) for x in(-1.72,-.75,.22)]
        wd.tube((-1.75,.2,z+1.6),(-1.75,.2,z+2.6),.13,.13,'#59626a',12);wd.lathe(-1.75,.2,z+2.6,[(.22,0),(.22,.05),(.04,.20)],14,'#59626a');wd.tube((1.75,0,1.2),(1.75,0,4.4),.05,.04,TRIM,10)
        for x in(-2.0,-.6,.9):[wd.tube((x+math.cos(a)*.24,-1.34,.62+S(a)*.24),(x+math.cos(a+.4)*.24,-1.34,.62+S(a+.4)*.24),.05,.05,'#3b4248',6) for a in np.arange(0,6.28,.4)] if 0 else None
    if kind==8:# harbour light
        wd.lathe(0,0,-.35,[(1.25,0),(1.62,.30),(1.62,.72),(1.30,.98),(.02,1.02)],36,RED);wd.lathe(0,0,.66,[(1.10,0),(1.08,.06),(.02,.07)],30,WH)
        P=[(1.02,.72),(.93,1.35),(.84,1.95),(.76,2.55),(.68,3.15),(.61,3.70)]
        for q in range(5):sl.lathe(0,0,0,[(P[q][0],P[q][1]),(P[q+1][0],P[q+1][1])],36,WH)
        wd.lathe(0,0,3.70,[(.86,0),(.86,.12),(.02,.13)],30,WH);[wd.tube((math.cos(a)*.76,S(a)*.76,3.8),(math.cos(a)*.76,S(a)*.76,4.22),.025,.025,STEEL,6) for a in np.arange(0,6.28,.52)];[wd.tube((math.cos(a)*.76,S(a)*.76,4.22),(math.cos(a+.26)*.76,S(a+.26)*.76,4.22),.028,.028,STEEL,6) for a in np.arange(0,6.28,.26)]
        wd.lathe(0,0,3.82,[(.40,0),(.40,.72),(.02,.73)],22,LIT);[wd.tube((math.cos(a)*.42,S(a)*.42,3.82),(math.cos(a)*.42,S(a)*.42,4.56),.03,.03,'#3b4248',6) for a in np.arange(0,6.28,.785)];wd.lathe(0,0,4.54,[(.62,0),(.56,.10),(.30,.38),(.05,.52)],26,RED);wd.ball(0,0,5.10,.09,RED,10,8);WIN.append((0,-1.2,4.2))
        wd.box(0,-.93,1.0,.52,.10,.95,OAK);wd.box(0,-.80,2.35,.30,.12,.42,LIT)
    if kind==9:# cedar canoe
        n,m=60,14;Lc=6.6
        def pt(t,a):
            e=abs(2*t-1);w=.92*(1-e**2.6)**.72+.015;sh=.86+.62*e**4;return -3.3+Lc*t-(.18*a*(1 if t>.5 else -1))*e**3,w*math.cos(a*pi/2)**.62,sh-(sh+.18)*a
        G=[[pt(i/n,a/m) for a in range(m+1)] for i in range(n+1)]
        for sg in(-1,1):
            for q in range(n):
                for a in range(m):P=[G[q][a],G[q+1][a],G[q+1][a+1],G[q][a+1]];(band if a<2 else sl).add([(x,sg*y,z) for x,y,z in P],[(0,1,2,3) if sg<0 else(3,2,1,0)],WH);wd.add([(x,sg*y*.95,z+.02) for x,y,z in P],[(3,2,1,0) if sg<0 else(0,1,2,3)],TRIM) if a<9 else None
                for a_ in(0,):A,B=G[q][0],G[q+1][0];wd.tube((A[0],sg*A[1],A[2]+.02),(B[0],sg*B[1],B[2]+.02),.05,.05,OAK,8)
        [wd.box(x,0,.76,.22,1.55,.06,OAK) for x in(-1.6,0,1.6)];wd.tube((-1.9,-.35,.92),(1.3,.25,1.02),.045,.04,TRIM,8);wd.box(1.75,.33,1.0,.85,.30,.05,OAK,rot=.18)
def ice(kind,bd,band,sl,wd,jb,foot):
    if kind==0:# iceboat
        b2,n2,w2=Bag(),Bag(),Bag();shell(b2,n2,w2,-3.0,6.1,.40,.46,.05,WH,0,WH,.75,1,6,.03)
        for q,o in((b2,bd),(n2,band),(w2,wd)):o.v+=[(x,y,z+.46) for x,y,z in q.v] if 0 else [];[None]
        for q,o in((b2,bd),(n2,band),(w2,wd)):
            q.v=[(p[0],p[1],p[2]+.44) for p in q.v];k=len(o.v);o.v+=q.v;o.f+=[tuple(i+k for i in f) for f in q.f]
            for at in('c','uv','w'):setattr(o,at,getattr(o,at)+getattr(q,at))
            o.n+=q.n
        wd.tube((-.5,-2.0,.50),(-.5,2.0,.50),.11,.11,RED,12);blade(wd,-.5,-2.0);blade(wd,-.5,2.0);blade(wd,2.7,0,.8);mx,H=.95,7.2;spar(wd,(mx,0,.9),(mx-.08,0,H),.09,.055);spar(wd,(mx,-.02,1.55),(-2.95,-.02,1.48),.07,.055)
        sheet(sl,lambda v:mx-.05-3.98*(1-min(1,v)**2.35)**.60*(1+.05*S(pi*v)),lambda v:mx-.12-.07*v,foot(1.72,.10),lambda u:H-.12,.45)
        [wd.tube((mx-.05,0,H*.86),(x,y,z),.012,.012,STEEL,5) for x,y,z in((2.9,0,.95),(-.5,-1.9,.6))]
    if kind==1:# ice-fishing shanty, gable to the viewer
        w,h,d,top=1.95,3.0,1.35,4.75;[bd.box(x,0,.02,.22,2*d+.5,.26,TRIM) for x in(-1.5,1.5)]
        P=[(-w,-d,.30),(w,-d,.30),(w,-d,h),(0,-d,top),(-w,-d,h)];quad(sl,P,WH);[quad(bd,[(x*w,-d,.30),(x*w,d,.30),(x*w,d,h),(x*w,-d,h)],WH) for x in(-1,1)]
        for z in np.arange(.72,4.5,.42):
            ww=w if z<h else w*(top-z)/(top-h);sl.box(0,-d-.012,z,2*ww-.06,.02,.035,'#dfe3e4')
        for a,b in(((-w,.30),(-w,h)),((w,.30),(w,h)),((-w,.36),(w,.36))):band.tube((a[0],-d-.03,a[1]),(b[0],-d-.03,b[1]),.085,.085,WH,8)
        ov=.34;k=(top-h)/w
        for s_ in(-1,1):slab(wd,s_*(w+ov),h-k*ov,0,top,-d-.32,d+.2,.13,TRIM);snowcap(jb,s_*(w+ov-.05),h-k*(ov-.05)+.12,s_*-.02,top+.13,-d-.34,d+.2,.34)
        wd.tube((1.05,.3,h+.5),(1.05,.3,5.5),.15,.15,'#59626a',12);wd.lathe(1.05,.3,5.5,[(.26,0),(.26,.06),(.05,.24)],14,'#59626a');wd.tube((-w-.62,-d,0),(-w-.62,-d,4.1),.045,.035,TRIM,8);tipup(wd,2.75,-1.2)
        wd.box(-.55,-d-.05,.34,1.05,.07,2.15,OAK);wd.box(-.55,-d-.09,.46,.85,.04,1.92,TRIM);wd.ball(-.24,-d-.14,1.35,.06,STEEL,8,6);win(wd,1.02,-d-.05,1.35,.95,.95);bd.box(.18,-d-.03,3.35,.0,.0,.0,WH) if 0 else None
    if kind==2:# A-frame warming hut in oak
        w,top,d=2.55,5.3,1.5;ff=.24;quad(sl,[(-w*(1-ff/top),-d,.28),(w*(1-ff/top),-d,.28),(0,-d,top)],WH);wd.box(0,0,.05,5.6,2*d+.5,.20,OAK)
        for z in np.arange(.75,4.6,.45):ww=w*(top-z)/top;sl.box(0,-d-.012,z,2*ww-.1,.02,.035,'#dfe3e4')
        for s_ in(-1,1):slab(wd,s_*(w+.18),-.10,0,top+.02,-d-.36,d+.2,.17,OAK);snowcap(jb,s_*(w+.02),.42,s_*-.02,top+.20,-d-.38,d+.2,.34);band.tube((s_*(w-.05),-d-.40,.30),(0,-d-.40,top-.12),.075,.075,WH,8)
        wd.tube((0,-.2,top),(0,-.2,6.2),.045,.035,TRIM,8);tipup(wd,-2.95,-1.1)
        wd.box(0,-d-.05,.30,1.25,.07,2.05,OAK);wd.box(0,-d-.09,.42,1.05,.04,1.82,TRIM);wd.ball(.36,-d-.14,1.30,.06,STEEL,8,6);win(wd,0,-d-.05,2.75,.80,.72)
    if kind==3:# a rokkaku kite over a small sled
        c0=5.15;hw,hh,sh=1.80,2.35,1.35;P=[(0,hh),(hw,sh),(hw,-sh),(0,-hh),(-hw,-sh),(-hw,sh)]
        def ins(u,v):a=abs(u)/hw;lim=hh-(hh-sh)*a;return v*lim
        n=30
        for i in range(n):
            for j in range(n):
                q=[(-hw+2*hw*a/n,ins(-hw+2*hw*a/n,2*b/n-1)) for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1))];sl.add([(x,-.25*(1-(x/hw)**2)-.1,c0+z) for x,z in q],[(0,1,2,3)],SAILW)
        R=P+[P[0]];[band.tube((a[0],-.16-.2*(1-(a[0]/hw)**2),c0+a[1]),(b[0],-.16-.2*(1-(b[0]/hw)**2),c0+b[1]),.06,.06,WH,8) for a,b in zip(R,R[1:])]
        [wd.tube((x0,.0,c0+z0),(x1,.0,c0+z1),.045,.045,TRIM,8) for x0,z0,x1,z1 in((0,-hh,0,hh),(-hw,sh*.9,hw,sh*.9),(-hw,-sh*.9,hw,-sh*.9))]
        T=[(-.0,c0-hh),(-.45,c0-hh-.5),(-.35,c0-hh-1.0),(-.85,c0-hh-1.45)];[wd.tube((a[0],-.1,a[1]),(b[0],-.1,b[1]),.022,.022,RED,6) for a,b in zip(T,T[1:])]
        for x,z in T[1:]:[wd.add([(x,-.12,z),(x+s_*.30,-.12,z+.14),(x+s_*.30,-.12,z-.14)],[(0,1,2)],RED) for s_ in(-1,1)]
        wd.tube((0,-.3,c0-.2),(1.45,-.1,.85),.014,.014,'#f3f4f2',5)
        for y in(-.42,.42):wd.tube((-.1,y,.10),(2.0,y,.10),.06,.06,STEEL,8);[wd.tube((2.0+S(a)*.38,y,.48-math.cos(a)*.38),(2.0+S(a+.4)*.38,y,.48-math.cos(a+.4)*.38),.06,.06,STEEL,8) for a in np.arange(0,2.0,.4)];[wd.tube((x,y,.10),(x,y,.46),.045,.045,TRIM,8) for x in(.2,1.6)]
        [wd.box(.95,y,.46,2.2,.24,.08,OAK) for y in(-.36,0,.36)];wd.lathe(1.45,-.1,.54,[(.24,0),(.24,.30),(.02,.31)],16,RED)
def build(kind,r):
    bd,band,sl,wd,jb=Bag(),Bag(),Bag(),Bag(),Bag();foot=lambda z,d:(lambda u:z-d*S(pi*u))
    WIN.clear()
    if r:ice(kind,bd,band,sl,wd,jb,foot);kind_=-1
    else:kind_=kind;water(kind,bd,band,sl,wd,jb)
    if kind_==0:# sloop
        shell(bd,band,wd,-3.0,5.7,1.18,.92,.34,WH);mx,H=.98,7.2;spar(wd,(mx,0,.8),(mx-.05,0,H),.085,.055);wd.ball(mx-.05,0,H+.05,.10,TRIM,12,8);spar(wd,(mx,-.02,1.62),(-2.94,-.02,1.56),.075,.06)
        sheet(sl,lambda v:mx-.02-3.98*(1-min(1,v)**2.35)**.60*(1+.05*S(pi*v)),lambda v:mx-.10-.05*v,foot(1.80,.10),lambda u:H-.12,.55);sheet(jb,lambda v:mx+.16,lambda v:2.56-(2.56-mx-.20)*v**.94,foot(1.42,.05),lambda u:H*.80,.35,red=((.10,.20),(.26,.30)))
    if kind_==1:# catamaran with a tall square-topped sail
        for y in(1.25,-1.25):shell(bd,band,wd,-2.9,5.9,.42,.86,.16,WH,y,WH,.8,1,5,.03)
        for x in(-1.9,1.1):bd.box(x,0,.86,.22,2.5,.14,WH)
        wd.box(-.4,0,.90,2.8,2.1,.05,RED);mx,H=1.15,7.5;spar(wd,(mx,0,.9),(mx-.10,0,H),.085,.06);spar(wd,(mx,-.02,1.62),(-2.55,-.02,1.62),.07,.055)
        sheet(sl,lambda v:-2.55-.34*S(pi*min(1,v*1.02))+.95*v**2.6,lambda v:mx-.10-.09*v,foot(1.80,.08),lambda u:H-.15-.55*(1-u)**1.6,.5)
    if kind_==2:# classic wooden boat, gaff rigged
        shell(bd,band,wd,-3.05,5.8,1.22,1.0,.46,OAK,deck='#e2bd8a');wd.box(-.75,0,1.0,1.5,1.1,.34,OAK);mx,H=1.05,6.6;spar(wd,(mx,0,.8),(mx,0,H),.095,.06);wd.ball(mx,0,H+.05,.11,TRIM,12,8);spar(wd,(mx,-.02,1.74),(-3.0,-.02,1.70),.08,.06);spar(wd,(mx-.02,-.02,5.12),(-2.42,-.02,7.02),.075,.05)
        sheet(sl,lambda v:-2.98+.62*v-.16*S(pi*v),lambda v:mx-.10,foot(1.90,.10),lambda u:5.0+1.88*(1-u),.55);sheet(jb,lambda v:mx+.18,lambda v:2.70-(2.70-mx-.22)*v**.94,foot(1.62,.05),lambda u:H*.86,.35,red=((.10,.20),(.26,.30)));wd.tube((-2.55,-.55,1.05),(-2.55,-.55,2.05),.04,.04,'#8a6a2c',8);wd.lathe(-2.55,-.55,1.12,[(.17,0),(.17,.05),(.13,.08),(.13,.42),(.19,.44),(.05,.60)],14,'#f7c65a');WIN.append((-2.55,-1.1,1.4))
    if kind_==3:# dinghy under one round sail
        shell(bd,band,wd,-2.65,5.3,1.25,.95,.30,WH,full=.5);H=7.0;spar(wd,(0,.10,.8),(0,.10,H),.085,.06);wd.ball(0,.10,H+.05,.10,TRIM,12,8)
        w=lambda v:2.42*(1-(abs(v-.40)/.605)**2.5)**.5 if abs(v-.40)<.605 else .02
        sheet(sl,lambda v:-w(v),lambda v:w(v),foot(1.45,.12),lambda u:H-.12-.10*(2*u-1)**2,.80,-.05);spar(wd,(-1.6,-.04,1.42),(1.6,-.04,1.42),.06,.06)
    M=Matrix.Translation(Vector((kind*CW,0,0))+UP*(r*CH))@Matrix.Rotation(-.16,4,'Z')
    for bg,mt,key in((bd,None if MASK else GEL,'b'),(band,None if MASK else GEL,'g'),(wd,None if MASK else VS,'b'),(sl,None if MASK else CL,'r'),(jb,None if MASK else CL,'b')):
        if bg.v:ob=bg.obj('c',{'r':R_,'g':G_,'b':B_}[key] if MASK else mt,True);ob.matrix_world=M
    if not MASK:
        for px,py,pz in (WIN or [(-.9,-2.0,2.1)]):l=bpy.data.lights.new('p','POINT');l.energy=16 if not WIN else 7;l.color=(1,.78,.5);l.shadow_soft_size=.2;q=link(bpy.data.objects.new('p',l));q.location=M@Vector((px,py,pz));q.lightgroup='lamp'
for r in(0,1):
    for q in range(10 if r==0 else 4):build(q,r)
render(out,SPP)

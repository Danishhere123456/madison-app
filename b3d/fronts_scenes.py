import inspect
CROP={}
_l2=K.link
def link2(o):
    o=_l2(o)
    if o.type=='LIGHT' and o.data.type=='POINT':o.visible_glossy=False
    return o
K.link=link2
_s2=start
def start(*a,**k):
    _s2(*a,**k);WET and [wetten(S.M[q]) for q in('PB','PV')];nt=bpy.context.scene.world.node_tree;b=[n for n in nt.nodes if n.type=='BACKGROUND'][0];lp=nt.nodes.new('ShaderNodeLightPath');m=nt.nodes.new('ShaderNodeMix');m.data_type='RGBA';m.inputs[6].default_value=b.inputs['Color'].default_value;m.inputs[7].default_value=(1.10,1.18,1.36,1);nt.links.new(lp.outputs['Is Glossy Ray'],m.inputs[0]);nt.links.new(m.outputs[2],b.inputs['Color'])
# ---------- shared pieces ----------
def zebra(xc,w,y0,y1,c='#f1efe8',bar=.55,gap=.62,z=.05):# a crossing walked away from us: its bars lie across the picture
    y=y0+.3
    while y+bar<y1:strip(xc-w/2,xc+w/2,y,y+bar,c,lift=z,n=2);y+=bar+gap
def kerb(y,x0,x1,z,c='#cfc8ba'):s=Site('street');n=int((x1-x0)/2.4);[s.V.box(x0+(i+.5)*2.4,y,z-.02,2.37,.26,.17,'#ffffff' if S.snow else c) for i in range(n)];s.put()
def road(y0,y1,x=70,mid=True,edge=True,wet=False):# asphalt across the picture with its painted lines
    street_mat('asphalt','#6f7276' if not S.snow else '#c3ccd6',wet=wet);strip(-x,x,y0,y1,'#707070',lift=.03,mat='asphalt',n=6)
    if S.snow:
        for y in(y0+(y1-y0)*.22,y0+(y1-y0)*.36,y0+(y1-y0)*.62,y0+(y1-y0)*.78):strip(-x,x,y,y+.42,'#9aa3ad',lift=.045,n=2)
        return
    m=(y0+y1)/2
    if mid:strip(-x,x,m-.16,m-.05,'#e8b83a',lift=.045,n=2);strip(-x,x,m+.05,m+.16,'#e8b83a',lift=.045,n=2)
    if edge:[strip(-x,x,q,q+.12,'#eceae2',lift=.045,n=2) for q in(y0+1.7,y1-1.8)]
def litter(n,x0,x1,y0,y1,ok=None,seed=1,k=.085,lift=.06):# leaves that have come down
    if S.q!='fall':return
    r=random.Random(seed);b=Bag()
    for i in range(n):
        y=y0+(y1-y0)*r.random()**1.5;x=r.uniform(x0,x1)
        if ok and not ok(x,y):continue
        a=r.random()*6.283;h=S.gf(x,y)+lift;q=k*r.uniform(.6,1.2);b.add([(x+math.cos(a+j*1.571)*q*(1 if j%2 else .6),y+math.sin(a+j*1.571)*q*(1 if j%2 else .6),h+(.03*r.random() if j%2 else 0)) for j in range(4)],[(0,1,2,3)],r.choice(('#e0762c','#c9452a','#e8b23a','#b8602c','#d8922e')))
    tag('lawn');b.obj('litter',S.M['L'])
def sbulbs(s,A,B_,n=16,sag=.6,r=.055):# a fine string of warm bulbs on its wire
    P=lambda t:(A[0]+(B_[0]-A[0])*t,A[1]+(B_[1]-A[1])*t,A[2]+(B_[2]-A[2])*t-sag*math.sin(t*math.pi))
    [s.MT.tube(P(i/24),P((i+1)/24),.012,.012,'#2a2e30',4) for i in range(24)];[s.BU.ball(*[a-(.06 if j==2 else 0) for j,a in enumerate(P((i+.5)/n))],r,'#fff1d2',7,5) for i in range(n)]
def low(s,x,y,z,h=.7,e=60):s.MT.cyl(x,y,z,.05,h,'#23282a',8);s.MT.lathe(x,y,z+h-.02,[(.05,.0),(.15,.10),(.01,.16)],12,'#23282a');s.BU.ball(x,y,z+h-.06,.05,'#fff1d2',7,5);s.lamp(x,y-.15,z+h-.1,e,'#ffc983',.12)
def glaze(s,x,y,z,k,c,plantk='flower',n=6,seed=1,i=None):# a glazed pot
    r=random.Random(seed);s.SM.lathe(x,y,z,[(.30*k,0),(.46*k,.18*k),(.56*k,.50*k),(.50*k,.82*k),(.44*k,.92*k),(.52*k,1.0*k),(.44*k,1.0*k),(.1,.86*k)],28,c)
    for j in range(n):a=r.random()*6.283;d=r.random()**.5*.32*k;plant(plantk if not S.bare else 'reed',x+math.cos(a)*d,y+math.sin(a)*d,r.uniform(.8,1.15)*k,z+.9*k,i=i)
def pads(xy,z,seed=1,flower='#f7b6cc',r0=.16,r1=.34):# water lilies
    if S.bare:return
    r=random.Random(seed);b=Bag();s=Site('lily')
    for x,y in xy:
        k=r.uniform(r0,r1);a=r.random()*6.283;P=[(x,y,z+.012)]+[(x+math.cos(a+.25+t)*k,y+math.sin(a+.25+t)*k,z+.012+.012*(j%3==0)) for j,t in enumerate(np.linspace(0,5.8,15))];b.add(P,[(0,j,j+1) for j in range(1,15)],r.choice(('#4f9a4a','#5dab52','#3f8743','#7aa850')))
        if r.random()<.26:
            for q in range(2):
                for t in np.linspace(0,6.283,9,endpoint=False):e=(.13-.05*q);s.V.add([(x,y,z+.05),(x+math.cos(t-.25+q*.3)*e*.7,y+math.sin(t-.25+q*.3)*e*.7,z+.09+.05*q),(x+math.cos(t+q*.3)*e,y+math.sin(t+q*.3)*e,z+.15+.05*q),(x+math.cos(t+.25+q*.3)*e*.7,y+math.sin(t+.25+q*.3)*e*.7,z+.09+.05*q)],[(0,1,2,3)],flower if q==0 else '#ffe3ec')
            s.V.ball(x,y,z+.12,.035,'#f4c542',6,4)
    tag('lily');b.obj('pads',S.M['V']);s.put()
def bamboo(x,y,z,h=5.,n=11,seed=1):
    r=random.Random(seed);b=Bag();lf=Bag();cl=('#7fa84a','#93b95a','#6c9440') if S.q!='snow' else('#a9b88a','#93a878','#c9d2bd')
    for i in range(n):
        a=r.random()*6.283;d=r.random()**.5*.55;x0,y0=x+math.cos(a)*d,y+math.sin(a)*d;H=h*r.uniform(.72,1.05);lx,ly=math.cos(a)*r.uniform(.05,.16)*H,math.sin(a)*.1*H;c=r.choice(cl);pt_=lambda t:(x0+lx*t*t,y0+ly*t*t,z+H*t-.06*H*t**4)
        m=int(H/.42)
        for j in range(m):b.tube(pt_(j/m),pt_((j+.93)/m),.036*(1-.5*j/m),.034*(1-.5*j/m),c,6);b.tube(pt_((j+.93)/m),pt_((j+1)/m),.045*(1-.5*j/m),.045*(1-.5*j/m),'#c9cf9a',6)
        for k in range(150):
            t=r.uniform(.30,1.0);p=pt_(t);e=r.random()*6.283;L_=r.uniform(.16,.34);o=r.uniform(.05,.55)*(1.1-t*.5);qx,qy=p[0]+math.cos(e)*o,p[1]+math.sin(e)*o;qz=p[2]+r.uniform(-.12,.12);dx,dy=math.cos(e)*L_,math.sin(e)*L_;w=.028;lf.add([(qx,qy,qz),(qx+dx*.4-math.sin(e)*w,qy+dy*.4+math.cos(e)*w,qz-.02),(qx+dx,qy+dy,qz-L_*.5),(qx+dx*.4+math.sin(e)*w,qy+dy*.4-math.cos(e)*w,qz-.02)],[(0,1,2,3)],r.choice(('#5f9c3f','#79b552','#8cc25e') if not S.snow else('#7d9a6a','#dfe8ee','#ffffff')))
    tag('bamboo');b.obj('bam',S.M['SM'],True);lf.obj('bamleaf',S.M['L'])
def arch2():# the real eagle on the arch is small and sits with folded wings
    src=inspect.getsource(__import__('places3').arch);i=src.index("    s.SM.ball(0,-.45,zt+1.0,.36,c,12,9,1.6)");j=src.index("    for q in(-1,1):x=q*(r+.95)");src=src[:i]+"""    c='#77796f';s.SM.ball(0,-.45,zt+1.05,.40,c,16,12,1.75);s.SM.ball(0,-.60,zt+1.55,.27,c,14,10,1.1);s.SM.ball(0,-.70,zt+1.98,.22,'#a3a59c',14,10,1.05);s.SM.tube((0,-.86,zt+2.0),(0,-1.14,zt+1.88),.085,.012,'#c9a24a',7);s.SM.box(0,-.45,zt+.25,1.0,.9,.28,G2)
    for q in(-1,1):
        s.SM.ball(q*.33,-.40,zt+1.12,.235,'#6a6c63',18,14,2.75);[s.SM.tube((q*(.22+k*.075),-.62+k*.035,zt+1.62-k*.05),(q*(.17+k*.060),-.52+k*.05,zt+.50+k*.07),.050,.022,'#5a5c54' if k%2 else '#7f8177',6) for k in range(5)]
    s.SM.tube((0,-.30,zt+.75),(0,-.05,zt+.28),.16,.10,'#5a5c54',8)
"""+src[j:];g=dict(globals());exec(src,g);return g['arch']()
def stadium2():# the same stand, with no words on it
    src=inspect.getsource(__import__('places3').stadium);g=dict(globals());g['text']=lambda *a,**k:None;exec(src,g);return g['stadium']()
def duck(s,x,y,z,rot=0,drake=True,k=1.):# a mallard on the water
    q=Bag();B_='#b9b4aa' if drake else '#9a7a56';D='#5a4434' if drake else '#7d6044';H_='#1f6b4a' if drake else '#8d6c4a'
    for i in range(11):t=i/10;u=-.26+.50*t;w=.125*math.sin(math.pi*min(1,.10+t*.86))**.7;q.ball(u,0,.075+.02*math.sin(t*3.1),max(.03,w),(D if t>.72 else B_),10,7,.82)
    q.ball(-.02,0,.135,.10,'#8d857a' if drake else '#86684a',10,6,.55);q.tube((-.27,0,.10),(-.40,0,.17),.05,.012,'#f1eee6' if drake else D,6)
    q.tube((.20,0,.12),(.25,0,.25),.052,.046,H_,8);q.ball(.27,0,.30,.068,H_,10,8,.95);q.tube((.32,0,.295),(.42,0,.275),.030,.026,'#e0b23a' if drake else '#c98a3a',6)
    if drake:q.lathe(.215,0,.165,[(.056,0),(.057,.022)],10,'#ffffff')
    turn(q,s.SM,x,y,z,rot,k)
def stonebridge2():# the lagoon's low bridge: cream limestone all through, a solid parapet with a smooth cap
    src=inspect.getsource(__import__('places3').stonebridge);i=src.index("        RD='#b3262e';n=88");j=src.index("        for q in(-1,1):# stepped blocks");src=src[:i]+"""        x=-L/2;kk=0
        for zz in(0,1):
            x=-L/2+zz*.4
            while x<L/2-.1:
                b=min(r.uniform(.55,1.2),L/2-x);xm=x+b/2;sl=(top(x+b)-top(x))/max(b,.01);ang=0;s.V.add([(u,y0+face*o,top(u)+.30+h_) for o in(-.20,.20) for u,h_ in((x+.02,zz*.40),(x+b-.02,zz*.40),(x+b-.02,zz*.40+.38),(x+.02,zz*.40+.38))],[(0,1,2,3),(4,5,6,7),(3,2,6,7),(0,3,7,4),(1,2,6,5)],r.choice(cs));x+=b
        for i in range(60):x0,x1=-L/2+i*L/60,-L/2+(i+1)*L/60;s.V.add([(u,y0+o,top(u)+h_) for o in(-.30,.30) for u,h_ in((x0,1.08),(x1,1.08),(x1,1.24),(x0,1.24))],[(0,1,2,3),(4,5,6,7),(3,2,6,7)],'#ffffff' if S.snow else '#efe7d4')
"""+src[j:];g=dict(globals());exec(src,g);return g['stonebridge']()
# ---------- State Street ----------
def near_trees():# the trees close to us need finer leaves
    if S.bare:return S.T['oak']
    if '_on' not in S.T:
        L_=K.LEAF[S.q];out=[]
        for i in range(5):r=random.Random(50+i);t=Bag();tips=K.branches(t,i,'#6b5647',1,.42,2,.034,.34);w=1+.15*(i%2);cl=[(0,0,.74,.30)]+[(p.x*w,p.y*w,min(.92,p.z),r.uniform(.17,.25)) for p in tips];out.append(K.leaves(f'oakn{i}',cl,25000,.0098,[L_[i%len(L_)],L_[(i+1)%len(L_)] if S.q!='fall' else L_[i%len(L_)],L_[i%len(L_)]],i,t))
        S.T['_on']=out
    return S.T['_on']
def near_flowers():
    if S.bare:return []
    if '_fn' not in S.T:
        P_=dict(spring=[('#f2456b','tulip'),('#ffd23f','tulip'),('#ffffff','daisy'),('#a56be0','iris'),('#ff8fb4','tulip')],summer=[('#e8382c','peony'),('#ffb02a','daisy'),('#d65bb0','peony'),('#ffffff','daisy'),('#6f5fe0','iris')],fall=[('#d9622b','peony'),('#e8b030','daisy'),('#a8324a','peony'),('#f4e6c8','daisy')])[S.q];out=[]
        for i,(c,kind) in enumerate(P_):
            b=Bag();r=random.Random(200+i);C=np.array(lin(c)[:3])
            def shade(k):return tuple(np.clip(C*k,0,1))+(1.,)
            for k in range(15):
                a=r.random()*6.283;d=r.random()**.5*.40;x,y,h=math.cos(a)*d,math.sin(a)*d,.5*r.uniform(.6,1.12);tx,ty=r.uniform(-.3,.3),r.uniform(-.5,.1);b.tube((x,y,0),(x+tx*.05,y+ty*.05,h),.011,.008,'#5f9f45',5);x+=tx*.05;y+=ty*.05;R=r.uniform(.062,.088)
                def petal(an,r0,r1,z0,z1,w,col,curl=0):# one curved petal of three strips
                    q=[(r0,z0,w*.45),((r0+r1)*.55,(z0+z1)/2+curl,w),(r1,z1,w*.55)];V=[]
                    for rr,zz,ww in q:
                        for e in(-1,1):V.append((x+math.cos(an)*rr-math.sin(an)*ww*e+tx*(zz)*.6,y+math.sin(an)*rr+math.cos(an)*ww*e+ty*zz*.6,h+zz))
                    b.add(V,[(0,1,3,2),(2,3,5,4)],col)
                if kind=='tulip':
                    for j in range(6):petal(j*1.047+(j%2)*.1,.012,R*(.62 if j%2 else .72),-.01,R*1.75,R*.55,shade(r.uniform(.82,1.12)),0) if j%2 else petal(j*1.047,.016,R*.55,-.01,R*1.85,R*.58,shade(r.uniform(.72,.95)))
                elif kind=='daisy':
                    for j in range(12):petal(j*.5236,.02,R*1.15,.0,R*.12*(1 if j%2 else -.4),R*.24,shade(r.uniform(.86,1.1)),.012)
                    b.ball(x,y,h+.008,R*.34,'#e8a020',8,5,.6)
                elif kind=='iris':
                    for j in range(3):petal(j*2.094+a,.01,R*1.05,.0,-R*.45,R*.42,shade(r.uniform(.85,1.05)),R*.35);petal(j*2.094+a+1.05,.01,R*.45,.0,R*1.25,R*.36,shade(r.uniform(1.0,1.3)))
                    b.ball(x,y,h+.01,R*.2,'#f4c542',6,4)
                else:
                    for lay,(n,r1,z1,w) in enumerate(((9,1.10,.10,.42),(8,.86,.55,.38),(7,.58,.85,.32),(5,.28,1.0,.24))):
                        for j in range(n):petal(j*6.283/n+lay*.4+a,.01,R*r1,-.005,R*z1,R*w,shade(r.uniform(.70+.10*lay,.95+.08*lay)),R*.10)
            for k in range(30):# leaves
                a=r.random()*6.283;d=r.random()**.5*.44;x,y=math.cos(a)*d,math.sin(a)*d;l=.5*r.uniform(.35,.85);e=r.random()*6.283;w=.022;dx,dy=math.cos(e),math.sin(e);b.add([(x-dy*w*.5,y+dx*w*.5,0),(x+dy*w*.5,y-dx*w*.5,0),(x+dx*l*.22+dy*w,y+dy*l*.22-dx*w,l*.6),(x+dx*l*.22-dy*w,y+dy*l*.22+dx*w,l*.6),(x+dx*l*.6,y+dy*l*.6,l*.92)],[(0,1,2,3),(3,2,4)],r.choice(('#5f9f45','#4f8f3c','#74b056')))
            o=b.obj(f'bloomn{i}',S.M['L']);bpy.context.scene.collection.objects.unlink(o);out.append([o.data])
        S.T['_fn']=out
    return S.T['_fn']
_pl=plant
def plant(k,x,y,h,*a,**kw):return _pl('flowern' if k=='flower' and y<34 else k,x,y,h,*a,**kw)
_mt=make_trees
def make_trees():_mt();S.T['oakn']=near_trees;S.T['flowern']=near_flowers
def umbrella(s,x,y,z,c,k=1.):
    C=np.array(lin(c)[:3]);n=8;R=1.35*k;H=z+2.35*k
    for i in range(n):
        a0,a1=i*2*math.pi/n+.2,(i+1)*2*math.pi/n+.2;V=[];m=6
        for j in range(m+1):
            t=j/m;rr=R*t;h=H-(.52*t**1.25)*k
            for u in range(5):v=u/4;a=a0+(a1-a0)*v;sag=.045*k*math.sin(math.pi*v)*t;V.append((x+math.cos(a)*rr*(1-.045*math.sin(math.pi*v)),y+math.sin(a)*rr*(1-.045*math.sin(math.pi*v)),h-sag))
        for u in range(5):p=V[m*5+u];V.append((p[0],p[1],p[2]-.13*k-.03*k*math.sin(math.pi*u/4)))
        s.V.add(V,[(j*5+u,j*5+u+1,(j+1)*5+u+1,(j+1)*5+u) for j in range(m+1) for u in range(4)],tuple(np.clip(C*(1.06 if i%2 else .90),0,1))+(1.,));s.MT.tube((x,y,H-.02),(x+math.cos(a0)*R,y+math.sin(a0)*R,H-.545*k),.012,.010,'#d9d2c4',4)
    s.V.ball(x,y,H+.03,.05*k,'#f3efe6',8,6)
def state_front():
    state_scene();near(7.6);r=random.Random(3);z=1.0;V_='#eef2f6'
    street_mat('road','#b4ada0' if not S.snow else '#d9e0e8',wet=WET,joint=(4.6,3.6,.045));strip(-4.45,4.45,7.0,160,'#b4ada0',lift=.036,mat='road',n=60)
    street_mat('field','#d6cdbb' if not S.snow else '#e6ecf2',wet=WET,joint=(1.0,1.0,.03))
    for a,b in((13.4,17.6),(46,50)):
        for u,v in((a,a+.75),(b-.75,b)):strip(-4.45,4.45,u,v,'#a35f47' if not S.snow else '#dfe6ee',lift=.05,mat='PB',n=3)
        strip(-4.45,4.45,a+.75,b-.75,'#cfc6b4',lift=.05,mat='field',n=3)
    if WET:street_mat('walk','#cbbda3',wet=True,joint=(1.5,1.2,.035));strip(-60,-6.55,7.0,56,'#ffffff',lift=.045,mat='walk',n=20);strip(6.55,60,7.0,72,'#ffffff',lift=.045,mat='walk',n=20)
    s=Site('street')
    for x0,x1,y0,y1 in((-9.8,-6.7,13.5,21.0),(6.7,9.8,19.0,26.5)):
        b=Bag();q=.30
        for i in range(int((x1-x0)/q)):
            for j in range(int((y1-y0)/q)):b.box(x0+(i+.5)*q,y0+(j+.5)*q,z+.03,q-.03,q-.03,.045,V_ if S.snow else r.choice(('#8f8a86','#a89c92','#77736f','#b5a79a')))
        b.obj('setts',S.M['V'])
    # the summer street: planters as big as a table and seats under umbrellas stand out in the road; the middle stays open
    for x,y,k,sd in((-3.55,19.4,1.05,1),(3.75,19.8,1.05,2),(-3.7,26.6,.95,3),(3.7,27.0,.95,4),(-3.75,34.5,.9,5),(3.75,35,.9,6),(-2.55,11.6,.92,7),(2.75,11.9,.92,8)):bowl(s,x,y,z+.03,k,seed=sd,n=13)
    if not S.bare:
        cf=Site('shops');us=Site('umbrella')
        for x,y,c in((-3.35,22.9,'#c8402f'),(3.45,23.3,'#2f6f5c'),(-3.4,30.4,'#e9e2d2'),(3.5,31.0,'#c8402f'),(-8.6,27.6,'#2f6f5c'),(-7.6,33,'#c8402f')):cafe(cf,x,y,z+.03,c,x,us=us)
        cf.put();us.put()
    s.V.lathe(-7.9,17.2,z,[(1.55,0),(1.55,.42),(1.62,.44),(1.62,.52),(1.18,.52),(1.14,.44),(.1,.42)],40,'#ffffff' if S.snow else '#c9c0ae');plant('oakn',-7.9,17.2,6.4,z+.35,i=1)
    plant('oakn',8.3,23,6.9,z,i=2);bench(s,-6.4,24.2,z,-math.pi/2,'#7f5236')
    bk=Site('bike')
    for i in range(4):bike(bk,6.7+i*.72,29.6+i*.15,z,COAT[(i*2+1)%8],math.pi/2+.12);bk.MT.tube((6.35+i*.72,29.2,z),(6.35+i*.72,29.2,z+.82),.028,.028,'#2f3537',6);bk.MT.tube((6.35+i*.72,30.1,z),(6.35+i*.72,30.1,z+.82),.028,.028,'#2f3537',6);bk.MT.tube((6.35+i*.72,29.2,z+.82),(6.35+i*.72,30.1,z+.82),.028,.028,'#2f3537',6)
    bk.put();s.put();st=Site('lamp');slamp(st,-5.7,21.6,z,1,4.9,300);slamp(st,5.7,22.4,z,-1,4.9,300)
    bu=Site('bulbs')
    for a,b_,n in((21.6,22.4,26),(36.2,37.0,26),(62,62.6,24),(85,85.6,22)):sbulbs(bu,(-5.6,a,z+4.7),(5.6,b_,z+4.7),n,.85,.05+.0009*a)
    [st.lamp(q*2.4,y,z+3.6,90,'#ffc983',.5) for y in(22,36.6,62) for q in(-1,1)];st.put();bu.put();litter(1500,-9,9,9,60,seed=4)
# ---------- Bascom Hill ----------
cut_=SRC
def bascom_front():
    bascom_scene();near(24);z=1.2;r=random.Random(7)
    road(66,81.4,wet=WET);kerb(65.85,-60,60,z);kerb(81.6,-60,60,z);zebra(0,7.4,66.6,81.2)
    strip(-60,60,58.6,65.7,'#d8d0bf',lift=.05,mat='PV',n=8);strip(-60,60,81.8,84.5,'#d8d0bf',lift=.05,mat='PV',n=4)
    # the foot of the mall: brick with pale bands, raised beds on both sides
    strip(-60,60,21,58.6,'#b27a62',lift=.04,mat='PB',n=40,m=2)
    for y in np.arange(24,58,5.6):strip(-60,60,y,y+.55,'#ded4c0',lift=.055,mat='PV',n=2)
    for q in(-1,1):strip(q*3.5-.28,q*3.5+.28,21,58.6,'#ded4c0',lift=.06,mat='PV',n=20)
    s=Site('street');ST='#d3c8b2'
    for q in(-1,1):
        for y0,y1 in((27.5,38.5),(43.2,55.4)):
            x0,x1=4.6,13.6
            for (cx,cy,w,d) in((q*(x0+x1)/2,y0,x1-x0,.5),(q*(x0+x1)/2,y1,x1-x0,.5),(q*x0,(y0+y1)/2,.5,y1-y0-.5),(q*x1,(y0+y1)/2,.5,y1-y0-.5)):lo=d<w;s.V.box(cx+(q*0 if lo else 0),cy,z,w+(.5 if lo else 0),d,.50,ST);s.V.box(cx,cy,z+.50,w+(.64 if lo else .14),d+(.14 if lo else -.14),.10,'#ffffff' if S.snow else '#e6dcc7')
            b=Bag();b.box(q*(x0+x1)/2,(y0+y1)/2,z,x1-x0-.4,y1-y0-.4,.46,GC[S.q]);tag('lawn');b.obj('bedlawn',S.M['GR'])
            for i in range(210):
                e=i%3;x=q*(x0+.55+r.random()*.9) if e else q*r.uniform(x0+.5,x1-.5);y=r.uniform(y0+.5,y1-.5) if e else y0+.45+r.random()*.8
                plant('flower' if not S.bare else 'grass',x,y,r.uniform(.42,.68),z+.44,i=(0,3)[i%2] if S.q=='summer' else None)
            for i in range(150):plant('grass',q*r.uniform(x0+1.6,x1-.5),r.uniform(y0+1.2,y1-.5),r.uniform(.16,.30),z+.46)
            plant('oakn',q*(x0+5.0),y0+6.4,8.6 if y0<40 else 8.2,z+.44,i=(1 if q>0 else 3));plant('box',q*(x0+7.6),y0+4.5,1.0,z+.44)
    s.put();s=Site('lamp')
    for q in(-1,1):[lampost(s,q*4.1,y,z,3.9,'#23282a',420) for y in(26.2,41,57.2)]
    s.put();s=Site('bench');[bench(s,q*3.95,y,z+.04,-q*math.pi/2,'#7f5236') for q in(-1,1) for y in(33.2,49)];s.put()
    bk=Site('bike');[bike(bk,6+i*.7,60.6,z+.05,COAT[(i*3+1)%8],math.pi/2+.1) for i in range(5)];bk.put()
    for x,y,h in((21,27,10),(25,44,11),(-21,27,10),(-25,44,11)):plant('oak',x,y,h)
    litter(2600,-15,15,22,64,seed=3,k=.10);litter(1500,-26,26,96,170,seed=5,k=.15)
# ---------- Camp Randall ----------
def randall_front():
    randall_scene();near(13);z=S.gf(0,20);r=random.Random(9)
    plaza(-40,40,10,27.2,'#a86450',kind='PB');road(27.6,41.4,wet=WET);kerb(27.35,-50,50,z);kerb(41.6,-50,50,z);strip(-50,50,41.8,45.7,'#d8d0bf',lift=.06,mat='PV',n=4)
    for y in np.arange(12.2,27,4.4):strip(-40,40,y,y+.5,'#d9cfbb',lift=.055,mat='PV',n=2)
    for x in np.arange(-13.2,14,4.4):strip(x-.25,x+.25,10,27.2,'#d9cfbb',lift=.06,mat='PV',n=12)
    # the brick crossing with pale edges
    strip(-2.7,2.7,27.5,41.5,'#a35f47',lift=.05,mat='PB',n=8);[strip(q*2.95-.25,q*2.95+.25,27.5,41.5,'#e9e4d8',lift=.055,n=8) for q in(-1,1)]
    s=Site('street')
    for q,x0,x1 in((-1,-9.5,-3.5),(1,3.5,9.5)):posts(s,[(x,26.7) for x in np.linspace(x0,x1,5)],z)
    s.put();s=Site('signal');signal(s,-3.15,25.7,z,3.7);signal(s,3.6,42.4,z,3.4);s.put();s=Site('street')
    # low beds of grasses and red and white flowers in the near corners
    for q in(-1,1):
        cx,cy=q*4.9,17.6;s.V.box(cx,cy,z,3.8,5.0,.26,'#cfc6b4');s.V.box(cx,cy,z+.26,3.95,5.15,.07,'#ffffff' if S.snow else '#e4dbc8');b=Bag();b.box(cx,cy,z,3.5,4.7,.37,'#6a5240' if not S.snow else '#ffffff');b.obj('soil',S.M['GR'])
        for i in range(120):x,y=cx+r.uniform(-1.6,1.6),cy+r.uniform(-2.2,2.2);plant('flower' if not S.bare else 'grass',x,y,r.uniform(.42,.66),z+.34,i=(0,3)[i%2] if S.q=='summer' else None)
        for i in range(12):plant('reed',cx+q*r.uniform(.3,1.6),cy+r.uniform(.6,2.1),r.uniform(1.0,1.45),z+.34)
    s.put();s=Site('lamp')
    for q in(-1,1):x,y=q*4.0,22.6;s.MT.lathe(x,y,z,[(.16,0),(.10,.4),(.06,.6),(.06,3.2)],8,'#23282a');s.MT.lathe(x,y,z+3.2,[(.12,0),(.26,.5),(.30,.52),(.05,.8)],6,'#23282a');s.BU.ball(x,y,z+3.45,.16,'#ffffff',8,6);s.lamp(x,y-.4,z+3.4,300,'#ffc983',.3)
    s.put()
    # the second cannon, on the other side of the arch
    s=Site('gun');x,y=X(1128,55),55;q0=S.gf(x,y);[[s.MT.tube((x+q,y+.7*math.cos(i*.448),q0+.72+.7*math.sin(i*.448)),(x+q,y+.7*math.cos((i+1)*.448),q0+.72+.7*math.sin((i+1)*.448)),.06,.06,'#5a4632',5) for i in range(14)] for q in(-.62,.62)];[s.MT.tube((x+q,y,q0+.72),(x+q,y+.62*math.cos(a),q0+.72+.62*math.sin(a)),.035,.03,'#5a4632',4) for q in(-.62,.62) for a in np.linspace(0,6.283,8,endpoint=False)];s.MT.tube((x,y+.9,q0+.85),(x+.1,y-1.5,q0+1.25),.22,.14,'#4f5f52',12);s.V.box(x,y+.1,q0,2.6,2.8,.16,'#cfc8b8');s.MT.tube((x,y+.4,q0+.7),(x,y+2.0,q0+.15),.10,.08,'#5a4632',6);s.put()
    # the tall trees of the park close in behind the arch
    for u,d,h in((742,84,17),(1062,88,17),(660,98,18),(1140,96,18),(575,84,16),(1215,86,16),(800,130,17),(1010,134,17)):plant('oak',X(u,d),d,h)
    for x,y,h in((14,12,8.5),(17,22,9.5),(-14,12,8.5),(-17,22,9.5)):plant('oak',x,y,h)
    litter(1500,-9,9,11,27,seed=3,k=.075);litter(1400,-18,18,46,90,seed=4,k=.12)
# ---------- the Red Gym from Library Mall ----------
def gym_front():
    start(S.q,S.sc,6,26.5,pu=905,f=750);gx,gy=0.,87.;r=random.Random(6)
    fn=lambda x,y:1.4+.5*sm((y-38)/18)+1.1*sm((y-62)/12)-8.5*sm((y-98)/26)
    ground(fn,6,240);hills(1500,.75);g=redgym();g.put(gx,gy,fn(gx,gy-14)-.1,.10,1.0)
    # Lake Mendota behind it, blue between the towers and the trees
    water_mat('mendota','#2f6f96' if not S.snow else '#dbe6ef','#cfe6f4' if not S.snow else '#ffffff',.55 if not S.snow else .2,.10,.25);sheet([(-1600,112),(1600,112),(2400,2300),(-2400,2300)],.2,'mendota','lake')
    if not S.bare and not APP:
        s=Site('boat');[sailboat(s,x,y,'#ffffff',c,1.3,a,sc_,.1) for x,y,c,a,sc_ in((-84,185,'#2f7fb8',.4,'#ffffff'),(-122,250,'#c23a2c',-.3,'#f6f1e2'),(-150,360,'#2f8f6b',.2,'#ffffff'),(112,230,'#31404f',.3,'#ffffff'))];s.put()
    # Langdon Street, its walks, the crossing, parked cars
    y0,y1=41.5,52.5;road(y0,y1,120,edge=False,wet=WET);kerb(y0-.2,-90,90,fn(0,y0));kerb(y1+.2,-90,90,fn(0,y1));strip(-120,120,y0-4.2,y0-.4,'#d8d0bf',lift=.05,mat='PV',n=4);strip(-120,120,y1+.4,y1+3.8,'#d8d0bf',lift=.05,mat='PV',n=4);zebra(0,5.2,y0,y1)
    s=Site('car')
    for i,x in enumerate((-29,-23.2,-17.2,-11.4,11.8,17.6,23.6,29.4)):car(s,x,y1-1.25,fn(0,y1)+.02,['#c9ced2','#2f5f8a','#a8322a','#e9e6dd','#3c4a4f','#d9b64a','#7d8a90','#2f6f5c'][i])
    for i,x in enumerate((-20.5,-14.6,14.4,20.6)):car(s,x,y0+1.25,fn(0,y0)+.02,['#e9e6dd','#5a6a72','#a8322a','#31404f'][i],math.pi)
    s.put()
    path([(gx,y1+3.6),(gx,66),(gx,77.5)],4.2,'#dfd2b6')
    # Library Mall: broad concrete walks that cross on the grass
    path([(0,4.0),(0,14),(0,24),(0,y0-4)],2.9,'#d9d1c0');path([(-13,8.5),(-7.6,15.5),(-2.0,23),(0,25)],2.5,'#d9d1c0');path([(13,8.5),(7.6,15.5),(2.0,23),(0,25)],2.5,'#d9d1c0');path([(-34,31),(-14,28.5),(0,26.5),(14,28.5),(34,31)],2.5,'#d9d1c0')
    s=Site('street');s.V.lathe(0,25.2,fn(0,25)+.03,[(3.3,0),(3.3,.10),(.05,.10)],48,'#ffffff' if S.snow else '#d4cbb8');s.V.lathe(0,25.2,fn(0,25)+.10,[(2.05,0),(2.05,.46),(2.15,.48),(2.15,.58),(1.72,.58),(1.70,.46),(.1,.42)],44,'#ffffff' if S.snow else '#c9bfab')
    [plant('flower' if not S.bare else 'reed',math.cos(a)*k,25.2+math.sin(a)*k,r.uniform(.5,.75),fn(0,25)+.52,i=j%3) for j,(a,k) in enumerate((t,.3+1.2*r.random()**.6) for t in np.linspace(0,18.8,70))];s.put()
    s=Site('lamp');[lampost(s,x,y,fn(x,y),3.7,'#23282a',e) for x,y,e in((-2.5,17.5,300),(2.5,17.5,300),(-2.6,35.5,420),(2.6,35.5,420),(-13,36.2,420),(13,36.2,420),(-3.1,59,420),(3.1,59,420),(-24,36.2,300),(24,36.2,300),(-3,70,300),(3,70,300))];s.put()
    s=Site('bench');[bench(s,q*2.5,21,fn(0,21),-q*math.pi/2,'#7f5236') for q in(-1,1)];[bench(s,q*4.2,26.4+.4,fn(0,26),0,'#7f5236') for q in(-1,1)];s.put()
    bk=Site('bike');[bike(bk,5.4+i*.72,37.4,fn(0,37)+.05,COAT[(i*3+1)%8],math.pi/2+.1) for i in range(6)];bk.put()
    for x,y,h,i in((-7.4,39.4,5.6,0),(7.4,39.4,6.4,1),(15.5,39.4,6.4,3),(-7.4,56.8,5.4,3),(9,56.8,6.6,1),(19,56.8,7,2),(-30,39.4,7,1),(26,39.4,7,2)):plant('oakn',x,y,h,i=i)
    for x,y,h,i in((-10.6,18.6,9.2,1),(9.8,21,8.6,2),(16,30,10,0),(36,66,12,2),(44,80,13,0),(-60,92,12,0)):plant('oakn' if y<40 else 'oak',x,y,h,i=i)
    for q in(-1,1):plant('oak',q*7.6,70,4.6);[plant('box',q*2.9,y,.9) for y in np.arange(61,76,1.0)];[plant('bush',q*(6+i*1.6),75.5,1.5) for i in range(5)];bed(q*8.0,66,7,2.4,[1,0],110,seed=112+q)
    for q in(-1,1):# ribbons of flowers down both sides of the walk, wider drifts in the corners
        for i in range(210):y=r.uniform(7.4,21.5);plant('flower' if not S.bare else 'grass',q*(1.95+r.random()*.62),y,r.uniform(.26,.44),i=(0,3)[i%2] if S.q=='summer' else None)
        for i in range(120):y=r.uniform(8.0,12.6);x=q*(3.9+(y-8)*.42+r.uniform(0,1.5));plant('flower' if not S.bare else 'grass',x,y,r.uniform(.28,.50),i=(1,2,3)[i%3] if S.q=='summer' else None)
    for x,y,h in((15.5,9.5,9),(21,15,10),(17.5,4.5,8.5),(-15.5,9.5,9),(-21,15,10)):plant('oak',x,y,h)
    near(8.2);sprinkle('grass',3000,500,1310,8,30,.07,.17,ok=lambda x,d:not onwalk(x,d,.12) and math.hypot(x,d-25.2)>3.4,seed=5,pw=1.6);turf(lambda x,d:d<37 and math.hypot(x,d-25.2)>3.4,4.4,.8)
    litter(2200,-16,16,7.5,36,seed=6,k=.075)
# ---------- the Thai Pavilion ----------
def thai_front():
    thai_scene();near(12);r=random.Random(5);wz=.40;tx=0.
    if not S.snow:water_mat('pool','#0f1d1c','#ffffff',.86,.030,.7,.012)
    else:street_mat('pool','#e9f0f6',.5)
    sheet([(tx-9.7,15.5),(tx+9.7,15.5),(tx+9.7,34.5),(tx-9.7,34.5)],wz,'pool');s=Site('plaza');G_='#8b8782' if not S.snow else '#f4f8fc'
    n=13
    for i in range(n):x=tx-9.75+(i+.5)*19.5/n;[s.V.box(x,y,.56,19.5/n-.02,w,.14,r.choice(('#8b8782','#95918b','#827e79')) if not S.snow else '#ffffff') for y,w in((15.05,1.1),(34.65,.7))]
    for i in range(12):y=15.6+(i+.5)*18.7/12;[s.V.box(tx+q*9.75,y,.56,.9,18.7/12-.02,.14,r.choice(('#8b8782','#95918b','#827e79')) if not S.snow else '#ffffff') for q in(-1,1)]
    [s.V.box(tx,y,.30,19,.12,.30,'#4a4846') for y in(15.62,34.32)];[s.V.box(tx+q*9.36,25,.30,.12,18.8,.30,'#4a4846') for q in(-1,1)];s.V.box(tx,34.95,.62,25,.30,.32,'#d9d3c4')
    # a walk of pale slabs before it, glazed pots at the corners, low lights along the edge
    strip(-30,30,12.0,14.5,'#cfcabd',lift=.05,mat='PV',n=4)
    for x,y,k,c,p,i in((-3.7,15.05,.95,'#1f4f8f','flower',0),(3.9,15.05,.95,'#1f4f8f','flower',1),(-9.7,24.5,1.0,'#2f7f86','reed',None),(9.7,24.5,1.0,'#2f7f86','reed',None),(-9.2,34.7,1.05,'#1f4f8f','flower',0),(9.2,34.7,1.05,'#1f4f8f','flower',2)):glaze(s,tx+x,y,.70,k,c,p,8,int(x*3+50),i)
    for q in(-1,1):[low(s,tx+q*9.75,y,.70,.55,70) for y in(19.5,29.4)];[low(s,tx+q*x,34.75,.70,.5,60) for x in(3.4,6.4)]
    s.put();pads([(tx-3.6+r.gauss(0,1.0),21.5+r.gauss(0,1.5)) for _ in range(46)]+[(tx+5.6+r.gauss(0,.8),28.5+r.gauss(0,1.5)) for _ in range(26)],wz,3)
    for x,y,h,k in((-13.4,52,6.6,1),(-15.2,55,7.4,2),(-11.6,57.5,6.8,3),(13.2,53,6.8,4),(15.4,56,7.4,5),(11.4,58.5,7,6),(-17,51,6.6,7)):bamboo(tx+x,y,S.gf(tx+x,y),h,12,k)
    for q in(-1,1):
        for i in range(16):x=q*r.uniform(2.6,5.6);y=r.uniform(10.6,11.8);plant('reed',tx+x,y,r.uniform(.8,1.3))
        for i in range(26):plant('flower' if not S.bare else 'grass',tx+q*r.uniform(1.3,5.4),r.uniform(10.8,11.7),r.uniform(.5,.8),i=(1,2,0)[i%3])
        for i in range(22):plant('reed',tx+q*r.uniform(10.5,14),r.uniform(16,34),r.uniform(1.0,1.9));plant('flower' if not S.bare else 'grass',tx+q*r.uniform(10.4,12),r.uniform(16,34),r.uniform(.6,1.0))
    for i in range(200):plant('grass',tx+r.uniform(-6,6),r.uniform(10.2,11.9),r.uniform(.2,.4))
# ---------- Allen Centennial Garden ----------
def koi(z,seed=2,n=9,cx=0,cy=0):
    if S.bare or APP:return
    r=random.Random(seed);s=Site('pond')
    for i in range(n):
        x,y,a=cx+r.uniform(-3.6,3.6),cy+r.uniform(-3.4,3.0),r.random()*6.283;c=r.choice(('#e8642a','#f0a23a','#f4efe4','#e8642a'));k=r.uniform(.8,1.15)
        for j in range(9):t=j/8;w=.13*math.sin(math.pi*(t*.9+.08))*k;u=(t-.5)*.95*k;e=.10*math.sin(t*4.6+i);s.V.ball(x+math.cos(a)*u-math.sin(a)*e,y+math.sin(a)*u+math.cos(a)*e,z+.002,max(.02,w),c if (j+i)%4 else '#f4efe4',9,5,.10)
        u=.62*k;s.V.add([(x+math.cos(a)*.45*k,y+math.sin(a)*.45*k,z+.012),(x+math.cos(a+.22)*u,y+math.sin(a+.22)*u,z+.012),(x+math.cos(a)*u*.86,y+math.sin(a)*u*.86,z+.012),(x+math.cos(a-.22)*u,y+math.sin(a-.22)*u,z+.012)],[(0,1,2,3)],c)
    s.put()
def gazebo(x,y,z,k=1.):# white, eight-sided, under a roof of grey shingles
    s=Site('gazebo');W='#f6f3ea';R0=2.5;s.V.lathe(0,0,0,[(R0+.35,0),(R0+.35,.42),(.05,.44)],8,'#cfc7b6');A=[math.pi/8+i*math.pi/4 for i in range(8)]
    for i,a in enumerate(A):
        px_,py_=math.cos(a)*R0,math.sin(a)*R0;s.V.box(px_,py_,.44,.17,.17,2.6,W,a);b=A[(i+1)%8];qx,qy=math.cos(b)*R0,math.sin(b)*R0
        s.V.tube((px_,py_,2.95),(qx,qy,2.95),.10,.10,W,5);[s.V.ball(px_+(qx-px_)*t,py_+(qy-py_)*t,2.70+.16*abs(t-.5)*2,.07,W,6,4) for t in np.linspace(.08,.92,9)]
        if i!=5:
            s.V.tube((px_,py_,1.28),(qx,qy,1.28),.05,.05,W,5);s.V.tube((px_,py_,.62),(qx,qy,.62),.04,.04,W,5);[s.V.tube((px_+(qx-px_)*t,py_+(qy-py_)*t,.62),(px_+(qx-px_)*t,py_+(qy-py_)*t,1.28),.022,.022,W,4) for t in np.linspace(.1,.9,9)]
    s.R.lathe(0,0,3.02,[(R0+.55,0),(R0*.62,1.0),(.40,1.75)],8,rf('#80868a'),False);s.V.lathe(0,0,4.72,[(.36,0),(.36,.34),(.44,.36),(.02,.78)],8,W);s.lamp(0,0,2.5,130,'#ffcf94',.3);s.put(x,y,z,.2,k)
def allen_front():
    start(S.q,S.sc,5,36,pu=800);hx,hy=X(985,82),82;px,py=-1.2,25.2;r=random.Random(6)
    if 'maple' not in S.T:mc=dict(spring=['#a8324a','#c24a5c'],summer=['#7d2433','#96303f','#6a1d2c'],fall=['#d8342a','#e8542f','#b8242a'],winter=['#6b5647'],snow=['#eef3f8','#6b5647'])[S.q];rr=random.Random(12);S.T['maple']=[K.leaves(f'maple{i}',[(rr.uniform(-.34,.34),rr.uniform(-.28,.28),rr.uniform(.42,.68),rr.uniform(.17,.25)) for _ in range(9)],7000 if not S.bare else 1200,.022,mc,90+i,K.branches(Bag(),3+i,'#4a3a34',1,.5,2,.03,.2) and None) for i in range(2)]
    ed=lambda a:1+.10*math.sin(a*2+.6)+.07*math.sin(a*3+2)+.04*math.sin(a*5);RX,RY=5.4,7.2
    def fn(x,y):
        a=math.atan2((y-py)/RY,(x-px)/RX);d=math.hypot((x-px)/RX,(y-py)/RY)/ed(a);return .7+.6*sm((y-39)/10)+1.0*sm((y-60)/30)-1.5*(1-sm((d-.86)/.22))+.10*math.sin(x*.7+y*.4)*sm((d-1.1)/.5)
    ground(fn,8,420);hills(800,.8);wz=.36;ring=[(px+math.cos(a)*RX*ed(a),py+math.sin(a)*RY*ed(a)) for a in np.linspace(0,2*math.pi,120,endpoint=False)]
    if not S.snow:water_mat('koi','#23402f','#f4fff4',.70,.035,.9,.015)
    else:street_mat('koi','#e6eef5',.5)
    sheet(ring,wz,'koi');cobbles(ring,wz+.04,.15,.34,3,rows=2);koi(wz,2,9,px+.4,py-2.6)
    s=Site('shore');[s.SM.ball(x,y,S.gf(x,y)+.06,k,'#b7aa9c' if not S.snow else '#ffffff',26,14,.36,.035,r) for x,y,k in((px-5.9,19.6,.8),(px+5.7,20.6,.75),(px-3.2,17.6,.55),(px+2.9,17.4,.62),(px+6.4,29,.8))];s.put()
    pads([(px-3.0+r.gauss(0,.8),py-1.2+r.gauss(0,1.5)) for _ in range(34)]+[(px+3.4+r.gauss(0,.5),py-3.2+r.gauss(0,.9)) for _ in range(16)],wz,5)
    s=Site();redbridge(s,px+.3,31.0,.92,14.2,1.9,.05,'#b8242f',.85);s.put(name='redbridge')
    h=deanhouse();h.put(hx,hy,fn(hx,hy)-.1,.10,1.0);pos('smoke',hx+3.4*math.cos(.10)+.5*math.sin(.10),hy+.3,fn(hx,hy)+16.9);cx=X(905,52);P='#dccdb0'
    path([(px+7.4,31.4),(X(1010,34),34),(X(1180,36),36),(X(1560,37),37)],1.9,P);path([(px-7.0,30.6),(X(420,33),33),(X(240,35),35)],1.9,P);path([(X(960,34),34),(cx,42),(cx,50),(cx,58),(cx+1,66),(hx-6.5,72)],2.2,P);path([(cx-9,52),(cx,52),(cx+9,52)],1.8,P)
    gazebo(X(560,50),50,fn(X(560,50),50),1.0);s=Site('pergola');pergola(s,X(1215,60),60,fn(X(1215,60),60),7.5,-.05,'#b5774a');pergola(s,X(400,66),66,fn(X(400,66),66),6,.05,'#b5774a');s.put();s=Site('urn')
    for x,y,k in((hx-1.2,69,1.5),(cx-3.2,44.6,.9),(cx+3.2,44.6,.9)):g=fn(x,y);s.SM.lathe(x,y,g,[(.62*k,0),(.62*k,.18*k),(.34*k,.32*k),(.30*k,.55*k),(.62*k,.8*k),(.84*k,1.2*k),(.95*k,1.35*k),(.80*k,1.34*k),(.1,1.1*k)],24,'#d6ccb8');[plant('flower' if not S.bare else 'reed',x+r.uniform(-.4,.4)*k,y+r.uniform(-.4,.4)*k,.9*k,g+1.1*k) for _ in range(5)]
    s.put();s=Site('bench');bench(s,px+7.9,24.6,fn(px+7.9,24.6),-1.2,'#8a5a3a');[lampost(s,x,y,fn(x,y),2.8,e=240,globe=.8) for x,y in((px+8.2,30),(px-7.8,29.4),(X(860,44),44),(X(1120,44),44))];[low(s,px+math.cos(a)*RX*1.18,py+math.sin(a)*RY*1.12,fn(px+math.cos(a)*RX*1.18,py+math.sin(a)*RY*1.12),.5,50) for a in(-2.5,-.62,.12,3.0)];s.put()
    for i,(u,d,w,dd,c) in enumerate(((770,48,7.0,3.4,[0,1,2]),(1048,48,7.0,3.4,[2,3,0]),(770,56.5,7.0,3.2,[1,3]),(1048,56.5,7.0,3.2,[0,2]),(1190,40,7,2.4,[1,0,3]))):
        bed(X(u,d),d,w,dd,c,150,(.55,1.0),60+i)
        if d>45:[plant('fir',X(u,d)+a*w/2,d+b*dd/2,1.7,wide=1.1) for a in(-1,1) for b in(-1,1)]
    # round the pond: drifts of flowers in front, irises and reeds, the dark red maple, a weeping spruce
    D=lambda x,y:math.hypot((x-px)/RX,(y-py)/RY)/ed(math.atan2((y-py)/RY,(x-px)/RX))
    for i in range(330):
        y=r.uniform(10.6,16.6);x=r.uniform(-5.6,5.4)*(y/14.)
        if D(x,y)>1.16 and r.random()<.35+.65*abs(math.sin(x*.9+y*.6)):plant('flower' if not S.bare else 'grass',x,y,r.uniform(.42,.80)*(1.12-.45*sm((y-12.5)/4)),i=int((x*.55+y*.35+8)%4) if S.q!='fall' else None)
    for i in range(300):
        y=r.uniform(10.4,20);x=r.uniform(-7,7)*(y/14.)
        if D(x,y)>1.10:plant('grass',x,y,r.uniform(.2,.42))
    for a in np.linspace(0,6.28,70):
        k=1.13+.05*math.sin(a*7);x,y=px+math.cos(a)*RX*ed(a)*k,py+math.sin(a)*RY*ed(a)*k
        if math.sin(a*4+1)>-.15 and not(y>28.5 and abs(y-31)<1.7) and y>18.5:plant('reed',x,y,r.uniform(.7,1.25));plant('flower' if not S.bare else 'grass',x+.2,y,r.uniform(.6,.95),i=4 if S.q=='summer' else 3)
    plant('maple',px-7.4,27.0,4.4);plant('maple',X(1165,36),35,3.8);plant('fir',px-9.2,35,6.8,wide=.62);plant('fir',X(1290,44),44,7.4,wide=.7)
    ok=lambda x,d:abs(x-cx)>2.6 and not(33<d<38) and D(x,d)>1.25 and not(abs(x-cx)<10.6 and 45<d<59) and not(hx-13<x<hx+13 and d>70) and math.hypot(x-X(560,50),d-50)>3.6
    sprinkle('box',22,-20,1620,58,74,1.0,1.9,ok=ok,seed=71);sprinkle('bush',60,-20,1620,38,80,1.1,2.4,ok=ok,seed=72);sprinkle('flower',240,-20,1620,38,72,.6,1.1,ok=ok,seed=73);sprinkle('reed',44,-20,1620,48,74,1.0,2.0,ok=ok,seed=74)
    for i in range(26):plant('bush' if i%3 else 'flower' if not S.bare else 'reed',hx-8+i*.66,hy-11.6-(i%2)*.8,1.0+.5*(i%4==0))
    okh=lambda x,d:not(hx-15<x<hx+14 and d<104);plant('oak',X(690,80),80,11);plant('oak',X(1310,84),84,10.5);plant('bloom',X(1245,72),72,5.2);plant('bloom',X(455,76),76,6);plant('fir',X(330,56),56,8.5)
    sprinkle('oak',34,-60,1660,96,150,10,16,ok=okh,seed=75);sprinkle('fir',14,-60,1660,92,140,9,15,ok=okh,seed=76)
    for x,y,h in((13.5,11,8),(17,22,9),(-13.5,11,8)):plant('oak',x,y,h)
    near(10.5);turf(lambda x,d:D(x,d)>1.12,4.6,.8);litter(1400,-9,9,11,40,ok=lambda x,y:D(x,y)>1.05,seed=8,k=.08)
# ---------- Tenney Park ----------
def ys_(x):return 18.3+1.3*math.sin(x*.42+.5)+.6*math.sin(x*1.1)
def bank(x,y):d=ys_(x)-y;return .62*sm((d+.6)/2.6)-.60*(1-sm((d+2.2)/2.6))+.05*math.sin(x*1.7+y)
def lagoon(bx_):
    if S.bare and not OPEN:street_mat('lagoon','#dbe7f0' if S.snow else '#b9d2de',.18,1.);S.M['lagoon'].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.8
    else:water_mat('lagoon','#1f3f38','#f2fbf6',.76,.045,.6,.015)
    sheet([(-70,13),(70,13),(120,100),(-120,100)],-.12,'lagoon')
def canoe2(s,x,y,z,c,rot=0,k=1.):
    q=Bag();w=Bag();n=36;m=9;V=[]
    for i in range(n+1):
        t=i/n;a=-2.55+5.1*t;b=.46*max(.0,math.sin(math.pi*t))**.82;h=.43+.27*abs(2*t-1)**3.2;kz=.02+.24*abs(2*t-1)**7
        for j in range(m):u=-1+2*j/(m-1);V.append((a,b*np.sign(u)*abs(u)**.72,kz+(h-kz)*abs(u)**2.6))
    q.add(V,[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(n) for j in range(m-1)],c);q.add([(p[0],p[1]*.95,p[2]+.012) for p in V],[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(n) for j in range(m-1)],'#d9b784')
    for e in(0,m-1):[w.tube(V[i*m+e],V[(i+1)*m+e],.022,.022,'#8a5a34',6) for i in range(n)]
    for a in(-1.25,0,1.25):i=int((a+2.55)/5.1*n);w.box(a,0,.36,.20,abs(V[i*m][1])*1.9,.03,'#c9a574')
    if S.snow:w.box(0,0,.25,3.6,.5,.08,'#ffffff')
    for i in range(2):w.tube((-.9+i*.5,-.2+i*.35,.40),(1.0+i*.3,-.1+i*.2,.44),.016,.016,'#c08a50',6);w.box(1.15+i*.3,-.09+i*.19,.43,.42,.14,.02,'#c08a50')
    turn(q,s.SM,x,y,z,rot,k);turn(w,s.V,x,y,z,rot,k)
def tenney_front():
    tenney_scene();near(12);r=random.Random(4);wz=-.12
    s=Site('bench');bench(s,-2.75,14.6,S.gf(-2.75,14.6),math.pi+.12,'#8a5a3a');lampost(s,-4.35,14.9,S.gf(-4.3,14.9),3.4,'#23282a',260,.8);s.put()
    if not S.bare:s=Site('boat');canoe2(s,2.9,16.4,S.gf(2.9,16.4)+.02,'#b8322a',.35);canoe2(s,3.7,15.2,S.gf(3.7,15.2)+.02,'#2f6f5c',.28);s.put()
    if not S.bare and not APP:s=Site('duck');[duck(s,x,y,wz,a,d,1.15) for x,y,a,d in((-.3,23.0,.35,True),(1.15,23.7,.5,False),(-1.7,26.4,.1,True),(5.2,27.4,2.7,False))];[duck(s,x,y,wz,.45,False,.52) for x,y in((.55,22.75),(.05,22.35),(.75,22.2),(1.35,22.6))] if S.q in('spring','summer') else 0;s.put()
    pads([(x_,ys_(x_)+2.4+abs(r.gauss(0,1.3))) for x_ in [r.uniform(-6.5,-1.2) for _ in range(44)]]+[(r.uniform(3.4,7.5),ys_(4)+3+abs(r.gauss(0,1.5))) for _ in range(28)]+[(r.uniform(-16,-10),r.uniform(28,33)) for _ in range(36)],wz,4)
    for i in range(110):
        x=r.uniform(-9,9);y=ys_(x)+r.uniform(-.7,.5)
        if math.sin(x*1.15+.4)>.05:plant('reed',x,y,r.uniform(.7,1.35),max(wz-.05,S.gf(x,y)-.05))
    for i in range(420):
        y=r.uniform(10.6,18.2);x=r.uniform(-.5,.5)*y*.95
        if S.gf(x,y)>-.02 and abs(y-(12.0-.013*x*x))>.95:plant('grass',x,y,r.uniform(.14,.34))
    for i in range(130 if not S.bare else 0):
        y=r.uniform(11.2,16.8);x=r.uniform(-.5,.5)*y*.95
        if S.gf(x,y)>.1 and math.sin(x*1.4+y*.9+2)>.15:plant('flower',x,y,r.uniform(.35,.6),i=(3,1)[i%2] if S.q=='summer' else None)
    near(11);turf(lambda x,d:S.gf(x,d)>0,1.7,.9);litter(900,-7,7,11,18,ok=lambda x,y:S.gf(x,y)>.05,seed=2,k=.07);plant('willow',6.5,17.6,8.4);plant('willow',-12.5,27,10.5);plant('willow',14.5,30,11)
    for x,y,h in((-15,27.5,.0),(15,31,.0)):b=Bag();b.lathe(x,y,-.6,[(6.5,0),(5.5,.75),(3.5,1.0),(.1,1.1)],36,GC[S.q]);tag('lawn');b.obj('isle',S.M['GR'],True)
    if (S.snow or S.bare) and not OPEN:# the ice has been swept for skating: long curved marks, a bench at its edge
        b=Bag()
        for i in range(70):
            x,y=r.uniform(-9,9),r.uniform(21,37);R_=r.uniform(1.5,5);a0=r.random()*6.283;L_=r.uniform(.5,1.5);w=.018
            for j in range(12):t,u=a0+L_*j/12,a0+L_*(j+1)/12;b.add([(x+math.cos(t)*R_,y+math.sin(t)*R_,wz+.012),(x+math.cos(u)*R_,y+math.sin(u)*R_,wz+.012),(x+math.cos(u)*(R_+w),y+math.sin(u)*(R_+w),wz+.012),(x+math.cos(t)*(R_+w),y+math.sin(t)*(R_+w),wz+.012)],[(0,1,2,3)],'#ffffff')
        tag('pond');b.obj('marks',S.M['V'])
        # warm bulbs over the rink, a lantern and a pair of skates left on the bench
        st=Site('lamp');bu=Site('bulbs');Pp=[(-6.6,20.6),(-7.6,33.5),(7.4,20.8),(8.2,33.5)];[(st.MT.tube((x,y,-.2),(x,y,4.3),.05,.04,'#3a3f42',7),S.snow and st.V.ball(x,y,4.32,.09,'#ffffff',7,5,.6)) for x,y in Pp]
        for i,j,n in((0,2,22),(1,3,24),(0,3,26),(2,1,26)):sbulbs(bu,(*Pp[i],4.25),(*Pp[j],4.25),n,.95,.055)
        [st.lamp(x,y,3.2,150,'#ffc983',.6) for x,y in((-3.5,22),(3.5,22),(-3.6,31),(3.8,31),(0,26.5))];bu.put()
        bz=S.gf(-2.75,14.6);x=-1.35;y=14.7;st.MT.lathe(x,y,S.gf(x,y)+.02,[(.11,0),(.11,.05),(.09,.06),(.09,.28),(.12,.30),(.02,.40)],10,'#2f3537');st.BU.ball(x,y,S.gf(x,y)+.18,.075,'#fff1d2',8,6);st.lamp(x,y-.3,S.gf(x,y)+.35,28,'#ffb765',.08)
        for q,(x,a) in enumerate(((-2.35,.2),(-2.08,-.15))):
            z=bz+.60;k=Bag();k.box(0,-.02,.05,.10,.27,.09,'#f7f5ef');k.box(0,.07,.13,.10,.11,.17,'#f7f5ef');k.box(0,-.02,.0,.012,.32,.045,'#aeb7bd');k.box(0,.07,.29,.11,.12,.025,'#c23a2c');[k.box(0,.005,.15+i*.04,.075,.02,.012,'#c23a2c') for i in range(3)];turn(k,st.V,x,14.42,z-.05,a+1.3)
        st.put()
# ---------- Monona Terrace, the skyline ----------
def shorewall(x,w):
    s=Site('shore');[s.V.box(x-w/2+(i+.5)*4,215.9,-.9,3.96,1.2,2.5,'#dcd6c8' if i%2 else '#d4cdbd') for i in range(int(w/4))];s.V.box(x,215.9,1.6,w,1.6,.22,'#ffffff' if S.snow else '#efe9dc');s.put()
def terrace_front():terrace_scene()
def skyline_front():# from Olin Park: the order of the blocks is the real one, from the yellow offices on the left to the glass tower on the right
    start(S.q,S.sc,11,250,pu=930);cx,cy=X(850,352),352;TU=1112;r=random.Random(3)
    fn=lambda x,y:1.5+1.2*sm((y-254)/6)+10.5*sm((y-272)/50);land(fn,1200,shore='none');rip(lambda x:abs(x-X(TU,250))<31,250);hills(1300,.75);shorewall2(X(TU,250),62)
    c=capitol();c.put(cx,cy,fn(cx,cy)-.5,0,.56);t=terrace();t.put(X(TU,262),260,1.4,-.04,.47)
    def bl(u,d,w,dp,h,k,c,win,seed,top=None,cap='#efeadd'):s=Site('hotel');x=X(u,d);z=fn(x,d-4)-1;bx(getattr(s,k),x,d,z,w,dp,h,c,0,win,seed);s.V.box(x,d,z+h,w+.7,dp+.7,.5,rf(cap));top and (bx(getattr(s,k),x+top[0],d+1,z+h+.4,top[1],dp*.7,top[2],c,0,win,seed+1),s.V.box(x+top[0],d+1,z+h+.4+top[2],top[1]+.5,dp*.7+.5,.4,rf(cap)));s.put()
    G_=(2.0,2.2,.44,.60)
    for a in((478,300,16,10,15,'A','#8fb3ad',(1.8,2.1,.80,.74),1,(1,10,3)),(556,298,17,10,14.5,'P','#e2cd87',(2.2,2.1,.66,.46),2,(2,9,2.2)),(642,296,14,10,17.5,'B','#8a5442',G_,3,(0,8,2.4)),(706,302,11,10,12,'P','#e9e0cd',G_,4),(766,300,10,9,8.6,'B','#b0714f',G_,5),(820,304,9,9,7,'T','#d9cfbd',G_,6),(886,300,13,9,7.6,'P','#efe9dc',(2.0,2.2,.62,.46),7),(952,303,11,9,9.6,'B','#a8694f',G_,8),(1012,298,13.5,10,21.5,'A','#cdd0cc',(1.8,2.2,.40,.64),9,(0,8.5,4)),(1076,306,12,10,15.5,'B','#7d4e3c',G_,10),(1140,300,14,10,21,'P','#f2ecdf',(1.9,2.1,.58,.48),11,(-1,8,2.6)),(1218,302,15,10,17.5,'B','#c07a52',(2.0,2.2,.56,.50),12,(1,9,2.6)),(1306,300,11,10,20.5,'A','#55707e',(1.5,2.1,.84,.78),13,(1,7,2)),(1372,304,13,10,13.5,'P','#efe9dc',G_,14),(1446,300,16,10,11,'B','#a8694f',G_,15),(1262,322,14,9,12,'P','#d9cfbd',G_,16),(600,326,16,9,11,'T','#cdb894',G_,17),(392,302,17,10,12,'B','#a8694f',G_,21,(1,8,2.2)),(300,306,15,10,14.5,'P','#e6dcc8',(2.0,2.2,.56,.5),22),(212,300,17,10,10.5,'B','#c9a57c',G_,23),(120,304,15,10,13,'A','#b9bfbf',(1.8,2.1,.72,.66),24,(0,8,2.4)),(30,302,16,10,9.5,'B','#9c5a44',G_,25),(980,330,16,9,12,'B','#b98a62',G_,18)):bl(*a)
    town(420,-40,1700,(11,17),7,('#c9b18a','#b07a5c','#d9cfbd','#b9bfbf'))
    path([(X(-40,255),255),(X(700,255),255.2),(X(1700,255),255)],2.6,'#dfd3ba')
    def ok(x,d):u=930+x*1500/d;return not(TU-172<u<TU+172 and d<285)
    sprinkle('oak',96,-60,1560,258,288,5,8.5,ok=ok,seed=121);sprinkle('oak',26,700,1010,262,292,5,7.5,ok=ok,seed=122);sprinkle('fir',8,340,1560,258,280,5,8,ok=ok,seed=124);sprinkle('bloom',8,340,1560,257,268,4,5.5,ok=ok,seed=126);sprinkle('oak',40,300,1600,340,400,9,13,seed=125)
    for q in(-1,1):plant('oak',X(TU,262)+q*17,252.8,4.4);plant('oak',X(TU,262)+q*29,252.8,3.6)
    turf(lambda x,d:True,1.12);lamps_along(16,340,1560,253.6,4.2,1300);s=Site('bench');[bench(s,X(u,253.9),253.9,1.7,0) for u in range(380,1500,90) if abs(u-TU)>190];s.put()
def rip(skip,d,k=1.):
    s=Site('shore');r=random.Random(3);x=X(-60,d)
    while x<X(1560,d):
        if not skip(x):
            for j in range(4):w=r.uniform(.45,1.05)*k;s.V.ball(x+r.uniform(-.5,.5),d-1.6+j*.75,-.15+j*.42,w,r.choice(('#a8a095','#8f887e','#bdb5a8','#9a9084','#b3a99a')),8,6,.62,.34,r)
            if S.snow and r.random()<.85:s.V.ball(x,d+.4,1.35,r.uniform(.7,1.2),'#ffffff',8,5,.42,.2,r)
        x+=r.uniform(.7,1.2)
    s.put()
def shorewall2(x,w):
    s=Site('shore');[s.V.box(x-w/2+(i+.5)*2,250,-.9,1.97,.9,2.4,'#dcd6c8' if i%2 else '#d4cdbd') for i in range(int(w/2))];s.V.box(x,250,1.5,w,1.2,.18,'#ffffff' if S.snow else '#efe9dc');s.put()
FRONT=dict(state=state_front,bascom=bascom_front,randall=randall_front,gym=gym_front,thai=thai_front,allen=allen_front,tenney=tenney_front,terrace=terrace_front,skyline=skyline_front)
VIEW=dict(state=(872,700),bascom=(849,720),randall=(890,740),gym=(905,760),thai=(884,860),allen=(812,900),tenney=(884,820),terrace=(902,860),skyline=(930,760))# middle column and width of the picture
for k_,(m_,w_) in [a for a in VIEW.items() if a[0] not in('terrace','skyline')]:CROP[k_]=(m_-w_/2-6,m_+w_/2+6)

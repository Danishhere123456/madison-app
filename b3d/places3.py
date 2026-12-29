# Rebuilt from photographs, so that each building is the one that stands there.
from places2 import *
import places,places2
def folk(*a,**k):return
places.folk=places2.folk=folk
_TX={}
def text(b,t,x,y,z,h,c,rot=0,font='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',thick=.04,squeeze=1.,serif=False):# letters standing on a wall that faces -Y
    f=font.replace('Sans-Bold','Serif-Bold') if serif else font;k=(t,f)
    if k not in _TX:
        cu=bpy.data.curves.new('t','FONT');cu.body=t;cu.align_x='CENTER'
        try:cu.font=bpy.data.fonts.load(f,check_existing=True)
        except Exception:pass
        cu.resolution_u=3;o=bpy.data.objects.new('t',cu);link(o);bpy.context.view_layer.update();me=o.to_mesh();_TX[k]=([tuple(v.co) for v in me.vertices],[tuple(p.vertices) for p in me.polygons]);o.to_mesh_clear();bpy.data.objects.remove(o)
    V,F=_TX[k];q,n=math.cos(rot),math.sin(rot);s=h/.70;W=[(x+a*s*squeeze*q+thick*n,y+a*s*squeeze*n-thick*q,z+e*s) for a,e,_ in V];b.add(W,F,c)
def vtext(b,t,x,y,z,h,step,c,rot=0,**k):[text(b,ch,x,y,z-i*step,h,c,rot,**k) for i,ch in enumerate(t)]
def drum(b,x,y,z,r,h,c,n=40):b.lathe(x,y,z,[(r,0),(r,h)],n,c)
def bricks_round(s,x,y,z,r,h,c,n=48):# a round tower in real brickwork
    V=[];F=[];uv=[]
    for i in range(n):a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n;V+=[(x+math.cos(a0)*r,y+math.sin(a0)*r,z),(x+math.cos(a1)*r,y+math.sin(a1)*r,z),(x+math.cos(a1)*r,y+math.sin(a1)*r,z+h),(x+math.cos(a0)*r,y+math.sin(a0)*r,z+h)];F.append((4*i,4*i+1,4*i+2,4*i+3));uv.append([(a0*r,0),(a1*r,0),(a1*r,h),(a0*r,h)])
    s.B.add(V,F,c,uv,NW)
def rampart(s,x,y,z,r,c,st,h=3.4,n=14):# the flared crown of a Red Gym tower: corbels, a band of brick, battlements with a stone cap
    for i in range(int(r*6.5)):a=2*math.pi*i/int(r*6.5);bx(s.B,x+math.cos(a)*(r+.17),y+math.sin(a)*(r+.17),z,.42,.42,h*.34,c,a+math.pi/2)
    bricks_round(s,x,y,z+h*.34,r+.42,h*.40,c);s.V.lathe(x,y,z+h*.34,[(r-.1,0),(r+.42,0)],40,c)
    for i in range(n):
        a=2*math.pi*(i+.5)/n;w=2*math.pi*(r+.3)/n*.80;bx(s.B,x+math.cos(a)*(r+.2),y+math.sin(a)*(r+.2),z+h*.74,w,.5,h*.26,c,a+math.pi/2);s.V.box(x+math.cos(a)*(r+.2),y+math.sin(a)*(r+.2),z+h,w+.12,.66,.16,rf(st),a+math.pi/2)
def slitw(s,x,y,z,w,h,rot=0,rnd=True,st='#6e5548',glass='#d9e2e6',sill=True):
    (archp if rnd else (lambda b,*a:archp(b,*a[:5],a[5],a[6],2,True)))(s.GL,x,y,z,w,h,glass,rot);archring(s.B,x+.0,y,z,w+.10,h,.22,.13,'#cf6446',rot,12) if rnd else s.B.box(x+.05*math.sin(rot),y-.05*math.cos(rot),z+h+.02,w+.45,.22,.24,'#cf6446',rot)
    q,n=math.cos(rot),math.sin(rot);pass
    if sill:s.V.box(x+.12*n,y-.12*q,z-.24,w+.5,.34,.24,st,rot)
def redgym():
    s=Site();C='#b4472f';ST='#6e5548';g='#c9d6dc'
    # the low front with a great drum at each corner
    bx(s.B,0,-10,0,36,8,12.4,C);s.V.box(0,-14.05,9.6,30,.25,.36,ST);s.V.box(0,-10,12.3,36,8.3,.3,ST);[bx(s.B,-14+i*2.55,-13.8,12.6,1.9,.5,1.1,C) for i in range(12)];[s.V.box(-14+i*2.55,-13.8,13.7,2.1,.7,.2,rf(ST)) for i in range(12)]
    for q in(-1,1):
        x=q*18.4;s.V.lathe(x,-9.4,0,[(5.9,0),(5.9,1.6),(5.6,1.8)],44,'#8a6f5e');bricks_round(s,x,-9.4,0,5.55,18.6,C);rampart(s,x,-9.4,17.6,5.55,C,ST,3.5,14)
        for a in(-.62,.05,.72):
            t=a*1.0+(-.10*q);X_,Y_=x+math.sin(t)*5.6,-9.4-math.cos(t)*5.6
            for z,h,r in((2.6,2.1,False),(7.0,2.6,False),(13.2,2.2,True)):slitw(s,X_,Y_,z,1.05,h,t,r,ST,g)
        bricks_round(s,q*13.2,-5.4,0,1.75,26.4,C,24);rampart(s,q*13.2,-5.4,25.6,1.75,C,ST,2.6,8);[s.V.lathe(q*13.2,-5.4,z,[(1.75,0),(1.95,.05),(1.95,.35),(1.75,.4)],24,ST) for z in(17.6,)]
    # the main hall behind it, with its stepped gable and a turret on the point
    bx(s.B,0,4,0,26.4,18,22.2,C);n=6
    for i in range(n):bx(s.B,0,-4.4,22.2+i*1.15,25-(i*3.35),1.3,1.17,C);s.V.box(0,-4.4,22.2+(i+1)*1.15,25-(i*3.35)+.3,1.6,.18,rf(ST))
    s.R.prism(0,5,22.2,20,24,7,rf('#7b8288'),math.pi/2);bricks_round(s,0,-5.2,22.6,1.7,10.6,C,24);s.B.lathe(0,-5.2,19.4,[(.05,0),(1.7,3.2)],24,C);rampart(s,0,-5.2,32.4,1.7,C,ST,2.6,8)
    s.V.box(0,-5.08,21.9,25.4,.3,.3,ST);[s.V.box(0,-5.08,z,25.8,.24,.20,ST) for z in(13.9,18.6)];[s.B.box(u,-5.1,13,.9,.3,8.4,'#a8402b') for u in(-11.6,-8.3,8.3,11.6)];[slitw(s,q*10,-5.06,z,.9,2.0,0,True,ST,g) for q in(-1,1) for z in(15.0,)];[bx(s.B,-11.6+i*.95,-5.15,21.2,.45,.3,.7,C) for i in range(26)]
    [slitw(s,-6.4+i*3.2,-5.06,14.8,.85,2.7,0,True,ST,g) for i in range(5)];[slitw(s,u,-5.06,23.3,.7,2.0,0,False,ST,g) for u in(-5.3,-4.0,4.0,5.3)];[slitw(s,-6.3+i*1.4,-5.06,13.0-.6,.8,.95,0,False,ST,g,False) for i in range(10)]
    # the doorway and the low windows
    for u in(-9.5,-6.2,6.2,9.5):slitw(s,u,-14.06,6.6,.75,1.3,0,True,ST,g)
    archp(s.GL,0,-14.10,.8,5.2,2.6,'#4a3028',0,18);[s.B.tube((math.cos(a)*(3.65+k*.42),-14.2,3.4+math.sin(a)*(3.65+k*.42)),(math.cos(a+.16)*(3.65+k*.42),-14.2,3.4+math.sin(a+.16)*(3.65+k*.42)),.16,.16,['#cf6446','#a53d28'][k%2],4) for k in range(2) for a in np.arange(0,math.pi-.1,.16)];[s.V.box(0,-14.08,z,30,.22,.22,ST) for z in(1.2,5.6)];[s.MT.tube((u,-14.2,.4),(u,-14.2,12.2),.09,.09,'#5a4a44',6) for u in(-12.2,12.2)];[s.B.box(u,-14.1,.4,1.0,.3,11.6,'#a8402b') for u in(-13.4,-7.9,-4.2,4.2,7.9,13.4)];archring(s.V,0,-14.06,.8,5.2,2.6,.95,.6,ST,0,20);text(s.V,'ARMORY',0,-14.2,8.1,.62,'#e9d9c4',serif=True);[slitw(s,u,-14.06,2.0,2.3,1.5,0,True,ST,g) for u in(-9.6,-5.9,5.9,9.6)];steps(s.V,0,-14.4,0,7,4,.5,.2,'#d9cdbb','#c6b8a3')
    r=random.Random(8);IV=dict(spring=['#7fb84e','#97cc64'],summer=['#4f9a3f','#6bb350'],fall=['#c2402f','#e0633a'],winter=['#8a7262'],snow=['#eef3f8','#8a7262'])[S.q]
    for q in(-1,1):
        for i in range(520 if not S.bare else 120):a=r.uniform(-1.3,1.3);h=(r.random()**1.8)*(9-abs(a)*3);s.L.ball(q*18.4+math.sin(a)*5.75,-9.4-math.cos(a)*5.75,h,.2+r.random()*.22,r.choice(IV),5,4,.9,.3,r)
    for q in(-24,-12,-4,4,12,24):s.lamp(q,-22,1.2,1300,'#ffc88a',1)
    s.lamp(0,-20,12,900,'#ffc88a',2);s.lamp(-19,-20,13,500,'#ffc88a',1.5);s.lamp(19,-20,13,500,'#ffc88a',1.5);return s
def science():
    s=Site();C='#9e3b2a';C2='#b14a35';SL='#55606b';BS='#8f8478';w=(4.2,5.4,.62,.56);G='#e4ebee'
    def win3(x,y,z,n,p,wd,h,rot=0,rnd=True):[(archp(s.GL,x+(i-(n-1)/2)*p,y-.05,z,wd,h,'#8fa9b4') if rnd else archp(s.GL,x+(i-(n-1)/2)*p,y-.05,z,wd,h,'#8fa9b4',0,2,True),[s.V.box(x+(i-(n-1)/2)*p+u,y-.10,z,.10,.10,h+(wd*.44 if rnd and abs(u)<.1 else 0),'#f7f3ea') for u in(-wd/2+.05,0,wd/2-.05)],[s.V.box(x+(i-(n-1)/2)*p,y-.10,z+h*k,wd,.10,.09,'#f7f3ea') for k in(0,.5,1)],s.V.box(x+(i-(n-1)/2)*p,y-.1,z-.28,wd+.5,.3,.26,'#7b2d20')) for i in range(n)]
    # two long wings and an end block on each
    for q in(-1,1):
        x=q*14;bx(s.T,x,1,0,12,15,3.4,BS);bx(s.B,x,1,3.4,11.4,14.6,15.2,C);[s.V.box(x,1,z,11.8,15,.35,C2) for z in(8.2,13.2,18.2)];win3(x,-6.3,4.4,2,5,2.6,1.9);win3(x,-6.3,9.4,2,5,3.0,2.6,0,False);win3(x,-6.3,14.2,2,5,3.0,2.6,0,False);s.R.prism(x,1,18.6,12.6,16.4,7,rf(SL))
        x=q*27.5;bx(s.T,x,-1,0,16,19,3.4,BS);bx(s.B,x,-1,3.4,15.4,18.4,15.8,C);[s.V.box(x,-1,z,15.9,18.9,.35,C2) for z in(8.2,13.2)];dentil(s.V,x,-1,18.6,15.4,18.4,C2,.8,.6);s.V.box(x,-1,19.2,16.4,19.4,.5,C2);win3(x,-10.2,4.4,3,4.7,2.6,1.9);win3(x,-10.2,9.4,3,4.7,2.7,2.6,0,False);win3(x,-10.2,14.2,3,4.7,2.5,1.8);s.R.prism(x,-1,19.6,17.2,20.2,9.6,rf(SL),0,7.9);bx(s.B,x,-8.4,19.4,4.6,2.4,3.6,C);gable(s,s.B,x,-8.2,23,4.6,2.8,2.8,C,SL);archp(s.GL,x,-9.68,20.6,2.1,1.2,'#8fa9b4');s.GO.tube((x,-1,29),(x,-1,31),.10,.03,'#8a9a90',6)
        for u in(-3,3):bx(s.B,x-q*9+u*.4,4,24,1.3,1.8,5.4,C)
    # the tall middle
    bx(s.T,0,-3,0,17.6,19,4.0,BS);bx(s.B,0,-3,4.0,17,18.4,29.6,C);[s.V.box(0,-3,z,17.5,18.9,.35,C2) for z in(9.2,14.4,19.8,25.6)];bx(s.B,0,-12.35,20.2,15.6,.4,4.6,C)
    archp(s.GL,0,-12.3,0,5.4,4.2,'#6e4a3a',0,20);archring(s.T,0,-12.28,0,5.4,4.2,1.5,.8,BS,0,22);win3(0,-12.2,10.2,3,4.2,2.7,2.7,0,False);win3(0,-12.2,15.2,3,4.2,2.3,1.9);text(s.V,'SCIENCE HALL',0,-12.62,21.4,.95,'#e9dccb',serif=True);win3(0,-12.2,26.0-.0,5,2.3,1.5,1.5,0,False);win3(0,-12.2,28.6,3,4.0,2.5,1.9)
    dentil(s.V,0,-3,33.0,17,18.4,C2,.8,.6);s.V.box(0,-3,33.5,18,19.4,.5,C2);gable(s,s.B,0,-3,34,13.4,18.4,9.4,C,SL,0,.7);win3(0,-12.2,36.0,2,1.6,.95,1.6,0,False)
    for sx in(-1,1):
        for sy in(-1,1):bx(s.B,sx*7.2,-3+sy*7.9,33.6,2.8,2.8,3.0,C);s.V.box(sx*7.2,-3+sy*7.9,36.5,3.2,3.2,.3,C2);s.R.lathe(sx*7.2,-3+sy*7.9,36.8,[(2.2,0),(.03,6.4)],4,rf(SL));s.GO.tube((sx*7.2,-3+sy*7.9,43),(sx*7.2,-3+sy*7.9,44.4),.08,.03,'#7fa59a',5)
    s.GO.lathe(0,-11.6,43.2,[(.5,0),(.34,.6),(.2,1.6),(.04,3)],8,'#6f9a8e');steps(s.V,0,-12.6,0,9,6,.55,.26,'#d6cdbd','#c4baa8')
    for q in(-30,-17,-6,6,17,30):s.lamp(q,-21,1.6,1300,'#ffcf94',1)
    s.lamp(0,-22,20,1300,'#ffcf94',2);return s
def bascom():
    s=Site();W='#c2a06b';W2='#b08d5a';T_='#f8f5ec';w=(3.7,4.5,.40,.56)
    def parapet(x,y,z,wd,d):s.V.box(x,y,z,wd+1.2,d+1.2,.9,T_);dentil(s.V,x,y,z-.45,wd+.4,d+.4,T_,.7,.45);s.V.box(x,y,z+.9,wd,d,.35,T_);n=int(wd/.42);[s.V.cyl(x-wd/2+(i+.5)*wd/n,y-d/2+.12,z+1.2,.11,.75,T_,6) for i in range(n)];s.V.box(x,y-d/2+.12,z+1.95,wd,.35,.2,rf(T_));[s.V.box(x+q*(wd/2-.3),y-d/2+.12,z+1.2,.7,.5,1.05,T_) for q in(-1,0,1)];s.V.box(x,y,z+1,wd-.6,d-.6,.3,rf('#b9ae98'))
    # the middle block and its white attic
    bx(s.T,0,0,0,42,20,4.6,W2);bx(s.T,0,0,4.6,41.4,19.4,11.4,W,0,w,5);s.V.box(0,0,4.5,42.2,20.2,.35,'#d7bb8a');s.V.box(0,0,15.8,43,21,1.0,T_);dentil(s.V,0,0,15.3,42,20,T_,.7,.5);bx(s.T,0,0,16.8,40.6,18.8,3.5,W,0,(4.06,3.5,.32,.46),6);s.V.box(0,0,20.2,42.2,20.4,.6,T_);dentil(s.V,0,0,19.85,41,19.2,T_,.55,.35);SR='#8f979b';s.V.prism(0,0,20.8,42.8,21,4.2,rf(SR),0,12.4);[s.V.tube((x,-10.5,20.86),(x*.42 if abs(x)>9 else x,-.1,25.0),.07,.07,'#a9b0b3' if not S.snow else '#ffffff',4) for x in np.linspace(-20.5,20.5,30)];[(s.V.cyl(x,-3.6,22.6,1.0,1.7,'#a5acaf',14),s.V.cyl(x,-3.6,24.2,1.25,.4,'#c3c9cb',14)) for x in(-7,7)]
    for q in(-1,1):
        x=q*37;bx(s.T,x,2,0,32,15,4.6,W2);bx(s.T,x,2,4.6,31.6,14.6,8.4,W,0,(3.75,4.2,.40,.58),7+q);s.V.box(x,2,4.5,32.2,15.2,.3,'#d7bb8a');parapet(x,2,13,31.6,14.6);x=q*58.5;bx(s.T,x,-1,0,12.4,21,4.6,W2);bx(s.T,x,-1,4.6,12,20.6,8.4,W,0,(3.9,4.2,.40,.58),9+q);parapet(x,-1,13,12,20.6)
        for i in range(7):u=q*(24.6+i*3.9);archp(s.GL,u,-5.56,.9,1.7,1.8,'#7f98a4');archring(s.V,u,-5.55,.9,1.7,1.8,.30,.15,'#d7bb8a')
        for i in range(2):u=q*(14.2+i*4);archp(s.GL,u,-10.06,.9,1.7,1.8,'#7f98a4');archring(s.V,u,-10.05,.9,1.7,1.8,.30,.15,'#d7bb8a')
        x=q*41;[column(s.SM,x+e*1.5,-8.2,.3,.22,2.9,T_,12) for e in(-1,1)];s.V.box(x,-7.2,3.2,4,2.6,.4,T_);gable_cap(s,x,-7.2,3.6,4.3,2.9,1.1,T_)
    # the porch: an arcade of three arches, and over it six white columns two storeys high under the pediment
    PW=22;bx(s.T,0,-13.2,0,PW,7.6,5.6,'#c9a35f');[(archp(s.GL,u,-17.06,.3,3.6,2.4,'#5a4636',0,18),archring(s.T,u,-17.05,.3,3.6,2.4,.85,.22,'#dcb872',0,20)) for u in(-6.6,0,6.6)];s.V.box(0,-13.2,5.5,PW+.8,8.2,.45,T_)
    for i,u in enumerate((-9.9,-7.7,-3.1,3.1,7.7,9.9)):column(s.SM,u,-16.2,5.95,.52,9.2,T_,22);s.V.box(u,-16.2,14.9,1.5,1.4,.32,T_)
    [column(s.SM,q*9.9,-12.4,5.95,.5,9.2,T_,18) for q in(-1,1)];n=40
    for i in range(n):
        u=-9.6+i*19.2/(n-1)
        if min(abs(u-c) for c in(-9.9,-7.7,-3.1,3.1,7.7,9.9))>.6:s.V.lathe(u,-16.6,6.0,[(.09,0),(.15,.35),(.08,.75)],8,T_)
    s.V.box(0,-16.6,6.75,19.6,.34,.16,T_);[s.GL.add([(u-1.1,-10.12,z),(u+1.1,-10.12,z),(u+1.1,-10.12,z+2.7),(u-1.1,-10.12,z+2.7)],[(0,1,2,3)],'#7f98a4') for u in(-5.4,0,5.4) for z in(6.8,11.2)]
    s.V.box(0,-13.2,15.2,PW+.6,8.4,1.5,T_);text(s.V,'BASCOM HALL',0,-17.45,15.55,.72,'#8c8676',serif=True);dentil(s.V,0,-13.2,16.6,PW+.6,8.4,T_,.62,.4);s.V.box(0,-13.2,17,PW+1.6,9.4,.45,T_);gable_cap(s,0,-13.2,17.4,PW+1.6,9.4,4.9,T_);s.V.lathe(0,-17.72,19.3,[(.01,0)],3,T_);s.SM.ball(0,-17.6,19.3,.72,'#8fb0c4',16,10,.72)
    [[s.V.box(q*20.9,-9.9,.4+j*.62,1.1 if j%2 else .75,.5,.55,'#d3b987') for j in range(25)] for q in(-1,1)];[[s.V.box(q*(52.6 if e else 64.6),-11.4,.4+j*.62,1.1 if j%2 else .75,.5,.55,'#d3b987') for j in range(20)] for q in(-1,1) for e in(0,1)];[(s.V.box(q*37,-5.75,z,32,.3,.22,'#d9bf8f'),s.V.box(q*58.5,-11.5,z,12.4,.3,.22,'#d9bf8f')) for q in(-1,1) for z in(8.6,)];s.V.box(0,-10.0,10.2,41.8,.3,.22,'#d9bf8f');steps(s.V,0,-17.2,0,18,6,.6,.24,'#e4dac6','#d3c7b0');[lampost(s,q*10.2,-19.6,1.2,3.0,'#2b2f30',420,1.2) for q in(-1,1)];[s.V.box(q*10.2,-19.6,0,1.4,2.6,1.2,'#d9ccb4') for q in(-1,1)]
    s.MT.tube((0,0,24),(0,0,36.5),.13,.06,'#e9e9e6',7);s.GO.ball(0,0,36.6,.24,'#f0bb35',8,6);x0,z0=.1,36.1
    for i in range(13):s.FL.add([(x0+a*4.4/8,.95+.18*math.sin(a*.9),z0-i*.19-a*.03) for a in range(9)]+[(x0+a*4.4/8,.95+.18*math.sin(a*.9),z0-(i+1)*.19-a*.03) for a in range(9)],[(a,a+1,a+10,a+9) for a in range(8)],'#b22a34' if i%2==0 else '#ffffff')
    s.FL.add([(x0,.90,z0),(x0+1.8,.92,z0-.03),(x0+1.8,.92,z0-1.36),(x0,.90,z0-1.33)],[(0,1,2,3)],'#31406f')
    for q in(-56,-44,-32,-22,22,32,44,56):s.lamp(q,-19,1.2,1500,'#ffe2b4',1.2)
    for q in(-8,8):s.lamp(q,-25,8,1500,'#ffe9c4',1.6)
    s.lamp(0,-13.6,3.6,420,'#ffcf94',.6);[s.lamp(u,-13.6,8,300,'#ffe9c4',.6) for u in(-5,5)];return s
def carillon():
    s=Site();A='#b99a6c';B_='#e3d6bb';t=7.3;bx(s.T,0,0,0,t+.35,t+.35,1.2,'#a98c61');bx(s.T,0,0,1.2,t,t,17.2,A)
    archp(s.GL,0,-t/2-.03,0,1.7,3.0,'#4a3426');archring(s.V,0,-t/2-.02,0,1.7,3.0,.62,.45,B_,0,18);s.V.box(0,-t/2-.1,3.1,1.9,.3,.2,B_);steps(s.V,0,-t/2-.5,0,3.4,3,.4,.16)
    for r in(0,1.5708,-1.5708):
        q,n=math.cos(r),math.sin(r);P=lambda a,o:(a*q+o*n,a*n-o*q)
        x,y=P(0,t/2+.03);s.GL.add([(P(-.28,t/2+.03)+(9.0,)),(P(.28,t/2+.03)+(9.0,)),(P(.28,t/2+.03)+(11.0,)),(P(-.28,t/2+.03)+(11.0,))],[(0,1,2,3)],'#33414a')
        c=[P(math.cos(a)*.72,t/2+.04)+(14.2+math.sin(a)*.72,) for a in np.linspace(0,6.283,20,endpoint=False)];s.GL.add(c,[tuple(range(20))],'#33414a');archring(s.V,*P(0,t/2+.0),14.2,1.44,0,.26,.18,B_,r,18);c2=[P(math.cos(a)*k,t/2+.18)+(14.2-abs(math.sin(a))*k,) for a in np.linspace(0,math.pi,14) for k in(.72,.98)];s.V.add(c2,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(13)],B_)
        s.V.box(*P(0,t/2+.55),17.0,3.6,1.1,.35,B_,r);[s.V.box(*P(e,t/2+.35),16.3,.3,.8,.75,B_,r) for e in(-1.3,0,1.3)];[s.V.lathe(*P(-1.6+i*.29,t/2+.95),17.35,[(.07,0),(.11,.35),(.06,.72)],6,B_) for i in range(12)];s.V.box(*P(0,t/2+.95),18.05,3.6,.3,.16,B_,r);[s.V.box(*P(e,t/2+.95),17.3,.32,.32,.95,B_,r) for e in(-1.72,1.72)]
        for e in(-.72,.72):archp(s.GL,*P(e,t/2+.05),18.1,1.06,3.1,'#241c18',r);archring(s.V,*P(e,t/2+.02),18.1,1.06,3.1,.24,.32,B_,r,14)
        s.SM.lathe(*P(0,t/2+.28),18.1,[(.17,0),(.13,.2),(.12,2.8),(.2,3.1)],10,B_);archring(s.V,*P(0,t/2+.03),18.0,3.05,3.35,.26,.22,B_,r,20);s.MT.lathe(*P(-.72,t/2-.1),19.2,[(.42,0),(.32,.35),(.2,.8),(.02,.95)],12,'#a9793a');s.MT.lathe(*P(.72,t/2-.1),19.2,[(.42,0),(.32,.35),(.2,.8),(.02,.95)],12,'#a9793a')
    s.V.box(0,0,17.0-.15,t+.3,t+.3,.4,B_);bx(s.T,0,0,18.4,t,t,5.4,A);s.V.box(0,0,23.7,t+.9,t+.9,.55,B_);dentil(s.V,0,0,23.3,t+.3,t+.3,B_,.5,.4);[s.V.box(sx*(t/2-.5),sy*(t/2-.5),24.2,1.3,1.3,1.5,B_) for sx in(-1,1) for sy in(-1,1)]
    for q in(-1,1):
        for i in range(12):a=-t/2+1.3+i*(t-2.6)/11;s.V.lathe(a,q*(t/2-.2),24.25,[(.09,0),(.14,.4),(.08,.95)],6,B_);s.V.lathe(q*(t/2-.2),a,24.25,[(.09,0),(.14,.4),(.08,.95)],6,B_)
        s.V.box(0,q*(t/2-.2),25.2,t,.42,.22,B_);s.V.box(q*(t/2-.2),0,25.2,.42,t,.22,B_);s.V.box(0,q*(t/2-.2),24.2,.9,.5,1.2,B_)
    [s.SM.lathe(sx*(t/2-.5),sy*(t/2-.5),25.7,[(.30,0),(.16,.2),(.42,.7),(.40,1.1),(.18,1.5),(.22,1.7),(.03,1.95)],12,B_) for sx in(-1,1) for sy in(-1,1)];[s.SM.lathe(0,q*(t/2-.2),25.4,[(.26,0),(.14,.2),(.36,.6),(.34,1.0),(.15,1.3),(.02,1.7)],12,B_) for q in(-1,1)]
    IV=dict(spring=['#7fb84e'],summer=['#4f9a3f','#6bb350'],fall=['#c2402f','#e0633a'],winter=['#8a7262'],snow=['#8a7262'])[S.q];r=random.Random(3)
    for i in range(300 if not S.bare else 60):h=(r.random()**1.5)*8.5;s.L.ball(t/2-(r.random()**2)*2.6*(1-h/11),-t/2-.1,h,.16+r.random()*.18,r.choice(IV),5,4,.9,.3,r)
    for a,b,h,e in((-5,-8,1,520),(5,-8,1,520),(0,-11,9,500),(0,-9,20,420)):s.lamp(a,b,h,e,'#ffd9a0',1)
    return s
def observatory():
    s=Site();A='#c4a274';A2='#ab8a5e';TR='#7a5b43';D='#eef3f7' if S.snow else '#5f5a5e';w=(3.3,4.3,.36,.62);cx,cy=-6.0,-1.5
    # the round tower under the dome
    s.T.lathe(cx,cy,0,[(6.5,0),(6.5,1.1),(6.3,1.2)],56,A2);V=[];F=[];uv=[];n=56
    for i in range(n):a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n;V+=[(cx+math.cos(a)*6.2,cy+math.sin(a)*6.2,z) for a,z in((a0,1.1),(a1,1.1),(a1,9.6),(a0,9.6))];F.append((4*i,4*i+1,4*i+2,4*i+3));uv.append([(a0*6.2,0),(a1*6.2,0),(a1*6.2,8.5),(a0*6.2,8.5)])
    s.T.add(V,F,A,uv,NW);s.V.lathe(cx,cy,9.4,[(6.2,0),(6.75,.25),(6.75,.75),(6.95,.8),(6.95,1.15),(6.4,1.2)],56,TR)
    s.V.lathe(cx,cy,5.2,[(6.2,-.5),(7.5,0),(7.5,.18),(6.2,.18)],56,TR)# the iron balcony that runs round it
    for i in range(80):a=2*math.pi*i/80;s.MT.cyl(cx+math.cos(a)*7.4,cy+math.sin(a)*7.4,5.35,.03,1.0,'#3a3532',4)
    [s.MT.lathe(cx,cy,z,[(7.36,0),(7.44,0),(7.44,.06),(7.36,.06)],56,'#3a3532') for z in(5.8,6.35)]
    for a in(-1.0,-.35,.30,.95):
        X_,Y_=cx+math.sin(a)*6.24,cy-math.cos(a)*6.24
        for z,h in((1.7,2.6),(6.3,2.3)):archp(s.GL,X_,Y_,z,1.15,h,'#5d7684',a,2,True);[s.V.box(X_+math.sin(a)*.06,Y_-math.cos(a)*.06,z+k,1.5,.14,.2,A2,a) for k in(-.2,h)]
    n=24;P_=[(6.55*math.cos(t),6.5*math.sin(t)) for t in np.linspace(0,1.55,n)];s.MT.lathe(cx,cy,10.6,P_,72,D)
    for i in range(36):
        a=2*math.pi*i/36
        for j in range(n-2):r0,h0=P_[j];r1,h1=P_[j+1];s.SM.tube((cx+math.cos(a)*r0*1.003,cy+math.sin(a)*r0*1.003,10.6+h0),(cx+math.cos(a)*r1*1.003,cy+math.sin(a)*r1*1.003,10.6+h1),.05,.05,'#4a4548' if not S.snow else '#cfd9e2',4)
    q_=.42;SL=[]
    for t in np.linspace(.02,1.46,20):
        for u in(-1.0,1.0):c,k=math.cos(t),math.sin(t);p=(u,-6.62*c);SL.append((cx+p[0]*math.cos(q_)-p[1]*math.sin(q_),cy+p[0]*math.sin(q_)+p[1]*math.cos(q_),10.62+6.58*k))
    s.MT.add([(a+0,b-.0,c+.10) for a,b,c in SL],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(19)],'#7c767a' if not S.snow else '#ffffff');[[s.SM.tube(SL[2*i+j],SL[2*i+2+j],.13,.13,'#3f3a3c',6) for i in range(19)] for j in(0,1)]
    # the house beside it, with its bracketed eaves and tall chimneys, and the low wing on the other side
    for x,y,wd,d,h in((6.4,.5,13.4,12.4,9.0),(-17.2,1.0,11,9,6.0)):
        bx(s.T,x,y,0,wd+.4,d+.4,1.1,A2);bx(s.T,x,y,1.1,wd,d,h-1.1,A,0,(wd/4,(h-1.1)/(2 if h>7 else 1),.34,.56 if h>7 else .50),31+int(x));[bx(s.T,x+q*(wd/2-.35),y-d/2-.05,1.1,.9,.3,h-1.2,A2) for q in(-1,1)];s.V.box(x,y,h-.1,wd+1.7,d+1.7,.45,TR);s.V.box(x,y,h-.7,wd+.4,d+.4,.62,TR);[s.V.box(x-wd/2+.3+i*(wd-.6)/int(wd/1.1),y-d/2-.45,h-.75,.22,.8,.62,'#8f6c50') for i in range(int(wd/1.1)+1)];hip(s,x,y,h+.35,wd,d,1.7,'#7f8c88',0,.8,wd*.4)
    for x,y,z in((3.4,1.5,9.6),(10.2,2.5,9.6),(-17,2,6.4)):bx(s.T,x,y,z,1.5,1.5,3.8,A);s.V.box(x,y,z+3.7,2.0,2.0,.5,A2);s.V.box(x,y,z+4.2,1.6,1.6,.3,rf(A2))
    s.V.box(6.4,-7.2,0,3.6,2.4,.5,'#cbbd9f');[column(s.SM,6.4+q*1.3,-7.9,.5,.16,2.6,'#e9dfc8',10) for q in(-1,1)];s.V.box(6.4,-7.0,3.1,3.6,2.4,.35,TR);archp(s.GL,6.4,-5.95,.6,1.4,2.2,'#4a3426',0,2,True);steps(s.V,6.4,-8.4,0,3,3,.4,.17)
    for q in(-20,-9,2,12):s.lamp(q,-12,1.0,620,'#ffe2b4',.8)
    s.lamp(-6,-15,14,800,'#e6ecff',1.4);s.lamp(6,-9,2,300,'#ffcf94',.5);return s
def arch():
    s=Site();G='#a7a59f';G2='#bdbab2';G3='#9d9b95';w_,d=11.4,4.6;r=2.95;zs=3.6
    RR=r+1.25+.22;zc=zs+.18
    def course(z,h,x0,x1,seed,ring=False):# rough-faced granite, each block a little proud; where one would run into the ring, smaller ones are cut to fit
        rr=random.Random(seed);x=x0
        def put(a,b,n):
            if ring and any(math.hypot(u,e-zc)<RR for u in(a,a+b/2,a+b) for e in(z,z+h) if e>zc-.01):
                if n:[put(a+q*b/2,b/2,n-1) for q in(0,1)]
                return
            s.V.box(a+b/2,-d/2-rr.uniform(.02,.12),z+.03,b-.05,.5,h-.06,rr.choice((G,G,'#b0aea7','#9c9a94')))
        while x<x1-.05:
            b=min(rr.uniform(1.1,1.9),x1-x)
            if x1-x-b<.5:b=x1-x
            put(x,b,3);x+=b
    bx(s.T,0,0,0,w_-.5,d-.4,.01,G)
    for q in(-1,1):
        cx=q*(r+(w_/2-r)/2);W_=w_/2-r;bx(s.T,cx,0,0,W_,d,zs,G);s.V.box(cx,0,0,W_+.4,d+.5,.7,G2);s.V.box(cx,0,zs-.1,W_+.3,d+.4,.28,G2)
        for i in range(4):course(.7+i*.72,.72,cx-W_/2,cx+W_/2,i*7+q)
    # the wall over the piers, cut by the ring of long wedge stones
    n=40;top=9.75
    for yy in(-d/2,d/2):
        for i in range(n):
            t,u=math.pi*i/n,math.pi*(i+1)/n;s.V.add([(math.cos(t)*r,yy,zs+math.sin(t)*r),(math.cos(u)*r,yy,zs+math.sin(u)*r),(math.cos(u)*r,yy,top),(math.cos(t)*r,yy,top)],[(0,1,2,3)],G3)
        for q in(-1,1):s.V.add([(q*r,yy,zs),(q*w_/2,yy,zs),(q*w_/2,yy,top),(q*r,yy,top)],[(0,1,2,3)],G3)
    [s.V.add([(q*w_/2,-d/2,zs),(q*w_/2,d/2,zs),(q*w_/2,d/2,top),(q*w_/2,-d/2,top)],[(0,1,2,3)],G) for q in(-1,1)];R1=r+1.25;m=23
    for i in range(m):t0,t1=math.pi*i/m+.012,math.pi*(i+1)/m-.012;s.V.add([(math.cos(t)*k,-d/2-o,zs+.18+math.sin(t)*k) for t in(t0,t1) for k in(r,R1) for o in(.02,.24)],[(1,3,7,5),(2,3,7,6),(0,1,5,4),(0,1,3,2),(4,5,7,6)],G if i%2 else '#b3b1aa')
    archring(s.V,0,-d/2,zs+.18,R1*2,0,.22,.34,G2,0,30)
    for j in range(10):
        z=zs+.2+j*.48
        if z+.48<top-1.6:course(z,.48,-w_/2,w_/2,40+j*3,True)
    s.V.add([(math.cos(a)*r,y,zs+math.sin(a)*r) for a in np.linspace(0,math.pi,30) for y in(-d/2,d/2)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(29)],'#8a8882')
    s.V.box(0,-d/2-.02,top-1.55,w_-.2,.42,1.5,G);s.V.box(0,-d/2-.24,top-1.32,7.4,.12,1.05,'#96948e');text(s.V,'CAMP RANDALL',0,-d/2-.33,top-1.12,.62,'#d9d6cc',serif=True)
    s.V.box(0,0,top,w_+.2,d+.3,.4,G2);dentil(s.V,0,0,top-.02,w_+.3,d+.4,G2,.34,.26);s.V.box(0,0,top+.38,w_+1.0,d+1.1,.42,G2);z=top+.8
    for i in range(3):s.V.box(0,0,z+i*.42,w_+.2-(i*1.0+.4),d-.2-i*.9,.44,rf([G,'#9c9a94',G][i]))
    zt=top+2.1;s.V.box(0,-.4,zt-.05,1.5,1.5,.5,G2);c='#6d6f6a'# the eagle on the top, wings half open
    s.SM.ball(0,-.45,zt+1.0,.36,c,12,9,1.6);s.SM.ball(0,-.62,zt+1.72,.20,'#8b8d87',10,7);s.SM.tube((0,-.78,zt+1.72),(0,-1.0,zt+1.62),.07,.01,'#c9a24a',6)
    for q in(-1,1):
        for k in range(7):a=k/6;s.SM.tube((q*(.22+a*.95),-.40+a*.12,zt+1.45+a*.42),(q*(.30+a*1.05),-.30+a*.1,zt+.62+a*.52),.13,.04,c,6)
        s.SM.tube((q*.15,-.4,zt+1.5),(q*1.22,-.28,zt+1.95),.12,.05,c,6)
    for q in(-1,1):x=q*(r+.95);s.V.box(x,-d/2-.75,0,1.7,1.3,.95,G2);s.V.box(x,-d/2-.75,.95,1.4,1.1,.18,G);soldier(s,x,-d/2-.75,1.13,.66,'#c3c0b6')
    for a,b,h,e in((-4.4,-6.5,.6,260),(4.4,-6.5,.6,260),(0,-7.5,1,240),(0,0,3.4,160)):s.lamp(a,b,h,e,'#ffe2b4',.6)
    return s
def soldier(s,x,y,z,k=1.,c='#c3c0b6'):
    q=Bag();[q.tube((a,0,0),(a*.8,0,1.5),.17,.20,c,8) for a in(-.22,.22)];q.lathe(0,0,1.2,[(.55,0),(.44,.7),(.48,1.3),(.36,1.75),(.14,1.9)],14,c);q.ball(0,0,3.35,.27,c,10,8,1.15);q.lathe(0,0,3.48,[(.36,0),(.28,.05),(.26,.32),(.02,.36)],10,c);q.tube((-.45,0,2.7),(-.25,-.4,1.9),.12,.10,c,6);q.tube((.45,0,2.7),(.2,-.42,2.2),.12,.10,c,6);turn(q,s.SM,x,y,z,0,k)
def stadium():# the east side of the stadium: tall tan concrete, two dark galleries of steel, square stair towers
    s=Site();C='#cbb795';C2='#d9c8a8';DK='#33393b';L=176
    bx(s.A,0,0,0,L,12,3.2,C);bx(s.A,0,1,8.4,L,12,2.0,C2);bx(s.A,0,1,15.0,L,12,17.5,C);s.V.box(0,1,32.4,L+.6,12.6,.5,rf(C2))
    for z,h in((3.2,5.2),(10.4,4.6)):
        s.V.add([(-L/2,-1.0,z),(L/2,-1.0,z),(L/2,-1.0,z+h),(-L/2,-1.0,z+h)],[(0,1,2,3)],'#4a4f50');s.MT.box(0,-4.7,z+h-.25,L,.3,.3,DK);s.MT.box(0,-4.7,z+h-1.7,L,.25,.25,DK);n=int(L/2.2)
        for i in range(n):x=-L/2+i*2.2;s.MT.tube((x,-4.7,z+h-1.6),(x+1.1,-4.7,z+h-.2),.10,.10,DK,5);s.MT.tube((x+1.1,-4.7,z+h-.2),(x+2.2,-4.7,z+h-1.6),.10,.10,DK,5)
        [s.MT.box(-L/2+i*6.6,-4.7,z,.34,.34,h,DK) for i in range(int(L/6.6)+1)];s.MT.box(0,-4.8,z+1.0,L,.1,.12,'#6d7476')
    for x in(-74,-40,-8,26,60):bx(s.A,x,-3,0,9.4,14,36.5,C2);s.V.box(x,-3,36.4,9.9,14.5,.5,rf(C2));[s.GL.add([(x-.4,-10.06,h),(x+.4,-10.06,h),(x+.4,-10.06,h+1.2),(x-.4,-10.06,h+1.2)],[(0,1,2,3)],'#5d7684') for h in(6,12,18,24,30)]
    for x in np.arange(-L/2+4,L/2,3.2):s.V.box(x,-4.96,15,.10,.12,17.4,'#b9a583')
    s.V.box(8.5,-5.2,22.4,18,.3,6.2,'#c5202a') if False else None;text(s.V,'WISCONSIN',9,-5.1,22.6,3.6,'#c5202a')
    for x in(-57,43):s.MT.tube((x,6,30),(x,6,42),.6,.45,'#cfd6d8',8);s.V.box(x,5.4,40,12,.6,4.4,'#8d979b');[s.BU.ball(x-4.8+i*2.4,4.9,41+j*2,.5,'#ffffff',8,6) for i in range(5) for j in range(2)];s.lamp(x,-2,39,2600,'#f4f7ff',2)
    for x in np.linspace(-80,80,11):s.lamp(x,-11,2.4,1700,'#ffd7a0',1.4)
    [s.lamp(x,-3,z,900,'#ffdca8',1.2) for x in(-57,-24,9,43,72) for z in(6,13)];return s
def thai():# gold from the columns to the ridge
    s=Site();G='#e9b63a';G2='#f3cd62';RD='#a8322a';DB='#26304a';TL='#dba63a';TL2='#c98f2c'
    s.V.box(0,0,0,17.4,12,.55,'#cfcabd');s.V.box(0,0,.55,16.6,11.2,.12,'#a9a59a');[s.V.box(-8+i*1.6,0,.66,.03,11.1,.02,'#8f8b80') for i in range(11)]
    cols=[(x,y) for x in(-5.6,-2.7,2.7,5.6) for y in(-2.9,2.9)]+[(x,y) for x in(-1.9,1.9) for y in(-4.6,4.6)]+[(-5.6,0),(5.6,0)]
    for x,y in cols:
        s.V.box(x,y,.67,.40,.40,.95,DB);s.GO.box(x,y,1.55,.46,.46,.14,G);s.GO.box(x,y,1.69,.36,.36,3.1,G);[s.GO.box(x,y,h,.44,.44,.07,G2) for h in(2.0,2.3,3.1,3.4)];[s.V.box(x,y,h,.375,.375,.10,c_) for h,c_ in((2.12,'#2f6f8a'),(2.6,'#a8322a'),(2.85,'#2f6f8a'),(3.2,'#a8322a'))];[s.GO.box(x+u*.19,y+v*.19,1.75,.05 if u else .10,.05 if v else .10,3.0,G2) for u,v in((1,0),(-1,0),(0,1),(0,-1))]
        for u,v in((1,0),(-1,0),(0,1),(0,-1)):# the flame-shaped brackets that fan out under the eaves
            for j in range(6):a=j/5;s.GO.ball(x+u*(.22+a*a*.62),y+v*(.22+a*a*.62),3.7+a*1.25,.19-.09*a,G2 if j%2 else G,7,5,1.5)
    def rail(x0,y0,x1,y1):
        L=math.hypot(x1-x0,y1-y0);a=math.atan2(y1-y0,x1-x0);n=int(L/.26);mx,my=(x0+x1)/2,(y0+y1)/2;s.V.box(mx,my,1.42,L,.14,.10,DB,a);s.V.box(mx,my,.80,L,.12,.08,DB,a);[s.GO.lathe(x0+(x1-x0)*(i+.5)/n,y0+(y1-y0)*(i+.5)/n,.86,[(.035,0),(.075,.18),(.03,.38),(.05,.55)],6,G) for i in range(n)]
    for a in((-5.6,-2.9,-2.7,-2.9),(2.7,-2.9,5.6,-2.9),(-5.6,-2.9,-5.6,2.9),(5.6,-2.9,5.6,2.9),(-5.6,2.9,-2.7,2.9),(2.7,2.9,5.6,2.9)):rail(*a)
    [s.GO.lathe(x,-4.75,.67,[(.17,0),(.15,.9),(.21,1.0),(.10,1.2),(.02,1.55)],10,G) for x in(-1.1,1.1)]
    s.GO.box(0,1.5,.7,2.2,1.2,.5,G)
    # the skirt of lower eaves, all round and out over the porch at the front
    def skirt(hw,hd,z,o,h,c):# a sloping band of tiles round a rectangle
        a=[(-hw,-hd),(hw,-hd),(hw,hd),(-hw,hd)];b=[(-hw-o,-hd-o),(hw+o,-hd-o),(hw+o,hd+o),(-hw-o,hd+o)]
        for i in range(4):j=(i+1)%4;s.RT.add([(b[i][0],b[i][1],z),(b[j][0],b[j][1],z),(a[j][0],a[j][1],z+h),(a[i][0],a[i][1],z+h)],[(0,1,2,3)],rf(c));p,q=b[i],b[j];s.GO.tube((p[0],p[1],z-.06),(q[0],q[1],z-.06),.13,.13,G2,8);s.GO.box((p[0]+q[0])/2,(p[1]+q[1])/2,z-.42,abs(q[0]-p[0]) or .16,abs(q[1]-p[1]) or .16,.26,G)
        for x,y in b:u,v=np.sign(x),np.sign(y);s.GO.tube((x,y,z),(x+u*.35,y+v*.35,z+.28),.13,.09,G2,6);s.GO.tube((x+u*.35,y+v*.35,z+.28),(x+u*.38,y+v*.38,z+.72),.09,.01,G2,6)
    s.V.box(0,0,4.75,11.8,6.4,.5,RD);s.V.box(0,0,4.75,4.4,10,.5,RD);skirt(5.7,3.0,4.95,1.25,.85,TL);skirt(2.1,4.7,4.97,1.25,.85,TL)
    for x in np.arange(-6.6,6.7,.34):[s.GO.ball(x,y,4.62,.10,G2,6,4,1.5) for y in(-4.15,4.15)];s.GO.ball(x,-4.2,4.86,.06,G,5,3)
    # steep gables: a long one across, a second one stepped above it, and one that comes forward
    def gab(cx,cy,L,W,z,H,rot,face=True,ov=.55):
        q,n=math.cos(rot),math.sin(rot);P=lambda a,b,h:(cx+a*q-b*n,cy+a*n+b*q,z+h);pr=[(0,H),(W*.20,H*.56),(W*.42,H*.24),(W*.60,0)]
        for sd in(-1,1):
            for t in range(3):s.RT.add([P(-L/2,sd*pr[t][0],pr[t][1]),P(L/2,sd*pr[t][0],pr[t][1]),P(L/2,sd*pr[t+1][0],pr[t+1][1]),P(-L/2,sd*pr[t+1][0],pr[t+1][1])],[(0,1,2,3)[::sd]],rf(TL if t!=1 else TL2))
            e0,e1=P(-L/2,sd*pr[3][0],-.02),P(L/2,sd*pr[3][0],-.02);s.GO.tube(e0,e1,.12,.12,G2,6)
        for e in(-1,1):
            x=e*(L/2);[s.GO.tube(P(x,sd*pr[t][0],pr[t][1]+.05),P(x,sd*pr[t+1][0],pr[t+1][1]+.05),.17,.17,G2,7) for sd in(-1,1) for t in range(3)]
            for sd in(-1,1):a,b=pr[3];s.GO.tube(P(x,sd*a,.05),P(x+e*.05,sd*(a+.42),.30),.16,.09,G2,6);s.GO.tube(P(x+e*.05,sd*(a+.42),.30),P(x+e*.05,sd*(a+.44),.80),.09,.01,G2,6);[s.GO.ball(*P(x,sd*(pr[t][0]+(pr[t+1][0]-pr[t][0])*f),pr[t][1]+(pr[t+1][1]-pr[t][1])*f+.22),.10,G,5,4,1.6) for t in range(3) for f in(.2,.5,.8)]
            s.GO.tube(P(x,0,H),P(x+e*.18,0,H+.8),.17,.10,G2,7);s.GO.tube(P(x+e*.18,0,H+.8),P(x+e*.02,0,H+1.7),.10,.01,G2,7);xi=x-e*ov
            s.V.add([P(xi,-pr[3][0]*.98,.02),P(xi,pr[3][0]*.98,.02),P(xi,pr[2][0]*.98,pr[2][1]),P(xi,pr[1][0]*.98,pr[1][1]),P(xi,0,H*.98),P(xi,-pr[1][0]*.98,pr[1][1]),P(xi,-pr[2][0]*.98,pr[2][1])],[(0,1,2,3,4,5,6)],RD)
            if face:# carved gold in the pediment
                xo=xi+e*.05;rr=random.Random(int(cx*7+L*3+e));s.GO.tube(P(xo,-W*.40,.18),P(xo,W*.40,.18),.09,.09,G2,6)
                for j in range(7):# rows of carved flames, the same on both sides, growing towards the middle
                    h=.22+j*H*.105;hw_=W*.45*(1-(h/H))**1.25
                    m_=max(1,int(hw_/.21))
                    for i in range(m_+1):
                        for sg in(-1,1):
                            b_=sg*i*hw_/m_
                            if i==0 and sg>0 or math.hypot(b_,h-H*.42)<.46:continue
                            s.GO.ball(*P(xo,b_,h),.085,G if (i+j)%2 else G2,6,4,1.5);s.GO.tube(P(xo+e*.03,b_,h+.05),P(xo+e*.05,b_-sg*.10,h+.24),.045,.008,G2,5)
                for k in range(16):a_=k*.3927;s.GO.tube(P(xo+e*.03,math.cos(a_)*.36,H*.42+math.sin(a_)*.36),P(xo+e*.05,math.cos(a_)*.56,H*.42+math.sin(a_)*.56),.055,.01,G,5)
                s.GO.ball(*P(xo,0,H*.42),.34,G2,12,9,1.2)
    gab(0,0,12.6,7.4,5.75,3.7,0);gab(0,0,7.4,6.8,7.05,3.5,0);gab(0,-.2,11.4,5.6,5.75,3.5,math.pi/2);gab(0,0,8.0,5.0,7.0,3.3,math.pi/2)
    steps(s.V,0,-6,0,4.4,3,.45,.18,'#d9d4c8','#c4bfb2')
    for x in(-4.4,-1.2,1.2,4.4):s.lamp(x,-1,2.6,190,'#ffcf7a',.5);s.lamp(x,-8,.5,330,'#ffcf7a',.6)
    s.lamp(-7,-7,8.4,240,'#ffe0a0',.8);s.lamp(7,-7,8.4,240,'#ffe0a0',.8);s.lamp(0,-10,5,260,'#ffe0a0',.8);return s
def deanhouse():# cream brick, red-brown shingles, a round tower with a witch's-hat roof, a half-timbered gable
    s=Site();BR='#cfa262';BR2='#e0ba7e';RF='#8f4a3f';TR='#b0523c';CR='#f6efdf';ST='#d9d2c2';w=(3.6,3.7,.34,.60);R2='#e9c98f'
    bx(s.T,0,0,0,15.6,11.6,.9,'#cbc3b2');bx(s.B,0,0,.9,15,11,7.3,BR);s.V.box(0,0,4.3,15.25,11.25,.24,ST)
    [(archp(s.GL,u,-5.55,z,wd,h,'#6f8794',0,2,True),s.V.box(u,-5.58,z-.18,wd+.3,.2,.18,ST),s.V.box(u,-5.6,z+h*.5,wd,.1,.09,'#4a3a32'),[s.V.box(u+e*wd/2,-5.6,z,.12,.12,h,TR) for e in(-1,1)],s.V.box(u,-5.6,z+h,wd+.2,.12,.14,TR)) for u,z,wd,h in((-.8,4.9,1.5,2.4),(3.6,5.6,1.1,1.1),(-1.2,1.5,2.0,2.2))]
    # the big hipped roof with flared eaves on brackets
    s.R.prism(0,0,8.35,18,14,5.4,rf(RF),0,6.4);s.V.box(0,0,8.05,17.6,13.6,.30,R2);[s.V.box(-8.2+i*1.1,-6.6,7.72,.24,.9,.36,R2) for i in range(16)]
    # the gable: white plaster between red-brown timbers
    gz=8.0;gable(s,s.V,-1.4,-3.2,gz,7.6,5.2,4.6,CR,RF,0,.8);yf=-5.85;s.V.box(-1.4,yf-.05,gz-.25,7.9,.4,.5,R2);archp(s.GL,-1.4,yf-.02,gz+.7,1.2,1.2,'#6f8794');archring(s.V,-1.4,yf,gz+.6,1.2,1.3,.18,.14,TR)
    for u,h in((-2.7,1.5),(-1.7,2.6),(1.7,2.6),(2.7,1.5)):s.V.box(-1.4+u,yf-.04,gz+.2,.17,.14,h,TR)
    for q in(-1,1):s.V.tube((-1.4+q*3.7,yf-.1,gz+.1),(-1.4,yf-.1,gz+4.6),.15,.15,R2,6);s.V.tube((-1.4+q*1.7,yf-.06,gz+2.6),(-1.4+q*.5,yf-.06,gz+3.2),.08,.08,TR,6);s.V.tube((-1.4+q*2.7,yf-.06,gz+1.7),(-1.4+q*1.75,yf-.06,gz+1.0),.08,.08,TR,6)
    # the tower
    x,y=6.6,-4.2;s.T.cyl(x,y,0,2.85,.9,'#cbc3b2',32);bricks_round(s,x,y,.9,2.65,9.6,BR);s.V.lathe(x,y,4.3,[(2.65,0),(2.78,.03),(2.78,.24),(2.65,.27)],32,ST);bx(s.B,x,y,8,.1,.1,.1,BR)
    for z,h in((1.5,2.2),(4.9,2.4),(8.5,1.5)):
        for a in(-.75,-.1,.55,1.2):
            if z>8 and a in(-.75,1.2):continue
            X_,Y_=x+math.sin(a)*2.69,y-math.cos(a)*2.69;archp(s.GL,X_,Y_,z,1.05,h,'#6f8794',a,2,True);s.V.box(X_+math.sin(a)*.05,Y_-math.cos(a)*.05,z-.18,1.3,.18,.18,ST,a);s.V.box(X_+math.sin(a)*.05,Y_-math.cos(a)*.05,z+h*.5,1.05,.09,.08,'#4a3a32',a);s.V.box(X_+math.sin(a)*.05,Y_-math.cos(a)*.05,z+h,1.2,.1,.12,TR,a)
    s.R.lathe(x,y,10.3,[(3.9,0),(3.5,.45),(2.6,1.6),(1.5,3.6),(.04,6.4)],36,rf(RF));s.V.lathe(x,y,10.1,[(2.6,0),(3.85,.12),(3.95,.26),(3.7,.3)],36,TR);[s.V.box(x+math.cos(a)*3.2,y+math.sin(a)*3.2,9.8,.9,.2,.3,R2,a) for a in np.linspace(0,6.283,18,endpoint=False)];s.GO.tube((x,y,16.6),(x,y,17.8),.07,.02,'#8a5a4a',6)
    bx(s.B,3.4,-.5,9,1.7,1.9,7.6,BR);[bx(s.B,3.4,-.5,z,1.95,2.15,.3,BR2) for z in(14.0,15.2)];s.V.box(3.4,-.5,16.5,2.1,2.3,.35,'#4a4440')
    # the porch on the left, under its own red roof
    s.V.box(-2.6,-7.0,0,12.6,3.2,.8,'#b9b09e');s.V.box(-2.6,-7.0,.8,12.8,3.4,.12,'#d9c9a4');s.R.prism(-2.6,-6.8,4.15,14.2,5.0,1.7,rf(RF),0,3.0);s.V.box(-2.6,-7.0,3.9,13,3.6,.28,R2);[s.V.box(-8.6+i*.9,-8.75,3.66,.18,.5,.28,R2) for i in range(14)]
    for u in(-8.4,-7.9,-4.6,-4.1,-.6,-.1,3.2,3.6):s.SM.lathe(u,-8.35,1.9,[(.20,0),(.16,.1),(.15,1.75),(.22,2.0)],12,'#d08a56')
    [s.V.box(u,-8.35,.9,1.1,.9,1.0,ST) for u in(-8.15,-4.35,-.35,3.4)];[s.V.box(-3.4+i*.28,-8.35,1.0,.09,.09,.75,TR) for i in range(10)];s.V.box(-2.3,-8.35,1.72,3,.14,.1,TR);[s.V.box(.7+i*.28,-8.35,1.0,.09,.09,.75,TR) for i in range(8)];s.V.box(1.6,-8.35,1.72,2.4,.14,.1,TR);steps(s.V,-6.25,-8.6,0,2.6,5,.32,.16,'#a7a59c','#96948b');s.V.box(-6.2,-5.6,1,1.3,.2,2.4,'#6b3626')
    # a small open balcony at the upper left
    s.V.box(-6.4,-5.9,4.55,2.6,1.2,.16,'#d9c9a4');[s.V.cyl(-7.5+i*.24,-6.4,4.7,.035,.75,TR,5) for i in range(10)];s.V.box(-6.4,-6.4,5.45,2.5,.12,.09,TR);[s.SM.cyl(u,-6.3,4.7,.13,3.1,'#d08a56',10) for u in(-7.6,-5.2)];archp(s.GL,-6.4,-5.56,4.75,1.6,2.3,'#4a3a32',0,2,True)
    IV=dict(spring=['#7fb84e'],summer=['#4f9a3f','#6bb350'],fall=['#c2402f','#e0633a','#e0a030'],winter=['#8a7262'],snow=['#8a7262','#eef3f8'])[S.q];r=random.Random(3)
    for i in range(420 if not S.bare else 90):u=r.uniform(-4.9,-3.4) if r.random()<.55 else r.uniform(-8.5,.6);h=r.uniform(.9,3.9) if u<-3.4 and u>-4.9 else r.uniform(3.4,4.1);s.L.ball(u,-8.75,h,.14+r.random()*.16,r.choice(IV),5,4,.9,.3,r)
    s.lamp(-6.2,-7.4,3.2,200,'#ffcf94',.4);s.lamp(1,-7.4,3.2,160,'#ffcf94',.4);s.lamp(0,-12,1.0,420,'#ffcf94',.8);s.lamp(8,-11,1.0,420,'#ffcf94',.8);return s
def redbridge(s,x,y,z,L=9,w=2.2,rot=0,c='#c8283c',rise=.35):# the garden's red footbridge with its crossed rails
    q=Bag();n=int(L/.24);H=lambda a:rise*(1-(2*a/L)**2)
    for i in range(n):a=-L/2+(i+.5)*L/n;q.box(a,0,H(a),L/n*.9,w,.10,'#ffffff' if S.snow else '#8f8578')
    for e in(-w/2,w/2):
        m=int(L/1.25)
        for i in range(24):a,b=-L/2+i*L/24,-L/2+(i+1)*L/24;q.tube((a,e,H(a)-.14),(b,e,H(b)-.14),.15,.15,c,5);q.tube((a,e,H(a)+1.0),(b,e,H(b)+1.0),.06,.06,c,5);q.tube((a,e,H(a)+.28),(b,e,H(b)+.28),.05,.05,c,5)
        for i in range(m+1):
            a=-L/2+i*L/m;q.box(a,e,H(a),.17,.17,1.25,c);q.ball(a,e,H(a)+1.36,.13,c,8,6)
            if i<m:b=a+L/m;q.tube((a,e,H(a)+.30),(b,e,H(b)+.98),.04,.04,c,4);q.tube((a,e,H(a)+.98),(b,e,H(b)+.30),.04,.04,c,4)
    turn(q,s.V,x,y,z,rot)
def stonebridge(L=26,w=4.4):# the Zimmerman bridge: a low arch faced in rough cream limestone, a pale curb, red iron railings
    s=Site();cs=['#d9cdb2','#cbbd9f','#e2d8c0','#bfb193','#d3c4a2'];r=random.Random(9);R_=9.6;ax=6.9;zc=-(math.sqrt(R_**2-ax**2))+.05;top=lambda x:2.35+1.25*math.exp(-(x/9.5)**2);inside=lambda x,z:abs(x)<ax and math.hypot(x,z-zc)<R_
    for face in(-1,1):
        y0=face*w/2;s.V.add([(x,y0-face*.05,z) for x in np.linspace(-L/2,L/2,90) for z in(max(-.8,zc+math.sqrt(max(0,R_**2-x*x)) if abs(x)<ax else -.8),top(x))],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(89)],'#a2957a');z=-.7;j=0
        while z<4.2:
            h=r.uniform(.26,.46);x=-L/2+(j%2)*.35
            while x<L/2:
                b=r.uniform(.45,1.25);xm=x+b/2
                def put(x0,b0,n):# where a stone would run into the arch or over the top, smaller ones are fitted in
                    m_=x0+b0/2;h_=min(h,min(top(x0),top(x0+b0))-z-.02)
                    if h_>.08 and not any(inside(u,z+e) for u in(x0,m_,x0+b0) for e in(0,h_)):s.V.box(m_,y0+face*r.uniform(.0,.09),z,b0-.05,.34,h_-.05,r.choice(cs))
                    elif n:[put(x0+q*b0/2,b0/2,n-1) for q in(0,1)]
                put(x,b,3)
                x+=b
            z+=h;j+=1
        for i in range(60):# the smooth pale edge of the arch, and the curb along the top
            a0=math.asin(ax/R_)*(1-2*i/60);a1=math.asin(ax/R_)*(1-2*(i+1)/60);P=lambda a,k:(math.sin(a)*k,y0+face*.24,zc+math.cos(a)*k);s.V.add([P(a0,R_),P(a1,R_),P(a1,R_+.34),P(a0,R_+.34)]+[(p[0],y0-face*.2,p[2]) for p in(P(a0,R_),P(a1,R_))],[(0,1,2,3),(0,1,5,4)],'#ece4d0')
            x0,x1=-L/2+i*L/60,-L/2+(i+1)*L/60;s.V.add([(x0,y0+face*.35,top(x0)),(x1,y0+face*.35,top(x1)),(x1,y0+face*.35,top(x1)+.30),(x0,y0+face*.35,top(x0)+.30),(x1,y0-face*.3,top(x1)+.30),(x0,y0-face*.3,top(x0)+.30)],[(0,1,2,3),(3,2,4,5)],'#ffffff' if S.snow else '#ece4d0')
        RD='#b3262e';n=88
        for i in range(n+1):x=-L/2+.3+i*(L-.6)/n;s.MT.cyl(x,y0,top(x)+.42,.022,.86,RD,4)
        for i in range(n):x0,x1=-L/2+.3+i*(L-.6)/n,-L/2+.3+(i+1)*(L-.6)/n;[s.MT.tube((x0,y0,top(x0)+k),(x1,y0,top(x1)+k),e,e,RD,5) for k,e in((.42,.035),(1.06,.03),(1.30,.05))]
        for i in range(9):x=-L/2+.3+i*(L-.6)/8;s.MT.box(x,y0,top(x)+.28,.13,.13,1.12,RD)
        for i in range(44):x=-L/2+.6+i*(L-1.2)/43;s.MT.box(x,y0,top(x)+1.10,.16,.03,.14,RD)
        for q in(-1,1):# stepped blocks where it meets the bank
            for i in range(5):[s.V.box(q*(L/2+.7+i*.95),y0+face*.25*k,-.6+j*.44,.92,.8,.42,r.choice(cs)) for j in range(5-i) for k in(0,)]
    s.V.add([(math.sin(a)*R_,y,zc+math.cos(a)*R_) for a in np.linspace(-math.asin(ax/R_),math.asin(ax/R_),30) for y in(-w/2,w/2)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(29)],'#a39a86');s.V.add([(x,y,top(x)+.12) for x in np.linspace(-L/2,L/2,60) for y in(-w/2,w/2)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(59)],rf('#c9c0ae'))
    s.lamp(-6,-6,1.0,300,'#ffd7a0',1);s.lamp(6,-6,1.0,300,'#ffd7a0',1);s.lamp(0,0,1.0,160,'#ffd7a0',.6);s.top=top;return s
def terrace():# seen from the lake: seven great arches of blue glass between white drums
    s=Site();W='#f1ece0';W2='#e4ddcc';RO=150.;hw=33.;cy=RO;ang=lambda x:math.asin(x/RO);Y=lambda x:cy-math.sqrt(RO*RO-x*x)
    # the curved front
    n=7;p=2*hw/n
    def curve(x0,x1,z0,z1,o,c,b=None,m=8):
        b=b or s.V;xs=np.linspace(x0,x1,m);V=[(x,Y(x)-o,z) for x in xs for z in(z0,z1)];b.add(V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(m-1)],c)
    s.GL.add([(x,Y(x)+2.6,z) for x in np.linspace(-hw,hw,40) for z in(.2,3.0)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(39)],'#33525f');[s.V.box(x,Y(x)+1.6,0,.5,.5,3.2,W2) for x in np.linspace(-hw+2,hw-2,15)]
    for a,b_,o,c in((3.0,4.3,1.4,W),):curve(-hw-1,hw+1,a,b_,o,c,m=60);s.V.add([(x,Y(x)+e,3.0) for x in np.linspace(-hw-1,hw+1,50) for e in(-1.4,3)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(49)],'#b9b2a2');s.V.add([(x,Y(x)+e,4.3) for x in np.linspace(-hw-1,hw+1,50) for e in(-1.4,1)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(49)],rf(W))
    r=p/2-.35;zs=8.6;zt=15.6
    for i in range(n):
        x=-hw+(i+.5)*p;a=math.atan2(x,RO);y=Y(x);archp(s.GL,x,y+.55,4.3,2*r,zs-4.3,'#3f8fb4',a,24)
        m=20
        for j in range(m):# the white wall round each arch
            t,u=math.pi*j/m,math.pi*(j+1)/m;q0,q1=(math.cos(t)*r,zs+math.sin(t)*r),(math.cos(u)*r,zs+math.sin(u)*r);ed=lambda q:max(-p/2,min(p/2,q*(p/2)/r));P=lambda e,z,o:(x+e*math.cos(a)+o*math.sin(a),y+e*math.sin(a)-o*math.cos(a),z);s.V.add([P(q0[0],q0[1],.2),P(q1[0],q1[1],.2),P(ed(q1[0]),zt,.2),P(ed(q0[0]),zt,.2),P(q0[0],q0[1],-.7),P(q1[0],q1[1],-.7)],[(0,1,2,3),(0,1,5,4)],W)
        for q in(-1,1):s.V.add([P(q*r,4.3,.2),P(q*p/2,4.3,.2),P(q*p/2,zt,.2),P(q*r,zs,.2)],[(0,1,2,3)],W);s.V.add([P(q*r,4.3,.2),P(q*r,zs,.2),P(q*r,zs,-.7),P(q*r,4.3,-.7)],[(0,1,2,3)],W2)
        for e in(-.62,-.31,0,.31,.62):s.V.box(*P(e*r,0,-.42)[:2],4.3,.09,.12,zs-4.3+math.sqrt(1-e*e)*r,'#e9f1f2',a)
        for z in(5.6,7.0,8.4,9.8,11.2,12.6):hwz=r if z<zs else math.sqrt(max(.01,r*r-(z-zs)**2));s.V.box(*P(0,0,-.42)[:2],z,2*hwz,.12,.08,'#e9f1f2',a)
        k=22;c0=[(math.cos(t)*r*.80,zs+r*.72-math.sin(t)*r*.60) for t in np.linspace(.12,math.pi-.12,k)];[s.SM.tube(P(*c0[j],-.36),P(*c0[j+1],-.36),.13,.13,'#dff3f4',5) for j in range(k-1)]
    [s.SM.lathe(x,Y(x)-.15,4.3,[(.34,0),(.30,.3),(.22,4.4),(.75,7.2)],14,W) for x in np.linspace(-hw+p,hw-p,n-1)];curve(-hw,hw,zt-.05,zt+1.3,.35,W,m=60);s.V.add([(x,Y(x)+e,zt+1.3) for x in np.linspace(-hw,hw,50) for e in(-.35,30)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(49)],rf('#d8cbb2'))
    # a slim tower and a broad drum at each side, the drum on low arches
    for q in(-1,1):
        x=q*(hw+4.4);y=3.0;s.V.lathe(x,y,0,[(5.4,0),(5.4,18.6),(5.9,18.9),(5.9,19.5),(4.9,19.6)],56,W);s.SM.lathe(x,y,19.5,[(5.6,0),(5.7,.3),(.1,.8)],56,rf('#6f7a78'));x=q*(hw+18.5);s.V.lathe(x,y+4.5,2.6,[(12.2,0),(12.2,14.2),(12.0,14.6),(11.4,14.6),(11.4,14.0),(.1,14.0)],80,W);s.V.lathe(x,y+4.5,16.4,[(11.4,0),(.1,.1)],64,rf('#d8cbb2'));s.V.lathe(x,y+4.5,0,[(11.2,0),(11.2,2.7)],64,'#7f796c')
        for i in range(14):
            a=-math.pi+(i+.5)*math.pi/7;X_,Y_=x+math.cos(a)*12.2,y+4.5+math.sin(a)*12.2;s.V.box(x+math.cos(a+math.pi/14)*12.0,y+4.5+math.sin(a+math.pi/14)*12.0,0,1.1,.9,1.6,W,a+math.pi/14+math.pi/2)
            for j in range(10):t,u=math.pi*j/10,math.pi*(j+1)/10;g=lambda t:(X_-math.sin(a)*math.cos(t)*2.5,Y_+math.cos(a)*math.cos(t)*2.5);s.V.add([(*g(t),1.0+math.sin(t)*1.0),(*g(u),1.0+math.sin(u)*1.0),(*g(u),2.7),(*g(t),2.7)],[(0,1,2,3)],W)
        for i in range(40):a=2*math.pi*i/40;s.MT.cyl(x+math.cos(a)*11.8,y+4.5+math.sin(a)*11.8,17.2,.035,1.0,'#dfe4e4',4)
        s.MT.lathe(x,y+4.5,18.15,[(11.76,0),(11.86,0),(11.86,.08),(11.76,.08)],64,'#dfe4e4');s.lamp(x,-13,2,1500,'#ffe2b4',1.5);s.lamp(q*(hw+4.4),-9,3,1000,'#ffe2b4',1.5)
    # on the roof: a rail, saucer lamps on spires, umbrellas
    for x in np.linspace(-hw,hw,70):s.MT.cyl(x,Y(x)+.2,zt+1.3,.035,1.0,'#dfe4e4',4)
    for i in range(40):x0,x1=-hw+i*hw/20,-hw+(i+1)*hw/20;s.MT.tube((x0,Y(x0)+.2,zt+2.3),(x1,Y(x1)+.2,zt+2.3),.05,.05,'#dfe4e4',5)
    for i in range(n+1):x=-hw+i*p;y=Y(x)+1.6;s.SM.lathe(x,y,zt+1.3,[(.55,0),(.35,.6),(.9,1.1),(1.25,1.35),(.9,1.6),(.2,1.75)],20,W);s.BU.lathe(x,y,zt+2.5,[(.2,0),(.95,.05),(1.0,.12)],16,'#ffffff');s.MT.tube((x,y,zt+3),(x,y,zt+9),.07,.02,'#e9ecec',6)
    if not S.bare:[umbrella(s,x,Y(x)+4.5,zt+1.3,['#e07b2c','#f0c23a','#2f7fb8','#e07b2c'][i%4],1.25) for i,x in enumerate(np.linspace(-hw+3,hw-3,13))]
    [s.lamp(-hw+(i+.5)*p,Y(-hw+(i+.5)*p)-7,2.4,900,'#ffe2b4',1.2) for i in range(n)];[s.lamp(-hw+(i+.5)*p,Y(-hw+(i+.5)*p)+3.6,9,420,'#ffd9a0',1) for i in range(n)];return s
# ---------- State Street, both sides of the 200 block ----------
def stfront(s,x,y,rot,w,h,kind,c,trim,d=14,seed=1,grid=(2.6,3.6,.46,.58),shop='#2f3a3c',aw=None,parapet=0,signc=None):
    q,n=math.cos(rot),math.sin(rot);P=lambda a,o,z=0:(x+a*q+o*n,y+a*n-o*q,z);b=getattr(s,kind);cx,cy,_=P(0,-d/2);g=4.0;m=max(1,round(w/grid[0]));bx(b,cx,cy,g,w,d,h-g,c,rot,(w/m,grid[1],grid[2],grid[3]),seed,rf('#9c958a'));bx(s.P,cx,cy,0,w,d-.4,g,shop,rot);k=max(2,round(w/2.8))
    for i in range(k):a=(-.5+(i+.5)/k)*w;ww=w/k-.4;s.GL.add([P(a-ww/2,-.16,.5),P(a+ww/2,-.16,.5),P(a+ww/2,-.16,3.1),P(a-ww/2,-.16,3.1)],[(0,1,2,3)],'#6f97a6')
    [s.V.box(*P((-.5+i/k)*w*.985,.02)[:2],0,.32,.4,g-.6,trim,rot) for i in range(k+1)];s.V.box(*P(0,.08)[:2],3.3,w,.55,.75,signc or trim,rot);s.V.box(*P(0,.2)[:2],4.0,w+.1,.8,.2,trim,rot);s.V.box(*P(0,.14)[:2],h-.35,w+.2,.8,.5,trim,rot);s.V.box(cx,cy,h+.1,w,d,.22,rf('#8f887c'),rot)
    if parapet:[bx(b,*P(0,-.3)[:2],h+i*.55,w*(1-i*.26),.6,.56,c,rot) for i in range(3)];s.V.box(*P(0,-.3)[:2],h+1.6,w*.5,.75,.15,rf(trim),rot)
    if aw:
        m2=max(4,int(w/.7))
        for i in range(m2):a0,a1=(-.5+i/m2)*w*.94,(-.5+(i+1)/m2)*w*.94;s.V.add([P(a0,.3,3.4),P(a1,.3,3.4),P(a1,1.6,2.65),P(a0,1.6,2.65),P(a1,1.6,2.4),P(a0,1.6,2.4)],[(0,3,2,1),(3,5,4,2)],rf(aw))
    return P
def orpheum(s,x,y,rot):
    C='#d8c7a2';C2='#c6b48c';P=stfront(s,x,y,rot,13,11.6,'T',C,C2,18,3,(3.2,6,.30,.5),'#4a2a26');q,n=math.cos(rot),math.sin(rot);RD='#b01f2c';GD='#d9a441'
    for i in range(7):a=-5.7+i*1.9;s.V.box(*P(a,.25)[:2],4.4,.62,.5,7.4,C2,rot);s.V.box(*P(a,.3)[:2],11.6,.8,.6,1.0+.7*(1-abs(i-3)/3.5),C2,rot)
    # the marquee: white boards framed in red, bulbs along the edges
    s.V.box(*P(0,2.0)[:2],3.6,9.4,4.0,1.9,RD,rot);s.BU.box(*P(0,4.03)[:2],3.95,8.7,.06,1.2,'#ffffff',rot) if False else None;s.GL.add([P(-4.3,4.04,3.95),P(4.3,4.04,3.95),P(4.3,4.04,5.15),P(-4.3,4.04,5.15)],[(0,1,2,3)],'#f6f3ea');[s.GL.add([P(e*4.74,.3,3.95),P(e*4.74,3.7,3.95),P(e*4.74,3.7,5.15),P(e*4.74,.3,5.15)],[(0,1,2,3)],'#f6f3ea') for e in(-1,1)];s.V.box(*P(0,3.9)[:2],5.5,5.4,.5,1.15,RD,rot);text(s.V,'ORPHEUM',*P(0,4.18)[:2],5.75,.62,'#fff3d6',rot);[s.BU.ball(*P(-4.6+i*.46,4.1)[:2],e,.06,'#ffffff',5,4) for i in range(21) for e in(3.72,5.38)];[s.BU.ball(*P(e*4.78,.3+i*.46)[:2],h,.06,'#ffffff',5,4) for i in range(9) for e in(-1,1) for h in(3.72,5.38)]
    # the tall upright sign, held out over the street; it reads from both ends of it
    a=0;o0,o1=1.5,3.5;z0,z1=9.0,20.9;s.V.box(*P(a,(o0+o1)/2)[:2],z0,1.0,o1-o0,z1-z0,RD,rot);[s.V.box(*P(a,(o0+o1)/2)[:2],z,1.15,o1-o0+.5,h,RD,rot) for z,h in((z0-.4,1.6),(z1-2.4,2.6))]
    for e in(-1,1):
        for oo in(o0-.02,o1+.02):s.GO.box(*P(a+e*.52,oo)[:2],z0-.3,.10,.14,z1-z0+.4,GD,rot)
        [s.GO.box(*P(a+e*.54,(o0+o1)/2)[:2],z,.10,o1-o0+.6,.14,GD,rot) for z in(z0-.4,z0+1.2,z1-2.4,z1+.2)]
        r2=rot+e*math.pi/2;cx,cy,_=P(a+e*.56,(o0+o1)/2);vtext(s.BU,'ORPHEUM',cx,cy,z1-3.7,1.14,1.36,'#ffffff',r2,thick=.05);text(s.BU,'NEW',cx,cy,z1-1.7,.72,'#ffffff',r2,thick=.05,squeeze=.8)
    [s.MT.tube(P(a+e*.3,1.6,z),P(a+e*3.2,-4,11.8),.10,.10,'#2f3335',5) for e in(-1,1) for z in(20,15)];s.MT.tube(P(a,1.6,19),P(a,-6,12),.14,.14,'#2f3335',5)
    [s.lamp(*P(u,5.2)[:2],3.2,230,'#ffe2b0',.6) for u in(-3,0,3)];s.lamp(*P(0,7)[:2],14,260,'#ffd9c0',1);return P
def baywhite(s,x,y,rot,w=9.5,h=14.2):# the white building next door, with its stacks of bay windows
    P=stfront(s,x,y,rot,w,h,'P','#efece3','#ffffff',14,7,(w/1,40,.01,.01),'#3a5a4c')
    for u in(-w*.26,w*.26):
        for i in range(3):
            z=5.0+i*3.0
            for a0,a1,o0,o1 in((-1.7,-1.0,.1,1.0),(-1.0,1.0,1.0,1.0),(1.0,1.7,1.0,.1)):
                s.V.add([P(u+a0,o0,z-.4),P(u+a1,o1,z-.4),P(u+a1,o1,z+2.6),P(u+a0,o0,z+2.6)],[(0,1,2,3)],'#f7f4ec');m=.12;L_=lambda t:(a0+(a1-a0)*t,o0+(o1-o0)*t+.03);p,q_=L_(m),L_(1-m);s.GL.add([P(u+p[0],p[1],z+.25),P(u+q_[0],q_[1],z+.25),P(u+q_[0],q_[1],z+2.15),P(u+p[0],p[1],z+2.15)],[(0,1,2,3)],'#7f98a4')
    return P
def mmoca(s,x,y,sd):# the museum's glass prow at Henry Street: a leaning wedge of glass with the stair inside
    # corner at x,y ; the State Street side runs away from us, the Henry Street side runs off to the right
    A=(x,y);B=(x+sd*9.5,y-1.5);C=(x,y+13);H=15.6;lean=.8;top=lambda p,k=1:(p[0]-sd*lean*k,p[1]-lean*.8*k)
    def pane(p,q,n,m):
        for i in range(n):
            for j in range(m):
                f=lambda a,b:(p[0]+(q[0]-p[0])*a,p[1]+(q[1]-p[1])*a,.5+b*(H-.5));L_=lambda a,b:(lambda v:(v[0]-sd*lean*b*(1-a),v[1]-lean*.8*b*(1-a),v[2]))(f(a,b));g=.018;a0,a1,b0,b1=i/n+g,(i+1)/n-g,j/m+g*.8,(j+1)/m-g*.8;s.GL.add([L_(a0,b0),L_(a1,b0),L_(a1,b1),L_(a0,b1)],[(0,1,2,3)[::(1 if sd>0 else -1)]],'#8fc0cc' if (i+j)%2 else '#a5d0d8')
        for j in range(m+1):s.V.tube((lambda v:v)((p[0]-sd*lean*j/m,p[1]-lean*.8*j/m,.5+j/m*(H-.5))),(q[0],q[1],.5+j/m*(H-.5)),.09,.09,'#eef4f4',5)
        for i in range(n+1):a=i/n;s.V.tube((p[0]+(q[0]-p[0])*a,p[1]+(q[1]-p[1])*a,.5),(p[0]+(q[0]-p[0])*a-sd*lean*(1-a),p[1]+(q[1]-p[1])*a-lean*.8*(1-a),H),.06,.06,'#eef4f4',5)
    pane(A,B,5,8);pane(A,C,6,8);t=top(A);s.V.add([(t[0]-sd*.5,t[1]-.8,H),(B[0]+sd*.2,B[1]-.8,H),(B[0]+sd*.2,B[1]+13,H),(C[0]-sd*.5,C[1]+.5,H),(t[0]-sd*.5,t[1]-.8,H+.6),(B[0]+sd*.2,B[1]-.8,H+.6),(B[0]+sd*.2,B[1]+13,H+.6),(C[0]-sd*.5,C[1]+.5,H+.6)],[(0,1,5,4),(3,0,4,7),(4,5,6,7)],'#ffffff' if S.snow else '#f3f0e8')
    for i in range(22):a=i/21;s.V.box(x+sd*(1.6+a*6.0),y+3.5,1.2+a*9,.5,2.2,.16,'#cfe6e2')# the stair
    s.V.tube((x+sd*1.6,y+2.4,2.2),(x+sd*7.6,y+2.4,11.2),.05,.05,'#ffffff',5);s.V.box(x+sd*5.4,y+7,0,.5,.5,H,'#ffffff')
    bx(s.B,x+sd*(9.5+11),y+6,0,22,14,14.6,'#e0cda6');s.V.box(x+sd*(20.5),y+6,14.5,22.4,14.4,.5,rf('#f3f0e8'));bx(s.P,x+sd*(9.5+7),y+7,14.8,14,12,2.6,'#eef0ee',0,(2.2,2.6,.8,.5),5);[s.V.box(x+sd*(9.5+11),y-1.06,z,22,.1,.12,'#cbb68c') for z in(4.6,9.4)];bx(s.P,x+sd*(9.5+11),y-1.1,4.8,20,.2,1.2,'#b9d0d2',0,(2.6,1.2,.86,.7),6)
    s.lamp(x+sd*4,y+4.5,4,420,'#fff0d2',.8);s.lamp(x+sd*4,y+4.5,11,420,'#fff0d2',.8);s.V.add([(x-sd*1.6,y+7.5,6),(x-sd*1.6,y+7.5,11.5),(x-sd*1.6,y+9.1,11.5),(x-sd*1.6,y+9.1,6)],[(0,1,2,3)],'#c9788f')
def overture(s,x,y0,rot,sd):# pale stone and glass, the old Capitol Theater's great arched window, and the glass dome over the rotunda
    P=stfront(s,x,y0+15,rot,30,14.5,'A','#e9e2d0','#f7f3ea',26,11,(3.0,4.6,.74,.70),'#8fb0b8',signc='#dfe6e4')
    C='#c4a078';P2=stfront(s,x,y0+30+11,rot,22,15.5,'B',C,'#dcbf96',26,13,(22,40,.01,.01),'#d3b48c',signc='#d3b48c');z=5.4;[(archp(s.GL,*P2(u,.10)[:2],z,2.0,h,'#8fb8d4',rot,16),archring(s.V,*P2(u,.10)[:2],z,2.0,h,.42,.35,'#d8bb95',rot,16)) for u,h in((-6.0,3.6),(-3.0,4.7),(0,5.2),(3.0,4.7),(6.0,3.6))];archring(s.V,*P2(0,.08)[:2],z,15.6,3.0,.5,.5,'#e3cba6',rot,30) if False else None;q,n=math.cos(rot),math.sin(rot)
    A_=[P2(math.cos(t)*8.6,.42)[:2]+(9.2+math.sin(t)*3.4,) for t in np.linspace(0,math.pi,26)];[s.V.tube(A_[i],A_[i+1],.26,.26,'#e3cba6',6) for i in range(25)];s.V.box(*P2(0,.3)[:2],z-.5,17.6,.6,.45,'#e3cba6',rot)
    cx,cy,_=P(8,-9);s.V.lathe(cx,cy,14.5,[(8.2,0),(8.2,1.6),(7.6,1.7)],40,'#f3f0e8');P_=[(7.4*math.cos(t)**.8,5.6*math.sin(t)) for t in np.linspace(0,1.36,10)];s.GL.lathe(cx,cy,16.1,P_,40,'#bfe0e6')
    for i in range(20):a=2*math.pi*i/20;[s.V.tube((cx+math.cos(a)*r0*1.01,cy+math.sin(a)*r0*1.01,16.1+h0),(cx+math.cos(a)*r1*1.01,cy+math.sin(a)*r1*1.01,16.1+h1),.10,.10,'#ffffff',5) for (r0,h0),(r1,h1) in zip(P_[:-1],P_[1:])]
    [s.V.lathe(cx,cy,16.1+h,[(r*1.005,0),(r*1.03,.05),(r*1.005,.16)],40,'#ffffff') for r,h in P_[::3]];s.lamp(cx,cy,18,900,'#fff0d2',1.5);[s.lamp(*P(u,3)[:2],3,300,'#ffe2b4',.8) for u in(-10,0,10)];[s.lamp(*P2(u,4)[:2],3,300,'#ffe2b4',.8) for u in(-5,5)]
def paras(s,x,y,sd):# the limestone corner with the clock
    C='#d9cdb6';r=6.2;V=[(x+math.cos(a)*r,y+math.sin(a)*r) for a in np.linspace(math.pi/8,2*math.pi+math.pi/8,8,endpoint=False)]
    for i in range(8):p,q=V[i],V[(i+1)%8];L=math.hypot(q[0]-p[0],q[1]-p[1]);s.T.add([(p[0],p[1],0),(q[0],q[1],0),(q[0],q[1],20),(p[0],p[1],20)],[(0,1,2,3)],C,[[(0,0),(L,0),(L,20),(0,20)]],NW);a=math.atan2((p[1]+q[1])/2-y,(p[0]+q[0])/2-x);R=r*math.cos(math.pi/8);X_,Y_=x+math.cos(a)*(R+.06),y+math.sin(a)*(R+.06);[s.GL.add([(X_-math.sin(a)*e*1.4,Y_+math.cos(a)*e*1.4,z) for e,z in((-1,z0),(1,z0),(1,z1),(-1,z1))],[(0,1,2,3)],'#6f97a6') for z0,z1 in((5.2,10.8),(11.4,14.2),(20.6,22.0))]
    [s.V.lathe(x,y,z,[(r+e,0),(r+e+.25,.1),(r+e+.25,h),(r+e,h+.05)],8,'#cfc2a8') for z,h,e in((4.4,.4,0),(14.8,.35,0),(19.6,.4,.1))];s.V.lathe(x,y,20,[(r-.1,0),(r-.1,2.4),(r+1.0,3.2),(r+1.0,3.7),(r-1,3.8),(.1,4.6)],8,rf('#b7a98e'))
    a=-math.pi/2;R=r*math.cos(math.pi/8)+.16;c=[(x+math.cos(t)*1.25,y-R,17.3+math.sin(t)*1.25) for t in np.linspace(0,6.283,24,endpoint=False)];s.GL.add(c,[tuple(range(24))],'#f3efe2');[s.V.tube(c[i],c[(i+1)%24],.13,.13,'#6b6458',5) for i in range(24)];s.V.tube((x,y-R-.05,17.3),(x+.2,y-R-.05,18.2),.06,.04,'#3a3632',4);s.V.tube((x,y-R-.05,17.3),(x-.7,y-R-.05,17.1),.06,.04,'#3a3632',4)
def slamp(s,x,y,z,sd,h=5.2,e=420):# State Street's black posts: a curved arm and a bell of light
    s.MT.lathe(x,y,z,[(.24,0),(.20,.5),(.10,.7),(.07,h)],10,'#24282a');P_=[(x+sd*(.9*math.sin(t)),y,z+h-.1+.55*math.sin(t*2)*.6+.25*(1-math.cos(t))) for t in np.linspace(0,1.57,7)];[s.MT.tube(P_[i],P_[i+1],.05,.05,'#24282a',5) for i in range(6)];a,b,c=P_[-1];s.MT.lathe(a,b,c-.62,[(.30,0),(.26,.2),(.12,.45),(.04,.62)],12,'#24282a');s.BU.ball(a,b,c-.66,.19,'#ffffff',10,7)
    if e:s.lamp(a,b-.3,c-.9,e,'#ffc983',.4)

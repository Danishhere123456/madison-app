from places import *
# ---------- State Street: a row of old shop fronts, each its own ----------
def shop(s,x,y,rot,w,h,kind,c,trim,aw,seed,d=14,top=0,shift=0):
    # front towards -Y before turning; kind: B brick, C boards, T stone, P plain
    q,n=math.cos(rot),math.sin(rot);P=lambda a,o,z=0:(x+a*q+o*n,y+a*n-o*q,z);b=getattr(s,kind);r=random.Random(seed);cx,cy,_=P(0,-d/2);fl=3.5;g=4.1
    bx(b,cx,cy,g,w,d,h-g,c,rot,(w/max(2,round(w/2.5)),fl,.46,.60),seed,rf('#a39c91'));bx(s.P,cx,cy,0,w,d-.5,g,'#33423f' if seed%3 else '#5a3d30',rot)
    n_=max(2,round(w/3))
    for i in range(n_):# shop windows, lit
        a=(-.5+(i+.5)/n_)*w;ww=w/n_-.45;u,v,_=P(a,-.12);door=i==seed%n_
        s.GL.add([P(a-ww/2,-.2,.55 if not door else .1),P(a+ww/2,-.2,.55 if not door else .1),P(a+ww/2,-.2,3.0),P(a-ww/2,-.2,3.0)],[(0,1,2,3)],'#5b95b2')
        if door:s.V.box(*P(a,-.05)[:2],.05,.10,.10,3,trim,rot);[s.V.box(*P(a+e,-.05)[:2],.05,.12,.12,3,trim,rot) for e in(-ww/2,ww/2)]
    for i in range(n_+1):s.V.box(*P((-.5+i/n_)*w*.985,.02)[:2],0,.34,.42,g-.6,trim,rot)
    s.V.box(*P(0,.08)[:2],3.2,w,.6,.9,trim,rot);s.V.box(*P(0,.22)[:2],4.05,w+.2,.9,.22,trim,rot)
    if aw:# a striped awning
        m=max(5,int(w/.62));V=[]
        for i in range(m):
            a0,a1=(-.5+i/m)*w*.96,(-.5+(i+1)/m)*w*.96;cc=aw if i%2 else '#fbf5e8';s.V.add([P(a0,.3,3.35),P(a1,.3,3.35),P(a1,1.9,2.55),P(a0,1.9,2.55),P(a1,1.9,2.25),P(a0,1.9,2.25)],[(0,3,2,1),(3,5,4,2)],rf(cc) if i%2 and S.snow else cc)
    else:s.BU.box(*P(0,.42)[:2],3.42,w*.46,.06,.42,'#ffffff',rot)
    # lintels under the windows, cornice, roof line
    k=1
    while g+k*fl<h-.4:s.V.box(*P(0,.06)[:2],g+k*fl-.5,w,.3,.20,trim,rot);k+=1
    s.V.box(*P(0,.18)[:2],h-.1,w+.3,1.0,.55,trim,rot);[s.V.box(*P((-.5+(i+.5)/int(w/.8))*w,.42)[:2],h-.55,.28,.5,.45,trim,rot) for i in range(int(w/.8))]
    if top==1:s.V.add([P(-w*.32,.2,h+.45),P(w*.32,.2,h+.45),P(w*.20,.2,h+1.9),P(0,.2,h+2.5),P(-w*.20,.2,h+1.9)],[(0,1,2,3,4)],trim);s.V.box(*P(0,-.4)[:2],h+.4,w*.4,.9,1.4,c,rot)
    if top==2:u,v,_=P(0,-1.6);s.R.lathe(u,v,h+.4,[(w*.17,0),(w*.17,1.5),(w*.20,1.7),(w*.10,3.1),(.03,4.4)],8,rf('#5f8a84'))
    if top==3:s.R.prism(cx,cy,h+.4,w+.6,d+.6,3,rf('#5f6b78'),rot,2.2);[gable(s,s.C,*P(e*w*.27,-1.9)[:2],h+.7,2.2,3,1.4,trim,'#5f6b78',rot,.2) for e in(-1,1)]
    s.V.box(cx,cy,h+.3,w,d,.25,rf('#8f887c'),rot)
    return P
def marquee(s,P,h,name=None):# a theatre with a tall upright sign of bulbs, no name on it
    s.V.box(*P(0,1.7)[:2],3.5,8.6,3.4,1.5,'#b3271f',P.r);s.V.box(*P(0,1.7)[:2],3.35,9,3.8,.2,'#f2c14b',P.r);s.V.box(*P(0,1.7)[:2],5,9,3.8,.2,'#f2c14b',P.r);s.V.box(*P(0,3.44)[:2],3.75,7.8,.06,1,'#fff6df',P.r)
    [s.BU.ball(*P(-4.2+i*.6,3.5)[:2],e,.09,'#ffffff',6,4) for i in range(15) for e in(3.48,5.1)]
    s.V.box(*P(-3.2,1.1)[:2],6.2,.55,1.9,h-3,'#b3271f',P.r);s.V.box(*P(-3.2,1.1)[:2],6.0+h-3,.7,2.2,.5,'#f2c14b',P.r);s.V.box(*P(-3.2,1.1)[:2],5.9,.7,2.2,.3,'#f2c14b',P.r)
    for i in range(int((h-3)/.42)):
        for o in(.16,2.04):
            for e in(-3.5,-2.9):s.BU.ball(*P(e,o)[:2],6.4+i*.42,.085,'#ffffff',6,4)
    for i in range(int((h-4)/1.35)):[s.V.box(*P(e,1.1)[:2],7+i*1.35,.05,.9,.8,'#fff6df',P.r) for e in(-3.52,-2.88)]
def tent(s,x,y,z,c,rot=0,k=1.):# a market stall
    q=Bag();[q.cyl(a,b,0,.05,2.2,'#f4efe4',6) for a in(-1.4,1.4) for b in(-1.2,1.2)];q.prism(0,0,2.2,3.3,2.9,.9,rf(c),0,1.3);q.box(0,0,1.95,3.3,2.9,.28,c);q.box(0,-.7,0,2.7,.9,.8,'#a87f52');r=S.R
    for i in range(46):q.ball(r.uniform(-1.25,1.25),r.uniform(-1.05,-.35),.86+r.uniform(0,.14),.10,r.choice(['#d8342a','#f0a92e','#6fae4c','#f4e06a','#8a4aa0','#e8713a']),6,4)
    turn(q,s.V,x,y,z,rot,k)
# ---------- Tenney Park: a rough limestone bridge with one round arch ----------
def stonebridge(L=30,rise=3.5,w=4.6):
    s=Site();cs=['#cdbf9f','#b8ab8e','#d9cdb0','#a89b80','#c6b48e','#bfb39b'];r=random.Random(9);R_=5.2;zc=-.7
    top=lambda x:2.2+rise*math.exp(-(x/9.2)**2);h_=.62
    for face in(-1,1):# laid stone by stone
        y0=face*w/2;z=-.8;j=0
        while z<7.2:
            x=-L/2+(j%2)*.6
            while x<L/2:
                b=r.uniform(.8,1.7);xm=x+b/2;t=top(xm)+.95;d=math.hypot(xm,z+h_/2-zc)
                if z+h_*.6<t and d>R_+1.0:s.V.box(xm,y0+face*r.uniform(-.05,.08),z,b-.07,.55,min(h_,t-z)-.06,r.choice(cs))
                x+=b
            z+=h_;j+=1
        n=23
        for i in range(n):# the ring of cut stones round the arch
            t0,t1=math.pi*i/n+.012,math.pi*(i+1)/n-.012;V=[]
            for a in(t0,t1):
                for q in(R_,R_+(1.15 if i!=n//2 else 1.5)):
                    for yy in(y0+face*.32,y0-face*.3):V.append((math.cos(a)*q,yy,zc+math.sin(a)*q))
            s.V.add(V,[(0,2,6,4),(1,3,7,5),(2,3,7,6),(0,1,5,4),(0,1,3,2),(4,5,7,6)],'#e4dac1' if i%2 else '#d5cab0')
        for i in range(60):x=-L/2+(i+.5)*L/60;s.V.box(x,y0,top(x)+.9,L/60+.03,.86,.26,rf('#ddd2b8') if not S.snow else '#ffffff')
        s.V.add([(x,y0+face*.02,z) for x in np.linspace(-L/2,L/2,60) for z in(-.8,)]+[(x,y0+face*.02,top(x)+.8) for x in np.linspace(-L/2,L/2,60)],[(i,i+1,61+i,60+i) for i in range(59) if abs(-L/2+(i+.5)*L/59)>R_+.6],'#8f846c')
    s.V.add([(math.cos(a)*R_,y,zc+math.sin(a)*R_) for a in np.linspace(0,math.pi,30) for y in(-w/2,w/2)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(29)],'#8d826b')
    s.V.add([(x,y,top(x)) for x in np.linspace(-L/2,L/2,60) for y in(-w/2,w/2)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(59)],rf('#cbb892'))
    for q in(-1,1):lampost(s,q*8.6,-w/2,top(8.6)+1.1,3.0,'#2f3c3a',520);lampost(s,q*8.6,w/2,top(8.6)+1.1,3.0,'#2f3c3a',300)
    s.lamp(0,-6,1.0,420,'#ffd7a0',1);s.lamp(0,0,2.5,260,'#ffd7a0',.6);s.top=top;return s
def shelter():# the park's low prairie-style pavilion
    s=Site();s.T.box(0,0,0,17,8,1.1,'#cdbf9f');bx(s.P,0,0,1.1,16.4,7.4,2.4,'#e9d9b6',0,(1.6,2.4,.80,.86),3);hip(s,0,0,3.5,17,8,2.6,'#7a5a44',0,1.8,9);hip(s,0,0,5.5,7,4,1.4,'#7a5a44',0,.8,3);bx(s.T,5.4,0,0,1.6,1.8,8,'#b8ab8e');s.V.box(5.4,0,8,2,2.2,.3,rf('#ddd2b8'));[s.T.box(q*8.6,-4.6,0,1,1,3.4,'#cdbf9f') for q in(-1,1)]
    s.lamp(0,-7,2.2,1100,'#ffcf94',1);return s
# ---------- the Thai Pavilion at Olbrich ----------
def thai():
    s=Site();RD='#a3262b';G='#e8b23c';GR='#2f7d5c';OR='#e07b2c';s.V.box(0,0,0,15,9.4,.5,'#d8cbb2');s.V.box(0,0,.5,14,8.4,.45,'#efe6d2');s.V.box(0,0,.95,13,7.4,.35,'#7d2a22')
    for x in(-5.6,-3.4,-1.15,1.15,3.4,5.6):
        for y in(-3.1,3.1):
            s.V.box(x,y,1.3,.42,.42,4.5,RD);[s.GO.box(x,y,h,.50,.50,.13,G) for h in(1.35,1.62,2.1,3.3,4.5,5.05,5.3)];s.GO.lathe(x,y,5.35,[(.22,0),(.34,.16),(.42,.42),(.30,.5)],8,G)
            for u,v in((.22,0),(-.22,0),(0,-.22),(0,.22)):[s.GO.ball(x+u,y+v,h,.05,G,5,4) for h in np.arange(1.9,4.9,.28)]
    for y in(-3.1,3.1):s.GO.box(0,y,5.55,12.2,.3,.32,G);s.V.box(0,y,5.85,12.4,.36,.24,RD);[s.GO.add([(x-.52,y-.2,5.55),(x+.52,y-.2,5.55),(x+.30,y-.2,5.1),(x,y-.2,4.72),(x-.30,y-.2,5.1)],[(0,1,2,3,4)],G) for x in(-4.5,-2.27,0,2.27,4.5)]
    for x in(-5.6,5.6):s.GO.box(x,0,5.55,.3,6.5,.32,G);s.V.box(x,0,5.85,.36,6.7,.24,RD)
    s.GO.box(0,1.6,1.3,2.6,1.6,.7,G);s.GO.lathe(0,1.6,2,[(.7,0),(.55,.5),(.3,1.1),(.12,1.7),(.02,2.3)],16,G);s.V.box(0,0,6.1,12.6,6.8,.18,'#7d2a22')
    # three roofs, one above the other, each in two tiers with a green border round an orange field
    def tier(hw,z,wd,h,ov):
        W=wd/2
        for q in(-1,1):# two slopes, curved like the real ones
            pr=[(0,h),(W*.30,h*.62),(W*.62,h*.30),(W,0)];pr=[(q*a,b) for a,b in pr]
            for band,(c0,off) in(('f',(GR,0)),('m',(OR,.02))):
                e=hw if band=='f' else hw-.55;p=pr if band=='f' else [(q*W*.10,h*.86),(q*W*.32,h*.60),(q*W*.62,h*.31),(q*W*.90,h*.075)]
                V=[(x,a,z+b+off) for a,b in p for x in(-e,e)];s.R.add(V,[(2*i,2*i+1,2*i+3,2*i+2)[::-q] for i in range(3)],rf(c0))
        for e in(-1,1):# the gilded bargeboards that end in a rising horn
            for q in(-1,1):
                pr=[(0,h),(q*W*.30,h*.62),(q*W*.62,h*.30),(q*W*1.02,-.02)]
                for (a0,b0),(a1,b1) in zip(pr[:-1],pr[1:]):s.GO.tube((e*hw,a0,z+b0),(e*hw,a1,z+b1),.13,.13,G,6)
                x=e*hw;a,b=pr[-1];s.GO.tube((x,a,z+b),(x+e*.05,a+q*.42,z+b+.30),.13,.08,G,6);s.GO.tube((x+e*.05,a+q*.42,z+b+.30),(x+e*.05,a+q*.40,z+b+.85),.08,.01,G,6)
            x=e*hw;s.GO.tube((x,0,z+h),(x+e*.34,0,z+h+.55),.14,.10,G,6);s.GO.tube((x+e*.34,0,z+h+.55),(x+e*.16,0,z+h+1.25),.10,.05,G,6);s.GO.tube((x+e*.16,0,z+h+1.25),(x+e*.42,0,z+h+1.95),.05,.01,G,6)
            s.V.add([(x-e*.06,-W*.93,z+.03),(x-e*.06,W*.93,z+.03),(x-e*.06,0,z+h*.93)],[(0,1,2)],RD);[s.GO.ball(x+e*.02,u*W,z+h*.12+(1-abs(u))*h*.32*k,.11,G,6,4) for u in(-.6,-.4,-.2,0,.2,.4,.6) for k in(.4,1,1.7) if (1-abs(u))*h*.32*k+h*.12<h*(1-abs(u))*.82]
        s.GO.tube((-hw,0,z+h),(hw,0,z+h),.13,.13,G,6)
    tier(8.1,5.6,9.0,2.3,0);tier(7.1,6.5,7.2,2.7,0);tier(5.4,7.5,5.6,3.0,0)
    for i in range(3):s.V.box(0,-4.9-i*.5,0,3.2,.55,.8-i*.25,'#efe6d2')
    for q in(-1,1):# a naga on each side of the steps
        P_=[Vector((q*1.9,-6.6+i*.30,.35+.55*math.sin(i*.9)*.35+.10*i)) for i in range(8)];[s.GO.tube(P_[i],P_[i+1],.17,.17,G,8) for i in range(7)];s.GO.lathe(q*1.9,-6.7,.3,[(.16,0),(.24,.5),(.34,.9),(.22,1.35),(.02,1.9)],10,G)
    for x in(-4.5,-1.5,1.5,4.5):s.lamp(x,-2,2.0,300,'#ffcf7a',.5);s.lamp(x,-7.5,.6,420,'#ffcf7a',.6)
    s.lamp(0,0,4.6,500,'#ffcf7a',.8);s.lamp(-7,-6,8.4,260,'#ffe0a0',.8);s.lamp(7,-6,8.4,260,'#ffe0a0',.8);return s
# ---------- the Dean's house at Allen Centennial Garden ----------
def deanhouse():
    s=Site();BR='#c08a63';SH='#7d8f6e';TR='#fbf4e4';SL='#5d666e';w=(2.6,3.3,.42,.62)
    bx(s.T,0,0,0,15,11.4,.9,'#b3a78f');bx(s.B,0,0,.9,14.4,10.8,3.6,BR,0,w,3);s.V.box(0,0,4.4,14.9,11.3,.3,TR);bx(s.C,0,0,4.7,14.4,10.8,3.0,SH,0,(2.6,3.0,.40,.62),4);s.V.box(0,0,7.6,15.2,11.6,.32,TR);hip(s,0,0,7.9,14.4,10.8,5.0,SL,0,.7,4)
    gable(s,s.C,3.6,-3.4,7.7,6.0,6.0,4.6,'#93a37f',SL);archp(s.GL,3.6,-6.44,8.6,1.1,1.1,'#54707e');[s.GL.add([(3.6+u-.42,-6.44,8.5),(3.6+u+.42,-6.44,8.5),(3.6+u+.42,-6.44,9.8),(3.6+u-.42,-6.44,9.8)],[(0,1,2,3)],'#54707e') for u in(-1.25,1.25)];bx(s.C,3.6,-5.3,4.7,5.6,2.2,3.0,SH,0,(1.4,3,.66,.62),6);bx(s.B,3.6,-5.3,.9,5.6,2.2,3.6,BR,0,(1.4,3.4,.62,.6),7);s.V.box(3.6,-5.3,7.6,6,2.6,.25,TR)
    # the round corner tower
    x,y=-6.4,-4.4;s.T.cyl(x,y,0,2.75,.9,'#b3a78f',28);s.SM.cyl(x,y,.9,2.55,3.6,BR,30);s.SM.cyl(x,y,4.7,2.5,4.1,SH,30);[s.SM.lathe(x,y,h,[(2.5,0),(2.75,.05),(2.75,.3),(2.5,.36)],30,TR) for h in(4.4,8.6)]
    for h,hh in((1.8,1.9),(5.6,1.9)):[s.GL.add([(x+math.sin(a-.17)*2.6,y-math.cos(a-.17)*2.6,h),(x+math.sin(a+.17)*2.6,y-math.cos(a+.17)*2.6,h),(x+math.sin(a+.17)*2.6,y-math.cos(a+.17)*2.6,h+hh),(x+math.sin(a-.17)*2.6,y-math.cos(a-.17)*2.6,h+hh)],[(0,1,2,3)],'#54707e') for a in(-1.4,-.75,-.1,.55,1.2)]
    s.R.lathe(x,y,8.9,[(3.1,0),(2.9,.35),(1.6,3.2),(.04,6.6)],30,rf(SL));s.GO.tube((x,y,15.4),(x,y,17),.07,.02,'#d9b24a',6);s.GO.ball(x,y,15.8,.18,'#d9b24a',8,6)
    # a porch that wraps the front
    s.V.box(-1.0,-6.6,0,10.6,2.8,.75,'#9c8f78');s.V.box(-1.0,-6.6,.75,10.8,3,.12,'#e9dcc0');[column(s.SM,u,-7.7,.85,.14,2.7,TR,10) for u in(-5.8,-4,-2.2,-.4,1.4,3.6)];s.V.box(-1.0,-6.6,3.55,11,3.1,.3,TR);s.R.prism(-1.0,-6.4,3.85,11.6,3.8,1.2,rf(SL),0,1.8);[s.V.cyl(-5.8+i*.26,-7.7,.95,.035,.7,TR,5) for i in range(37) if not 13<i<19];[s.V.box(a,-7.7,1.62,l,.12,.09,TR) for a,l in((-4.1,3.4),(1.3,4.6))];steps(s.V,-1.6,-8,0,2.2,4,.35,.2)
    s.V.box(-1.6,-5.45,1,1.3,.2,2.4,'#7d3b2c');bx(s.B,2.0,2.5,7,1.1,1.5,7.2,BR);s.V.box(2.0,2.5,14.2,1.5,1.9,.3,TR);bx(s.B,-3.4,3,7,1.0,1.3,6.6,BR);s.V.box(-3.4,3,13.6,1.4,1.7,.3,TR)
    s.lamp(-1.6,-7,2.9,260,'#ffcf94',.4);s.lamp(3.6,-10,1.0,420,'#ffcf94',.8);s.lamp(-7,-10,1.0,420,'#ffcf94',.8);return s
def pergola(s,x,y,z,L=7,rot=0,c='#fbf4e4'):
    q=Bag();[q.box(a,b,0,.24,.24,2.8,c) for a in np.linspace(-L/2,L/2,4) for b in(-1.1,1.1)];[q.box(0,b,2.8,L+1,.16,.26,c) for b in(-1.1,1.1)];[q.box(a,0,3.06,.10,3.2,.16,c) for a in np.linspace(-L/2-.3,L/2+.3,14)]
    if S.snow:[q.box(a,0,3.22,.14,3.2,.1,'#ffffff') for a in np.linspace(-L/2-.3,L/2+.3,14)]
    turn(q,s.V,x,y,z,rot)
# ---------- on the water's edge ----------
def pier(s,x,y0,y1,w=3,z=1.0,c='#c9a574',head=0,hw=9):
    n=int(abs(y1-y0)/.42);dy=(y1-y0)/n
    for i in range(n):s.V.box(x,y0+(i+.5)*dy,z,w,abs(dy)*.88,.12,'#ffffff' if S.snow else ('#d3b182' if i%3 else c))
    if head:[s.V.box(x+a,y1-1.4,z,.38,3.6,.12,'#ffffff' if S.snow else c) for a in np.arange(-hw/2,hw/2,.42)]
    for i in range(int(abs(y1-y0)/3.2)+1):[s.V.cyl(x+q*w/2,y0+(y1-y0)*i/max(1,int(abs(y1-y0)/3.2)),-1.2,.13,z+2.1,'#8a6a48',8) for q in(-1,1)];[s.V.cyl(x+q*w/2,y0+(y1-y0)*i/max(1,int(abs(y1-y0)/3.2)),z+.9,.17,.12,'#ffffff',8) for q in(-1,1)] if S.snow else 0
def sailboat(s,x,y,c='#ffffff',st='#c23a2c',k=1.,rot=0,sail=None,z=0):# asleep at its mooring, or with its sail up
    q=Bag();n=14;V=[]
    for i in range(n+1):
        t=i/n;a=-3.1+6.4*t;b=1.05*math.sin(math.pi*min(1,.18+t*.90))**.8 if t<1 else .02;V+=[(a,-b,1.0+.18*t),(a,-b*.72,.1),(a,b*.72,.1),(a,b,1.0+.18*t)]
    q.add(V,[(i*4+j,(i+1)*4+j,(i+1)*4+j+1,i*4+j+1) for i in range(n) for j in range(3)],c);q.add(V,[(i*4+3,(i+1)*4+3,(i+1)*4,i*4) for i in range(n)],'#e9d8b4' if not S.snow else '#ffffff');q.add([(p[0],p[1]*1.012,p[2]-(.20 if j%4 in(0,3) else -.50)) for j,p in enumerate(V)],[(i*4,(i+1)*4,(i+1)*4+1,i*4+1) for i in range(n)],st);q.box(.5,0,1.05,1.9,1.1,.5,c);q.box(.5,-.56,1.2,1.4,.03,.2,'#43545c');q.tube((.7,0,1),(.7,0,9.2),.07,.045,'#e8e4da',7);q.tube((.7,0,2.0),(-2.5,0,2.0),.05,.05,'#e8e4da',6)
    for a in((3.2,0,1.2),(-3.0,0,1.05)):q.tube((.7,0,9.1),a,.015,.015,'#8a949a',3)
    if sail:q.add([(.62,-.02,2.2),(-2.45,-.16,2.15),(-1.5,-.34,4.6),(-.3,-.24,7.2),(.62,-.02,9.0)],[(0,1,2,3,4)],sail);q.add([(.8,.02,8.4),(3.1,0,1.35),(1.0,-.22,1.9)],[(0,1,2)],sail)
    else:q.tube((.6,0,2.16),(-2.4,0,2.16),.17,.12,st,8)
    turn(q,s.V,x,y,z,rot,k)
def canoe(s,x,y,z,c,rot=0,k=1.):
    q=Bag();n=14;V=[]
    for i in range(n+1):t=i/n;a=-2.5+5*t;b=.44*math.sin(math.pi*t)**.6;h=.42+.30*(2*t-1)**4;V+=[(a,-b,h),(a,-b*.6,.03+.18*(2*t-1)**6),(a,b*.6,.03+.18*(2*t-1)**6),(a,b,h)]
    q.add(V,[(i*4+j,(i+1)*4+j,(i+1)*4+j+1,i*4+j+1) for i in range(n) for j in range(3)],c);[q.box(a,0,.34,.16,.72,.04,'#c9a574') for a in(-1.2,0,1.2)];turn(q,s.V,x,y,z,rot,k)
def lights_on(s,P_,q,n=14,sag=.9):# a string of bulbs from post to post
    for i in range(n+1):t=i/n;s.BU.ball(P_[0]+(q[0]-P_[0])*t,P_[1]+(q[1]-P_[1])*t,P_[2]+(q[2]-P_[2])*t-sag*math.sin(t*math.pi),.13,'#ffffff',6,4)
def town(d,u0,u1,hs,seed,pal=('#d9b98f','#c97a5c','#e6d6b8','#b9c2c0','#d8a988','#efe6d2'),wd=(14,24),gap=1.5):# the city's ordinary blocks, further off
    r=random.Random(seed);s=Site();x=X(u0,d)
    while x<X(u1,d):
        w=r.uniform(*wd);h=r.uniform(*hs);c=r.choice(pal);k=r.choice('BPTB');bx(getattr(s,k),x+w/2,0,0,w,12,h,c,0,r.choice(((3.2,3.4,.46,.56),(2.4,3.3,.72,.56),(3.6,3.6,.44,.6))),r.random()*90,rf('#a39c91'));s.V.box(x+w/2,0,h,w+.6,12.6,.6,'#fbf4e6');t=r.random()
        if t<.3:hip(s,x+w/2,0,h+.5,w,12,r.uniform(3,5),r.choice(('#6b7680','#7d5b4c')))
        elif t<.6:bx(s.P,x+w*.5,1,h+.4,w*.4,6,2.6,c);s.V.box(x+w*.5,1,h+3,w*.44,6.6,.3,rf('#fbf4e6'))
        x+=w+r.uniform(.2,gap)
    g=S.gf(X((u0+u1)/2,d),d);s.put(0,d,g-1.2);return s

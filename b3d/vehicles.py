# Cars and a bus that drive past, each from the side, seen from a little above, in the same six lights as the places. usage: vehicles.py outdir
import sys;sys.argv=['x']+sys.argv[1:];OUTD=sys.argv[1]
src=open('/home/claude/b3d/fronts.py').read().split("\nif __name__=='__main__':\n    import json")[0];exec(src)
def bus(s,x,y,z,c,c2,rot=0):# a city bus: a long body with rounded corners, dark glass all round, light inside, no badge
    b=Bag();d=Bag();g=Bag();L_,W_,H=12.0,2.52,3.05;n=6;r=.28
    P=[]
    for (sx,sy) in((-1,-1),(1,-1),(1,1),(-1,1)):
        for i in range(n+1):a=math.atan2(sy,sx)+(-math.pi/4+i*math.pi/2/n);P.append((sx*(L_/2-r)+math.cos(a)*r,sy*(W_/2-r)+math.sin(a)*r))
    m=len(P)
    def ring(z0,z1,k0,k1,col,bag):bag.add([(p[0]*k0,p[1]*k0,z0) for p in P]+[(p[0]*k1,p[1]*k1,z1) for p in P],[(i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m)],col)
    ring(.32,.62,.985,1,'#22272a',b);ring(.62,1.02,1,1,c2,b);ring(1.02,1.24,1,1,c,b);ring(1.24,2.40,.997,.992,'#26323a',b);ring(2.40,2.86,1,.985,c,b);ring(2.86,3.02,.985,.93,c,b);b.add([(p[0]*.93,p[1]*.93,3.02) for p in P],[tuple(range(m))],'#e9ecec');b.box(-2.2,0,3.0,3.6,1.7,.26,'#dfe3e3');b.box(2.8,0,3.0,1.6,1.4,.16,'#dfe3e3')
    for q in(-1,1):
        doors=(4.55,-.1) if q<0 else ()
        for i in range(8):
            u=-5.1+i*1.36
            if any(abs(u-k)<.72 for k in doors):continue
            g.add([(u-.58,q*(W_/2+.012),1.32),(u+.58,q*(W_/2+.012),1.32),(u+.58,q*(W_/2+.008),2.32),(u-.58,q*(W_/2+.008),2.32)],[(0,1,2,3)],'#ffffff')
        for k in doors:
            for e in(-.31,.31):g.add([(k+e-.27,q*(W_/2+.014),.55),(k+e+.27,q*(W_/2+.014),.55),(k+e+.27,q*(W_/2+.010),2.34),(k+e-.27,q*(W_/2+.010),2.34)],[(0,1,2,3)],'#ffffff')
        for wx in(-3.4,3.5):
            A=np.linspace(0,6.283,33);O=lambda r_,o:[(wx+r_*math.cos(t),q*o,.48+r_*math.sin(t)) for t in A]
            for r0,r1,o,cc in((0,.60,W_/2+.015,'#15181a'),(.30,.48,W_/2+.03,'#1f2326'),(0,.31,W_/2+.04,'#b9bfc4'),(0,.10,W_/2+.05,'#80888d')):P0,P1=O(r0,o),O(r1,o);d.add(P0+P1,[(i,i+1,33+i+1,33+i) for i in range(32)],cc)
    d.box(L_/2-.02,0,.72,.10,1.7,.14,'#f4f1e6');d.box(-L_/2+.02,0,.78,.10,1.9,.12,'#b8261f');d.box(L_/2-.05,0,2.48,.12,1.5,.26,'#20282c')
    for bag,mt in((b,s.SM),(d,s.V)):turn(bag,mt,x,y,z,rot)
    q=Bag();turn(g,q,x,y,z,rot);tag('car');o=q.obj('busglass',lit('busglass','#ffe9c0',1.0,'#2a3942'));o.lightgroup='lamp'
S.q='summer';S.sc=1;S.late=[];S.street=False;V_=[('#c9ced2',0),('#2f5f8a',0),('#a8322a',0),('#2f3a3f',0),('#e9e6dd',0),('#5f7f6a',0),('bus',1)]
CW,CH=300,120
def one(i,rot):
    start('summer',1.,6.6,55.,pu=750,f=1500.);b=Bag();b.add([(-60,30,-.001),(60,30,-.001),(60,90,-.001),(-60,90,-.001)],[(0,1,2,3)],'#8a8a88');o=b.obj('floor',S.M['V']);o.is_shadow_catcher=False;o.visible_camera=False
    s=Site('car');c,k=V_[i]
    if k:bus(s,0,55.,0,'#f2f1ea','#1f7f86',rot)
    else:car(s,0,55.,0,c,rot)
    s.put();r=bpy.context.scene.render;SC_=30/(1500/55.)*1.0;r.resolution_x=int(1500*SC_);r.resolution_y=int(990*SC_)
    # 30 points to the metre: the cell is ten or fourteen metres wide
    w=(14. if k else 5.6)*30;h=4.2*30 if k else 1.9*30+14;u=750*SC_;v=(S.yh+S.h*1500/55.)*SC_;X0,X1=u-w/2,u+w/2;Y0,Y1=v-h+10,v+10;r.use_border=True;r.use_crop_to_border=True;r.border_min_x=X0/r.resolution_x;r.border_max_x=X1/r.resolution_x;r.border_max_y=1-Y0/r.resolution_y;r.border_min_y=1-Y1/r.resolution_y;p=f'{OUTD}/v{i}_{0 if rot==0 else 1}.exr';finish(p,64);return p
F=[]
for i in range(len(V_)):
    for rot in(0,math.pi):F.append(one(i,rot))

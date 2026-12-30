# New fronts for nine of the ten places (design study; the app is not touched). The scenes themselves come from spots.py; here the lake in front is taken away and the real ground is laid.
import re,sys
SRC=open('/home/claude/b3d/spots.py').read().split("if __name__=='__main__':")[0]
def cut(a,b,n=1):
    global SRC
    assert SRC.count(a)==n,(SRC.count(a),a[:90]);SRC=SRC.replace(a,b)
import spotkit
spotkit.WL=620;spotkit.FH=990
exec(open('/home/claude/b3d/fronts_edits.py').read())
exec(SRC)
import spotkit as K
from mathutils import noise as NZ
WET=False;APP=True;POS={}
_tag=K.tag;ALIAS=dict(oakn='tree',flowern='flower',maple='tree');K.tag=lambda n:_tag(ALIAS.get(n,n))
def pos(k,x,y,z,r=0):POS.setdefault(k,[]).append([round(S.pu+x*S.f/y,1),round(S.yh-(z-S.h)*S.f/y-144,1),round(r*S.f/y,2)])# where a thing stands in the app's picture
def wetten(m,dark=.56):# after rain: darker, with a skin of water that is smooth in the puddles
    nt=m.node_tree;N=nt.nodes;L=nt.links;b=[n for n in N if n.type=='BSDF_PRINCIPLED'][0];l=b.inputs['Base Color'].links
    if l:h=N.new('ShaderNodeHueSaturation');h.inputs['Value'].default_value=dark;src=l[0].from_socket;L.new(src,h.inputs['Color']);L.new(h.outputs[0],b.inputs['Base Color'])
    geo=N.new('ShaderNodeNewGeometry');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.42;n.inputs['Detail'].default_value=3;L.new(geo.outputs['Position'],n.inputs['Vector']);r=N.new('ShaderNodeMapRange');L.new(n.outputs[0],r.inputs['Value']);[setattr(r.inputs[k],'default_value',v) for k,v in(('From Min',.44),('From Max',.56),('To Min',.34),('To Max',.03))];L.new(r.outputs[0],b.inputs['Roughness']);b.inputs['Specular IOR Level'].default_value=.55;b.inputs['Coat Weight'].default_value=.5;b.inputs['Coat Roughness'].default_value=.05
def ground(fn,d0,y1=900,c=None,rows=230,cols=170,paint=None):# land that comes all the way to our feet
    S.gf=fn;G=Bag();ys=list(np.geomspace(d0,y1,rows));a=X(-160,1);b=X(1660,1);V=[(( a+(b-a)*t)*y,y,fn((a+(b-a)*t)*y,y)) for y in ys for t in np.linspace(0,1,cols)];n=cols
    G.add(V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(rows-1) for i in range(n-1)],c or GC[S.q]);tag('lawn');G.obj('land',S.M['GR'],True)
def near(d):S.sh0=S.sh;S.sh=d
def strip(x0,x1,y0,y1,c,z=None,lift=.02,mat='V',n=24,m=2,t=None):# a flat sheet that follows the ground
    if S.snow and mat in('PB','PV'):c='#dccbc4' if mat=='PB' else '#e8eef4'
    b=Bag();xs=np.linspace(x0,x1,m);ys=np.linspace(y0,y1,n);V=[(x,y,(S.gf(x,y) if z is None else z)+lift) for y in ys for x in xs];b.add(V,[(j*m+i,j*m+i+1,(j+1)*m+i+1,(j+1)*m+i) for j in range(n-1) for i in range(m-1)],c,[[(xs[i],ys[j]),(xs[i+1],ys[j]),(xs[i+1],ys[j+1]),(xs[i],ys[j+1])] for j in range(n-1) for i in range(m-1)]);tag(t or ('street' if S.street else 'plaza' if mat in('PB','PV') else 'road'));return b.obj('strip',S.M[mat] if isinstance(mat,str) else mat)
def street_mat(name,base,rough=.82,scale=1.,wet=False,joint=None):# asphalt or poured concrete: grain, stains, saw cuts; after rain a skin of water with real puddles
    m,N,L,b,M=nodes(name);geo=N.new('ShaderNodeNewGeometry');uv=N.new('ShaderNodeUVMap');uv.uv_map='m'
    def ns(sc,det=4):n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc*scale;n.inputs['Detail'].default_value=det;L.new(geo.outputs['Position'],n.inputs['Vector']);return n.outputs[0]
    def rng(x,a0,a1,b0,b1):r=N.new('ShaderNodeMapRange');L.new(x,r.inputs['Value']);[setattr(r.inputs[k],'default_value',q) for k,q in(('From Min',a0),('From Max',a1),('To Min',b0),('To Max',b1))];return r.outputs[0]
    v=M('MULTIPLY',M('MULTIPLY',rng(ns(.18),.3,.7,.90,1.08),rng(ns(1.6),.3,.7,.95,1.05)),rng(ns(34,2),.3,.7,.90,1.09));col=N.new('ShaderNodeRGB');col.outputs[0].default_value=lin(base);c=col.outputs[0]
    if joint:
        br=N.new('ShaderNodeTexBrick');br.offset=0;br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=joint[0];br.inputs['Row Height'].default_value=joint[1];br.inputs['Mortar Size'].default_value=joint[2];br.inputs['Mortar Smooth'].default_value=.2;br.inputs['Color1'].default_value=(.96,)*3+(1,);br.inputs['Color2'].default_value=(1.04,)*3+(1,);br.inputs['Mortar'].default_value=(.62,)*3+(1,);L.new(uv.outputs[0],br.inputs['Vector']);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L.new(c,mx.inputs[6]);L.new(br.outputs['Color'],mx.inputs[7]);c=mx.outputs[2]
    if wet:v=M('MULTIPLY',v,.52)
    h=N.new('ShaderNodeHueSaturation');L.new(c,h.inputs['Color']);L.new(v,h.inputs['Value']);L.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Specular IOR Level'].default_value=.5 if wet else .25
    if wet:p=rng(ns(.32,3),.46,.56,0,1);L.new(M('SUBTRACT',.30,M('MULTIPLY',p,.28)),b.inputs['Roughness']);b.inputs['Coat Weight'].default_value=.55;b.inputs['Coat Roughness'].default_value=.05
    else:b.inputs['Roughness'].default_value=rough
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.10 if wet else .22;bp.inputs['Distance'].default_value=.03;L.new(ns(30,3),bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);MATS[name]=m;S.M[name]=m;return m
def water_mat(name,deep,tint='#ffffff',mirror=.72,ripple=.05,scale=.9,rough=.02):# still water: dark below, a mirror above, a breath of wind
    m,N,L,b,M=nodes(name);nt=m.node_tree;geo=N.new('ShaderNodeNewGeometry');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.45,1.5,1);L.new(geo.outputs['Position'],mp.inputs['Vector']);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=3;L.new(mp.outputs[0],n.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=ripple;bp.inputs['Distance'].default_value=.2;L.new(n.outputs[0],bp.inputs['Height'])
    d=N.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=lin(deep);g=N.new('ShaderNodeBsdfGlossy');g.inputs[0].default_value=lin(tint);g.inputs['Roughness'].default_value=rough;L.new(bp.outputs[0],g.inputs['Normal']);lw=N.new('ShaderNodeLayerWeight');lw.inputs['Blend'].default_value=.5;L.new(bp.outputs[0],lw.inputs['Normal']);mr=N.new('ShaderNodeMapRange');L.new(lw.outputs['Facing'],mr.inputs['Value']);mr.inputs['From Min'].default_value=.4;mr.inputs['From Max'].default_value=.95;mr.inputs['To Min'].default_value=mirror*.55;mr.inputs['To Max'].default_value=mirror;x=N.new('ShaderNodeMixShader');L.new(mr.outputs[0],x.inputs[0]);L.new(d.outputs[0],x.inputs[1]);L.new(g.outputs[0],x.inputs[2]);L.new(x.outputs[0],N['Material Output'].inputs[0]);MATS[name]=m;S.M[name]=m;return m
def sheet(pts,z,mat,name='pond'):b=Bag();b.add([(x,y,z) for x,y in pts],[tuple(range(len(pts)))],'#406070');tag(name if name in TAGS else 'pond');return b.obj(name,S.M[mat])
def cobbles(pts,z,r0=.16,r1=.36,seed=1,cols=('#d9d4ca','#c4bcae','#b7aa9c','#e4e0d8','#a89f94','#cbb7a6'),rows=2):# rounded stones along a waterline
    r=random.Random(seed);s=Site('shore');n=len(pts)
    for i in range(n):
        a=np.array(pts[i]);b=np.array(pts[(i+1)%n]);L_=np.hypot(*(b-a));t=0
        if L_<1e-6 or L_>12:continue
        nx,ny=(b-a)[1]/L_,-(b-a)[0]/L_
        while t<L_:
            for q in range(rows):
                k=r.uniform(r0,r1);o=(q-.3)*r1*1.3+r.uniform(-.06,.06);p=a+(b-a)*t/L_;s.SM.ball(p[0]+nx*o,p[1]+ny*o,z+.03+q*.07,k*.62,r.choice(cols),9,6,.62)
                if S.snow:s.V.ball(p[0]+nx*o,p[1]+ny*o,z+.07+q*.07+k*.2,k*.56,'#ffffff',8,5,.5)
            t+=r.uniform(r0,r1)*1.15
    s.put()
def ladder(xc,w,y0,y1,c='#f1efe8',n=7,z=.035):# a crosswalk of long white bars, its bars running away from us
    for i in range(n):x=xc-w/2+(i+.5)*w/n;strip(x-w/n*.29,x+w/n*.29,y0,y1,c,lift=z)
def cafe(s,x,y,z,c,rot=0,k=1.,us=None):# a small round table, two chairs, an umbrella
    s.MT.cyl(x,y,z,.03,.72,'#3a3f42',7);s.V.lathe(x,y,z+.72,[(.42*k,0),(.42*k,.03),(.01,.035)],18,'#e9e2d2' if not S.snow else '#ffffff');s.MT.lathe(x,y,z,[(.24,0),(.2,.04),(.03,.06)],12,'#3a3f42')
    for q in(0,2.2,4.1):a=q+rot;u,v=x+math.cos(a)*.78,y+math.sin(a)*.78;s.V.box(u,v,z+.42,.38,.38,.04,'#b8452f' if q else '#3c5a66',a);s.V.box(u+math.cos(a)*.18,v+math.sin(a)*.18,z+.46,.05,.38,.42,'#b8452f' if q else '#3c5a66',a);[s.MT.cyl(u+e*.15,v+f*.15,z,.015,.42,'#3a3f42',5) for e in(-1,1) for f in(-1,1)]
    if c and not S.bare:s.MT.cyl(x,y,z+.7,.025,1.65,'#f3efe6',7);umbrella(us or s,x,y,z,c,1.05)
def bowl(s,x,y,z,k=1.,c='#6d6a63',n=9,seed=1,cols=None):# a round concrete planter that spills over
    r=random.Random(seed);s.SM.lathe(x,y,z,[(.50*k,0),(.60*k,.12*k),(.80*k,.62*k),(.82*k,.72*k),(.70*k,.72*k),(.1,.62*k)],26,c)
    for i in range(n):
        a=r.random()*6.283;d=r.random()**.5*.55*k;plant('flower' if not S.bare else 'reed',x+math.cos(a)*d,y+math.sin(a)*d,r.uniform(.55,.85)*k,z+.62*k,i=None if cols is None else r.choice(cols))
    if not S.bare:[plant('grass',x+math.cos(a)*.6*k,y+math.sin(a)*.6*k,.42*k,z+.62*k) for a in np.linspace(0,6.2,9)]
def signal(s,x,y,z,h=3.6,rot=0):# a traffic light on its post
    s.MT.cyl(x,y,z,.16,.5,'#1c2022',10);s.MT.cyl(x,y,z,.07,h,'#1c2022',9);bx(s.V,x,y-.12,z+h-.95,.36,.26,1.0,'#15181a')
    [pos('sig',x,y-.36,z+h-.78+i*.31,.105) for i in range(3)]
    for i,c in enumerate(('#24483a','#4a3e22','#4a2320') if APP else ('#35e08a','#5a4a22','#5a2420')):s.SM.lathe(x,y-.26,z+h-.80+i*.31,[(.11,0),(.12,.02),(.01,.03)],14,c);s.BU.ball(x,y-.25,z+h-.78,.10,'#ffffff',10,7) if False else s.V.ball(x,y-.25,z+h-.78+i*.31,.105,c,10,7,1)
def posts(s,pts,z,c='#22282a',h=.78):# low iron posts with a chain
    for i,(x,y) in enumerate(pts):
        s.MT.cyl(x,y,z,.035,h,c,7)
        if i:
            a=pts[i-1];n=8
            for j in range(n):t,u=j/n,(j+1)/n;f=lambda t:(a[0]+(x-a[0])*t,a[1]+(y-a[1])*t,z+h-.08-.16*math.sin(math.pi*t));s.MT.tube(f(t),f(u),.012,.012,c,4)
def car(s,x,y,z,c,rot=0,k=1.):# a parked car with rounded sides, no badge
    body=Bag();dark=Bag();gl=Bag();n=40
    def sp(P,m=4):# a smooth line through these points
        P=[np.array(p,float) for p in P];Q=[]
        for i in range(len(P)-1):
            p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
            for t in np.linspace(0,1,m,endpoint=False):Q.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
        return Q+[P[-1]]
    top=sp([(-2.22,.36),(-2.26,.58),(-2.18,.80),(-1.90,.89),(-1.40,.92),(-.5,.93),(.6,.93),(1.10,.92),(1.70,.84),(2.08,.72),(2.22,.54),(2.20,.36)],5)
    def loft(b,prof,lay,col,z0=None):
        m=len(prof);V=[]
        for (w,inx,dz) in lay:V+=[((a*(1-inx)),w,max(.26,h-dz)) for a,h in prof]
        b.add(V,[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(len(lay)-1) for j in range(m-1)],col)
    L1=[(-.86,.030,.10),(-.90,.012,.05),(-.87,.004,.015),(-.74,0,0),(0,0,-.012),(.74,0,0),(.87,.004,.015),(.90,.012,.05),(.86,.030,.10)];loft(body,top,L1,c)
    m=len(top)
    for q in(-1,1):# the flanks, with a crease and round wheel openings
        prev=[(a*.97,q*.86,max(.26,h-.10)) for a,h in top];rows_=[(.905,.66),(.90,.48),(.87,.30)];V=prev[:]
        for w,zz in rows_:V+=[(a*.985,q*w,min(zz,max(.26,h-.10))) for a,h in top]
        body.add(V,[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(3) for j in range(m-1)],c)
        for wx in(-1.36,1.38):
            A=np.linspace(0,2*math.pi,29);O=lambda r,o:[(wx+r*math.cos(t),q*o,.33+r*math.sin(t)) for t in A]
            for r0,r1,o,cc in((0,.40,.908,'#16181a'),(.20,.33,.925,'#1f2224'),(0,.205,.935,'#c3c8cc'),(0,.06,.945,'#8a9196')):
                P0,P1=O(r0,o),O(r1,o);(dark if cc!='#c3c8cc' else dark).add(P0+P1,[(i,i+1,29+i+1,29+i) for i in range(28)],cc)
            for t in np.linspace(0,6.283,6)[:-1]:dark.tube((wx+.05*math.cos(t),q*.945,.33+.05*math.sin(t)),(wx+.19*math.cos(t),q*.945,.33+.19*math.sin(t)),.022,.016,'#8f979c',4)
    dark.box(0,0,.20,3.9,1.60,.18,'#1b1d1f')
    cab=sp([(-1.62,.90),(-1.10,1.22),(-.72,1.40),(-.10,1.46),(.42,1.42),(.80,1.26),(1.26,.90)],6);mc=len(cab)
    W=lambda h:.80-.24*(h-.90)/.56
    gl.add([(a,q*W(h),h) for q in(-1,1) for a,h in cab],[(j,j+1,mc+j+1,mc+j) for j in range(mc-1)],'#31434d')
    for q in(-1,1):
        gl.add([(a,q*W(h),h) for a,h in cab]+[(a,q*W(.90),.90) for a,h in cab],[(j,j+1,mc+j+1,mc+j) for j in range(mc-1)],'#2c3c46')
        for a0,a1 in((-.14,-.08),(-1.12,-1.02)):h=float(np.interp((a0+a1)/2,[p[0] for p in cab],[p[1] for p in cab]));body.add([(a0,q*(W(.9)+.012),.90),(a1,q*(W(.9)+.012),.90),(a1,q*(W(h)+.012),h),(a0,q*(W(h)+.012),h)],[(0,1,2,3)],c)
        rl=[p for p in cab if p[1]>1.20];body.add([(a,q*(W(h)+.014),h-.07) for a,h in rl]+[(a,q*(W(h)-.02),h+.02) for a,h in rl],[(j,j+1,len(rl)+j+1,len(rl)+j) for j in range(len(rl)-1)],c)
        body.box(.86,q*.92,.92,.16,.16,.11,c)
    rl=[p for p in cab if p[1]>1.27];body.add([(a,w*W(h)*.99,h+.025-.03*w*w) for w in(-1,-.6,0,.6,1) for a,h in rl],[(i*len(rl)+j,i*len(rl)+j+1,(i+1)*len(rl)+j+1,(i+1)*len(rl)+j) for i in range(4) for j in range(len(rl)-1)],c if not S.snow else '#ffffff')
    for q in(-1,1):dark.box(2.14,q*.62,.58,.10,.34,.12,'#f3f1e8');dark.box(-2.21,q*.64,.62,.08,.32,.14,'#b8261f')
    if S.snow:body.add([(a*.97,w*.80,h+.035) for w in(-1,0,1) for a,h in top if h>.80],[(i*mm+j,i*mm+j+1,(i+1)*mm+j+1,(i+1)*mm+j) for mm in(len([1 for a,h in top if h>.80]),) for i in range(2) for j in range(mm-1)],'#ffffff')
    turn(body,s.SM,x,y,z,rot,k);turn(dark,s.V,x,y,z,rot,k);turn(gl,s.SM,x,y,z,rot,k)
OPEN=False
exec(open('/home/claude/b3d/fronts_scenes.py').read())
exec(open('/home/claude/b3d/finer.py').read())
exec(open('/home/claude/b3d/remade.py').read())
exec(open('/home/claude/b3d/bascom3.py').read())
if __name__=='__main__':
    import json
    name,season,spp,scale,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),sys.argv[5];WET='wet' in sys.argv;OPEN='open' in sys.argv;APP='design' not in sys.argv;S.q=season;S.sc=scale;S.late=[];S.street=name=='state';start(season,scale,*FIRST.get(name,(9,80)));FRONT[name]();r=bpy.context.scene.render;r.use_border=True;r.use_crop_to_border=True
    if APP or name in('terrace','skyline','hill'):rows=500 if name in('terrace','skyline','hill') else 846;r.border_min_x=0;r.border_max_x=1;r.border_min_y=1-(144+rows)/990;r.border_max_y=1-144/990
    else:a,b=CROP[name];r.border_min_x=a/1500;r.border_max_x=b/1500;r.border_min_y=0;r.border_max_y=1
    json.dump(POS,open(out[:-4]+'.json','w'));bpy.context.scene.view_layers[0].use_pass_z=True;finish(out,spp)

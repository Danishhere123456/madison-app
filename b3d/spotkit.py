import sys
# The ten places: materials with real surfaces, planting, people, lights. Units are metres; every landmark is built round its own middle, front towards -Y.
from kit import *
import kit
FW,FH,WL=1500,500,476   # picture units: width, height, row of the waterline
class G_:pass
S=G_()
def start(season,scale,h=9.,sh=80.,pu=750,f=1500.):
    S.q=season;S.snow=season=='snow';S.bare=season in('snow','winter');S.R=random.Random(11);random.seed(11);MATS.clear();s=reset();S.f=f;S.h=h;S.sh=sh;S.pu=pu;S.yh=WL-h*f/sh
    for g in('sky','left','right','high','back','lamp'):s.view_layers[0].lightgroups.add(name=g)
    s.view_layers[0].cycles.denoising_store_passes=True;s.view_layers[0].use_pass_object_index=True;S.ob=0;S.walks=[]
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o;o.location=(0,0,h);o.rotation_euler=(math.pi/2,0,0);c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*f/FW;c.clip_end=9000;c.shift_x=(FW/2-pu)/FW;c.shift_y=(S.yh-FH/2)/FW
    s.render.resolution_x=int(FW*scale);s.render.resolution_y=int(FH*scale);s.render.resolution_percentage=100;s.cycles.sample_clamp_indirect=4;s.cycles.transparent_max_bounces=12
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;nt=w.node_tree;nt.nodes.clear();O=nt.nodes.new('ShaderNodeOutputWorld');b=nt.nodes.new('ShaderNodeBackground');t=nt.nodes.new('ShaderNodeTexCoord');x=nt.nodes.new('ShaderNodeSeparateXYZ');m=nt.nodes.new('ShaderNodeMapRange')
    for k,v in(('From Min',-.15),('From Max',.6),('To Min',.5),('To Max',1.1)):m.inputs[k].default_value=v
    nt.links.new(t.outputs['Generated'],x.inputs[0]);nt.links.new(x.outputs['Z'],m.inputs['Value']);nt.links.new(m.outputs[0],b.inputs['Strength']);nt.links.new(b.outputs[0],O.inputs[0]);w.lightgroup='sky'
    # five suns, one for each side the light can come from; the phone mixes them by where the sun really is
    for n,az,el,st,ang in(('left',-68,17,3.2,2.2),('right',68,17,3.2,2.2),('high',30,46,3.2,2),('back',172,24,3.2,3)):
        l=bpy.data.lights.new(n,'SUN');l.energy=st;l.angle=math.radians(ang);ob=bpy.data.objects.new(n,l);link(ob);a,e=math.radians(az),math.radians(el);d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)));ob.rotation_euler=d.to_track_quat('Z','Y').to_euler();ob.lightgroup=n
    make_mats();S.gf=lambda x,y:.8
# ---- every object carries the number of what it is, so that a tap in the widget can tell
import kit as _k
TAGS=['','lawn','shore','path','tree','fir','willow','bloom','bush','flower','reed','lamp','bench','hills','pond','town','capitol','bascom','lincoln','southhall','northhall','science','hillstairs','banner','terrace','stateoffice','hotel','cornerblock','shops','orpheum','bays','street','mmoca','overture','capitoltheater','paras','busstop','bike','planter','stonebridge','shelter','thai','plaza','deanhouse','redbridge','pergola','urn','arch','stadium','gun','observatory','carillon','redgym','boat','chadbourne','boathouse','hedge','road','car','signal','umbrella','lily','lake','gazebo','bamboo','bulbs']
S.ob=0;_l=_k.link
def link(o):o.pass_index=S.ob;return _l(o)
_k.link=link
def tag(n):S.ob=TAGS.index(n)
X=lambda u,d:(u-S.pu)*d/S.f            # world x of a picture column at distance d
rf=lambda c:'#ffffff' if S.snow else c  # roofs and ledges carry the snow
def row(z,d):return S.yh-(z-S.h)*S.f/d
# ---------- surfaces ----------
def nodes(name):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links;b=N['Principled BSDF']
    def M(op,a,c=None,clamp=False):
        q=N.new('ShaderNodeMath');q.operation=op;q.use_clamp=clamp
        for i,v in enumerate([a,c]):
            if v is None:continue
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:L.new(v,q.inputs[i])
        return q.outputs[0]
    return m,N,L,b,M
def wall(name,lit=.5,kind='plain',glass='#4f6b7c',frame='#f6f1e4',rough=.86):
    # a wall that knows its own metres: courses of brick or stone; sash windows with a lintel, a sill, a frame, bars, a reveal in shadow, blinds here and there, and some of them lit at night
    m,N,L,b,M=nodes(name);col=N.new('ShaderNodeVertexColor');col.layer_name='col';w=N.new('ShaderNodeVertexColor');w.layer_name='win';uv=N.new('ShaderNodeUVMap');uv.uv_map='m';sx=N.new('ShaderNodeSeparateXYZ');L.new(uv.outputs[0],sx.inputs[0]);sw=N.new('ShaderNodeSeparateColor');L.new(w.outputs[0],sw.inputs[0]);sd=N.new('ShaderNodeAttribute');sd.attribute_name='seed';u,v=sx.outputs[0],sx.outputs[1];pu,pv,fu,fv=sw.outputs[0],sw.outputs[1],sw.outputs[2],w.outputs[1]
    A=lambda a,c:M('ADD',a,c);T=lambda a,c:M('MULTIPLY',a,c);D=lambda a,c:M('SUBTRACT',a,c);LT=lambda a,c:M('LESS_THAN',a,c);GT=lambda a,c:M('GREATER_THAN',a,c);AB=lambda a:M('ABSOLUTE',a)
    def mixc(f,x,y):
        q=N.new('ShaderNodeMix');q.data_type='RGBA'
        for i,k in((0,f),(6,x),(7,y)):
            if isinstance(k,str):q.inputs[i].default_value=lin(k)
            elif isinstance(k,(int,float)):q.inputs[i].default_value=k
            else:L.new(k,q.inputs[i])
        return q.outputs[2]
    def val(c,k):h=N.new('ShaderNodeHueSaturation');L.new(c,h.inputs['Color']);(L.new(k,h.inputs['Value']) if not isinstance(k,(int,float)) else setattr(h.inputs['Value'],'default_value',k));return h.outputs[0]
    def rng(x,a0,a1,b0,b1):r=N.new('ShaderNodeMapRange');L.new(x,r.inputs['Value']);[setattr(r.inputs[k],'default_value',q) for k,q in(('From Min',a0),('From Max',a1),('To Min',b0),('To Max',b1))];return r.outputs[0]
    au=M('DIVIDE',u,M('MAXIMUM',pu,.01));av=M('DIVIDE',v,M('MAXIMUM',pv,.01));cu,cv=M('FLOOR',au),M('FLOOR',av);su=T(D(D(au,cu),.5),pu);sv=T(D(D(av,cv),.5),pv);du=AB(su);dv=AB(sv);hu=T(T(fu,pu),.5);hv=T(T(fv,pv),.5);has=GT(pu,.05)
    inn=T(T(LT(du,hu),LT(dv,hv)),has);fw=.11;gl=T(T(LT(du,D(hu,fw)),LT(dv,D(hv,fw))),has)
    lint=T(T(T(LT(du,A(hu,.26)),GT(sv,hv)),LT(sv,A(hv,.34))),has);sill=T(T(T(LT(du,A(hu,.24)),LT(sv,T(hv,-1))),GT(sv,A(T(hv,-1),-.22))),has);under=T(T(T(LT(du,A(hu,.24)),LT(sv,A(T(hv,-1),-.22))),GT(sv,A(T(hv,-1),-.36))),has)
    bar=M('MAXIMUM',LT(du,.045),LT(AB(D(sv,T(hv,.04))),.06));fine=M('MAXIMUM',LT(AB(D(du,T(hu,.5))),.022),LT(AB(D(dv,T(hv,.5))),.022));bar=M('MAXIMUM',bar,fine);pane=T(gl,D(1,bar))
    # the masonry
    base=col.outputs[0];bh=None
    if kind!='plain':
        br=N.new('ShaderNodeTexBrick');br.inputs['Scale'].default_value=1;br.offset=.5;W_,H_,mt=dict(brick=(.62,.21,.030),stone=(1.35,.52,.045),ash=(2.6,1.0,.055),clap=(9,.34,.05))[kind];br.inputs['Brick Width'].default_value=W_;br.inputs['Row Height'].default_value=H_;br.inputs['Mortar Size'].default_value=mt;br.inputs['Mortar Smooth'].default_value=.3;d_=dict(brick=(.78,1.18,.74),stone=(.80,1.14,.72),ash=(.92,1.05,.82),clap=(1,1,.82))[kind]
        for i,k in enumerate(('Color1','Color2','Mortar')):br.inputs[k].default_value=(d_[i],)*3+(1,)
        L.new(uv.outputs[0],br.inputs['Vector']);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L.new(base,mx.inputs[6]);L.new(br.outputs['Color'],mx.inputs[7]);base=mx.outputs[2];bh=br.outputs['Fac']
    # weather: blotches, streaks that run down, darker near the ground
    geo=N.new('ShaderNodeNewGeometry')
    for sc,lo,hi,st in((.16,.90,1.07,(1,1,1)),(1.1,.93,1.05,(1,1,.10))):
        mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=st;L.new(geo.outputs['Position'],mp.inputs['Vector']);nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=sc;nz.inputs['Detail'].default_value=4;L.new(mp.outputs[0],nz.inputs['Vector']);base=val(base,rng(nz.outputs[0],.3,.7,lo,hi))
    pale=mixc(.45,base,'#efe6d2');base=mixc(lint,base,pale);base=mixc(sill,base,val(pale,1.06));base=mixc(under,base,val(base,.72))
    a=mixc(inn,base,frame)
    wn=N.new('ShaderNodeTexWhiteNoise');wn.noise_dimensions='4D';cb=N.new('ShaderNodeCombineXYZ');L.new(cu,cb.inputs[0]);L.new(cv,cb.inputs[1]);L.new(sd.outputs['Fac'],cb.inputs[2]);L.new(cb.outputs[0],wn.inputs['Vector']);L.new(sd.outputs['Fac'],wn.inputs['W']);sc=N.new('ShaderNodeSeparateColor');L.new(wn.outputs['Color'],sc.inputs[0])
    up=M('DIVIDE',sv,M('MAXIMUM',hv,.01))# -1 at the sill, 1 at the top
    g=N.new('ShaderNodeRGB');g.outputs[0].default_value=lin(glass);g=val(g.outputs[0],T(rng(sc.outputs[0],0,1,.62,1.35),rng(up,-1,1,.74,1.42)));slope=LT(AB(D(A(up,M('DIVIDE',su,M('MAXIMUM',hu,.01))),D(T(sc.outputs[2],1.6),.5))),.20);g=val(g,A(1,T(slope,.34)))
    blind=T(LT(sc.outputs[1],.34),GT(up,D(1,T(sc.outputs[2],1.5))));g=mixc(T(blind,.72),g,'#e8dfca');shade=M('MAXIMUM',GT(sv,D(hv,.30)),LT(su,A(T(hu,-1),.22)));g=val(g,D(1,T(shade,.38)));c=mixc(pane,a,g);L.new(c,b.inputs['Base Color'])
    L.new(rng(T(pane,D(1,blind)),0,1,rough,.10),b.inputs['Roughness']);b.inputs['Specular IOR Level'].default_value=.4
    on=T(pane,LT(wn.outputs['Value'],lit));L.new(mixc(sc.outputs[1],'#ffb95a','#ffe2ab'),b.inputs['Emission Color']);L.new(T(T(on,A(T(sc.outputs[2],1.1),.55)),T(D(1,T(blind,.35)),rng(up,-1,1,.80,1.15))),b.inputs['Emission Strength'])
    hgt=A(T(D(1,inn),.7),T(M('MAXIMUM',lint,sill),.3))
    if bh is not None:hgt=D(hgt,T(bh,.10))
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.62;bp.inputs['Distance'].default_value=.32;L.new(hgt,bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);MATS[name]=m;return m
def roof(name='roof',step=.40,wd=.55):
    # slates or tiles: every row laid half a tile over the last, each with its own shade and a shadow under its lower edge
    m,N,L,b,M=nodes(name);col=N.new('ShaderNodeVertexColor');col.layer_name='col';geo=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');L.new(geo.outputs['Position'],sp.inputs[0])
    cr=N.new('ShaderNodeVectorMath');cr.operation='CROSS_PRODUCT';L.new(geo.outputs['True Normal'],cr.inputs[0]);cr.inputs[1].default_value=(0,0,1);no=N.new('ShaderNodeVectorMath');no.operation='NORMALIZE';L.new(cr.outputs[0],no.inputs[0]);dt=N.new('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';L.new(no.outputs[0],dt.inputs[0]);L.new(geo.outputs['Position'],dt.inputs[1])
    a=M('DIVIDE',sp.outputs[2],step);row=M('FLOOR',a);fr=M('SUBTRACT',a,row);k=M('ADD',M('DIVIDE',dt.outputs['Value'],wd),M('MULTIPLY',M('MODULO',row,2),.5));ci=M('FLOOR',k);fc=M('SUBTRACT',k,ci);cb=N.new('ShaderNodeCombineXYZ');L.new(row,cb.inputs[0]);L.new(ci,cb.inputs[1]);wn=N.new('ShaderNodeTexWhiteNoise');L.new(cb.outputs[0],wn.inputs['Vector'])
    sh=M('MULTIPLY',M('ADD',.80,M('MULTIPLY',wn.outputs['Value'],.34)),M('ADD',.70,M('MULTIPLY',M('POWER',fr,.35),.36)));sh=M('MULTIPLY',sh,M('SUBTRACT',1,M('MULTIPLY',M('LESS_THAN',fc,.07),.26)))
    h=N.new('ShaderNodeHueSaturation');L.new(col.outputs[0],h.inputs['Color'])
    if S.snow:h.inputs['Value'].default_value=1
    else:L.new(sh,h.inputs['Value'])
    L.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.68;b.inputs['Specular IOR Level'].default_value=.28
    if not S.snow:bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.4;bp.inputs['Distance'].default_value=.12;L.new(sh,bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    MATS[name]=m;return m
def pave(name,W_,H_,mt,d_):# walks of slabs or of brick, laid along the path
    m,N,L,b,M=nodes(name);col=N.new('ShaderNodeVertexColor');col.layer_name='col';uv=N.new('ShaderNodeUVMap');uv.uv_map='m';br=N.new('ShaderNodeTexBrick');br.inputs['Scale'].default_value=1;br.offset=.5;br.inputs['Brick Width'].default_value=W_;br.inputs['Row Height'].default_value=H_;br.inputs['Mortar Size'].default_value=mt;br.inputs['Mortar Smooth'].default_value=.2
    for i,k in enumerate(('Color1','Color2','Mortar')):br.inputs[k].default_value=(d_[i],)*3+(1,)
    L.new(uv.outputs[0],br.inputs['Vector']);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.35 if S.snow else 1;L.new(col.outputs[0],mx.inputs[6]);L.new(br.outputs['Color'],mx.inputs[7]);c=mx.outputs[2];geo=N.new('ShaderNodeNewGeometry');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.3;n.inputs['Detail'].default_value=5;L.new(geo.outputs['Position'],n.inputs['Vector']);r=N.new('ShaderNodeMapRange');L.new(n.outputs[0],r.inputs['Value']);r.inputs['From Min'].default_value=.3;r.inputs['From Max'].default_value=.7;r.inputs['To Min'].default_value=.93;r.inputs['To Max'].default_value=1.05;h=N.new('ShaderNodeHueSaturation');L.new(r.outputs[0],h.inputs['Value']);L.new(c,h.inputs['Color']);L.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.88;b.inputs['Specular IOR Level'].default_value=.15;MATS[name]=m;return m
def ground_mat():
    m,N,L,b,M=nodes('ground');col=N.new('ShaderNodeVertexColor');col.layer_name='col';c=col.outputs[0];geo=N.new('ShaderNodeNewGeometry')
    for sc,lo,hi in((.05,.84,1.14),(.5,.90,1.10),(5,.88,1.10),(26,.86,1.10)):
        n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=3;L.new(geo.outputs['Position'],n.inputs['Vector']);r=N.new('ShaderNodeMapRange');L.new(n.outputs[0],r.inputs['Value']);r.inputs['From Min'].default_value=.3;r.inputs['From Max'].default_value=.7;r.inputs['To Min'].default_value=lo if not S.snow else .975;r.inputs['To Max'].default_value=hi if not S.snow else 1;h=N.new('ShaderNodeHueSaturation');L.new(r.outputs[0],h.inputs['Value']);L.new(c,h.inputs['Color']);c=h.outputs[0]
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.4 if S.snow else 9;n.inputs['Detail'].default_value=4;L.new(geo.outputs['Position'],n.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35 if S.snow else .5;bp.inputs['Distance'].default_value=.25;L.new(n.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    L.new(c,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Specular IOR Level'].default_value=.06;MATS['ground']=m;return m
def leafy():
    m,N,L,b,M=nodes('leaf');a=N.new('ShaderNodeVertexColor');a.layer_name='col';oi=N.new('ShaderNodeObjectInfo');r=N.new('ShaderNodeMapRange');L.new(oi.outputs['Random'],r.inputs['Value']);r.inputs['To Min'].default_value=.86;r.inputs['To Max'].default_value=1.12;h=N.new('ShaderNodeHueSaturation');L.new(a.outputs[0],h.inputs['Color']);L.new(r.outputs[0],h.inputs['Value']);L.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;b.inputs['Specular IOR Level'].default_value=.18
    t=N.new('ShaderNodeBsdfTranslucent');L.new(h.outputs[0],t.inputs[0]);mx=N.new('ShaderNodeMixShader');mx.inputs[0].default_value=.38;O=N['Material Output'];L.new(b.outputs[0],mx.inputs[1]);L.new(t.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],O.inputs[0]);MATS['leaf']=m;return m
def make_mats():
    S.M=dict(P=wall('plain',.5),B=wall('brick',.5,'brick'),T=wall('stone',.5,'stone'),A=wall('ash',.45,'ash'),C=wall('clap',.6,'clap'),R=roof(),RT=roof('tiles',.15,.17),V=solid('vcol'),SM=solid('smooth',.7,.22,.05,.07),L=leafy(),GR=ground_mat(),PV=pave('slabs',1.5*S.sh/60,1.2*S.sh/60,.035*S.sh/60,(.95,1.04,.80)),PB=pave('bricks',.62*S.sh/60,.26*S.sh/60,.025*S.sh/60,(.82,1.16,.78)),GO=mat('gold','#f0b429',.32,.6),BU=mat('bulb','#ffffff',.5,.2,0,'#ffd591',26),GL=glow('panes','#5b95b2','#ffcf88',1.1),MT=solid('metal',.32,.6,.08,.05))
def solid(name,rough=.85,spec=.2,amp=.13,grain=.10):
    m,N,L,b,M=nodes(name);a=N.new('ShaderNodeVertexColor');a.layer_name='col';geo=N.new('ShaderNodeNewGeometry');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=5;L.new(geo.outputs['Position'],n.inputs['Vector']);v=M('ADD',M('ADD',1-amp/2-grain/2,M('MULTIPLY',geo.outputs['Random Per Island'],amp)),M('MULTIPLY',n.outputs[0],grain));h=N.new('ShaderNodeHueSaturation');L.new(a.outputs[0],h.inputs['Color']);L.new(v,h.inputs['Value']);L.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=spec;MATS[name]=m;return m
def glow(name,c,e,s):# window glass: each pane mirrors the sky a little differently, and at night not every one is lit alike
    m,N,L,b,M=nodes(name);a=N.new('ShaderNodeVertexColor');a.layer_name='col';geo=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');L.new(geo.outputs['Position'],sp.inputs[0]);r=geo.outputs['Random Per Island'];w=N.new('ShaderNodeTexWave');w.wave_type='BANDS';w.bands_direction='DIAGONAL';w.inputs['Scale'].default_value=.16;w.inputs['Distortion'].default_value=2.2;w.inputs['Detail'].default_value=1;L.new(geo.outputs['Position'],w.inputs['Vector']);k=N.new('ShaderNodeMapRange');L.new(w.outputs[1],k.inputs['Value']);k.inputs['From Min'].default_value=.55;k.inputs['From Max'].default_value=.80;k.inputs['To Max'].default_value=1
    h=N.new('ShaderNodeHueSaturation');L.new(a.outputs[0],h.inputs['Color']);L.new(M('ADD',.72,M('MULTIPLY',r,.42)),h.inputs['Value']);q=N.new('ShaderNodeMix');q.data_type='RGBA';L.new(M('MULTIPLY',k.outputs[0],.42),q.inputs[0]);L.new(h.outputs[0],q.inputs[6]);q.inputs[7].default_value=lin('#dcecf2');L.new(q.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.10;b.inputs['Emission Color'].default_value=lin(e);L.new(M('MULTIPLY',s,M('ADD',.35,M('MULTIPLY',r,.95))),b.inputs['Emission Strength']);MATS[name]=m;return m
# ---------- a landmark: solids sorted by surface, set down as one ----------
class Site:
    def __init__(s,name=None):s.name=name or sys._getframe(1).f_code.co_name;s.b={k:Bag() for k in('P','B','T','A','C','R','RT','V','SM','GO','BU','GL','MT','L','FL')};s.p=[];s.b['GL'].site=s
    def __getattr__(s,k):return s.b[k]
    def lamp(s,x,y,z,e,c='#ffd9a0',r=.8):s.p.append((x,y,z,e,c,r))
    def put(s,x=0,y=0,z=0,rot=0,k=1.,name=None):
        n_=name or s.name;S.ob=TAGS.index(n_) if n_ in TAGS else 0;c,q=math.cos(rot),math.sin(rot);out=[]
        for n,b in s.b.items():
            if not b.f:continue
            o=b.obj(n,S.M['V' if n=='FL' else n],n in('SM','GO','MT','BU'));o.location=(x,y,z);o.rotation_euler=(0,0,rot);o.scale=(k,k,k);out.append(o);o.pass_index=TAGS.index('banner') if n=='FL' else S.ob
            if n in'PBTACGL' or n in('BU','GL'):o.lightgroup='lamp'
            if n in('SM','MT','GO'):
                try:o.data.set_sharp_from_angle(angle=math.radians(38))
                except Exception:pass
        for a,b_,h,e,cl,r in s.p:pt(x+(a*c-b_*q)*k,y+(a*q+b_*c)*k,z+h*k,e*k*k,cl,r)
        return out
def pt(x,y,z,e,c='#ffcf8a',r=.6):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin(c)[:3];l.shadow_soft_size=r;o=link(bpy.data.objects.new('p',l));o.location=(x,y,z);o.lightgroup='lamp'
NW=(.001,1,0,0)
def bx(b,x,y,z,w,d,h,c,rot=0,win=NW,seed=0,top=None):b.box(x,y,z,w,d,h,c,rot,top or c,win,seed)   # with metres on every wall
lum=lambda c:sum(int(c.lstrip('#')[i:i+2],16)*k for i,k in((0,.30),(2,.59),(4,.11)))/255
def archp(b,x,y,z,w,h,c,rot=0,n=12,flat=False):# a pane with a round head in a wall that faces -Y
    q,s=math.cos(rot),math.sin(rot);P=lambda a,k:(x+a*q,y+a*s,z+k);top=[P(w/2*math.cos(t),h+(0 if flat else w/2*math.sin(t))) for t in np.linspace(0,math.pi,n)];b.add([P(-w/2,0),P(w/2,0)]+top,[tuple(range(n+2))],c)
    t=getattr(b,'site',None)
    if t is None or w<.45:return
    door=lum(c)<.42;O=lambda p,o:(p[0]+o*s,p[1]-o*q,p[2]);fr='#3a2a20' if door else '#f3ebd9';k=max(.030,min(.09,w*.035));B=lambda p,r_,m=1:t.V.tube(O(p,.05),O(r_,.05),k*m,k*m,fr,4)
    ring=[P(w/2,0)]+top+[P(-w/2,0)]
    for i in range(len(ring)-1):B(ring[i],ring[i+1],1.25)
    B(P(-w/2,0),P(w/2,0),1.5);hh=h+(0 if flat else w/2);zt=lambda a:h+(0 if flat else math.sqrt(max(0,(w/2)**2-a*a)))
    if door:
        n2=max(3,int(w/.42))
        for i in range(1,n2):a=-w/2+w*i/n2;B(P(a,.05),P(a,zt(a)*.98),.45)
        for z_ in(.32,.62):B(P(-w*.47,h*z_),P(w*.47,h*z_),.8)
        if w>1.2:B(P(0,0),P(0,zt(0)),1.0);t.GO.ball(*O(P(.16,1.0),.12),.06,'#d9a441',6,5);t.GO.ball(*O(P(-.16,1.0),.12),.06,'#d9a441',6,5)
    else:
        m=max(1,int(w/.95+.5))
        for i in range(1,m*2):a=-w/2+w*i/(m*2);B(P(a,0),P(a,zt(a)),1.0 if i%2==0 or m==1 else .42)
        for i in range(1,4):z_=h*i/4 if flat else h*i/3.;B(P(-w/2,min(h,z_)),P(w/2,min(h,z_)),1.0 if i==2 and flat or i==3 and not flat else .42)
def archring(b,x,y,z,w,h,t,d,c,rot=0,n=14):# the raised surround of such an arch
    q,s=math.cos(rot),math.sin(rot);P=lambda a,o,k:(x+a*q+o*s,y+a*s-o*q,z+k);V=[];pts=[(-1,0,0)]+[(math.cos(a),h,math.sin(a)) for a in np.linspace(math.pi,0,n)]+[(1,0,0)]
    for i,(a,zi,k) in enumerate(pts):
        for r in(w/2,w/2+t):
            for o in(0,d):V.append(P(a*r,o,zi+k*r))
    F=[]
    for i in range(len(pts)-1):a=i*4;e=a+4;F+=[(a+1,a+3,e+3,e+1),(a+2,e+2,e+3,a+3),(a,a+1,e+1,e)]
    b.add(V,F,c)
def cren(b,x,y,z,w,d,c,n,k=1.35,h=1.8):
    [bx(b,x+q*(w/2-k/2),y-d/2+k*.4,z,k,k*.8,h,c) for q in np.linspace(-1,1,n)];m=max(2,int(n*d/w+.5));[bx(b,x+sx*(w/2-k*.4),y+q*(d/2-k/2),z,k*.8,k,h,c) for q in np.linspace(-1,1,m) for sx in(-1,1)]
def dentil(b,x,y,z,w,d,c,step=1.1,h=.5):[b.box(x-w/2+(i+.5)*w/int(w/step),y-d/2-.18,z,step*.5,.4,h,c) for i in range(int(w/step))]
def flag(s,x,y,z,h,c='#c5231f',w=4.2,wave=.5,second=None):
    s.MT.tube((x,y,z),(x,y,z+h),.13,.07,'#f4f4f4',7);s.GO.ball(x,y,z+h+.15,.24,'#f0bb35',8,6);n=10;V=[];hh=w*.58
    for i in range(n+1):
        a=i/n
        for k in(0,1):V.append((x+.12+a*w,y+math.sin(a*6.2+x)*wave*a,z+h-.2-k*hh-a*.35+math.sin(a*5)*.12))
    s.V.add(V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],c)
    if second:s.V.add([(p[0],p[1]-.03,p[2]-(hh*.33 if i%2==0 else -hh*.33)) for i,p in enumerate(V)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],second)
def lampost(s,x,y,z,h=4.6,c='#2f3c3a',e=900,globe=1):
    s.MT.lathe(x,y,z,[(.34,0),(.30,.3),(.14,.55),(.09,1),(.07,h-.5),(.16,h-.4),(.18,h-.2),(.05,h-.1)],10,c);s.BU.ball(x,y,z+h+.2,.34*globe,'#ffffff',12,8);s.MT.lathe(x,y,z+h+.5*globe,[(.28*globe,0),(.1,.18),(.02,.36)],10,c)
    if S.snow:s.V.ball(x,y,z+h+.72*globe,.2,'#ffffff',8,5,.6)
    if e:s.lamp(x,y-.7,z+h+.1,e,'#ffc983',.5)
def bench(s,x,y,z,rot=0,c='#8a5a3a'):
    q=Bag();[q.box(0,-.25+i*.17,.45,1.9,.13,.05,c) for i in range(3)];[q.box(0,.26,.62+i*.2,1.9,.05,.14,c) for i in range(3)];[q.box(a,0,0,.08,.6,.45,'#2f3a3a') for a in(-.8,.8)]
    if S.snow:q.box(0,-.08,.5,1.9,.5,.12,'#ffffff')
    turn(q,s.V,x,y,z,rot)
def turn(q,b,x,y,z,rot=0,k=1):# pour one bag into another, turned
    c,n=math.cos(rot),math.sin(rot);b.v+=[(x+(a*c-e*n)*k,y+(a*n+e*c)*k,z+h*k) for a,e,h in q.v];b.f+=[[i+b.n for i in f] for f in q.f];b.c+=q.c;b.uv+=q.uv;b.w+=q.w;b.n+=q.n
COAT=['#d8442f','#f0a92e','#2f8f6b','#2f7fb8','#f4f0e6','#6f57b0','#e27aa0','#31404f']
def folk(s,x,y,z,rnd=None,k=1.,rot=0):
    r=rnd or S.R;q=Bag();co=r.choice(COAT);sk=r.choice(['#e0ad86','#8d5a3b','#f0c8a4','#c58c62']);ha=r.choice(['#4a3226','#20181a','#c79a5b','#6b4630']);le=r.choice(['#33415a','#4a4038','#2c2c34','#7a6a55'])
    for a in(-.13,.13):q.tube((a,0,0),(a*.9,a*.8*r.choice((-1,1)),.85),.10,.12,le,7)
    q.lathe(0,0,.78,[(.24,0),(.27,.25),(.25,.55),(.14,.72)],10,co);[q.tube((a*.24,0,1.4),(a*.36,-.08-.1*r.random(),.88),.075,.06,co,6) for a in(-1,1)];q.ball(0,0,1.72,.155,sk,10,7,1.15);q.ball(0,.03,1.77,.17,ha if not S.bare else r.choice(COAT),10,6,.95);turn(q,s.V,x,y,z,rot or r.uniform(-.8,.8),k)
def bike(s,x,y,z,c='#d8442f',rot=0):
    q=Bag()
    for a in(-.52,.52):
        for i in range(14):t,u=i*.4488,(i+1)*.4488;q.tube((a+.33*math.cos(t),0,.34+.33*math.sin(t)),(a+.33*math.cos(u),0,.34+.33*math.sin(u)),.028,.028,'#26292c',4)
    for A,B in(((-.52,.34),(-.1,.34)),((-.1,.34),(.36,.82)),((-.52,.34),(-.18,.80)),((-.18,.80),(.36,.82)),((-.1,.34),(-.2,.92)),((.52,.34),(.34,.98)),((.34,.98),(.22,1.02))):q.tube((A[0],0,A[1]),(B[0],0,B[1]),.03,.03,c,5)
    q.box(-.2,0,.92,.24,.12,.06,'#26292c');turn(q,s.V,x,y,z,rot)
# ---------- land ----------
GC=dict(spring='#8cc25e',summer='#74b350',fall='#a2b256',winter='#a3b06c',snow='#f7fafe');HILL=dict(spring=('#7fb27c','#a4c9a0','#bcd7cb'),summer=('#69a26c','#8fbd92','#b0d0c8'),fall=('#c98750','#d9a877','#dcc3ab'),winter=('#8f9f88','#a9b8a6','#c0cdcc'),snow=('#c9d6e4','#dbe5ef','#eaf0f7'))
def land(fn,y1=700,xw=None,c=None,shore='wall',wallc=('#c9bfae','#bdb3a3','#d3cab9'),skip=None,top=None):
    S.gf=fn;G=Bag();sh=S.sh;ys=[sh-.02*sh]+list(np.geomspace(sh,sh*1.6,46))+list(np.geomspace(sh*1.62,y1,40));a=X(-120,1);b=X(FW+120,1);n=150;V=[];C=[]
    for y in ys:
        for t in np.linspace(0,1,n):x=(a+(b-a)*t)*y;V.append((x,y,fn(x,y) if y>=sh*1.004 else -.8))
    G.add(V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(ys)-1) for i in range(n-1)],c or GC[S.q]);tag('lawn');G.obj('land',S.M['GR'],True)
    x0,x1=X(-60,sh),X(FW+60,sh);s=Site();r=random.Random(3)
    if shore=='wall':
        k=min(1.15,max(.40,sh/72));t=top if top is not None else fn(0,sh*1.02);bw=2.2*k;hh=.46*k;n=int((x1-x0)/bw);m=max(2,int((t+.12)/hh+.5));hh=(t+.02)/m
        for i in range(n):
            x=x0+(i+.5)*bw
            for j in range(-1,m):s.V.box(x+(j%2)*bw/2,sh*.998-j*.02*k,j*hh,bw*.985,.9*k,hh*.96,r.choice(wallc))
        s.V.box((x0+x1)/2,sh*.998,t-.02,x1-x0,1.2*k,.15*k+.03,'#ffffff' if S.snow else '#e9e0cf')
    elif shore=='rocks':
        x=x0
        while x<x1:
            if skip and skip(x):x+=.5;continue
            for j in range(3):w=r.uniform(.35,1.05)*sh/80;s.V.ball(x+r.uniform(-.5,.5),sh*1.0-1.0*sh/80+j*.8*sh/80+r.uniform(-.2,.2),-.05+j*.28*sh/80,w,r.choice(('#a8a095','#8f887e','#bdb5a8','#9a9084')),8,6,.62,.32,r)
            if S.snow and r.random()<.8:s.V.ball(x,sh*1.0+.3,.62*sh/80,r.uniform(.5,1.0)*sh/80,'#ffffff',8,5,.42,.2,r)
            x+=r.uniform(.6,1.1)*sh/80
    s.put(name='shore');return s
def hills(d=1500,k=1.,tree=True,rows=((1,38,0,5.2,1),(1.5,66,1,.4,0),(2.2,112,2,2.1,0))):
    for dd,hh,ci,ph,tr in rows:
        D=d*dd;h=Bag();a,b=X(-80,D),X(FW+80,D);q=np.linspace(a,b,700);n=len(q);w=D/1500;top=[S.h+k*w*hh*(.40+.26*math.sin(x/w*.0029+ph)+.14*math.sin(x/w*.0071+ph*2)+.03*math.sin(x/w*.031))+(w*(abs(math.sin(x/w*.13+ph))*3.4+abs(math.sin(x/w*.071))*2.6+abs(math.sin(x/w*.31+1))*1.6) if tr else 0) for x in q];h.add([(x,D,-5) for x in q]+[(x,D+hh*2,z) for x,z in zip(q,top)],[(i,i+1,n+i+1,n+i) for i in range(n-1)],HILL[S.q][ci]);tag('hills');h.obj('hill',S.M['V'],True)
def path(pts,w,c='#e6d8bd',lift=.05,n=60,kind='PV',kerb=True):# a walk through these points, lying on the ground
    S.nl=getattr(S,'nl',0)+1;lift+=.006*(S.nl%12);P=[np.array(p,float) for p in pts];Q=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for t in np.linspace(0,1,max(4,n//len(P)),endpoint=False):Q.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    Q.append(P[-1]);b=Bag();V=[];m=6;S.walks=getattr(S,'walks',[]);S.walks.append((np.array([q[:2] for q in Q]),w));l=np.concatenate([[0],np.cumsum([np.hypot(*(Q[i+1]-Q[i])) for i in range(len(Q)-1)])])
    for i,q in enumerate(Q):
        d=Q[min(i+1,len(Q)-1)]-Q[max(0,i-1)];d=d/max(1e-6,np.hypot(*d));nx,ny=-d[1],d[0]
        for k in np.linspace(-.5,.5,m):x,y=q[0]+nx*w*k,q[1]+ny*w*k;V.append((x,y,S.gf(x,y)+lift))
    b.add(V,[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(len(Q)-1) for j in range(m-1)],'#e3eaf2' if S.snow else c,[[(l[i],j*w/(m-1)),(l[i],(j+1)*w/(m-1)),(l[i+1],(j+1)*w/(m-1)),(l[i+1],j*w/(m-1))] for i in range(len(Q)-1) for j in range(m-1)]);tag('path');b.obj('path',S.M[kind],True)
    if kerb:
        k=Bag();t=.0022*S.sh;[k.tube(tuple(V[i*m+e])[:2]+(V[i*m+e][2]+t*.2,),tuple(V[(i+1)*m+e])[:2]+(V[(i+1)*m+e][2]+t*.2,),t,t,'#f3f6fa' if S.snow else '#d2c6b0',4) for i in range(len(Q)-1) for e in(0,m-1)];k.obj('kerb',S.M['V'])
def onwalk(x,d,m=.4):
    for Q,w in getattr(S,'walks',[]):
        if np.min((Q[:,0]-x)**2+(Q[:,1]-d)**2)<(w/2+m)**2:return True
    return False
def turf(ok=None,d1=2.0,dens=1.,seed=5):# real blades over the near lawn, with clover in spring and fallen leaves in autumn
    if S.q=='snow':return
    rr=random.Random(seed);S.T['turf']=[];g=GC[S.q]
    for i in range(5):
        b=Bag();cols=[g,g]+dict(spring=['#a6d876','#7cb552'],summer=['#8cc862','#5f9f42'],fall=['#b9bf66','#8c9c48'],winter=['#b7b67c','#8d9a5c'])[S.q]
        for k in range(210):
            x,y=rr.uniform(-.6,.6),rr.uniform(-.6,.6);a=rr.random()*6.283;h=rr.uniform(.045,.115);w=.010;l=rr.uniform(-.05,.05);dx,dy=math.cos(a)*w,math.sin(a)*w;b.add([(x-dx,y-dy,-.02),(x+dx,y+dy,-.02),(x+l,y+rr.uniform(-.05,.05),h)],[(0,1,2)],rr.choice(cols))
        if S.q in('fall','spring','summer'):
            for k in range(dict(fall=9,spring=5,summer=2)[S.q]):
                x,y=rr.uniform(-.6,.6),rr.uniform(-.6,.6);a=rr.random()*6.283;r=.034 if S.q=='fall' else .017;z=.10 if S.q!='fall' else .06;c=rr.choice(dict(fall=['#e0762c','#c9452a','#e8b23a','#b8602c'],spring=['#ffe14d','#ffffff','#ffe14d'],summer=['#ffffff','#ffe88a'])[S.q]);b.add([(x+math.cos(a+q*1.57)*r*(1 if q%2 else .62),y+math.sin(a+q*1.57)*r*(1 if q%2 else .62),z+(q%2)*.02) for q in range(4)],[(0,1,2,3)],c)
        o=b.obj(f'turf{i}',S.M['L']);bpy.context.scene.collection.objects.unlink(o);S.T['turf'].append(o.data)
    tag('lawn');d=S.sh*1.012
    while d<S.sh*d1:
        t=d*.024;u=-20
        while u<1520:
            x=X(u+rr.uniform(-9,9),d);y=d+rr.uniform(-.4,.4)*t;u+=36/dens
            f=(d/S.sh-1)/(d1-1)
            if rr.random()<max(0,f-.35)*1.5 or (ok and not ok(x,y)) or onwalk(x,y,t*.35):continue
            o=link(bpy.data.objects.new('t',S.T['turf'][rr.randrange(5)]));o.location=(x,y,S.gf(x,y));o.scale=(t,t,t*rr.uniform(.8,1.25)*(1-.5*f));o.rotation_euler=(0,0,rr.random()*6.283)
        d+=t*.8/dens
def plaza(x0,x1,y0,y1,c,kind='PV',lift=.03,n=40):# a paved square
    b=Bag();ys=np.linspace(y0,y1,n);V=[(x,y,S.gf(x,y)+lift) for y in ys for x in(x0,x1)];b.add(V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],'#e6ecf3' if S.snow else c,[[(x0,ys[i]),(x1,ys[i]),(x1,ys[i+1]),(x0,ys[i+1])] for i in range(n-1)]);tag('plaza');b.obj('plaza',S.M[kind])
def stairs(b,x,y,z,w,n,run,rise,c='#d9d0bd',c2='#beb39e',rail='#23282a',mt=None,cheek='#d8cfbd'):# a flight that climbs away from us, with cheek walls and iron rails
    for i in range(n):b.box(x,y+run*(i+.5)+run*(n-i)*.5,z,w,run*(n-i+1),rise*(i+1),c if i%2 else c2);b.box(x,y+run*i+.02,z+rise*(i+1)-.03,w,.10,.05,'#ffffff' if S.snow else '#efe8d8')
    H=rise*n;L=run*n
    for q in(-1,1):b.add([(x+q*(w/2+o),yy,zz) for o in(0,.42) for yy,zz in((y-.5,z),(y-.5,z+.55),(y+L+.4,z+H+.55),(y+L+.4,z))],[(0,1,2,3),(4,5,6,7),(1,2,6,5),(0,1,5,4)],'#eef2f7' if S.snow else cheek)
    if mt is not None:
        for q in((-1,1) if w<5 else(-1,0,1)):
            u=x+q*(w/2-.12);mt.tube((u,y-.6,z+1.0),(u,y,z+1.05),.045,.045,rail,6);mt.tube((u,y,z+1.05),(u,y+L,z+H+1.0),.045,.045,rail,6);mt.tube((u,y+L,z+H+1.0),(u,y+L+.6,z+H+.98),.045,.045,rail,6);[mt.cyl(u,y+L*k,z+H*k,.035,1.02,rail,6) for k in(0,.33,.66,1)]
# ---------- planting ----------
LEAF=dict(spring=['#9fce63','#b4db7c','#86c058'],summer=['#5fae4c','#74bd58','#4c9a44','#86c766'],fall=['#ee9131','#d9552f','#f4b93c','#c43f2c','#e8773a','#b7b84f'],winter=[],snow=[])
def leaves(name,clumps,n,size,cols,seed,trunk=None,droop=0):
    r=np.random.default_rng(seed);V=[];C=[]
    top=max(c[2]+c[3] for c in clumps);bot=min(c[2]-c[3] for c in clumps)
    for cx,cy,cz,cr in clumps:
        m=int(n*cr*cr);d=r.normal(size=(m,3));d/=np.linalg.norm(d,axis=1)[:,None];rad=cr*(1-.30*r.random(m)**2)[:,None];P=np.array([cx,cy,cz])+d*rad*np.array([1,1,.86]);t=r.normal(size=(m,3))*.55+d*.0;nrm=d+r.normal(size=(m,3))*.45;nrm/=np.linalg.norm(nrm,axis=1)[:,None];a=np.cross(nrm,r.normal(size=(m,3)));a/=np.linalg.norm(a,axis=1)[:,None]+1e-9;b=np.cross(nrm,a);s=size*(.65+.7*r.random(m))[:,None]
        q=np.stack([P-a*s,P-b*s*.55,P+a*s,P+b*s*.55],1);V.append(q.reshape(-1,3));base=np.array([lin(c)[:3] for c in cols])[r.integers(0,len(cols),m)];k=(.72+.42*((P[:,2]-bot)/(top-bot)))*(.86+.28*r.random(m));C.append(np.clip(base*k[:,None],0,1))
    V=np.concatenate(V);C=np.concatenate(C);me=bpy.data.meshes.new(name);F=np.arange(len(V)).reshape(-1,4);me.from_pydata(V.tolist(),[],F.tolist());a=me.color_attributes.new('col','FLOAT_COLOR','CORNER');a.data.foreach_set('color',np.repeat(np.hstack([C,np.ones((len(C),1))]),4,axis=0).astype(np.float32).ravel());me.materials.append(S.M['L']);o=[me]
    if trunk:
        t=trunk.obj(name+'t',S.M['V'],True);bpy.context.scene.collection.objects.unlink(t);o.append(t.data)
    return o
def branches(b,seed,col,h=1.,spread=.42,depth=3,w=.045,start=.28,snow=False):
    r=random.Random(seed);tips=[]
    def br(p,a,e,l,ww,d):
        q=p+Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))*l;b.tube(p,q,ww,ww*.72,col,6 if d>1 else 4)
        if snow and ww>.006:b.tube(p+Vector((0,0,ww*.75)),q+Vector((0,0,ww*.55)),ww*.8,ww*.55,'#ffffff',4)
        if d>0:
            k=3 if d>1 else 3
            for i in range(k):br(q,a+(i-(k-1)/2)*r.uniform(.8,1.5)*(2.1 if d==depth else 1)+r.uniform(-.3,.3),min(1.5,max(.05,e-spread*r.uniform(.2,1.1)+(.22 if i==1 else 0))),l*r.uniform(.60,.84),ww*.62,d-1)
        else:tips.append(q)
    br(Vector((0,0,-.05)),r.random()*6,1.52,h*start,w,depth);return tips
def make_trees():
    q=S.q;S.T={};r=random.Random(5)
    def oak(i,cols,wide=1.):
        t=Bag();tips=branches(t,i,'#6b5647',1,.42,2,.034,.34);cl=[(0,0,.74,.30)]+[(p.x*1.0*wide,p.y*wide,min(.92,p.z),r.uniform(.17,.25)) for p in tips];return leaves(f'oak{i}',cl,6200,.0195,cols,i,t)
    def bare(i):
        t=Bag();branches(t,i,'#6f5d50',1,.40,5 if not S.snow else 4,.030,.30,S.snow);o=t.obj(f'bare{i}',S.M['V'],True);bpy.context.scene.collection.objects.unlink(o);return[o.data]
    if S.bare:S.T['oak']=[bare(i) for i in range(5)];S.T['bloom']=S.T['oak']
    else:
        L=LEAF[q];S.T['oak']=[oak(i,[L[i%len(L)],L[(i+1)%len(L)] if q!='fall' else L[i%len(L)],L[i%len(L)]],1+.15*(i%2)) for i in range(6)];S.T['bloom']=[oak(20+i,(['#ffc4d8','#ffdbe8','#ffa9c8'] if q=='spring' else ['#6ab257','#83c469'] if q=='summer' else ['#d8493a','#e8664a']),1.15) for i in range(3)]
    def fir(i,h=1.):
        t=Bag();t.tube((0,0,-.05),(0,0,.2),.028,.024,'#5f4a3b',6);rr=np.random.default_rng(i);V=[];C=[];cols=[lin(c)[:3] for c in('#2f6f50','#3c8060','#28614a')]
        for lv in range(15):
            z=.10+lv*.060;R_=.29*(1-lv/15.6)**.9+.012;m=int(26+120*R_/.29)
            a=rr.random(m)*6.283;rad=R_*(.35+.65*rr.random(m)**.6);x,y=np.cos(a)*rad,np.sin(a)*rad;zz=z-rad*.42+rr.random(m)*.03;s=.030+.020*rr.random(m);dx,dy=np.cos(a),np.sin(a)
            for j in range(m):
                p=np.array([x[j],y[j],zz[j]]);o=np.array([dx[j],dy[j],-.35]);sd=np.array([-dy[j],dx[j],0]);V+=[p-o*s[j]*1.2,p-sd*s[j]*.55,p+o*s[j]*1.2,p+sd*s[j]*.55];c=np.array(cols[rr.integers(0,3)])*(.65+.6*rad[j]/max(R_,1e-3)*.8+.1*lv/15);w=S.snow and rr.random()<.62*(rad[j]/R_)**.7;C.append(np.clip(np.array([.93,.96,1.]) if w else c,0,1))
        me=bpy.data.meshes.new('fir');me.from_pydata([v.tolist() for v in V],[],np.arange(len(V)).reshape(-1,4).tolist());a=me.color_attributes.new('col','FLOAT_COLOR','CORNER');a.data.foreach_set('color',np.repeat(np.hstack([np.array(C),np.ones((len(C),1))]),4,axis=0).astype(np.float32).ravel());me.materials.append(S.M['L']);o=t.obj('ft',S.M['V'],True);bpy.context.scene.collection.objects.unlink(o);return[me,o.data]
    S.T['fir']=[fir(i) for i in range(3)]
    def willow(i):
        t=Bag();rr=np.random.default_rng(i+40);tips=branches(t,i+3,'#7a6550',1,.30,3,.045,.30,S.snow);V=[];C=[];cols=dict(spring=['#b9d96a','#cfe58a'],summer=['#8fbf58','#a5cf6a'],fall=['#e6c04a','#d8a93c'],winter=['#c9b27a','#b59c66'],snow=['#c9b98f','#e9edf2'])[S.q];cols=[np.array(lin(c)[:3]) for c in cols]
        for p in tips:
            for k in range(20 if not S.bare else 15):
                a=rr.random()*6.283;d=rr.random()*.17;x0,y0,z0=p.x+math.cos(a)*d,p.y+math.sin(a)*d,min(p.z,.95)+rr.random()*.05;L_=min(z0-.05,.32+.45*rr.random());n=int(L_/.018);sw=rr.random()*.10
                for j in range(n):
                    u=j/n;x=x0+math.cos(a)*sw*math.sin(u*2.2);y=y0+math.sin(a)*sw*math.sin(u*2.2);z=z0-L_*u;s=.013 if not S.bare else .010;w=.42 if not S.bare else .14;e=rr.random()*6.283;q=np.array([math.cos(e),math.sin(e),0]);P=np.array([x,y,z]);V+=[P+[0,0,s*1.25],P-q*s*w,P-[0,0,s*1.25],P+q*s*w];C.append(np.clip(cols[rr.integers(0,2)]*(.70+.45*rr.random()),0,1))
        me=bpy.data.meshes.new('wil');me.from_pydata([np.asarray(v).tolist() for v in V],[],np.arange(len(V)).reshape(-1,4).tolist());a=me.color_attributes.new('col','FLOAT_COLOR','CORNER');a.data.foreach_set('color',np.repeat(np.hstack([np.array(C),np.ones((len(C),1))]),4,axis=0).astype(np.float32).ravel());me.materials.append(S.M['L']);o=t.obj('wt',S.M['V'],True);bpy.context.scene.collection.objects.unlink(o);return[me,o.data]
    S.T['willow']=lambda:S.T.setdefault('_w',[willow(0),willow(1)])
    # low planting: bushes, grasses, flowers
    bc=dict(spring=['#7fb856','#93c968'],summer=['#4f9a48','#66ad55'],fall=['#c9632f','#d98d3a','#8f9a4a'],winter=['#8a7a5f','#6f7f55'],snow=['#eef3f8','#dfe7ef','#7d8a6a'])[q];S.T['bush']=[leaves(f'bush{i}',[(r.uniform(-.25,.25),r.uniform(-.2,.2),.30,r.uniform(.26,.36)) for _ in range(5)],2300,.025,bc,60+i) for i in range(3)]
    hc=dict(spring=['#5f9f4a','#6fae55'],summer=['#3f8743','#4f974d'],fall=['#5c8a43','#6d9549'],winter=['#5a7a4c','#688657'],snow=['#f4f8fc','#dfe8f0','#4f7a50'])[q];S.T['box']=[leaves(f'box{i}',[(0,0,.42,.46)],3600,.0195,hc,70+i) for i in range(2)]
    def tuft(i,cols,h=1.,n=90,lean=.35):
        b=Bag();rr=random.Random(i)
        for k in range(n):
            a=rr.random()*6.283;d=rr.random()*.14;l=h*rr.uniform(.6,1);e=rr.uniform(.05,lean);x,y=math.cos(a)*d,math.sin(a)*d;c=rr.choice(cols);w=.012;p1=(x+math.cos(a)*e*l*.35,y+math.sin(a)*e*l*.35,l*.55);p2=(x+math.cos(a)*e*l,y+math.sin(a)*e*l,l*(1-e*.35));nx,ny=-math.sin(a)*w,math.cos(a)*w;b.add([(x-nx,y-ny,0),(x+nx,y+ny,0),(p1[0]+nx*.8,p1[1]+ny*.8,p1[2]),(p1[0]-nx*.8,p1[1]-ny*.8,p1[2]),p2],[(0,1,2,3),(3,2,4)],c)
        o=b.obj(f'tuft{i}',S.M['L']);bpy.context.scene.collection.objects.unlink(o);return[o.data]
    gc=dict(spring=['#7dbb52','#9bd06a'],summer=['#5fa844','#7dbb52'],fall=['#c9b058','#b3a24d','#d8c070'],winter=['#c2ac74','#b09a66','#d2bf8c'],snow=['#cdb98a','#e8edf2','#b9a878'])[q];S.T['reed']=[tuft(80+i,gc,1.,120,.40) for i in range(3)];S.T['grass']=[tuft(90+i,[GC[q] if q!='snow' else '#e9eff5',gc[0]],1.,46,.7) for i in range(3)]
    def bloom(i,c,stem='#5f9f45',n=16,hh=.5):
        b=Bag();rr=random.Random(i)
        for k in range(n):
            a=rr.random()*6.283;d=rr.random()**.5*.42;x,y,h=math.cos(a)*d,math.sin(a)*d,hh*rr.uniform(.6,1.1);b.tube((x,y,0),(x,y,h),.012,.010,stem,3);b.ball(x,y,h,rr.uniform(.055,.095),c if rr.random()<.75 else '#fff6df',6,4,.75)
        for k in range(26):
            a=rr.random()*6.283;d=rr.random()**.5*.46;x,y=math.cos(a)*d,math.sin(a)*d;z=rr.uniform(.05,hh*.7);e=rr.random()*6.283;w=.06;b.add([(x,y,z-.07),(x+math.cos(e)*w,y+math.sin(e)*w,z),(x,y,z+.09),(x-math.cos(e)*w,y-math.sin(e)*w,z)],[(0,1,2,3)],stem)
        o=b.obj(f'bloom{i}',S.M['L']);bpy.context.scene.collection.objects.unlink(o);return[o.data]
    FL=dict(spring=['#f2456b','#ffd23f','#ffffff','#b06fe0','#ff8fb4'],summer=['#e8452f','#ffb52e','#d65bb0','#ffffff','#7f6be0'],fall=['#d9622b','#e8b030','#a8324a','#f0e0c0'],winter=[],snow=[])[q];S.FL=len(FL);S.T['flower']=[bloom(100+i,c) for i,c in enumerate(FL)]
def plant(k,x,y,h,z=None,i=None,wide=1.,rot=None):
    l=S.T[k];l=l() if callable(l) else l
    if not l:return
    m=l[S.R.randrange(len(l)) if i is None else i%len(l)];a=S.R.random()*6.283 if rot is None else rot;w=h*wide*S.R.uniform(.92,1.1)
    tag(dict(oak='tree',box='hedge',grass='lawn').get(k,k))
    for d in m:o=link(bpy.data.objects.new('p',d));o.location=(x,y,(S.gf(x,y)-.04*h if h>2 else S.gf(x,y)) if z is None else z);o.scale=(w,w,h);o.rotation_euler=(0,0,a)
def sprinkle(k,n,u0,u1,d0,d1,h0,h1,ok=None,seed=1,pw=1.):
    r=random.Random(seed);i=t=0
    while i<n and t<n*12:
        t+=1;d=d0+(d1-d0)*r.random()**pw;x=X(r.uniform(u0,u1),d)
        if ok and not ok(x,d):continue
        plant(k,x,d,r.uniform(h0,h1));i+=1
def finish(path,spp):
    s=bpy.context.scene;s.cycles.samples=spp;s.render.image_settings.media_type='MULTI_LAYER_IMAGE';s.render.image_settings.file_format='OPEN_EXR_MULTILAYER';s.render.image_settings.color_depth='16';s.render.filepath=path;bpy.ops.render.render(write_still=True)

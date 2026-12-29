# Shared modelling kit: metres, camera at the origin side looking down +Y, water level z=0.
import bpy,math,random,os
import numpy as np
from mathutils import Vector,Matrix,noise
SC=2.0;PW,PH=1640,477;F=900.0;CAMH=6.0;HZ=.62*PH
def lin(h,a=1):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)+(a,)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.render.film_transparent=True;s.view_settings.view_transform='Standard';s.cycles.max_bounces=5;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=2;s.cycles.transparent_max_bounces=8;s.cycles.use_adaptive_sampling=False;s.cycles.use_denoising=False;s.render.use_persistent_data=False;return s
def cam(cx=0,w=PW,h=PH,sc=SC,hz=HZ,f=F,ch=CAMH):
    s=bpy.context.scene;c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o;o.location=(0,0,ch);o.rotation_euler=(math.pi/2,0,0);c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*f/w;c.clip_end=5000;c.shift_y=-(h/2-hz)/w*1.0;c.shift_y=(hz-h/2)/w;s.render.resolution_x=int(w*sc);s.render.resolution_y=int(h*sc);s.render.resolution_percentage=100;return o
def border(y0,y1,x0=0,x1=1,h=PH):# in picture units from the top
    r=bpy.context.scene.render;r.use_border=True;r.use_crop_to_border=True;r.border_min_x=x0;r.border_max_x=x1;r.border_max_y=1-y0/h;r.border_min_y=1-y1/h
GROUPS=['sky','day','rise','set','moon','lamp']
def lights():
    s=bpy.context.scene;vl=s.view_layers[0];vl.cycles.denoising_store_passes=True
    for g in GROUPS:vl.lightgroups.add(name=g)
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;nt=w.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputWorld');b=nt.nodes.new('ShaderNodeBackground');t=nt.nodes.new('ShaderNodeTexCoord');x=nt.nodes.new('ShaderNodeSeparateXYZ');m=nt.nodes.new('ShaderNodeMapRange');m.inputs['From Min'].default_value=-.15;m.inputs['From Max'].default_value=.6;m.inputs['To Min'].default_value=.55;m.inputs['To Max'].default_value=1.1;nt.links.new(t.outputs['Generated'],x.inputs[0]);nt.links.new(x.outputs['Z'],m.inputs['Value']);nt.links.new(m.outputs[0],b.inputs['Strength']);b.inputs['Color'].default_value=(1,1,1,1);nt.links.new(b.outputs[0],o.inputs[0]);w.lightgroup='sky'
    def sun(n,az,el,st,ang):# az: 0 = from behind the camera, + = from the right
        l=bpy.data.lights.new(n,'SUN');l.energy=st;l.angle=math.radians(ang);ob=bpy.data.objects.new(n,l);s.collection.objects.link(ob);a,e=math.radians(az),math.radians(el);d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)));ob.rotation_euler=d.to_track_quat('Z','Y').to_euler();ob.lightgroup=n
    sun('day',38,46,3.2,2.5);sun('rise',-72,15,3.2,4);sun('set',74,13,3.2,4);sun('moon',30,42,3.2,5)
def link(o):bpy.context.scene.collection.objects.link(o);return o
MATS={}
def mat(name,color,rough=.85,spec=.2,var=0,emis=None,es=0,bump=0,scale=1):
    if name in MATS:return MATS[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];c=lin(color) if isinstance(color,str) else color;b.inputs['Base Color'].default_value=c;b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=spec
    if var:
        oi=nt.nodes.new('ShaderNodeObjectInfo');h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=c;r=nt.nodes.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=1-var;r.inputs['To Max'].default_value=1+var;nt.links.new(oi.outputs['Random'],r.inputs['Value']);nt.links.new(r.outputs[0],h.inputs['Value']);nt.links.new(h.outputs[0],b.inputs['Base Color'])
    if emis:b.inputs['Emission Color'].default_value=lin(emis);b.inputs['Emission Strength'].default_value=es
    MATS[name]=m;return m
def vcol(name='vcol',rough=.85,spec=.2,trans=0):# colour comes from the mesh itself
    if name in MATS:return MATS[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];a=nt.nodes.new('ShaderNodeVertexColor');a.layer_name='col';nt.links.new(a.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=spec
    if trans:
        o=nt.nodes['Material Output'];t=nt.nodes.new('ShaderNodeBsdfTranslucent');nt.links.new(a.outputs[0],t.inputs[0]);mx=nt.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=trans;nt.links.new(b.outputs[0],mx.inputs[1]);nt.links.new(t.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],o.inputs[0])
    MATS[name]=m;return m
class Bag:# collects many small solids into one mesh with a colour (and window layout) per face
    def __init__(s):s.v=[];s.f=[];s.c=[];s.uv=[];s.w=[];s.n=0
    def add(s,verts,faces,col,uvs=None,win=(0,0,0,0)):
        c=lin(col) if isinstance(col,str) else col
        for i,fa in enumerate(faces):s.f.append([k+s.n for k in fa]);s.c.append(c);s.uv.append(uvs[i] if uvs else [(0,0)]*len(fa));s.w.append(win if uvs else(0,0,0,0))
        s.v+=[tuple(p) for p in verts];s.n+=len(verts)
    def box(s,x,y,z,w,d,h,col,rot=0,top=None,win=None,seed=0):# centre x,y; base z
        c,sn=math.cos(rot),math.sin(rot);P=[(x+a*c-b*sn,y+a*sn+b*c) for a,b in((-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2))];V=[(p[0],p[1],z) for p in P]+[(p[0],p[1],z+h) for p in P];S=[w,d,w,d];F=[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]
        if win:s.add(V,F,col,[[(0,0),(S[i],0),(S[i],h),(0,h)] for i in range(4)],win+(seed,));s.add(V,[(4,5,6,7)],top or col)
        else:s.add(V,F+[(4,5,6,7)],col) if not top else(s.add(V,F,col),s.add(V,[(4,5,6,7)],top))
    def prism(s,x,y,z,w,d,h,col,rot=0,hip=0):# gable or hipped roof, ridge along w
        c,sn=math.cos(rot),math.sin(rot);R=lambda a,b,q:(x+a*c-b*sn,y+a*sn+b*c,z+q);k=w/2-hip;V=[R(-w/2,-d/2,0),R(w/2,-d/2,0),R(w/2,d/2,0),R(-w/2,d/2,0),R(-k,0,h),R(k,0,h)];s.add(V,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],col)
    def lathe(s,x,y,z,prof,n,col,smooth=True,a0=0,a1=2*math.pi):
        V=[];m=len(prof)
        for i in range(n):
            a=a0+(a1-a0)*i/n
            for r,h in prof:V.append((x+math.cos(a)*r,y+math.sin(a)*r,z+h))
        F=[(i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+j+1,i*m+j+1) for i in range(n) for j in range(m-1)];s.add(V,F,col)
    def cyl(s,x,y,z,r,h,col,n=10,r2=None):r2=r if r2 is None else r2;s.lathe(x,y,z,[(r,0),(r2,h),(0.001,h)],n,col)
    def tube(s,p,q,r,r2,col,n=6):
        p,q=Vector(p),Vector(q);d=(q-p);L=d.length
        if L<1e-6:return
        m=d.to_track_quat('Z','Y').to_matrix();V=[];
        for i in range(n):
            a=2*math.pi*i/n;u=Vector((math.cos(a),math.sin(a),0));V.append(p+m@(u*r));V.append(p+m@(u*r2)+d)
        s.add(V,[(2*i,2*((i+1)%n),2*((i+1)%n)+1,2*i+1) for i in range(n)],col)
    def ball(s,x,y,z,r,col,n=8,m=6,sq=1,jit=0,rnd=random):
        V=[];
        for j in range(m+1):
            t=math.pi*j/m
            for i in range(n):
                a=2*math.pi*(i+(j%2)*.5)/n;k=r*(1+(rnd.random()-.5)*jit);V.append((x+math.sin(t)*math.cos(a)*k,y+math.sin(t)*math.sin(a)*k,z+math.cos(t)*k*sq))
        s.add(V,[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(m) for i in range(n)],col)
    def obj(s,name,material,smooth=False,group=None):
        me=bpy.data.meshes.new(name);me.from_pydata(s.v,[],s.f);n=sum(len(f) for f in s.f);ls=np.array([len(f) for f in s.f]);col=np.repeat(np.array(s.c,dtype=np.float32),ls,axis=0);a=me.color_attributes.new('col','FLOAT_COLOR','CORNER');a.data.foreach_set('color',col.ravel());uv=me.uv_layers.new(name='m');uv.data.foreach_set('uv',np.array([p for f in s.uv for p in f],dtype=np.float32).ravel())
        if any(w[0] for w in s.w):
            W=np.array([tuple(w)+(0,)*(5-len(w)) for w in s.w],dtype=np.float32);W=np.repeat(W,ls,axis=0);b=me.color_attributes.new('win','FLOAT_COLOR','CORNER');b.data.foreach_set('color',W[:,:4].ravel());e=me.attributes.new('seed','FLOAT','CORNER');e.data.foreach_set('value',W[:,4])
        me.materials.append(material);
        if smooth:me.shade_smooth()
        me.update();o=link(bpy.data.objects.new(name,me))
        if group:o.lightgroup=group
        return o
def winmat(lit=.45,glass='#5d7684'):# walls with a real window grid; some windows light up at night
    m=bpy.data.materials.new('win');m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links;b=N['Principled BSDF'];n=lambda t,**k:[setattr(q:=N.new(t),a,v) for a,v in k.items()] and q or N.new(t)
    def math_(op,a,c=None,clamp=False):
        q=N.new('ShaderNodeMath');q.operation=op;q.use_clamp=clamp
        for i,v in enumerate([a,c]):
            if v is None:continue
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:L.new(v,q.inputs[i])
        return q.outputs[0]
    col=N.new('ShaderNodeVertexColor');col.layer_name='col';w=N.new('ShaderNodeVertexColor');w.layer_name='win';uv=N.new('ShaderNodeUVMap');uv.uv_map='m';sx=N.new('ShaderNodeSeparateXYZ');L.new(uv.outputs[0],sx.inputs[0]);sw=N.new('ShaderNodeSeparateColor');L.new(w.outputs[0],sw.inputs[0]);sd=N.new('ShaderNodeAttribute');sd.attribute_name='seed';u,v=sx.outputs[0],sx.outputs[1];pu,pv,fu,fv=sw.outputs[0],sw.outputs[1],sw.outputs[2],w.outputs[1]
    au=math_('DIVIDE',u,math_('MAXIMUM',pu,.01));av=math_('DIVIDE',v,math_('MAXIMUM',pv,.01));cu,cv=math_('FLOOR',au),math_('FLOOR',av);inu=math_('LESS_THAN',math_('ABSOLUTE',math_('SUBTRACT',math_('SUBTRACT',au,cu),.5)),math_('MULTIPLY',fu,.5));inv=math_('LESS_THAN',math_('ABSOLUTE',math_('SUBTRACT',math_('SUBTRACT',av,cv),.52)),math_('MULTIPLY',fv,.5));mask=math_('MULTIPLY',math_('MULTIPLY',inu,inv),math_('GREATER_THAN',pu,.05))
    wn=N.new('ShaderNodeTexWhiteNoise');wn.noise_dimensions='4D';cb=N.new('ShaderNodeCombineXYZ');L.new(cu,cb.inputs[0]);L.new(cv,cb.inputs[1]);L.new(sd.outputs['Fac'],cb.inputs[2]);L.new(cb.outputs[0],wn.inputs['Vector']);L.new(sd.outputs['Fac'],wn.inputs['W']);on=math_('MULTIPLY',mask,math_('LESS_THAN',wn.outputs['Value'],lit))
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(mask,mx.inputs[0]);L.new(col.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=lin(glass);L.new(mx.outputs[2],b.inputs['Base Color']);r=N.new('ShaderNodeMapRange');L.new(mask,r.inputs['Value']);r.inputs['To Min'].default_value=.88;r.inputs['To Max'].default_value=.18;L.new(r.outputs[0],b.inputs['Roughness']);b.inputs['Specular IOR Level'].default_value=.35
    ec=N.new('ShaderNodeMix');ec.data_type='RGBA';L.new(wn.outputs['Color'],N.new('ShaderNodeSeparateColor').inputs[0]) if 0 else None;ec.inputs[6].default_value=lin('#ffbe62');ec.inputs[7].default_value=lin('#ffe2ab');sc_=N.new('ShaderNodeSeparateColor');L.new(wn.outputs['Color'],sc_.inputs[0]);L.new(sc_.outputs[1],ec.inputs[0]);L.new(ec.outputs[2],b.inputs['Emission Color']);L.new(math_('MULTIPLY',on,math_('ADD',math_('MULTIPLY',sc_.outputs[2],.9),.5)),b.inputs['Emission Strength']);return m
def render(path,spp):
    s=bpy.context.scene;s.cycles.samples=spp;s.render.image_settings.media_type='MULTI_LAYER_IMAGE' if hasattr(s.render.image_settings,'media_type') else s.render.image_settings.media_type;s.render.image_settings.file_format='OPEN_EXR_MULTILAYER';s.render.image_settings.color_depth='16';s.render.filepath=path;bpy.ops.render.render(write_still=True)

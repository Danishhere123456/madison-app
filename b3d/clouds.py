# Six soft 3D clouds, lit by the same sun, moon and sky as everything else.
import sys;from kit import *
SPP=int(sys.argv[1]);PPM=float(sys.argv[2]);out=sys.argv[3];CW,CH,NC,NR=44.0,20.0,2,3;s=reset();lights();P_=-.16
UP=Vector((0,math.sin(P_),math.cos(P_)));FW=Vector((0,math.cos(P_),-math.sin(P_)))
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o;c.type='ORTHO';c.ortho_scale=NC*CW;ctr=Vector((NC*CW/2-CW/2,0,0))+UP*(NR*CH/2-3.2);o.location=ctr-FW*400;o.rotation_euler=(math.pi/2-P_,0,0);c.clip_end=2000;s.render.resolution_x=int(NC*CW*PPM);s.render.resolution_y=int(NR*CH*PPM)
m=bpy.data.materials.new('cl');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.93,.95,1,1);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;b.inputs['Subsurface Weight'].default_value=.55;b.inputs['Subsurface Radius'].default_value=(1.4,1.5,1.7);b.inputs['Subsurface Scale'].default_value=1.6
n1=nt.nodes.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=.55;n1.inputs['Detail'].default_value=5;bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.8;tc=nt.nodes.new('ShaderNodeNewGeometry');nt.links.new(tc.outputs['Position'],n1.inputs['Vector']);nt.links.new(n1.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],b.inputs['Normal'])
SH=[(17,1.0,5),(12,.80,7),(15,.62,11),(9.5,.95,13),(18,.72,17),(7,.7,23)]
for k,(w,t,seed) in enumerate(SH):
    r=random.Random(seed);mb=bpy.data.metaballs.new(f'm{k}');mb.resolution=.42;mb.render_resolution=.42;mb.threshold=.5;ob=link(bpy.data.objects.new(f'cloud{k}',mb));M=Vector(((k%2)*CW,0,0))+UP*((k//2)*CH);ob.location=M
    pk=[r.uniform(-.45,.45) for _ in range(3)]
    n=int(34+w*3.4)
    for i in range(n):
        u=r.uniform(-1,1);env=(1-abs(u)**2.4)*(.42+.58*max(math.exp(-((u-p)/.30)**2)*(1 if j==0 else .72) for j,p in enumerate(pk)));z=r.random()**1.35*env*8.5*t;rad=(1.35+2.1*env*r.uniform(.55,1.25))*(.95 if w>10 else .75);e=mb.elements.new();e.co=(u*w,r.uniform(-1,1)*(1.2+2.4*env),z+rad*.28);e.radius=rad*1.28;e.stiffness=2
    mb.materials.append(m)
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(ob.evaluated_get(dg));o2=link(bpy.data.objects.new(f'c{k}',me));o2.location=M;bpy.data.objects.remove(ob)
    me.materials.clear();me.materials.append(m);me.shade_smooth()
    tx=bpy.data.textures.new('t','CLOUDS');tx.noise_scale=2.6;tx.noise_depth=2;md=o2.modifiers.new('d','DISPLACE');md.texture=tx;md.strength=1.0;md.mid_level=.5;tx2=bpy.data.textures.new('t2','CLOUDS');tx2.noise_scale=.95;tx2.noise_depth=3;md=o2.modifiers.new('d2','DISPLACE');md.texture=tx2;md.strength=.30;md.mid_level=.5
render(out,SPP)

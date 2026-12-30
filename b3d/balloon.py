# One hot-air balloon; its envelope takes any sky painted onto it live. argv: SPP PX OUT [mask]
import sys
MASK=len(sys.argv)>4;PX=int(sys.argv[2]);src=open('boat.py').read();i=src.index("def shell(");h=src[:i];h=h.replace("CW,CH,NC,NR=12.0,12.5,10,4","CW,CH,NC,NR=6.0,8.0,1,1").replace("NR*CH","CH");exec(h)
s=bpy.context.scene;c=bpy.data.cameras[0];c.ortho_scale=CH;o=[q for q in bpy.data.objects if q.type=='CAMERA'][0];ctr=UP*(CH/2-.35);o.location=ctr-FW*200;s.render.resolution_x=int(PX*.75);s.render.resolution_y=PX
env,wd,ro=Bag(),Bag(),Bag();n,m=96,46;z0,z1=2.05,7.25;P=[]
for j in range(m+1):
    v=j/m;R=(.46+1.96*math.sin(math.pi/2*v/.56)**1.12) if v<.56 else max(.02,2.42*(1-((v-.56)/.44)**2.15)**.5);z=z0+(z1-z0)*v;row=[]
    for q in range(n):a=2*math.pi*q/n;g=1+.030*abs(math.sin(a*8))**.8*min(1,math.sin(math.pi*min(1,v*1.02))*1.4);row.append((math.cos(a)*R*g,math.sin(a)*R*g,z))
    P.append(row)
for j in range(m):
    for q in range(n):env.add([P[j][q],P[j][(q+1)%n],P[j+1][(q+1)%n],P[j+1][q]],[(0,1,2,3)],SAILW)
r0=max(abs(p[0]) for p in P[0]);wd.lathe(0,0,1.78,[(r0*.94,0),(r0*1.02,.30)],40,'#c5050c')
for a in np.arange(.4,6.6,1.5708):ro.tube((math.cos(a)*.42,math.sin(a)*.42,.86),(math.cos(a)*r0*.92,math.sin(a)*r0*.92,1.86),.022,.022,'#5a4632',6)
wd.lathe(0,0,.02,[(.36,0),(.44,.10),(.50,.80),(.46,.80),(.02,.78)],28,'#b9793f');wd.lathe(0,0,.80,[(.53,0),(.55,.05),(.53,.10)],28,'#7a4b26')
for z in(.22,.40,.58):wd.lathe(0,0,z,[(.475+z*.03,0),(.485+z*.03,.03)],28,'#94602f')
M=Matrix.Rotation(.2,4,'Z')
for bg,mt,key in((env,None if MASK else CL,'r'),(wd,None if MASK else VS,'b'),(ro,None if MASK else V,'b')):ob=bg.obj('c',{'r':R_,'g':G_,'b':B_}[key] if MASK else mt,True);ob.matrix_world=M
if not MASK:
    for z,e in((2.6,34),(4.2,22)):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=(1,.74,.42);l.shadow_soft_size=.5;q=link(bpy.data.objects.new('p',l));q.location=(0,-2.9,z);q.lightgroup='lamp'
render(out,SPP)

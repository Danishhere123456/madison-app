import sys,os;from kit import *;ONE=os.environ.get('ONE')
season=sys.argv[1];SPP=int(sys.argv[2]);scale=float(sys.argv[3]);out=sys.argv[4]
snow=season=='snow';bare=season in('snow','winter');R=random.Random(7);random.seed(7);MATS.clear();s=reset();lights();cam(sc=scale,f=1152);border(146,312,(600 if ONE else 275)/1640,1325/1640);s.cycles.sample_clamp_indirect=4
X=lambda px,d:(px-820)*d/1152
def grass():
    m=bpy.data.materials.new('grass');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];a=nt.nodes.new('ShaderNodeVertexColor');a.layer_name='col';b.inputs['Roughness'].default_value=.95;b.inputs['Specular IOR Level'].default_value=.05
    tc=nt.nodes.new('ShaderNodeNewGeometry');c=a.outputs[0]
    for sc,lo,hi in((.035,.86,1.12),(.45,.90,1.09)):
        n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=3;nt.links.new(tc.outputs['Position'],n.inputs['Vector']);mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.3;mr.inputs['From Max'].default_value=.7;mr.inputs['To Min'].default_value=lo if not snow else .97;mr.inputs['To Max'].default_value=hi if not snow else 1.0;nt.links.new(n.outputs[0],mr.inputs['Value']);h=nt.nodes.new('ShaderNodeHueSaturation');nt.links.new(mr.outputs[0],h.inputs['Value']);nt.links.new(c,h.inputs['Color']);c=h.outputs[0]
    nt.links.new(c,b.inputs['Base Color']);return m
W=winmat(.56);V=vcol();GR=grass();VS=vcol('smooth',.9,.1);bl=Bag();ex=Bag();sm=Bag()

CX,CY=X(1010,930),930
def bump(x,c,w):return math.exp(-((x-c)/w)**2)
BX,BY=X(516,930),930;OX,OY=X(350,905),905
def ground(x,y):# a soft rise under the Capitol, and a rounder hill for the old hall
    t=min(1,max(0,(y-792)/90));return 1.4+t*(3+17*max(0,min(1,1.5*bump(x,CX,112)))*(lambda t:t*t*(3-2*t))(min(1,max(0,(y-800)/62)))+26*min(1,1.95*bump(x,BX,66))*(lambda t:t*t*(3-2*t))(min(1,max(0,(y-806)/84)))+19*min(1,1.7*bump(x,OX,46))*(lambda t:t*t*(3-2*t))(min(1,max(0,(y-812)/72))))
gc='#f6f9fd' if snow else {'spring':'#93c766','summer':'#7fbb58','fall':'#a3b85a','winter':'#8bb465'}[season]
G=Bag();xs=np.linspace(-1000,1000,221);ys=[786,790,794,802,815,830,850,872,895,920,950,1000,1100,1250];vv=[(x,y,ground(x,y) if y>788 else -.6) for y in ys for x in xs];n=len(xs);G.add(vv,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(ys)-1) for i in range(n-1)],gc);G.obj('land',GR,True)
# soft hills far behind, for depth
HC={'spring':('#a9cfa0','#bcd9c4'),'summer':('#93c394','#b2d3c6'),'fall':('#d9a877','#dcc3ab'),'winter':('#a7bba4','#c0cfcd'),'snow':('#e3ecf5','#eef3f9')}[season]
HD={'spring':'#8fbf8a','summer':'#79b07c','fall':'#cc8f5c','winter':'#93a892','snow':'#d3dfeb'}[season]
for D_,hh,c,ph,tr in((1480,40,HD,5.2,1),(1900,72,HC[0],.4,0),(2700,132,HC[1],2.1,0)):
    h=Bag();q=np.linspace(-2500,2500,420);top=[hh*(.60+.26*math.sin(x*.0029+ph)+.14*math.sin(x*.0071+ph*2)+.03*math.sin(x*.031))+(abs(math.sin(x*.13+ph))*3.4+abs(math.sin(x*.071))*2.6 if tr else 0) for x in q];h.add([(x,D_,-5) for x in q]+[(x,D_+hh*2,z) for x,z in zip(q,top)],[(i,i+1,420+i+1,420+i) for i in range(419)],c);h.obj('hill',V,True)
rf=lambda c:'#ffffff' if snow else c
def bldg(px,y,w,h,c,k='a',seed=1,trim='#fbf4e6',crown=0):# big clear windows, one tidy crown
    x=X(px,y);z=ground(x,y)-1;d=w*.62;sd=seed*13.7
    win={'a':(4.4,4.8,.46,.56),'b':(3.2,4.7,.80,.60),'c':(5.2,5.2,.44,.58)}[k];bl.box(x,y,z,w,d,h,c,0,rf('#a39c91'),win,sd);ex.box(x,y,z+h,w+1.4,d+1.4,1.3,trim)
    if k=='c':ex.box(x,y,z+6.2,w+.8,d+.8,.8,trim)
    if crown==1:bl.box(x,y,z+h+1.2,w*.62,d*.6,h*.2,c,0,rf('#a39c91'),win,sd+2);ex.box(x,y,z+h*1.2+1.2,w*.62+1,d*.6+1,1,trim)
    if crown==2:sm.prism(x,y,z+h+1.2,w+1.6,d+1.6,h*.2,rf('#6f8f8c'),0,w*.28)
    if crown==3:sm.lathe(x,y,z+h+1.2,[(w*.2,0),(w*.2,3.4),(w*.17,4.4),(w*.1,6.4),(.05,7.4)],20,rf('#7fa6a2'))
    if crown==4:[blobs.append((x+q*w*.24,y-d*.25,z+h+1,4.2)) for q in(-1,0,1)]
    if snow:ex.box(x,y,z+h+1.2,w+.6,d+.6,.9,'#ffffff')
blobs=[]
# painted lakefront houses
def house(px,y,w,h,c,roof,turn=0):
    x=X(px,y);z=ground(x,y)-.8;d=w*.9;bl.box(x,y,z,w,d,h,c,0,None,(4.2,4.6,.46,.60),px*.7)
    if turn:sm.prism(x,y,z+h,d+2.4,w+2.4,w*.52,rf(roof),math.pi/2);sm.add([(x-w/2,y-d/2-.02,z+h),(x+w/2,y-d/2-.02,z+h),(x,y-d/2-.02,z+h+w*.5)],[(0,1,2)],c);ex.box(x,y-d/2-.1,z+h+w*.12,2.4,.3,3,'#5d7684')
    else:sm.prism(x,y,z+h,w+2.6,d+2.4,h*.5,rf(roof),0,w*.16);[(ex.box(x+q*w*.24,y-d*.36,z+h+.6,3,2.6,3.4,c),sm.prism(x+q*w*.24,y-d*.36,z+h+4,3.4,3.8,1.9,rf(roof),math.pi/2)) for q in(-1,1)]
    ex.box(x,y-d/2-1.6,z,w*.84,3,.7,'#fffaf0');ex.box(x,y-d/2-1.6,z+4.4,w*.9,3.4,.5,'#fffaf0');[ex.box(x+q*w*.38,y-d/2-2.8,z,.5,.5,4.4,'#fffaf0') for q in(-1,-.33,.33,1)];ex.box(x+w*.3,y,z+h,1.7,1.7,h*.62,'#a9583f')
for a in((1356,824,19,11,'#f7d9a8','#8a5b48',0),(1392,822,18,10,'#8fb9c9','#5d6f78',1),(1430,824,19,11,'#f8efe0','#6b7d80',0),(250,822,19,11,'#e9a07c','#6d4f48',1),(212,824,19,11,'#f8efe0','#6b7d80',0),(172,822,18,10,'#8fb9c9','#5d6f78',1)):house(*a)
# ---- the old hall on its hill: a long white front, six tall columns, a pediment
z=ground(BX,BY)-1.2;WH='#f8f0de';bl.box(BX,BY,z,92,24,23,WH,0,rf('#b9ab95'),(5.4,6.6,.42,.60),5);ex.box(BX,BY,z+23,94,26,1.8,'#fffaf0');ex.box(BX,BY-13,z,30,6,2,'#fffaf0');ex.box(BX,BY-13,z+22,31,7,2.6,'#fffaf0');sm.prism(BX,BY-12,z+24.6,33,9,7.5,rf('#fffaf0'));sm.add([(BX-15.5,BY-16.6,z+24.7),(BX+15.5,BY-16.6,z+24.7),(BX,BY-16.6,z+31.4)],[(0,1,2)],'#fffaf0')
for i in range(6):sm.lathe(BX-12.5+i*5,BY-15,z+2,[(1.25,0),(1.05,1),(.9,18.6),(1.35,20)],12,'#fffdf6')
ex.box(BX,BY-1,z-9,99,33,9.6,'#d9cdb6');ex.box(BX,BY-1,z-.2,100.5,34.5,1,'#fffaf0')
for i in range(8):ex.box(BX,BY-19-i*1.7,z-9,(30+i*1.6),2,9-i*1.05,'#ffffff' if snow and i%2 else('#fff8ea' if i%2 else '#e6dac2'))
for q in(-1,1):bl.box(BX+q*39,BY-2,z,18,28,25,WH,0,rf('#b9ab95'),(5.4,6.6,.42,.60),6);ex.box(BX+q*39,BY-2,z+25,19.6,29.6,1.8,'#fffaf0')
W2=Bag();W2.add([(BX+math.sin((yy-800)/18)*5+q*(5.2-(yy-800)*.012),yy,ground(BX,yy)+.42) for yy in np.linspace(799,915,40) for q in(-1,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(39)],'#eef3f8' if snow else '#ead9b8');W2.obj('walk',V)

# ---- Lincoln in front of the old hall
lz=ground(BX,BY-30)+.2;ex.box(BX+9,BY-31,lz,4.2,3.6,2.6,'#e9e0cc');ex.box(BX+9,BY-31,lz+2.6,3.2,2.8,1.5,'#fffaf0');sm.ball(BX+9,BY-31,lz+5.6,1.25,'#5d6f5c',10,8,1.25);ex.box(BX+9,BY-32,lz+4.1,2,1.9,1.2,'#5d6f5c');sm.ball(BX+9,BY-31.2,lz+7.7,.72,'#5d6f5c',10,7,1.15);ex.box(BX+9,BY-29.8,lz+4,2.6,.6,3.6,'#54655a')
ge=bpy.data.materials.new('ge');ge.use_nodes=True;gb_=ge.node_tree.nodes['Principled BSDF'];gb_.inputs['Base Color'].default_value=lin('#5b95b2');gb_.inputs['Roughness'].default_value=.2;gb_.inputs['Emission Color'].default_value=lin('#ffd08a');gb_.inputs['Emission Strength'].default_value=1.05
AG=Bag();DKG='#54707e'
def frame(x,y,rot):# local across/out/up to world
    c,q=math.cos(rot),math.sin(rot);return lambda a,b,h:(x+a*c-b*q,y+a*q+b*c,h)
def archpane(P,a,b,z0,w,h,bag,c,n=10):bag.add([P(a-w/2,b,z0),P(a+w/2,b,z0),P(a+w/2,b,z0+h)]+[P(a+w/2*math.cos(t),b,z0+h+w/2*math.sin(t)) for t in np.linspace(.2,math.pi-.2,n)]+[P(a-w/2,b,z0+h)],[tuple(range(n+4))],c)
# ---- the observatory: a white villa with a silver dome, on its own hill
oz=ground(OX,OY)-1;OW='#fbf5e7';OD='#ffffff' if snow else '#a9c4c4'
for q in(-1,1):bl.box(OX+q*18.5,OY+1,oz,23,16,13,OW,0,rf('#c8bca6'),(5.4,12,.40,.55),31);ex.box(OX+q*18.5,OY+1,oz+13,24.6,17.6,1.3,'#fffdf6');[ex.box(OX+q*18.5+u,OY-7.6,oz+14.2,.8,.6,1.8,'#fffdf6') for u in np.linspace(-11.4,11.4,10)];ex.box(OX+q*18.5,OY-7.6,oz+15.9,23.8,.9,.6,'#fffdf6')
bl.box(OX,OY-2,oz,21.5,21.5,17,OW,0,None,(7.1,16,.34,.5),33);ex.box(OX,OY-2,oz+17,23.6,23.6,1.5,'#fffdf6');sm.lathe(OX,OY-2,oz+18.5,[(10,0),(10,3.2),(10.7,3.4),(10.7,4.2)],32,'#fffdf6');sm.lathe(OX,OY-2,oz+22.6,[(10.4*math.cos(t),10.8*math.sin(t)) for t in np.linspace(0,1.52,13)],36,OD)
for i in range(12):a=2*math.pi*i/12;[sm.tube((OX+math.cos(a)*10.45*math.cos(t),OY-2+math.sin(a)*10.45*math.cos(t),oz+22.6+10.85*math.sin(t)),(OX+math.cos(a)*10.45*math.cos(t+.19),OY-2+math.sin(a)*10.45*math.cos(t+.19),oz+22.6+10.85*math.sin(t+.19)),.16,.16,'#8fb0b0' if not snow else '#e8eef4',4) for t in np.arange(0,1.4,.19)]
SL=[(OX+q*(1.35-.3*t)+1.5,OY-2-10.7*math.cos(t),oz+22.6+11.05*math.sin(t)) for t in np.linspace(.12,1.35,10) for q in(-1,1)];AG.add(SL,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(9)],DKG)
for i in range(5):ex.box(OX,OY-14-i*1.2,oz,(9+i*1.4),1.4,2.6-i*.5,'#efe4cd')
archpane(frame(OX,OY,0),0,-12.95,oz+.4,3.8,6.4,AG,DKG)
# ---- the carillon: a tall sandstone tower with an open belfry
TX,TY=X(640,900),900;tz=ground(TX,TY)-1;SA='#e6c894';SA2='#f3deb4';tw=12.6
bl.box(TX,TY,tz,tw+3,tw+3,9,SA,0,SA2,(5.2,8.5,.24,.40),41);ex.box(TX,TY,tz+9,tw+4,tw+4,1.1,SA2);ex.box(TX,TY,tz+10,tw,tw,30,SA)
for q in(-1,-.36,.36,1):ex.box(TX+q*(tw/2-.9),TY-tw/2-.2,tz+10,1.7,.9,31,SA2)
for q in(-1,1):ex.box(TX+tw/2+.1,TY+q*(tw/2-.9),tz+10,.8,1.7,31,SA2)
for h in(15,23,31):AG.add([(TX-.9,TY-tw/2-.08,tz+h),(TX+.9,TY-tw/2-.08,tz+h),(TX+.9,TY-tw/2-.08,tz+h+4.4),(TX-.9,TY-tw/2-.08,tz+h+4.4)],[(0,1,2,3)],DKG)
ex.box(TX,TY,tz+40.6,tw+2.4,tw+2.4,1.5,SA2)
for sx in(-1,1):
    for sy in(-1,1):ex.box(TX+sx*(tw/2-1.3),TY+sy*(tw/2-1.3),tz+42,2.6,2.6,11,SA)
for q in(-.32,.32):ex.box(TX+q*tw*.5,TY-tw/2+1,tz+42,1.1,1.1,8.4,SA2);ex.box(TX+tw/2-1,TY+q*tw*.5,tz+42,1.1,1.1,8.4,SA2)
for q in(-1,0,1):sm.lathe(TX+q*2.9,TY-2,tz+43.4+abs(q)*1.6,[(1.55,0),(1.25,.8),(.9,2.1),(.3,2.7),(.05,2.9)],14,'#b98a3e')
ex.box(TX,TY,tz+50.6,tw+.6,tw+.6,2.6,SA);ex.box(TX,TY,tz+53.2,tw+2.2,tw+2.2,1.2,SA2)
for q in np.linspace(-1,1,7):ex.box(TX+q*(tw/2+.4),TY-tw/2-.5,tz+54.4,.8,.8,2.1,SA2);ex.box(TX+tw/2+.5,TY+q*(tw/2+.4),tz+54.4,.8,.8,2.1,SA2)
ex.box(TX,TY-tw/2-.5,tz+56.4,tw+1.8,1,.6,'#ffffff' if snow else SA2);ex.box(TX+tw/2+.5,TY,tz+56.4,1,tw+1.8,.6,SA2)
for sx in(-1,1):sm.lathe(TX+sx*(tw/2+.4),TY-tw/2-.4,tz+57,[(.9,0),(.6,.7),(1,1.5),(.3,2.6),(.02,3.4)],10,SA2)
# ---- the red brick science hall: steep slate roofs, a round turret at each end and a tall square tower
HX,HY=X(727,876),876;hz_=ground(HX,HY)-1;BK='#b8533c';BK2='#d98a63';SLT=rf('#5f6b78');sh=1.0
bl.box(HX,HY,hz_,64,20,21,BK,0,None,(4.6,6.6,.42,.60),51);ex.box(HX,HY,hz_,65,21,2.6,BK2);ex.box(HX,HY,hz_+9.2,64.8,20.8,.7,BK2);ex.box(HX,HY,hz_+21,66,22,1.1,BK2);sm.prism(HX,HY,hz_+22,67,23.4,11,SLT,0,9)
for q in(-1,1):
    bl.box(HX+q*20,HY-3,hz_,14,20,24,BK,0,None,(4.4,6.6,.44,.60),53);ex.box(HX+q*20,HY-3,hz_+24,15.2,21.2,1,BK2);sm.prism(HX+q*20,HY-3,hz_+25,22,15.4,10,SLT,math.pi/2);sm.add([(HX+q*20-7,HY-13.2,hz_+25),(HX+q*20+7,HY-13.2,hz_+25),(HX+q*20,HY-13.2,hz_+33.6)],[(0,1,2)],BK);archpane(frame(HX+q*20,HY,0),0,-13.4,hz_+26,2.2,2.4,AG,DKG)
    tx=HX+q*33;sm.cyl(tx,HY-8,hz_,5,27,BK,20);sm.lathe(tx,HY-8,hz_+26.4,[(5.7,0),(5.7,1)],20,BK2);sm.lathe(tx,HY-8,hz_+27.4,[(6,0),(3.2,6),(.05,15)],20,SLT);sm.tube((tx,HY-8,hz_+42),(tx,HY-8,hz_+45.4),.16,.05,'#d9b24a',5)
    for f in(5,12,19.5):[archpane(frame(tx+math.sin(a)*5.06,HY-8-math.cos(a)*5.06,a),0,0,hz_+f,1.5,2.5,AG,DKG,6) for a in(-.75,0,.75)]
bl.box(HX,HY-6,hz_,13,15,34,BK,0,None,(4.2,6.8,.44,.60),55);ex.box(HX,HY-6,hz_+34,14.6,16.6,1.3,BK2)
for q in(-1,1):
    for yy in(-1,1):sm.lathe(HX+q*6,HY-6+yy*7,hz_+33,[(1.5,0),(1.7,3.4),(.05,8)],10,SLT if yy>0 else BK2)
sm.prism(HX,HY-6,hz_+35.3,13.4,15.2,17,SLT,0,6.6);sm.tube((HX,HY-6,hz_+51),(HX,HY-6,hz_+57),.2,.06,'#d9b24a',5);archpane(frame(HX,HY,0),0,-14.0,hz_,5.4,4.4,AG,DKG);[archpane(frame(HX,HY,0),q*2.6,-13.62,hz_+27,2.0,3.2,AG,DKG) for q in(-1,1)]
for q in(-13,13):ex.box(HX+q*.9,HY+3,hz_+30,2.4,2.4,9.5,BK);ex.box(HX+q*.9,HY+3,hz_+39.5,3,3,.7,BK2)
# ---- Chadbourne Hall: eleven floors of tan brick, a blank tower at the joint and two angled wings banded with pale green
KX,KY=X(842,878),878;kz=ground(KX,KY)-1;TB='#dcb98a';TB2='#e9cda3';GP='#9fd3c0';FL,NF=4.3,11
def wing(x0,y0,ang,L,D,sd,endcap):
    c,q=math.cos(ang),math.sin(ang);cx,cy=x0+c*L/2,y0+q*L/2;h=FL*NF+2;bl.box(cx,cy,kz,L,D,h,GP,ang,rf('#b9a58a'),(4.15,FL,.50,.98),sd)
    for i in range(NF+1):ex.box(cx,cy,kz+i*FL-.4,L+.5,D+.7,1.95 if i else 3.2,TB,ang)
    ex.box(cx,cy,kz+h-.6,L+1.0,D+1.2,1.7,TB2,ang)
    if snow:ex.box(cx,cy,kz+h+1.1,L,D,.7,'#ffffff',ang)
    for e in endcap:px_,py=cx+c*e*(L/2-1.9),cy+q*e*(L/2-1.9);ex.box(px_,py,kz-.5,4.6,D+1.7,h+1.6,TB,ang)
    n=int(L/8.3)
    for i in range(1,n):u=-L/2+i*L/n;ex.box(cx+c*u,cy+q*u,kz,.7,D+1.0,h,TB,ang)
wing(KX-40,KY+10,-.24,38,15,61,(-1,));wing(KX+4,KY-4,-.74,42,15,63,(1,))
ex.box(KX-1,KY-8,kz-.5,15.5,17,FL*NF+13,TB,.06,rf('#c9ab7e'));ex.box(KX-1,KY-8,kz+FL*NF+12.5,16.6,18,1.4,TB2,.06)
for h in np.arange(4,FL*NF+11,6.2):ex.box(KX-1,KY-8,kz+h,15.75,17.25,.16,'#c39f70',.06)
ex.box(KX-1,KY-2,kz+FL*NF+13,5,5,3.2,'#cfd6d8');sm.tube((KX+2,KY-4,kz+FL*NF+14),(KX+2,KY-4,kz+FL*NF+26),.16,.06,'#eef2f4',5)
# a glass lobby and its canopy, and ivy climbing the end wall
ex.box(KX-20,KY-6,kz,32,9,4.6,'#f4e6cb',-.24);P_=frame(KX-20,KY-6,-.24);[archpane(P_,-12.5+i*5,-4.62,kz+.4,3.9,1.9,AG,DKG,6) for i in range(6)];ex.box(KX-20,KY-7,kz+5.2,35,12.5,.9,'#ffffff' if snow else '#c9463a',-.24)
IV={'spring':['#7fbf58','#97cf6c'],'summer':['#5fa24e','#77b85f'],'fall':['#c2402f','#e0633a','#a93328'],'winter':['#8a7a66'],'snow':['#f4f8fc','#9a8f84']}[season];ri=random.Random(5);c_,q_=math.cos(-.74),math.sin(-.74)
for i in range(110 if not bare else 30):
    v=ri.uniform(-8.2,8.2);hh=(ri.random()**1.6)*(26-abs(v+2)*1.6);u=42.9;px_,py=KX+4+c_*u-q_*v,KY-4+q_*u+c_*v;sm.ball(px_,py,kz+max(.4,hh),1.0+ri.random()*.7,ri.choice(IV),6,4,.9,.2,ri)
# ---- the stadium arch: grey granite with crenellated towers, a flag and two bronze soldiers
AX,AY=X(1152,838),838;az_=ground(AX,AY)-.8;GN='#d5cec1';GN2='#ebe5d8'
def cren(x,y,z,w,d,c,n):[ex.box(x+q*(w/2-.7),y-d/2+.5,z,1.35,1.1,1.8,c) for q in np.linspace(-1,1,n)];[ex.box(x+sx*(w/2-.5),y+q*(d/2-.7),z,1.1,1.35,1.8,c) for q in(-.3,.45) for sx in(-1,1)]
for q in(-1,1):
    ex.box(AX+q*11,AY,az_,9.6,10,24,GN);ex.box(AX+q*11,AY,az_,10.8,11.2,3,GN2);ex.box(AX+q*11,AY,az_+24,10.8,11.2,1.5,GN2);cren(AX+q*11,AY,az_+25.5,10.8,11.2,GN2,4)
    archpane(frame(AX+q*11,AY,0),0,-5.06,az_+13.5,2.2,4,AG,DKG);ex.box(AX+q*11,AY-5.3,az_+6,5.4,.5,5,'#c3bbab')
    ex.box(AX+q*20.5,AY-3,az_,4.6,4.6,4.8,GN2);sm.ball(AX+q*20.5,AY-3,az_+8.3,1.15,'#6b7a62',9,7,1.9);sm.ball(AX+q*20.5,AY-3.1,az_+11.2,.75,'#6b7a62',9,7);sm.tube((AX+q*20.5-1.4,AY-3.6,az_+5),(AX+q*20.5-1.0,AY-3.6,az_+12.6),.16,.1,'#6b7a62',5)
    for k in range(4):ex.box(AX+q*(26.6+k*7),AY,az_,1.6,1.6,6.2,GN2);ex.box(AX+q*(30.1+k*7),AY,az_+.6,5.6,.4,.4,'#4d565a') if k<3 else 0;ex.box(AX+q*(30.1+k*7),AY,az_+4.4,5.6,.4,.4,'#4d565a') if k<3 else 0;[ex.box(AX+q*(27.9+k*7+j*1.1),AY,az_+.4,.22,.3,4.9,'#4d565a') for j in range(5)] if k<3 else 0
VO=[];nA=16;r0=6.3
for i in range(nA+1):t=math.pi*i/nA;VO+=[(AX+math.cos(t)*r0,AY-4.4,az_+12+math.sin(t)*r0),(AX+math.cos(t)*r0,AY+4.4,az_+12+math.sin(t)*r0)]
ex.add(VO,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(nA)],'#b9b1a2')
for yy in(-4.4,4.4):
    for i in range(nA):t,t2=math.pi*i/nA,math.pi*(i+1)/nA;ex.add([(AX+math.cos(t)*r0,AY+yy,az_+12+math.sin(t)*r0),(AX+math.cos(t2)*r0,AY+yy,az_+12+math.sin(t2)*r0),(AX+math.cos(t2)*r0,AY+yy,az_+22.4),(AX+math.cos(t)*r0,AY+yy,az_+22.4)],[(0,1,2,3)],GN)
for i in range(11):t=math.pi*(i+.5)/11;ex.box(AX+math.cos(t)*(r0+.9),AY-4.6,az_+12+math.sin(t)*(r0+.9)-.8,1.6,.5,1.6,GN2,0)
ex.box(AX,AY,az_+22.4,13.4,9.6,3.2,GN);ex.box(AX,AY,az_+25.6,13.8,10,1,GN2);cren(AX,AY,az_+26.6,13.8,10,GN2,5);ex.box(AX,AY-4.9,az_+22.9,10,.3,2.0,'#c3bbab');sm.tube((AX,AY,az_+26),(AX,AY,az_+43),.24,.12,'#f4f4f4',6);ex.box(AX+3.7,AY,az_+38.6,7.2,.25,4,'#d9322b');AG.obj('panes',ge,group='lamp')
# ---- a boathouse and a long pier with strings of lights
ux,uy=X(812,800),800;ex.box(ux-6,uy,1.2,30,11,1.4,'#c9a878');bl.box(ux-9,uy,2.4,19,10,7.2,'#fbf4e4',0,None,(4.6,7,.5,.42),71);sm.prism(ux-9,uy,9.6,21.4,12.6,5.6,rf('#b8463a'));[ex.box(ux-14.6+i*5.6,uy-5.2,2.6,4.2,.4,4.8,'#c9463a' if i!=1 else '#2f7fb8') for i in range(3)]
PC='#ffffff' if snow else '#d9b98c'
for q in range(23):ex.box(ux+14,uy-8-q*2.1,1.5,6.4,1.9,.45,PC)
ex.box(ux+14,uy-58,1.5,38,8,.55,PC);[sm.cyl(ux+14+a,uy-b,-1,.45,2.8,'#8a6a48',7) for a in(-3,3) for b in range(10,56,9)];[sm.cyl(ux+14+a,uy-b,-1,.45,3.2,'#8a6a48',7) for a in(-18,-9,9,18) for b in(55,61)]
def um(u,y,zz,c,s_=1):sm.cyl(u,y,zz,.22,6.2*s_,'#fffaf0',7);sm.lathe(u,y,zz+5.4*s_,[(4.9*s_,-.5),(4.7*s_,.3),(2.6*s_,1.9*s_),(.05,3*s_)],16,c);[ex.box(u+math.cos(a)*4.5*s_,y+math.sin(a)*4.5*s_,zz+5.0*s_,.9,.3,.7,'#fffaf0') for a in np.linspace(3.3,6.1,6)]
def folk3(u,y,zz,c,h='#4a3226',sk='#d8a37c'):sm.ball(u,y,zz+1.7,.85,c,8,6,1.7,0);sm.ball(u,y-.05,zz+3.75,.62,sk,8,6);sm.ball(u,y+.12,zz+3.95,.64,h,8,6,.8)
if ONE:folk3=lambda *a,**k:None
FC=['#ea5138','#f4b92f','#2f9a72','#2f86c0','#ffffff','#7a5fc0']
if not snow:
    um(ux+3,uy-58,2,'#ea5138',.95);um(ux+25,uy-58,2,'#f4b92f',.95)
    for a,b in((6,-57),(22,-59),(14,-40),(12.6,-22),(28,-57.6)):folk3(ux+a,uy+b,2,R.choice(FC),R.choice(['#4a3226','#20181a','#c79a5b']),R.choice(['#d8a37c','#8d5a3b','#f0c8a4']))
for i in range(9):px_=[372,455,560,690,905,968,1075,1212,1290][i];folk3(X(px_,793),793,1.6,FC[(i*5)%6],R.choice(['#4a3226','#20181a','#c79a5b']),R.choice(['#d8a37c','#8d5a3b','#f0c8a4']))
for i,c in enumerate(('#ea5138','#f4b92f','#2f86c0','#2f9a72','#7a5fc0')):sm.tube((ux-32-i*3.4,uy-3,2.6),(ux-30-i*3.4,uy-2,9.6),.75,.25,c,8)
# ---- the red gym, a small brick castle by the water
gx,gy=X(1242,814),814;z=2;BR='#c45a41';bl.box(gx,gy,z,34,20,18,BR,0,rf('#8b5445'),(5.6,7,.4,.6),9);ex.box(gx,gy,z+18,35.4,21.4,1.4,'#d77358')
for i in range(8):ex.box(gx-15.4+i*4.4,gy-10.4,z+19.2,2.5,1.2,2.3,'#d77358')
for q in(-1,1):
    tx=gx+q*18;sm.cyl(tx,gy-9,z,6.2,27,BR,20);sm.lathe(tx,gy-9,z+25,[(6.2,0),(7.3,1.4),(7.3,3.6),(6.4,3.6)],20,'#d77358')
    for i in range(10):t=i*.628;ex.box(tx+math.cos(t)*6.8,gy-9+math.sin(t)*6.8,z+28.4,2.2,1.6,2.4,'#d77358',t+1.571)
    for f in(7,15):ex.box(tx,gy-15.3,z+f,1.7,.6,4.4,'#4d3a38')
ex.box(gx,gy-10.4,z,7,.8,8,'#4d3a38');sm.add([(gx+math.cos(t)*3.5,gy-10.85,z+8+math.sin(t)*3.4) for t in np.linspace(0,math.pi,10)],[tuple(range(10))],'#4d3a38');sm.tube((gx,gy,z+18),(gx,gy,z+36),.25,.18,'#f4f4f4',6);ex.box(gx+3.6,gy,z+31.8,7,.3,4,'#e8483f')
# steps and a lawn walk up to the Capitol
W3=Bag();W3.add([(CX+q*7,yy,ground(CX,yy)+.42) for yy in np.linspace(799,858,26) for q in(-1,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(25)],'#eef3f8' if snow else '#efe2c6');W3.obj('walk2',V)
# ---- the Capitol, from its published heights in feet
ft=.3048;cz=ground(CX,CY)-1;K='#f4f1e9';K2='#e2ded3';cw=Bag();cs=Bag()
def cb(x,y,z,w,d,h,c=K,win=None,b=None):(b or cw).box(CX+x*ft,CY+y*ft,cz+z*ft,w*ft,d*ft,h*ft,c,0,('#ffffff' if snow else None),win,abs(x)+y+5)
wn=(3.1,4.6,.42,.62)
for a in((428,96),(96,428)):cb(0,0,0,a[0],a[1],66,K,wn);cb(0,0,66,a[0]+6,a[1]+6,5,K2);cb(0,0,71,a[0]-4,a[1]-4,13,K);cb(0,0,84,a[0]+2,a[1]+2,2.5,K2)
for dx,dy in((-186,0),(186,0),(0,-186),(0,186)):
    w,d=((52,112) if dx else(112,52));cb(dx,dy,0,w,d,74,K,wn);cb(dx,dy,74,w+7,d+7,6,K2)
    q=Bag();zz=cz+80*ft
    if dy:sm.prism(CX,CY+(dy)*ft,zz,(w+6)*ft,(d+6)*ft,16*ft,'#ffffff' if snow else K)
    else:sm.prism(CX+dx*ft,CY,zz,(d+6)*ft,(w+6)*ft,16*ft,'#ffffff' if snow else K,math.pi/2)
for i in range(6):# the portico facing the lake
    cs.lathe(CX+(-35+i*14)*ft,CY-(214)*ft,cz+16*ft,[(3.2*ft,0),(3*ft,3*ft),(2.6*ft,52*ft),(3.4*ft,56*ft)],10,K)
cb(0,-216,66,96,14,8,K2);cb(0,-216,0,104,18,16,K2)
cb(0,0,-34,440,108,34,K2);cb(0,0,-34,108,440,34,K2)
for i in range(9):cb(0,-226-i*4.2,-34,(92+i*7),6,34+14-i*5.4,'#ffffff' if snow and i%2 else K2)
cb(0,0,0,168,168,98,K,None);cb(0,0,98,176,176,4,K2);cb(0,0,102,150,150,8,K)
for sx in(-1,1):
    for sy in(-1,1):# four small domes at the corners
        px_,py=CX+sx*66*ft,CY+sy*66*ft;cs.lathe(px_,py,cz+102*ft,[(11*ft,0),(11*ft,17*ft),(12.5*ft,18*ft),(12*ft,20*ft),(9.5*ft,25*ft),(5*ft,29.5*ft),(.1,31.5*ft)],16,K);cs.lathe(px_,py,cz+133*ft,[(1.4*ft,0),(.05,7*ft)],6,'#d9b24a')
L_=lambda prof,c=K,n=48,b=None:(b or cs).lathe(CX,CY,cz,[(r*ft,h*ft) for r,h in prof],n,c)
L_([(66,100),(66,112),(63,114),(63,117),(50,117)],K);L_([(46,116),(46,163)],'#cfc9ba')
for i in range(32):a=2*math.pi*(i+.5)/32;x_,y_=CX+math.cos(a)*56*ft,CY+math.sin(a)*56*ft;cs.lathe(x_,y_,cz+117*ft,[(2.7*ft,0),(2.5*ft,2*ft),(2.1*ft,40*ft),(3*ft,43*ft)],8,K);w_=(CX+math.cos(a+math.pi/32)*46.3*ft,CY+math.sin(a+math.pi/32)*46.3*ft);ex.box(w_[0],w_[1],cz+124*ft,.6,3.6*ft,22*ft,'#6e7f88',a+math.pi/32)
L_([(46,160),(60,160),(62,163),(62,168),(60,169),(60,173),(58.5,173),(58.5,170),(48,170)],K);L_([(48,169),(48,190),(50.5,191),(50.5,194),(47,195.5)],K)
for i in range(24):a=2*math.pi*(i+.5)/24;ex.box(CX+math.cos(a)*48.3*ft,CY+math.sin(a)*48.3*ft,cz+174*ft,.5,4*ft,11*ft,'#74858d',a)
dome=[(47*math.cos(t)**.92 if t<1.5 else 6,195+46*math.sin(t)) for t in np.linspace(0,1.42,15)];L_(dome,'#ffffff' if snow else '#ece9e1',64)
for i in range(24):
    a=2*math.pi*i/24
    for (r0,h0),(r1,h1) in zip(dome[:-1],dome[1:]):cs.tube((CX+math.cos(a)*r0*ft,CY+math.sin(a)*r0*ft,cz+h0*ft),(CX+math.cos(a)*r1*ft,CY+math.sin(a)*r1*ft,cz+h1*ft),1.25*ft,1.1*ft,'#d4d0c4',5)
L_([(11,239),(11.5,243),(8,243.5),(6.4,244),(6.4,259)],K,20);[cs.lathe(CX+math.cos(a)*8.4*ft,CY+math.sin(a)*8.4*ft,cz+243*ft,[(1.1*ft,0),(1*ft,16*ft)],6,K) for a in np.linspace(0,2*math.pi,10,endpoint=False)];L_([(9.6,259),(10,262),(6.5,265),(3,268.5),(2.4,270)],K,20)
g_=Bag();g_.lathe(CX,CY,cz+269.5*ft,[(2.3*ft,0),(2*ft,4*ft),(1.5*ft,8*ft),(1.7*ft,10.5*ft),(.7*ft,12*ft),(1*ft,13.4*ft),(.05,14.8*ft)],10,'#f0bb35');g_.tube((CX,CY,cz+279.5*ft),(CX+4.6*ft,CY-.4,cz+283*ft),.6*ft,.4*ft,'#f0bb35')
cw.obj('capw',W);cs.obj('caps',VS,True).data;g_.obj('gold',mat('gold','#f0b429',.35,.6),True)
bl.obj('bl',W,group='lamp');ex.obj('ex',V);sm.obj('sm',V)
for o in bpy.data.objects:
    if o.name in('capw',):o.lightgroup='lamp'
# ---- trees
def blob(name,c,k):
    b=Bag();r=random.Random(k)
    for i in range(9):
        a=r.random()*6.28;d=r.random()*.55;h=.62+r.random()*.62;b.ball(math.cos(a)*d,math.sin(a)*d,h,.36+r.random()*.2,c if r.random()<.6 else '#%02x%02x%02x'%tuple(int(max(0,min(255,int(c[1+2*j:3+2*j],16)*r.uniform(.82,1.16)))) for j in range(3)),9,6,.88,.16,r)
    b.tube((0,0,-.1),(0,0,.6),.06,.045,'#6a5546',6);o=b.obj(name,V,True);return o
def fir(name,c,k):
    b=Bag();r=random.Random(k)
    for i in range(6):
        h=i*.23;w=(.44-i*.062);b.lathe(0,0,.14+h,[(w,0),(w*.5,.22),(.02,.42)],11,c if not(snow and i%1==0) else c);
        if snow:b.lathe(0,0,.2+h,[(w*.86,0),(w*.45,.2),(.02,.4)],11,'#ffffff')
    return b.obj(name,V)
def twig(name,k):
    b=Bag();r=random.Random(k);col='#7a6a5c'
    def br(p,a,e,l,w,d):
        q=p+Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))*l;b.tube(p,q,w,w*.7,col,5)
        if snow and w>.012:b.tube(p+Vector((0,0,w*.8)),q+Vector((0,0,w*.6)),w*.8,w*.5,'#ffffff',5)
        if d>0:[br(q,a+r.uniform(-1.6,1.6),min(1.5,max(.12,e+r.uniform(-.75,.45))),l*r.uniform(.62,.82),w*.64,d-1) for _ in range(3)]
    br(Vector((0,0,0)),0,1.55,.34,.035,4)
    if snow:
        for i in range(26):a=r.random()*6.28;d=r.random()*.5;b.ball(math.cos(a)*d,math.sin(a)*d,.55+r.random()*.6,.07+r.random()*.05,'#f4f8fc',5,4,.7,.2,r)
    return b.obj(name,V)
LEAF={'spring':['#a9d873','#93cd66','#c6e58e','#ffc2d6','#ffdbe7','#ffafca'],'summer':['#74bd5c','#86cb69','#62ab52','#98d57a'],'fall':['#f0983f','#e06a38','#f5c04a','#cf4a34','#ee8740','#b9bf5c'],'winter':[],'snow':[]}[season]
pro=[blob(f'b{i}',c,i) for i,c in enumerate(LEAF*2)] or [twig(f't{i}',i) for i in range(6)];firs=[fir(f'f{i}',c,i) for i,c in enumerate(['#3f8463','#4c936c','#377557'])]
for o in pro+firs:o.location=(0,-500,0);o.hide_render=True
def plant(p,x,y,h,z=None):o=bpy.data.objects.new('p',p.data);link(o);o.location=(x,y,(ground(x,y)-.3) if z is None else z);k=h/1.35;o.scale=(k,k,k*R.uniform(.9,1.1));o.rotation_euler=(0,0,R.random()*6.28)
KEEP=[(304,396,905),(446,586,935),(618,664,905),(676,780,885),(778,912,882),(925,1094,925),(1092,1212,880),(1205,1282,880),(786,842,812)]# landmarks stay clear in front
def clear(px,y):return not any(a<px<b and y<c for a,b,c in KEEP)
i=0
while i<92:
    px=R.uniform(0,1640);y=R.uniform(796,808) if i<18 else R.uniform(838,905);h=R.uniform(10,14) if y<810 else R.uniform(14,21)
    if not clear(px,y) or (y<810 and R.random()<.35):i+=(1 if R.random()<.3 else 0);continue
    if y>810 and (680<px<930):h*=.8
    plant(R.choice(firs) if R.random()<(.13 if not bare else .3) else R.choice(pro),X(px,y),y,h);i+=1
for px,y,h in((296,868,15),(404,872,14),(412,884,14),(434,880,16),(448,905,18),(590,880,15),(604,906,16),(612,866,12),(668,870,15),(676,846,12),(784,850,13),(778,872,15),(918,884,15),(930,868,13),(1078,884,16),(1090,870,14),(1112,850,13),(1192,850,13),(1204,866,14),(1300,850,15),(1316,866,16),(696,838,10),(760,840,10),(806,842,9),(926,846,11)):plant(R.choice(pro),X(px,y),y,h)
for px in(472,490,542,560):plant(firs[0],X(px,890),890,8)
for px in(966,980,1040,1054):plant(firs[1],X(px,868),868,8)
for px,y in((330,884),(374,884),(842,846),(880,848)):plant(firs[2],X(px,y),y,7)
for x,y,z,h in blobs:
    if not bare:plant(R.choice(pro),x,y,h,z)
w_=Bag()
for i in range(100):x=-990+i*20;w_.box(x,787.5,-.6,20.2,1.6,2.3,['#c9bfae','#bdb3a3','#d3cab9'][i%3])
if snow:w_.box(0,788.2,1.7,1980,1.9,.6,'#ffffff')
for px in(1372,1410,230):x=X(px,780);w_.box(x,779,.7,2.4,17,.4,'#ffffff' if snow else '#d6b98a')
w_.obj('wall',V)
def pt(x,y,z,e,c='#ffcf8a',r=.6):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin(c)[:3];l.shadow_soft_size=r;o=link(bpy.data.objects.new('p',l));o.location=(x,y,z);o.lightgroup='lamp'
for i in range(10):a=2*math.pi*i/10+.3;pt(CX+math.cos(a)*108*ft,CY+math.sin(a)*108*ft,cz+140*ft,9000,'#ffe6bd',2.5)
for i in range(8):a=2*math.pi*i/8;pt(CX+math.cos(a)*92*ft,CY+math.sin(a)*92*ft,cz+232*ft,6500,'#fff0d2',2.5)
for x in(-160,-100,-30,30,100,160):pt(CX+x*ft,CY-(280 if abs(x)<60 else 130)*ft,cz+14*ft+6,5200,'#ffdfae',1.5)
for q in(-34,-12,12,34):pt(BX+q,BY-32,ground(BX,BY-32)+5,5200,'#ffe2b4',1.5)
for q in(-22,0,22):pt(OX+q,OY-22,oz+6,3000,'#ffe2b4',1.2)
pt(OX,OY-22,oz+26,2600,'#dfe9ff',1.5)
for a,b,h,e in((-4,-18,4,3600),(4,-18,16,3000),(0,0,47,2600)):pt(TX+a,TY+b,tz+h,e,'#ffd9a0',1)
for q in(-30,-10,10,30):pt(HX+q,HY-26,hz_+6,3600,'#ffcf94',1.2)
for q in(-36,-16,4,30):pt(KX+q,KY-28,kz+7,4600,'#ffd7a0',1.4);pt(KX+q,KY-34,kz+34,2600,'#ffd7a0',2)
for q in(-22,-8,8,22):pt(AX+q,AY-15,az_+4,2600,'#ffe2b4',1.2)
pt(AX,AY-2,az_+8,2200,'#ffd08a',1);pt(ux-9,uy-12,8,2200,'#ffcb82',1);pt(ux+14,uy-52,9,2000,'#ffcb82',1)
for q in(-18,0,18):pt(gx+q,gy-24,6,2600,'#ffc27a',1)
sm2=Bag();bulb=mat('bulb','#ffffff',.5,.2,0,'#ffd591',26);lb=Bag()
for i in range(34):px=20+i*49;x=X(px,794);z=ground(x,794);lb.ball(x,791.5,z+5,.6,'#ffffff',8,5);pt(x,791,z+5,700,'#ffc983',.5)
if not snow:
    pass
def string(p,q,n,sag=1.6):
    for i in range(n+1):t=i/n;lb.ball(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,p[2]+(q[2]-p[2])*t-sag*math.sin(t*math.pi),.42,'#ffffff',6,4)
PL=[(ux+10.6,uy-10,9.6),(ux+17.4,uy-24,9.6),(ux+10.6,uy-38,9.6),(ux+17.4,uy-52,9.6)]
for a in PL:sm2.tube((a[0],a[1],1.6),a,.26,.2,'#5a4a40',6)
for a,b in zip(PL[:-1],PL[1:]):string(a,b,12)
for a in((ux-4,uy-61.5,9),(ux+14,uy-61.5,9.4),(ux+32,uy-61.5,9)):sm2.tube((a[0],a[1],1.6),a,.26,.2,'#5a4a40',6)
string((ux-4,uy-61.5,9),(ux+14,uy-61.5,9.4),18);string((ux+14,uy-61.5,9.4),(ux+32,uy-61.5,9),18)
lb.obj('bulbs',bulb,group='lamp');sm2.obj('poles',V)
render(out,SPP)

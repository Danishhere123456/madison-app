# The right-hand page's land: the same ground and the same edges, with a pavilion, a picnic table and a hammock instead of the dock, the fire and the flamingos.
s=open('phone.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
r("FP=(wx(905,49.5),49.5)","FP=(wx(905,50),50)")
i=s.index("# ---- dock with a T at the end");j=s.index("# ---- lakeside chairs, a bench");s=s[:i]+"LP=[]\n"+s[j:]
i=s.index("for px,d,c,ro in((850,50.4");j=s.index("# a bench beside the stone path");s=s[:i]+'''BULB=[];SB=Bag()
# a white pavilion on the shore, with lights around its eaves
GZ=Bag();x,y=FP;z=hgt(x,y);wh='#fbf7ee';n8=8;R8=3.1;C8=lambda i,r:(x+math.cos(i*math.pi/4+.39)*r,y+math.sin(i*math.pi/4+.39)*r)
GZ.lathe(x,y,z-.1,[(R8+.45,0),(R8+.45,.30),(R8+.1,.34),(.01,.36)],8,'#d9d2c4');GZ.lathe(x,y,z+.2,[(R8+.1,0),(R8+.1,.25),(.01,.27)],8,'#efe8da')
for i in range(8):
    a,b=C8(i,R8-.15);GZ.cyl(a,b,z+.45,.13,3.0,wh,10);GZ.cyl(a,b,z+.45,.2,.16,wh,10);GZ.cyl(a,b,z+3.25,.2,.16,wh,10);p,q=C8(i+1,R8-.15)
    if i not in(5,6):
        GZ.tube((a,b,z+1.42),(p,q,z+1.42),.06,.06,wh,6);GZ.tube((a,b,z+.72),(p,q,z+.72),.05,.05,wh,6)
        for k in range(1,7):t=k/7;GZ.tube((a+(p-a)*t,b+(q-b)*t,z+.72),(a+(p-a)*t,b+(q-b)*t,z+1.42),.03,.03,wh,5)
    GZ.tube((a,b,z+3.42),(p,q,z+3.42),.09,.09,wh,6)
    for k in range(4):t=(k+.5)/4;u,v=a+(p-a)*t,b+(q-b)*t;SB.ball(u,v-.02,z+3.22,.085,'#fff1cf',8,6);BULB.append((u,v,z+3.22))
GZ.lathe(x,y,z+3.42,[(R8+.55,0),(R8+.5,.12),(R8*.62,1.0),(.55,1.75),(.5,1.8)],8,'#4f7f8c' if not snow else '#f8fbff');GZ.lathe(x,y,z+5.2,[(.5,0),(.5,.42),(.62,.46),(.05,1.05),(.02,1.5)],8,'#4f7f8c' if not snow else '#f8fbff');GZ.lathe(x,y,z+5.2,[(.52,0),(.52,.4)],8,wh)
GZ.obj('pavilion',V)
pt(x,y,z+2.9,620,'#ffcf8f',.4)
# a picnic table with a striped umbrella; in winter the umbrella is put away
PT_=Bag();a,b=wx(720,47),47;zz=hgt(a,b);wd='#b9814b' if not snow else '#ffffff';PT_.box(a,b,zz+.86,2.6,1.0,.07,wd);[PT_.box(a,b+q,zz+.5,2.6,.32,.06,wd) for q in(-.85,.85)]
for q in(-1,1):PT_.tube((a+q*.95,b-.8,zz),(a+q*.95,b+.3,zz+.88),.05,.05,'#8a5f38',6);PT_.tube((a+q*.95,b+.8,zz),(a+q*.95,b-.3,zz+.88),.05,.05,'#8a5f38',6)
if not bare:
    PT_.cyl(a,b,zz,.045,3.0,'#efe8da',8)
    for i in range(12):
        t0,t1=i*.5236,(i+1)*.5236;PT_.add([(a+math.cos(t0)*1.75,b+math.sin(t0)*1.75,zz+2.35),(a+math.cos(t1)*1.75,b+math.sin(t1)*1.75,zz+2.35),(a,b,zz+3.05)],[(0,1,2)],'#d9482f' if i%2 else '#fff6e6')
else:PT_.cyl(a-.4,b,zz+.93,.09,.22,'#c5202a',10);PT_.cyl(a+.3,b-.1,zz+.93,.09,.22,'#3b7fc4',10)
PT_.obj('table',V)
# a hammock between two posts, a bird bath
HM=Bag();u,v=wx(1085,43),43;zz=hgt(u,v)
for q in(-1,1):HM.cyl(u+q*1.7,v,zz,.09,1.9,'#7a5a3e',9)
P0=None
for i in range(15):
    t=i/14;xx=u-1.6+3.2*t;sag=1.55-.95*(1-(2*t-1)**2);w2=.08+.42*math.sin(math.pi*t)**.6
    P1=((xx,v-w2,zz+sag+.05),(xx,v,zz+sag-.08),(xx,v+w2,zz+sag+.05))
    if P0:HM.add([P0[0],P1[0],P1[1],P0[1]],[(0,1,2,3)],['#f2b42c','#d9482f','#fff3dc','#3f8f5a'][i%4]);HM.add([P0[1],P1[1],P1[2],P0[2]],[(0,1,2,3)],['#f2b42c','#d9482f','#fff3dc','#3f8f5a'][i%4])
    P0=P1
HM.obj('hammock',V);BB=Bag();u,v=wx(1000,33),33;zz=hgt(u,v);BB.lathe(u,v,zz,[(.32,0),(.30,.08),(.12,.2),(.10,.75),(.2,.88),(.52,1.0),(.55,1.08),(.46,1.05),(.02,1.0)],14,'#cfc8bb' if not snow else '#eaf0f6');BB.obj('bath',V,True)
'''+s[j2:] if (j2:=s.index("# a bench beside the stone path")) else s
i=s.index("def flam(px,d,rot,k=1):");j=s.index("import json\nif len(sys.argv)>5:");s=s[:i]+s[j:]
r("(1062,31),31","(1062,31),31") if 0 else None
s=s.replace("pt(FP[0],FP[1],hgt(*FP)+.55,900,'#ff9a48',.3)","0")
r("def clear(x,y,m=0):","def clear(x,y,m=0):\n    if math.hypot(x-wx(720,47),y-47)<1.9 or math.hypot(x-FP[0],y-FP[1])<3.9:return False",1)
open('phoneb.py','w').write(s)

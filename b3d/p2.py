s=open('phone.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a));s=s.replace(a,b)
r("**2*.55","**2*.12");r("np.linspace(14.5,40,170","np.linspace(12.2,40,190");r("dmin=15,","dmin=12.4,");r("border(96,614,","border(96,612,")
r("(560,43,.8),(1120,44,.85)):bush(px,d,rr,G","(500,40,.75),(1190,39,.8),(655,26,.42),(850,24,.46)):bush(px,d,rr,G")
r("for px,d,rr in((410,22,.95),(1245,23.5,1.0),(560,43,.8),(1120,44,.85)):\n            x=wx","for px,d,rr in((410,22,.95),(1245,23.5,1.0),(500,40,.75),(1190,39,.8),(655,26,.42),(850,24,.46)):\n            x=wx")
r("((495,24),(1165,26),(735,21),(1010,21),(880,36),(600,33))","((495,24),(1165,26),(640,18.5),(1030,19.5),(930,34),(585,31),(1105,15.5),(520,15))")
r("y=15.2;k=0","y=12.6;k=0")
r("SS.obj('steps',V)","""SS.obj('steps',V)
# small lanterns along both sides of the stone path
LA=Bag();LG=Bag()
for i,y in enumerate((15.5,20,25.5,32,39.5,48)):
    for sd in(-1,1):
        x=x2(y+ (1.2 if sd>0 else 0))+sd*1.5;yy=y+(1.2 if sd>0 else 0);z=hgt(x,yy);LA.box(x,yy,z,.24,.24,.05,'#2f3b40');[LA.box(x+a*.10,yy+b*.10,z+.05,.025,.025,.34,'#2f3b40') for a in(-1,1) for b in(-1,1)];LA.prism(x,yy,z+.38,.30,.30,.13,'#2f3b40' if not snow else '#ffffff',0,.14);LG.cyl(x,yy,z+.06,.065,.22,'#fff4d8',9);pt(x,yy-.1,z+.36,46,r=.08);PL.append((x,yy,z+.18))
LA.obj('lanterns',V)""")
r("SS=Bag();y=12.6","PL=[];SS=Bag();y=12.6")
r("SB.obj('bulbs'","LG.obj('lanternglow',mat('gl','#fff1d0',.4,.3,0,'#ffcf86',7),True,group='lamp');SB.obj('bulbs'")
r("'bulbs':[pj(*b) for b in BULB],","'bulbs':[pj(*b) for b in BULB],'lanterns':[pj(*b) for b in PL],")
i=s.index("def pt(x,y,z,e,c=");j=s.index("\n",i);d=s[i:j+1];s=s[:i]+s[j+1:];k=s.index("# ---- dock with a T at the end");s=s[:k]+d+s[k:]
open('phone.py','w').write(s)

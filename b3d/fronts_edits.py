# ---- State Street: the street itself runs on to our feet
cut("land(fn,1300,c='#edf2f7' if S.snow else '#cdbfa6',top=1.0,wallc=('#cbbfa8','#beb198','#d6cab4'));hills(1500,.6)","ground(fn,7.0,1300,c='#edf2f7' if S.snow else '#cdbfa6');hills(1500,.6)")
cut("plaza(-60,-4.7,34.6,56,'#d5c8b0');plaza(4.7,60,34.6,72,'#d5c8b0')","plaza(-60,-4.7,7.0,56,'#d5c8b0');plaza(4.7,60,7.0,72,'#d5c8b0')")
cut("ys=np.linspace(35.2,470,110);A([(q*4.6,y,fn(0,y)+.03)","ys=np.geomspace(7.0,470,110);A([(q*4.6,y,fn(0,y)+.03)")
cut("for y in np.arange(37,160,4.2):A(","for y in []:A(")
i=SRC.index("    st.put();st=Site('shore')\n    for i in range(2):st.V.box(0,34.5");j=SRC.index("# ---------- 5: Tenney Park");SRC=SRC[:i]+"    st.put()\n"+SRC[j:]
# ---- Bascom Hill: the walk, Park Street and the crossing
cut("land(fn,900);hills(1500,.6)\n    b=bascom()","ground(fn,20,900);hills(1500,.6)\n    b=bascom()")
cut("lamps_along(9,120,1400,86.9+0,3.6,520)","lamps_along(9,120,1400,87.6,3.6,520)")
# ---- Camp Randall: the corner of the street
cut("land(fn,900);hills(1500,.5);a=arch();a.put(ax,ay,fn(ax,ay-3)-.05,-.10,1.0);t=stadium();t.put(X(830,236),236,fn(0,236)-.5)","ground(fn,10,900);hills(1500,.5);a=arch2();a.put(ax,ay,fn(ax,ay-3)-.05,-.10,1.0);sprinkle('oak',60,560,1240,150,240,13,18,ok=lambda x,d:True,seed=88)")
cut("x,y=X(560,56),56;z=fn(x,y);[[s.MT.tube","x,y=X(640,55),55;z=fn(x,y);[[s.MT.tube")
cut("sprinkle('bush',46,-20,1520,44.8,45.6,.5,.9,ok=lambda x,d:abs(x-ax)>4,seed=85);","")
cut("path([(ax-.2,44.8),(ax-.2,50),","path([(ax-.2,47.6),(ax-.2,50),")
cut("for u,d in((690,50.5),(1095,50.5),(420,52),(1340,52)):","for u,d in((700,50.5),(1092,50.5),(420,52),(1340,52)):")
# ---- the Red Gym: Library Mall and Langdon Street in front, the lake behind
i=SRC.index("def gym_scene():");j=SRC.index("# ---------- 1: the skyline");SRC=SRC[:i]+SRC[j:]
# ---- the Thai Pavilion: its pool
cut("land(fn,420,shore='wall',top=.8,wallc=('#bdb9b0','#b0aca2','#c8c4bb'));hills(800,.8)","ground(fn,9,420);hills(800,.8)")
cut("fn=lambda x,y:.8+.5*sm((y-58)/14)+1.6*sm((y-75)/60);","fn=lambda x,y:(.8+.5*sm((y-58)/14)+1.6*sm((y-75)/60)) if y>34.9 else (.62-.95*(sm((y-15.6)/.5)*sm((10.1-abs(x-X(890,24)*1.0))/.3)*sm((34.4-y)/.3)));")
cut("sprinkle('grass',360,-20,1520,35.4,48,.2,.4,ok=ok,seed=52)","sprinkle('grass',360,-20,1520,35.4,48,.2,.4,ok=ok,seed=52)")
# ---- Allen Centennial Garden
i=SRC.index("def allen_scene():");j=SRC.index("# ---------- 8: Camp Randall");ALLEN=SRC[i:j];SRC=SRC[:i]+SRC[j:]
# ---- Tenney Park: a lagoon with a near bank
cut("land(fn,500,shore='rocks',skip=lambda x:abs(x-bx_)<8.6);hills(900,.9);p=Bag();p.add([(bx_-40,39.4,-.12),(bx_+40,39.4,-.12),(bx_+40,100,-.12),(bx_-40,100,-.12)],[(0,1,2,3)],'#dfeaf2' if S.snow else '#4f8fb0');m=mat('pond','#dfeaf2' if S.snow else '#3f7f9f',.5 if S.snow else .08,.6);tag('pond');p.obj('pond',m)","ground(lambda x,y:fn(x,y) if y>36 else bank(x,y),9,500);hills(900,.9);lagoon(bx_)")
cut("b=stonebridge();b.put(bx_,by,0)","b=stonebridge2();b.put(bx_,by,0)")
cut("side=sm((a-W_)/5.0)","side=sm((a-W_)/5.0)*sm((y-37.5-1.2*math.sin(x*.5)-.8*math.sin(x*.21+1))/2.2)")
# ---- Monona Terrace: rocks along the water, the path of the lake loop above them
cut("land(fn,1200,top=1.6,wallc=('#d9d4c6','#cfc9ba','#e0dbce'));hills(1300,.6)\n    c=capitol();cx,cy=X(905,346)","land(fn,1200,shore='rocks',skip=lambda x:abs(x-X(905,216))<70);hills(1300,.6);shorewall(X(905,216),140)\n    c=capitol();cx,cy=X(905,346)")
cut("lamps_along(13,-20,1520,217.6,5.2,1500)","path([(X(-40,220),220.2),(X(400,220),220.2),(X(900,219),219.2),(X(1540,220),220.2)],3.2,'#d8d2c4');lamps_along(13,-20,1520,218.4,5.2,1500)")
cut("gym=gym_scene)","gym=None)");cut("allen=allen_scene,","");cut("SCENES=dict(skyline=skyline_scene,","SCENES=dict(")
# ---- the camera now looks straight down the axis of each place
cut("start(S.q,S.sc,9,82)","start(S.q,S.sc,9,82,pu=850)");cut("start(S.q,S.sc,5,44)","start(S.q,S.sc,5,44,pu=895)");cut("start(S.q,S.sc,4.6,34)","start(S.q,S.sc,4.6,34,pu=890)");cut("start(S.q,S.sc,4.4,40)","start(S.q,S.sc,4.4,40,pu=880)")
i=SRC.index("def skyline_scene():");j=SRC.index("SCENES=dict(");SRC=SRC[:i]+SRC[j:]
cut("land(fn,1200,shore='rocks',skip=lambda x:abs(x-X(905,216))<70)","land(fn,1200,shore='none');rip(lambda x:abs(x-X(905,216))<70,216)")
cut("l.put(lx,ly,fn(lx,ly),0,.92)","l.put(lx,ly,fn(lx,ly),0,1.4)")
cut("s.put(X(1290,96),96,fn(X(1290,96),96)-.2,-.18,1.0)","s.put(X(1175,92),92,fn(X(1175,92),92)-.2,-.16,1.0)")

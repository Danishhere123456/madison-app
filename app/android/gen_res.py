# Writes the widget layouts: each in light ink for dark skies and dark ink for bright ones.
import os
R=os.path.dirname(os.path.abspath(__file__))+'/res/';X='xmlns:android="http://schemas.android.com/apk/res/android"'
for d in('layout','drawable','drawable-nodpi','values','xml','mipmap-anydpi-v26','mipmap-xxxhdpi','anim'):os.makedirs(R+d,exist_ok=True)
def w(p,s):open(R+p,'w').write('<?xml version="1.0" encoding="utf-8"?>\n'+s+'\n')
MP='android:layout_width="match_parent" android:layout_height="match_parent"';WC='android:layout_width="wrap_content" android:layout_height="wrap_content"'
VEC=f'<vector {X} android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">'
def stroke(d,c,sw):return f'<path android:pathData="{d}" android:strokeColor="{c}" android:strokeWidth="{sw}" android:strokeLineCap="round" android:strokeLineJoin="round" android:fillColor="#00000000"/>'
DISC='M12,12m-12,0a12,12 0 1,0 24,0a12,12 0 1,0 -24,0'
def F(f):return f'android:format12Hour="{f}" android:format24Hour="{f}"'
MA='android:timeZone="America/Chicago"';KA='android:timeZone="Asia/Karachi"';MED='sans-serif-medium'
INK={'l':('#FFFFFFFF','#E6FFFFFF','#B00A0E30','#38182050','#2EFFFFFF','#B3141A44','#FFFFD07A','#FF3A2608'),'d':('#FF1B2A3C','#E01B2A3C','#D9FFFFFF','#66FFFFFF','#73FFFFFF','#D9F6FAFD','#FF0F7A68','#FFFFFFFF')}
for k,(ink,sub,sh,glass,line,panel,on,oi) in INK.items():
    for n,c in(('pill',glass),('panel',panel)):w(f'drawable/{n}_{k}.xml',f'<shape {X}><solid android:color="{c}"/><corners android:radius="20dp"/><stroke android:width="1dp" android:color="{line}"/></shape>')
    w(f'drawable/ok_{k}.xml',VEC+stroke('M5,12.5l4.5,4.5L19,7.5',ink,2.8)+'</vector>')
    w(f'drawable/shut_{k}.xml',VEC+stroke('M6,6l12,12M18,6l-12,12',sub,2.4)+'</vector>')
    for n,c in(('now',ink),('done',on)):w(f'drawable/{n}_{k}.xml',f'<shape {X} android:shape="oval"><solid android:color="#00000000"/><stroke android:width="2dp" android:color="{c}"/></shape>')
    w(f'drawable/tick_{k}.xml',VEC+f'<path android:pathData="{DISC}" android:fillColor="{on}"/>'+stroke('M6.5,12.6l3.8,3.8L17.6,8.8',oi,3.2)+'</vector>')
    line2='#73FFFFFF' if k=='l' else '#591B2A3C'
    S=f'android:shadowColor="{sh}" android:shadowRadius="5" android:shadowDx="0" android:shadowDy="0.6" android:includeFontPadding="false" android:maxLines="1"'
    def T(tag,i,size,col,fam,more=''):return f'<{tag} android:id="@+id/{i}" {WC} android:textSize="{size}dp" android:textColor="{col}" android:fontFamily="{fam}" {S} {more}/>'
    def block(i,big,sm,lb,tz,extra=''):
        top=T('TextClock',f't{i}',big,ink,'sans-serif-light',F('h:mm')+' '+tz)+T('TextClock',f'a{i}',sm,sub,MED,F('a')+' android:layout_marginStart="3dp" '+tz)
        up='android:layout_marginTop="%ddp"'%(-2 if big<40 else 1);low=T('TextView','n1',lb,sub,MED,'android:text="Madison" android:maxWidth="112dp" android:ellipsize="end" '+up) if i==1 else T('TextClock','n2',lb,sub,MED,F("'Lahore,' EEEE")+' '+up+' '+tz)
        return f'<LinearLayout {WC} android:orientation="vertical" {extra}><LinearLayout {WC} android:orientation="horizontal" android:baselineAligned="true">{top}</LinearLayout>{low}</LinearLayout>'
    def pill(h,fs,m):
        im=f'<ImageView android:id="@+id/em" android:layout_width="{h-8}dp" android:layout_height="{h-8}dp" android:src="@drawable/em_isha"/>'
        t1=T('TextView','pname',fs,ink,MED,'android:layout_marginStart="7dp" android:textStyle="bold"');t2=T('TextView','pleft',fs,sub,MED,'android:layout_marginStart="5dp" android:layout_marginEnd="6dp"')
        ok=f'<ImageView android:id="@+id/pok" android:layout_width="{h-4}dp" android:layout_height="{h-4}dp" android:padding="{4 if h<34 else 5}dp" android:src="@drawable/ok_{k}" android:contentDescription="Mark as prayed"/>'
        return f'<LinearLayout android:id="@+id/pill" android:layout_width="wrap_content" android:layout_height="{h}dp" android:layout_marginTop="{m}dp" android:orientation="horizontal" android:gravity="center_vertical" android:background="@drawable/pill_{k}" android:paddingStart="4dp" android:paddingEnd="3dp">{im}{t1}{t2}{ok}</LinearLayout>'
    def five(cell,ic,m):
        s=f'<LinearLayout android:id="@+id/five" android:layout_width="match_parent" android:layout_height="{cell}dp" android:layout_gravity="top" android:layout_marginStart="{m}dp" android:layout_marginEnd="{m}dp" android:orientation="horizontal" android:gravity="center_vertical" android:background="@drawable/panel_{k}" android:visibility="gone">'
        for i,p in enumerate(['fajr','dhuhr','asr','maghrib','isha']):
            s+=f'<LinearLayout android:id="@+id/p{i}" android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="1" android:orientation="vertical" android:gravity="center"><FrameLayout android:layout_width="{ic+8}dp" android:layout_height="{ic+6}dp"><ImageView android:layout_width="{ic}dp" android:layout_height="{ic}dp" android:layout_gravity="center" android:src="@drawable/em_{p}" android:padding="2dp"/><ImageView android:id="@+id/r{i}" android:layout_width="{ic+4}dp" android:layout_height="{ic+4}dp" android:layout_gravity="center" android:src="@drawable/done_{k}" android:visibility="invisible"/><ImageView android:id="@+id/k{i}" android:layout_width="14dp" android:layout_height="14dp" android:layout_gravity="bottom|end" android:src="@drawable/tick_{k}" android:visibility="gone"/></FrameLayout>'
            s+=f'<TextView {WC} android:text="{p.capitalize()}" android:textSize="11.5dp" android:textColor="{ink}" android:fontFamily="{MED}" android:textStyle="bold" android:includeFontPadding="false" android:layout_marginTop="2dp"/><TextView android:id="@+id/w{i}" {WC} android:maxLines="1" android:textSize="10.5dp" android:textColor="{sub}" android:fontFamily="{MED}" android:includeFontPadding="false" android:layout_marginTop="1dp"/></LinearLayout>'
        return s+f'<ImageView android:id="@+id/shut" android:layout_width="38dp" android:layout_height="match_parent" android:padding="12dp" android:scaleType="fitCenter" android:src="@drawable/shut_{k}" android:contentDescription="Close"/></LinearLayout>'
    def say(m):return f'<TextView android:id="@+id/say" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_gravity="bottom" android:layout_margin="{m}dp" android:background="@drawable/panel_{k}" android:paddingStart="14dp" android:paddingEnd="14dp" android:paddingTop="9dp" android:paddingBottom="10dp" android:textSize="13dp" android:textColor="{ink}" android:fontFamily="{MED}" android:maxLines="4" android:ellipsize="end" android:visibility="gone"/>'
    pic=f'<ImageView android:id="@+id/beat" android:layout_width="1dp" android:layout_height="1dp" android:importantForAccessibility="no"/><ImageView android:id="@+id/base" {MP} android:scaleType="fitXY"/><FrameLayout android:id="@+id/box" {MP}/><FrameLayout android:id="@+id/fx" {MP}/><FrameLayout android:id="@+id/zones" {MP}/>'
    # The two halves of the two-page view keep straight edges where they meet: a widget that looks after its own outline is not rounded off by the home screen.
    own=lambda s:f'<FrameLayout {X} android:id="@android:id/background" android:clipToOutline="true" {MP}>{s.replace(" "+X,"")}</FrameLayout>'
    if k=='l':w('layout/view_right.xml',own(f'<FrameLayout {X} android:id="@+id/root" {MP}>{pic}{say(7)}</FrameLayout>'))
    def day(z):return T('TextClock','day',z,sub,MED,F('EEEE d MMMM')+' android:layout_marginTop="1dp" '+MA)
    gap=lambda n:f'android:layout_marginStart="{n}dp"'
    under=lambda p:f'<FrameLayout android:id="@+id/fives" {MP}>{p}</FrameLayout>'
    # what the weather is about to do: a small moving symbol, its name and the hours that are left. In the tall view it stands under the temperatures, in the wide one its words stand beside it.
    def soon(end):
        two=T('TextView','sname',11.5,ink,MED,'android:textStyle="bold"')+T('TextView','sin',11.5,sub,MED,'android:layout_marginTop="0.5dp"')
        return f'<FrameLayout android:id="@+id/soonbox" {MP}><LinearLayout android:id="@+id/soon" android:layout_width="wrap_content" android:layout_height="38dp" android:layout_gravity="top|end" android:layout_marginEnd="{end}dp" android:orientation="horizontal" android:gravity="center_vertical" android:background="@drawable/pill_{k}" android:paddingStart="6dp" android:paddingEnd="11dp" android:visibility="gone"><FrameLayout android:id="@+id/spic" android:layout_width="33dp" android:layout_height="33dp"/><LinearLayout {WC} android:orientation="vertical" android:layout_marginStart="4dp">{two}</LinearLayout></LinearLayout></FrameLayout>'
    def temps(top,end,more=''):return f'<LinearLayout android:id="@+id/wx" {WC} android:layout_gravity="top|end" android:layout_marginTop="{top}dp" android:layout_marginEnd="{end}dp" android:orientation="vertical" android:gravity="end" android:visibility="gone"><LinearLayout {WC} android:orientation="horizontal" android:gravity="center_vertical">'+T('TextView','tf',14,ink,MED)+f'<FrameLayout android:layout_width="1.2dp" android:layout_height="11dp" android:layout_marginStart="7dp" android:layout_marginEnd="7dp" android:layout_marginTop="1dp" android:background="{line2}"/>'+T('TextView','tc',14,ink,MED)+'</LinearLayout>'+T('TextView','tl',11.5,sub,MED,'android:layout_marginTop="2dp"')+more+'</LinearLayout>'
    def head(z,c,a,n,g,m,p):return f'<LinearLayout {WC} android:orientation="vertical" {m}><LinearLayout android:id="@+id/head" {WC} android:orientation="vertical">{day(z)}</LinearLayout><LinearLayout android:id="@+id/clocks" {WC} android:orientation="horizontal" android:layout_marginTop="{-1 if c<40 else 6}dp">{block(1,c,a,n,MA)}{block(2,c,a,n,KA,gap(g))}</LinearLayout>{p}</LinearLayout>'
    wide=f'<FrameLayout {X} android:id="@+id/root" {MP}>{pic}'+head(12.5,28,10.5,11,16,'android:layout_marginStart="14dp" android:layout_marginTop="7dp"',pill(28,12,6))+temps(9.5,14).replace('android:orientation="vertical" android:gravity="end"','android:orientation="horizontal" android:gravity="center_vertical"').replace('android:layout_marginTop="2dp"','android:layout_marginStart="9dp"')+soon(11)+under(five(74,26,7))+say(7)+'</FrameLayout>';w(f'layout/view_wide_{k}.xml',wide);w(f'layout/view_left_{k}.xml',own(wide))
    w(f'layout/view_tall_{k}.xml',f'<FrameLayout {X} android:id="@+id/root" {MP}>{pic}'+head(16,45,15,13.5,24,'android:layout_marginStart="18dp" android:layout_marginTop="15dp"',pill(34,14,9))+temps(16,18)+soon(14)+under(five(84,34,10))+say(10)+'</FrameLayout>')
w('layout/frame.xml',f'<ImageView {X} android:id="@+id/pic" {MP} android:scaleType="fitXY"/>')
w('layout/flip_loop.xml',f'<ViewFlipper {X} android:id="@+id/flip" {MP} android:autoStart="true" android:flipInterval="3200" android:inAnimation="@anim/in" android:outAnimation="@anim/out"/>')
w('layout/flip_act.xml',f'<ViewFlipper {X} android:id="@+id/flip" {MP} android:autoStart="true" android:flipInterval="68"/>')
# The lake in motion: a strip a quarter of the picture high. Its place is set in 128ths of the height, by showing or hiding spacers that weigh 64, 32, 16 and so on, so it always lines up with the picture however large the widget really is.
sp=lambda c:''.join(f'<TextView android:id="@+id/{c}{n}" android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="{n}" android:visibility="gone"/>' for n in(64,32,16,8,4,2,1))
w('layout/flip_lake.xml',f'<LinearLayout {X} {MP} android:orientation="vertical">{sp("u")}<ViewFlipper android:id="@+id/flip" android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="32" android:autoStart="true" android:flipInterval="100"/>{sp("d")}</LinearLayout>')
# Weather and birds, drawn by the home screen itself at full smoothness: small endless drawings laid over the picture.
import random
AA='xmlns:aapt="http://schemas.android.com/aapt"'
def anim(t,l):return f'<target android:name="{t}"><aapt:attr name="android:animation"><set>'+''.join(f'<objectAnimator android:propertyName="{pn}" android:duration="{d}" android:valueFrom="{a}" android:valueTo="{b}" android:valueType="{"pathType" if pn=="pathData" else "floatType"}" android:repeatCount="infinite" android:repeatMode="{m}" android:startOffset="{o}" android:interpolator="{i}"/>' for pn,a,b,d,m,o,i in l)+'</set></aapt:attr></target>'
LIN='@android:anim/linear_interpolator';SOFT='@android:anim/accelerate_decelerate_interpolator'
def fx(n,W_,H_,body,an):
    w(f'drawable/{n}.xml',f'<animated-vector {X} {AA}><aapt:attr name="android:drawable"><vector android:width="{W_}dp" android:height="{H_}dp" android:viewportWidth="{W_}" android:viewportHeight="{H_}">{body}</vector></aapt:attr>{an}</animated-vector>')
    w(f'layout/{n}.xml',f'<ProgressBar {X} {MP} android:indeterminate="true" android:indeterminateDrawable="@drawable/{n}" android:indeterminateTint="@null" android:maxWidth="4000dp" android:maxHeight="4000dp" android:minWidth="10dp" android:minHeight="10dp" android:background="@null" android:importantForAccessibility="no"/>')
dot=lambda x,y,r:f'M{x-r:.1f},{y:.1f}a{r},{r} 0 1,0 {2*r},0a{r},{r} 0 1,0 -{2*r},0z'
for tag,W_,H_ in(('w',360,218),('t',360,452)):
    A_=W_*H_/78480
    def fall(n,layers,shape,color,seed,sway=True,slant=0,stroke_=None):
        R=random.Random(seed);b='';an=''
        for k,(cnt,r,sec,al) in enumerate(layers):
            pts=[(R.uniform(-14,W_+14),R.uniform(0,H_)) for _ in range(int(cnt*A_))];d=''.join(shape(x,y+o,r) for o in(0,-H_) for x,y in pts)
            pa=f'android:strokeColor="{color}" android:strokeWidth="{r}" android:strokeAlpha="{al}" android:strokeLineCap="round"' if stroke_ else f'android:fillColor="{color}" android:fillAlpha="{al}"'
            b+=f'<group android:name="s{k}"><group android:name="g{k}"><path android:pathData="{d}" {pa}/></group></group>';an+=anim(f'g{k}',[('translateY',0,H_,int(sec*1000*H_/218),'restart',0,LIN)])
            if sway:an+=anim(f's{k}',[('translateX',-5-k*2,6+k*2,3100+900*k,'reverse',0,SOFT)])
        fx(f'{n}_{tag}',W_,H_,b,an)
    fall('fx_snow',[(34,.9,17,.75),(24,1.4,11,.9),(11,2.1,7.5,.95)],dot,'#FFFFFF',5);fall('fx_snow2',[(60,1.0,13,.8),(34,1.6,8.5,.9),(16,2.4,6,.95)],dot,'#FFFFFF',9)
    line=lambda n:lambda x,y,r:f'M{x:.1f},{y:.1f}l-{n*.13:.1f},-{n}'
    fall('fx_rain',[(46,.6,.95,.42),(24,.9,.62,.55)],line(9),'#DCE8F6',7,False,1,True);fall('fx_rain2',[(90,.7,.72,.5),(46,1.1,.46,.62)],line(13),'#DCE8F6',8,False,1,True)
    # a few leaves in autumn, petals in spring, each on its own way down
    for n,cols,z,pd in(('fx_leaf',['#E8862E','#CF4A2C','#F2B83C','#B8402A','#DD6F2B'],.8,'M0,-6C3,-5 5,-2 4.5,1C4,4 1.5,5.5 0,6C-1.5,5.5 -4,4 -4.5,1C-5,-2 -3,-5 0,-6Z'),('fx_petal',['#FFC6D8','#FFDFE9','#FFF4F7','#FFB0C9','#FFD3E1'],.7,'M0,-4C3,-4.5 4,-1 2.5,2C1.6,3.6 .6,4 0,3C-.6,4 -1.6,3.6 -2.5,2C-4,-1 -3,-4.5 0,-4Z')):
        RR=random.Random(3);b='';an=''
        for k in range(8 if tag=='w' else 14):
            x=RR.uniform(10,W_-10);d_=int(RR.uniform(8,14)*1000*H_/218);b+=f'<group android:name="y{k}" android:translateX="{x:.0f}" android:translateY="-20"><group android:name="r{k}" android:scaleX="{z}" android:scaleY="{z}"><path android:pathData="{pd}" android:fillColor="{cols[k%5]}"/></group></group>'
            an+=anim(f'y{k}',[('translateY',-14,H_+14,d_,'restart',int(RR.uniform(0,9000)),LIN),('translateX',f'{x-16:.0f}',f'{x+20:.0f}',int(RR.uniform(2300,3900)),'reverse',0,SOFT)])+anim(f'r{k}',[('rotation',-70,80,int(RR.uniform(1500,2900)),'reverse',0,SOFT),('scaleX',z,-z*.6,int(RR.uniform(1300,2500)),'reverse',0,SOFT)])
        fx(f'{n}_{tag}',W_,H_,b,an)
    # stars that twinkle at night, only high in the sky
    RR=random.Random(12);b='';an=''
    for k in range(7):
        d=''
        for _ in range(3 if tag=='w' else 4):
            x,y,r=RR.uniform(6,W_-6),RR.uniform(4,H_*(.36 if tag=='w' else .44)),RR.uniform(1.3,2.7);q=r*.16;d+=f'M{x:.1f},{y-r:.1f}L{x+q:.2f},{y-q:.2f}L{x+r:.1f},{y:.1f}L{x+q:.2f},{y+q:.2f}L{x:.1f},{y+r:.1f}L{x-q:.2f},{y+q:.2f}L{x-r:.1f},{y:.1f}L{x-q:.2f},{y-q:.2f}Z'
        b+=f'<path android:name="p{k}" android:pathData="{d}" android:fillColor="#FFF6DC" android:fillAlpha="0"/>';an+=anim(f'p{k}',[('fillAlpha',0,.95,1500+k*430,'reverse',k*350,SOFT)])
    fx(f'fx_stars_{tag}',W_,H_,b,an)
    # a line of white birds that crosses the sky now and then
    UP='M-6.5,-3.6C-4.5,-4.6 -2,-2 0,0C2,-2 4.5,-4.6 6.5,-3.6C4.5,-3.4 2.4,-.6 0,1.5C-2.4,-.6 -4.5,-3.4 -6.5,-3.6Z';DN='M-6.2,3.2C-4.6,.4 -2.2,-.8 0,0C2.2,-.8 4.6,.4 6.2,3.2C4.4,1.6 2.2,1 0,1.6C-2.2,1 -4.4,1.6 -6.2,3.2Z';b='<group android:name="fly" android:translateX="-90" android:translateY="%d"><group android:name="bob">'%(H_*(.35 if tag=='w' else .42));an=''
    for k in range(5):b+=f'<group android:translateX="{-k*15}" android:translateY="{(k%2)*2.4+k*1.1:.1f}" android:scaleX="{.78-.03*k:.2f}" android:scaleY="{.78-.03*k:.2f}"><path android:name="b{k}" android:pathData="{UP}" android:fillColor="#FFFFFF"/></group>';an+=anim(f'b{k}',[('pathData',UP,DN,430+k*17,'reverse',k*90,SOFT)])
    fx(f'fx_birds_{tag}',W_,H_,b+'</group></group>',an+anim('fly',[('translateX',-20,W_*2.3,46000,'restart',2500,LIN)])+anim('bob',[('translateY',-4,5,5200,'reverse',0,SOFT)]))
# The weather symbols, each a small endless drawing.
import wxicons as WI
IP={'lin':LIN,'soft':SOFT,'in':'@android:anim/accelerate_interpolator'}
def drawn(n,W_,H_,L):
    """A drawing out of parts that move by themselves."""
    b='';an=''
    for i,q in enumerate(L):
        g=[(pn,x,y,d,m,o,IP[ip]) for pn,x,y,d,m,o,ip in q['anim'] if not pn.endswith('Alpha')];f=[(pn,x,y,d,m,o,IP[ip]) for pn,x,y,d,m,o,ip in q['anim'] if pn.endswith('Alpha')];pv=q['pivot']
        at=f'android:pathData="{q["d"]}"'+(f' android:fillColor="{q["fill"]}" android:fillAlpha="{q["alpha"]}"' if q['fill'] else '')+(f' android:strokeColor="{q["stroke"]}" android:strokeWidth="{q["w"]}" android:strokeAlpha="{q["alpha"]}" android:strokeLineCap="round" android:strokeLineJoin="round"' if q['stroke'] else '')
        gr=q['grad'];x0,y0,x1,y1=q.get('gbox') or (0,8,0,30)
        inner=f'<aapt:attr name="android:fillColor"><gradient android:type="linear" android:startX="{x0}" android:startY="{y0}" android:endX="{x1}" android:endY="{y1}" android:startColor="{gr[0]}" android:endColor="{gr[1]}"/></aapt:attr>' if gr else ''
        b+=f'<group android:name="g{i}"'+(f' android:pivotX="{pv[0]}" android:pivotY="{pv[1]}"' if pv else '')+f'><path android:name="p{i}" {at}>{inner}</path></group>';an+=(anim(f'g{i}',g) if g else '')+(anim(f'p{i}',f) if f else '')
    if not an:an=anim('g0',[('translateX',0,.4,4000,'reverse',0,SOFT)])
    fx(n,W_,H_,b,an)
for k in WI.KINDS:
    for m in 'ld':drawn(f'wx_{k}_{m}',48,48,WI.icon(k,m))
for n in WI.MOVES:
    W_,H_,L=WI.scene(n)
    if 'birds' in L[0]:
        q=L[0];b=f'<group android:name="fly" android:translateX="-60" android:translateY="{H_*.42}"><group android:name="bob">';an=''
        for i,(x,y,z) in enumerate(q['birds']):b+=f'<group android:translateX="{x}" android:translateY="{y:.1f}" android:scaleX="{z:.2f}" android:scaleY="{z:.2f}"><path android:name="b{i}" android:pathData="{q["up"]}" android:fillColor="#FFFFFF"/></group>';an+=anim(f'b{i}',[('pathData',q['up'],q['dn'],400+i*23,'reverse',i*90,SOFT)])
        fx(n,W_,H_,b+'</group></group>',an+anim('fly',[('translateX',-20,W_+60,27000,'restart',900,LIN)])+anim('bob',[('translateY',-5,6,4700,'reverse',0,SOFT)]))
    else:drawn(n,W_,H_,L)
w('layout/pad.xml',f'<FrameLayout {X} android:id="@+id/pad" {MP}/>')
w('drawable/dot.xml',f'<shape {X}><solid android:color="#00000000"/><size android:width="1dp" android:height="1dp"/></shape>')
w('layout/zone.xml',f'<FrameLayout {X} android:id="@+id/pad" {MP}><TextView android:id="@+id/hit" {MP}/></FrameLayout>')
for n,a,b in(('in',0,1),('out',1,0)):w(f'anim/{n}.xml',f'<alpha {X} android:fromAlpha="{a}" android:toAlpha="{b}" android:duration="1300" android:interpolator="@android:anim/linear_interpolator"/>')
w('drawable/ic_add.xml',VEC+stroke('M12,5v14M5,12h14','#FF3A2608',2.6)+'</vector>');w('drawable/ic_mic.xml',VEC+stroke('M9,6a3,3 0 0,1 6,0v5a3,3 0 0,1 -6,0zM5.5,11.5a6.5,6.5 0 0,0 13,0M12,18v3','#FFFFFFFF',2.2)+'</vector>');w('drawable/ic_note.xml',VEC+stroke('M17.8,14.2A7.6,7.6 0 1,1 10.6,4.4a6,6 0 0,0 7.2,9.8z','#FFFFFFFF',2.2)+'</vector>')
w('drawable/box_off.xml',f'<shape {X} android:shape="oval"><solid android:color="#00000000"/><stroke android:width="2dp" android:color="#8CFFFFFF"/></shape>')
w('drawable/box_on.xml',VEC+f'<path android:pathData="{DISC}" android:fillColor="#FFFFD07A"/>'+stroke('M6.8,12.5l3.6,3.6L17.3,8.8','#FF3A2608',2.6)+'</vector>')
for n,c in(('round_dim','#33FFFFFF'),('round_on','#FFFFD07A')):w(f'drawable/{n}.xml',f'<shape {X} android:shape="oval"><solid android:color="{c}"/></shape>')
w('drawable/sheet.xml',f'<shape {X}><solid android:color="#85141A44"/><corners android:radius="18dp"/><stroke android:width="1dp" android:color="#24FFFFFF"/></shape>')
TX=f'android:textColor="#FFFFFFFF" android:includeFontPadding="false" android:fontFamily="{MED}"'
btn=lambda i,bg,src,pad,desc,m:f'<ImageView android:id="@+id/{i}" android:layout_width="38dp" android:layout_height="38dp" android:layout_marginStart="{m}dp" android:padding="{pad}dp" android:background="@drawable/{bg}" android:src="@drawable/{src}" android:contentDescription="{desc}"/>'
w('layout/tasks.xml',f'<FrameLayout {X} android:id="@+id/root" {MP}><ImageView android:id="@+id/base" {MP} android:scaleType="fitXY"/><FrameLayout android:id="@+id/box" {MP}/><FrameLayout android:id="@+id/keep" {MP} android:padding="8dp"><LinearLayout {MP} android:orientation="vertical" android:background="@drawable/sheet" android:paddingTop="6dp"><LinearLayout android:id="@+id/top" android:layout_width="match_parent" android:layout_height="42dp" android:orientation="horizontal" android:gravity="center_vertical" android:paddingStart="14dp" android:paddingEnd="7dp"><ImageView android:id="@+id/greet" android:layout_width="wrap_content" android:layout_height="26dp" android:adjustViewBounds="true" android:scaleType="fitStart"/><TextView android:id="@+id/count" android:layout_width="0dp" android:layout_height="wrap_content" android:layout_weight="1" android:layout_marginStart="9dp" android:textSize="13dp" android:maxLines="1" {TX} android:alpha="0.8"/>{btn("mic","round_dim","ic_mic",9,"Speak your tasks",0)}{btn("plus","round_on","ic_add",8,"Add tasks",7)}</LinearLayout><FrameLayout {MP}><ListView android:id="@+id/list" {MP} android:divider="@null" android:dividerHeight="0dp" android:listSelector="@android:color/transparent" android:scrollbars="none" android:paddingBottom="6dp" android:clipToPadding="false"/><TextView android:id="@+id/none" {MP} android:gravity="center" android:paddingStart="20dp" android:paddingEnd="20dp" android:text="Nothing to do. Tap the microphone and say a few things." android:textSize="14dp" {TX} android:alpha="0.85"/></FrameLayout></LinearLayout></FrameLayout></FrameLayout>')
w('layout/row.xml',f'<LinearLayout {X} android:id="@+id/row" android:layout_width="match_parent" android:layout_height="wrap_content" android:minHeight="44dp" android:orientation="horizontal" android:gravity="center_vertical" android:paddingStart="13dp" android:paddingEnd="12dp"><ImageView android:id="@+id/ck" android:layout_width="23dp" android:layout_height="23dp" android:src="@drawable/box_off"/><LinearLayout android:layout_width="0dp" android:layout_height="wrap_content" android:layout_weight="1" android:layout_marginStart="12dp" android:orientation="vertical" android:paddingTop="5dp" android:paddingBottom="5dp"><TextView android:id="@+id/txt" android:layout_width="match_parent" android:layout_height="wrap_content" android:textSize="15dp" android:maxLines="2" android:ellipsize="end" {TX}/><TextView android:id="@+id/due" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="2dp" android:textSize="12dp" android:fontFamily="{MED}" android:textColor="#CCFFFFFF" android:includeFontPadding="false"/></LinearLayout></LinearLayout>')
w('layout/wait.xml',f'<FrameLayout {X} android:id="@+id/root" {MP} android:background="#FF1B2350"><TextView {MP} android:gravity="center" android:text="Painting Madison" android:textSize="15dp" android:fontFamily="{MED}" android:textColor="#CCFFFFFF"/></FrameLayout>')
def P(n,mw,mh,prev,rmw,rmh,cells=None,hide=False):w(f'xml/{n}.xml',f'<appwidget-provider {X} android:minWidth="{mw}dp" android:minHeight="{mh}dp" android:minResizeWidth="{rmw}dp" android:minResizeHeight="{rmh}dp"'+(f' android:targetCellWidth="{cells[0]}" android:targetCellHeight="{cells[1]}"' if cells else '')+(' android:widgetFeatures="2"' if hide else '')+f' android:resizeMode="horizontal|vertical" android:updatePeriodMillis="21600000" android:initialLayout="@layout/wait" android:previewImage="@drawable/{prev}" android:widgetCategory="home_screen"/>')
P('w_long',320,250,'prev_long',220,150,(4,4));P('w_view',320,110,'prev_view',220,100,(4,2),True);P('w_left',320,110,'prev_view',220,100,None,True);P('w_right',320,110,'prev_view',220,100,None,True);P('w_tasks',320,180,'prev_tasks',200,140);P('w_day',320,110,'prev_day',220,100,(4,2))
w('layout/day.xml',f'<FrameLayout {X} android:id="@+id/root" {MP}><ImageView android:id="@+id/back" {MP} android:scaleType="fitXY" android:importantForAccessibility="no"/><FrameLayout android:id="@+id/sky" {MP}/><ImageView android:id="@+id/pic" {MP} android:scaleType="fitXY"/><FrameLayout android:id="@+id/nowbox" {MP} android:visibility="gone">'+open(R+'layout/dy_now.xml').read().split('?>')[1].strip().replace(X+' ','')+'</FrameLayout></FrameLayout>')
w('layout/spare.xml',f'<FrameLayout {X} android:id="@+id/root" {MP}><TextView {MP} android:layout_margin="8dp" android:background="@drawable/sheet" android:gravity="center" android:paddingStart="20dp" android:paddingEnd="20dp" android:text="The city lives on one page now. You can remove this half and use the room for Today\'s schedule." android:textSize="14dp" {TX}/></FrameLayout>')
BAR='<item name="android:statusBarColor">@android:color/transparent</item><item name="android:navigationBarColor">@android:color/transparent</item><item name="android:windowDrawsSystemBarBackgrounds">true</item>'
w('values/s.xml',f'<resources><style name="App" parent="@android:style/Theme.Material.NoActionBar"><item name="android:windowBackground">@color/night</item><item name="android:colorBackground">@color/night</item>{BAR}</style><style name="Quick" parent="@android:style/Theme.Material.NoActionBar"><item name="android:windowIsTranslucent">true</item><item name="android:windowBackground">@android:color/transparent</item><item name="android:colorBackgroundCacheHint">@null</item><item name="android:backgroundDimEnabled">true</item><item name="android:backgroundDimAmount">0.45</item>{BAR}</style><style name="Wall" parent="@android:style/Theme.Material.NoActionBar.Fullscreen"><item name="android:windowBackground">@color/night</item><item name="android:windowAnimationStyle">@null</item><item name="android:windowIsFloating">false</item><item name="android:backgroundDimEnabled">false</item></style><string name="wall">Lake Mendota and Madison, running live: the real sky, weather, sun, moon and prayers. Another place in Madison every hour, or as often as you choose, and it answers your touch.</string><string name="wall_name">Madison, live</string><color name="night">#FF1B2350</color></resources>')
w('mipmap-anydpi-v26/ic.xml',f'<adaptive-icon {X}><background android:drawable="@mipmap/ic_bg"/><foreground android:drawable="@android:color/transparent"/></adaptive-icon>')
w('xml/wall.xml',f'<wallpaper {X} android:thumbnail="@drawable/prev_long" android:description="@string/wall" android:settingsActivity="com.danish.madison.Main"/>')
print('ok')

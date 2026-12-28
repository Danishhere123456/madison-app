# The widget as the phone will show it: real picture, Android's own measurements (dp as px), Roboto for the system font.
import sys,re,xml.etree.ElementTree as E,subprocess,json
from playwright.sync_api import sync_playwright
A='{http://schemas.android.com/apk/res/android}';R='/home/claude/madison/app/android/res/'
def col(v):
    v=v.lstrip('#');return f'rgba({int(v[2:4],16)},{int(v[4:6],16)},{int(v[6:8],16)},{int(v[:2],16)/255:.2f})' if len(v)==8 else '#'+v
def dp(v):return v.replace('dp','px')
def bg(n):
    t=E.parse(R+f'drawable/{n}.xml').getroot();s='';
    if t.tag=='shape':
        for c in t:
            if c.tag=='solid':s+=f"background:{col(c.get(A+'color'))};"
            if c.tag=='corners':s+=f"border-radius:{dp(c.get(A+'radius'))};"
            if c.tag=='stroke':s+=f"box-shadow:inset 0 0 0 {dp(c.get(A+'width'))} {col(c.get(A+'color'))};"
        if t.get(A+'shape')=='oval':s+='border-radius:50%;'
    return s
def img(n):
    import os
    if os.path.exists(R+f'drawable-nodpi/{n}.png'):return f'<img src="http://localhost:8131/app/android/res/drawable-nodpi/{n}.png" style="width:100%;height:100%;object-fit:contain">'
    t=E.parse(R+f'drawable/{n}.xml').getroot()
    if t.tag!='vector':return f'<div style="width:100%;height:100%;{bg(n)}"></div>'
    return '<svg viewBox="0 0 24 24" style="width:100%;height:100%">'+''.join(f'<path d="{p.get(A+"pathData")}" fill="{col(p.get(A+"fillColor","#00000000"))}" stroke="{col(p.get(A+"strokeColor","#00000000"))}" stroke-width="{p.get(A+"strokeWidth","0")}" stroke-linecap="round" stroke-linejoin="round"/>' for p in t)+'</svg>'
TX={'t1':'10:21','a1':'PM','t2':'9:21','a2':'AM','day':'Saturday 26 December','n1':'Madison, 32°F','n2':'Lahore, Sunday','pname':'Isha','pleft':'until 11:58 pm','w0':'6:02 am','w1':'12:01 pm','w2':'2:15 pm','w3':'4:29 pm','w4':'5:54 pm','count':'4 to do, 2 done'}
def node(n,show,parent,hello):
    g=lambda k,d='':n.get(A+k,d);i=g('id').split('/')[-1];
    if g('visibility')=='gone' and i not in show or i in('zones','box') or i=='pill' and 'hidepill' in show:return ''
    s='box-sizing:border-box;';w,h=g('layout_width'),g('layout_height');par=parent
    s+=f'width:{"100%" if w=="match_parent" else "max-content" if w=="wrap_content" else dp(w)};height:{"100%" if h=="match_parent" else "auto" if h=="wrap_content" else dp(h)};'
    if g('layout_weight'):s+='flex:1;min-width:0;width:auto;'
    for k,c in(('layout_marginStart','margin-left'),('layout_marginTop','margin-top'),('layout_marginEnd','margin-right')):
        if g(k):s+=f'{c}:{dp(g(k))};'
    m=g('layout_margin')
    for k,c in(('padding','padding'),('paddingStart','padding-left'),('paddingEnd','padding-right'),('paddingTop','padding-top'),('paddingBottom','padding-bottom')):
        if g(k):s+=f'{c}:{dp(g(k))};'
    if par=='FrameLayout':
        gr=g('layout_gravity');s+='position:absolute;'
        if m:s+=f'left:{dp(m)};right:{dp(m)};width:auto;'+(f'bottom:{dp(m)};' if 'bottom' in gr else f'top:{dp(m)};')
        else:s+=('right:0;' if 'end' in gr else 'left:0;')+(f'bottom:{dp(g("layout_marginBottom") or "0dp")};' if 'bottom' in gr else 'top:0;')
        if gr=='center':s+='inset:0;margin:auto;'
    if g('background').startswith('@draw'):s+=bg(g('background').split('/')[-1])
    if g('visibility')=='invisible' and i not in show:s+='visibility:hidden;'
    if n.tag in('TextView','TextClock'):
        t=TX.get(i,g('text'));s+=f"font:{'700' if g('textStyle') else '500' if 'medium' in g('fontFamily') else '300'} {dp(g('textSize'))}/1.17 Roboto;color:{col(g('textColor'))};white-space:nowrap;"
        if g('shadowColor'):s+=f"text-shadow:0 .6px 5px {col(g('shadowColor'))};"
        if g('gravity')=='center':s+='display:grid;place-items:center;'
        return f'<div style="{s}">{t}</div>'
    if n.tag=='ImageView':
        if i=='greet':return f'<div style="{s}font:{float(g("layout_height")[:-2])*.88}px/{g("layout_height")[:-2]}px Greet;color:{hello[1]};text-shadow:0 .6px 5px {hello[2]};white-space:nowrap">{hello[0]}</div>'
        if i=='base':return f'<img src="http://localhost:8131/app/{hello[3]}" style="{s}">'
        if not g('src'):return ''
        return f'<div style="{s}">{img(g("src").split("/")[-1])}</div>'
    if i=='spic':
        import sys;sys.path.insert(0,'/home/claude/madison/app/android');import wxicons as WI;return f'<div style="{s}">{WI.svg(TX["spic"],TX["smode"],1500)}</div>'
    if n.tag=='FrameLayout' and len(n)==1 and n[0].get(A+'id','').endswith('/pill'):s+=f"height:{dp(n[0].get(A+'layout_height'))};width:260px;"
    if n.tag=='LinearLayout':s+='display:flex;'+('flex-direction:column;' if g('orientation')=='vertical' else 'align-items:baseline;' if g('baselineAligned') else 'align-items:center;' if 'center' in g('gravity') else 'align-items:flex-start;')+('align-items:flex-end;' if g('gravity')=='end' and g('orientation')=='vertical' else 'align-items:center;justify-content:center;' if g('gravity')=='center' else '')
    else:s+='position:relative;' if par!='FrameLayout' else ''
    return f'<div style="{s}">'+''.join(node(c,show,n.tag,hello) for c in n)+'</div>'
def page(l,W,H,pic,hello,ink,glow,show=()):return f'<div style="position:relative;width:{W}px;height:{H}px;border-radius:26px;overflow:hidden">'+node(E.parse(R+f'layout/{l}.xml').getroot(),show,'FrameLayout',(hello,ink,glow,pic))+'</div>'
if __name__=='__main__':
    import shutil;[shutil.copy(f'/tmp/w_{n}.jpg',f'/home/claude/madison/app/_{n}.jpg') for n in('wide','day','tall','tasks','pano')];from PIL import Image;p_=Image.open('/tmp/w_pano.jpg');w=round(p_.width*344/712);p_.crop((0,0,w,p_.height)).save('/home/claude/madison/app/_left.jpg');p_.crop((p_.width-w,0,p_.width,p_.height)).save('/home/claude/madison/app/_right.jpg')
    L=('#fff','rgba(10,14,48,.69)');D=('#1b2a3c','rgba(255,255,255,.85)');ck=('hidepill','five','k0','k1','k2','k3','r0','r1','r2','r3')
    h='<!doctype html><meta charset=utf-8><style>@font-face{font-family:Greet;src:url(http://localhost:8131/app/www/fonts/serif.woff2)}body{margin:0;padding:16px;background:#3a4152;display:grid;grid-template-columns:344px 344px 344px;gap:18px}</style>'
    h+=page('view_wide_l',344,172,'_wide.jpg','Good night, Danish',*L)+page('view_wide_d',344,172,'_day.jpg','Good afternoon, Danish',*D)+page('view_wide_l',344,172,'_wide.jpg','Good night, Danish',*L,ck)+page('view_wide_l',344,172,'_left.jpg','Good night, Danish',*L)+page('view_right',344,172,'_right.jpg','',*L)+'<div></div>'+page('view_tall_l',344,400,'_tall.jpg','Good night, Danish',*L)+page('view_tall_l',344,400,'_tall.jpg','Good night, Danish',*L,ck)+page('tasks',344,260,'_tasks.jpg','Tasks',*L).replace('box-sizing:border-box;width:100%;height:100%;padding:8px;','box-sizing:border-box;width:100%;height:100%;padding:8px 8px 52px;')
    open('/home/claude/madison/app/_mock.html','w').write(h)
    with sync_playwright() as p:b=p.chromium.launch();g=b.new_page(viewport={'width':1100,'height':860},device_scale_factor=2);g.goto('http://localhost:8131/app/_mock.html');g.wait_for_timeout(600);g.screenshot(path='/tmp/mock.png');b.close()

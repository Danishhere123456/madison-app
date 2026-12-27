# Small pictures Android needs: prayer emblems, widget previews, the app's icon.
import json,base64,sys,time
sys.path.insert(0,'/home/claude/madison/app')
from shot import native,store
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
R='/home/claude/madison/app/android/res/';f=open('/home/claude/madison/src5/faith.js').read();em=f[f.index('let emN=0;'):f.index('const fcss=')]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader']);g=b.new_page(viewport={'width':200,'height':200},device_scale_factor=2)
    for n in('fajr','dhuhr','asr','maghrib','isha'):
        g.set_content('<body style="margin:0;background:transparent"><div id=a style="width:64px;height:64px"></div></body>');g.evaluate("([c,n])=>{const f=new Function(c+';return emblem');document.querySelector('#a').innerHTML=f()(n).replace('<svg','<svg width=64 height=64')}",[em,n]);g.locator('#a').screenshot(path=R+f'drawable-nodpi/em_{n}.png',omit_background=True)
    g.close()
    def paint(T,w,W,H,d,pano=False,kind='view',done=(0,1,2,3)):
        g=b.new_context(viewport={'width':300,'height':200},timezone_id='America/Chicago').new_page();g.add_init_script(native(store(w,done)));g.clock.install(time=T);g.goto('http://localhost:8131/app/www/engine.html');g.evaluate("j=>{__done=__fail=0;__job(JSON.stringify(j))}",dict(id='1',kind=kind,w=W,h=H,d=d,frames=1,fresh=False,pano=pano,star=-1))
        for _ in range(400):
            g.clock.run_for(50);g.wait_for_timeout(15)
            if g.evaluate("window.__done||window.__fail"):break
        open('/tmp/pv.jpg','wb').write(base64.b64decode(g.evaluate("Native.frames[0][2]")));g.close();return Image.open('/tmp/pv.jpg').convert('RGB')
    def rnd(i,r):m=Image.new('L',(i.width*2,i.height*2),0);ImageDraw.Draw(m).rounded_rectangle((0,0,m.width-1,m.height-1),r*2,fill=255);o=i.convert('RGBA');o.putalpha(m.resize(i.size,3));return o
    T='2026-12-26T19:00:00-06:00';a=paint(T,'clear',344,172,2);rnd(a,44).save(R+'drawable-nodpi/prev_view.png');l_=paint(T,'clear',344,400,2);rnd(l_,44).save(R+'drawable-nodpi/prev_long.png');q=paint(T,'clear',688,172,2,True);rnd(q.crop((0,0,688,344)),44).save(R+'drawable-nodpi/prev_left.png');rnd(q.crop((q.width-688,0,q.width,344)),44).save(R+'drawable-nodpi/prev_right.png');t=paint(T,'clear',344,260,2,kind='tasks');rnd(t,44).save(R+'drawable-nodpi/prev_tasks.png')
    s=paint('2026-12-26T16:35:00-06:00','clear',344,172,6);s.save('/tmp/ic_src.png');b.close()

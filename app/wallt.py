# Runs the live wallpaper page as Android does: two screens wide. args: name,time,weather,W,H[,json]
import sys,json,time
from playwright.sync_api import sync_playwright
from shot import native,store
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader'])
    for a in sys.argv[1:]:
        q=a.split(',',5);n,T,w,W,H=q[:5];C=json.loads(q[5]) if len(q)>5 else dict(pano=True,left=230,screen=int(W)//2);g=b.new_context(viewport={'width':int(W),'height':int(H)},device_scale_factor=1,timezone_id='America/Chicago').new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if 'GL Driver' not in m.text else None)
        g.add_init_script(native(store(w,done=(0,1)))+f";Native.wall=()=>'{json.dumps(C)}';Native.look=(...a)=>Native.calls.push(a.join('|'));Native.up=()=>{{window.__up=1}}")
        g.clock.install(time=T);g.goto('http://localhost:8131/app/www/wall.html');t=time.time()
        def go(ms):
            for _ in range(int(ms/50)):g.clock.run_for(50);g.wait_for_timeout(8)
        for _ in range(100):
            go(100)
            if g.evaluate("window.__up"):break
        go(2500);g.screenshot(path=f'/tmp/wall_{n}.jpg',quality=88,type='jpeg');print(n,round(time.time()-t,1),'s',er[:4],g.evaluate("Native.calls"))
        # one tap on the Capitol, a second for its words; a stroke through the lake
        cx,cy=g.evaluate("(()=>{const p=__wall.view.parts(),c=p.parts.find(o=>o[0]==='capitol');return[c[1]+c[3]/2,c[2]+c[4]*.6]})()");wy=g.evaluate("__wall.view.parts().wy")
        g.evaluate(f"__t('d',{cx},{cy});__t('u',{cx},{cy});__tap()");go(250);print(' jolt',g.evaluate("__wall.view._jolts()"));g.screenshot(path=f'/tmp/wall_{n}_jolt.jpg',quality=88,type='jpeg');go(500);g.evaluate(f"__tap({cx},{cy})");go(200);print(' tip',g.evaluate("[document.querySelector('#tip').hidden,document.querySelector('#tip').textContent]"))
        g.evaluate(f"__t('d',{int(W)*.55},{wy+70})")
        for i in range(12):g.evaluate(f"__t('m',{int(W)*(.55+i*.02)},{wy+70+i*4})");go(50)
        g.evaluate("__t('u',0,0)");g.screenshot(path=f'/tmp/wall_{n}_wave.jpg',quality=88,type='jpeg')
        g.evaluate("Native.s.done=JSON.stringify({[new Date().toLocaleDateString('en-CA')]:{fajr:1,dhuhr:1,asr:1}});__sync()");go(1500);g.screenshot(path=f'/tmp/wall_{n}_pray.jpg',quality=88,type='jpeg');print(' ',er[:6]);g.close()
    b.close()

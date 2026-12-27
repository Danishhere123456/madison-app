# Runs the widget painter the way Android does and photographs its frames. args: name,time,weather,kind,W,H[,x,y]
import sys,json,time,base64
from playwright.sync_api import sync_playwright
from shot import native,store
T3=[dict(id='a',text='Buy milk',due='2026-12-27',time=None,part=None,done=1,at=1),dict(id='b',text='Call mom',due='2026-12-27',time=1020,part=None,done=0,at=2),dict(id='c',text='Finish the chem lab report',due='2026-12-28',time=None,part=None,done=1,at=3)]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader'])
    for a in sys.argv[1:]:
        q=a.split(',');n,T,w,kind,W,H=q[:6];g=b.new_context(viewport={'width':int(W),'height':int(H)},device_scale_factor=1,timezone_id='America/Chicago').new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type in('error','warning') and 'GL Driver' not in m.text else None)
        t0=T3 if kind=='tasks' else [];now=int(time.mktime(time.strptime(T[:19],'%Y-%m-%dT%H:%M:%S'))*1000)
        for t in t0:t['done']=now-3e6 if t['done'] else 0
        g.add_init_script(native(store(w,tasks=t0)));g.clock.install(time=T);g.goto('http://localhost:8131/app/www/engine.html');t=time.time()
        def go(j):
            g.evaluate("j=>{__done=__fail=0;Native.frames=[];__job(JSON.stringify(j))}",j);
            for _ in range(300):
                g.clock.run_for(50);g.wait_for_timeout(15)
                if g.evaluate("window.__done||window.__fail"):break
            return g.evaluate("[window.__done,window.__fail,Native.frames.map(f=>[f[0],f[1],f[2].length])]")
        j=dict(id='1',kind=kind,w=int(W),h=int(H),d=3,frames=2,fresh=False,pano=kind=='pano');r=go(j);print(n,round(time.time()-t,1),'s',str(r)[:260],er[:3])
        def save(s,i,f):open(f,'wb').write(base64.b64decode(g.evaluate("([s,i])=>(Native.frames.find(f=>f[0]===s&&f[1]===i)||[0,0,''])[2]",[s,i])))
        save('loop',0,f'/tmp/w_{n}.jpg')
        if len(q)>6:
            t=time.time();j.update(id='2',x=float(q[6]),y=float(q[7]),act=12,frames=1);r=go(j);print('  tap',round(time.time()-t,1),'s',str(r)[-300:]);[save('act',i,f'/tmp/w_{n}_a{i}.jpg') for i in(1,4,8)];t=time.time();r=go({**j,'id':'3'});print('  second tap',str(r[0])[-200:],er[:3])
        g.close()
    b.close()

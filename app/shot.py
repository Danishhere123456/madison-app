# Photographs the app's page at phone sizes. args: name=time,weather ; e.g. night
import sys,json,time
from playwright.sync_api import sync_playwright
WX={'clear':dict(t=32,w=5,g=9,az=250,c=20,code=1,sd=0,ice=0,rise=447,set=988),'cloud':dict(t=32,w=5,g=9,az=250,c=70,code=2,sd=0,ice=0,rise=447,set=988),'snow':dict(t=22,w=6,g=9,az=250,c=25,code=1,sd=18,ice=0,rise=447,set=988),'ice':dict(t=12,w=6,g=9,az=250,c=25,code=1,sd=18,ice=1,rise=447,set=988),'snowing':dict(t=26,w=8,g=9,az=250,c=100,code=73,sd=12,ice=0,rise=447,set=988)}
def native(store):return "window.Native={s:"+json.dumps({k:json.dumps(v) for k,v in store.items()})+",get(k){return this.s[k]||null},set(k,v){this.s[k]=v},fetch(id){setTimeout(()=>__net(id,0,''),30)},insets:()=>'{\"top\":30,\"bottom\":14}',status:()=>JSON.stringify(window.ST||{notify:false,battery:false,exact:true}),calls:[],haptic(k){this.calls.push(k)},changed(k){this.calls.push(k)},frames:[],frame(id,set,i,d){this.frames.push([set,i,d])},ready(){},first(){},beat(){},done(id,j){window.__done=j},failed(id,e){window.__fail=e},engineUp(){window.__up=1},sheet(){},pin(){},listen(){},keyboard(){},close(){}}"
def store(w,done=(0,1,2),tasks=()):
    day=time.strftime('%Y-%m-%d');return {'madisonWx':dict(WX[w],v=6,at=int(time.time()*1000),day=day),'done':{'2026-12-26':{p:1 for i,p in enumerate(['fajr','dhuhr','asr','maghrib','isha']) if i in done},'2026-12-27':{p:1 for i,p in enumerate(['fajr','dhuhr','asr','maghrib','isha']) if i in done}},'tasks':list(tasks)}
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader']);I=[]
        for a in sys.argv[1:]:
            n,T,w,W,H=a.split(',');g=b.new_context(viewport={'width':int(W),'height':int(H)},device_scale_factor=2,timezone_id='America/Chicago',has_touch=True,is_mobile=True).new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type in('error','warning') and 'GL Driver' not in m.text else None)
            g.add_init_script(native(store(w)));g.clock.install(time=T);g.goto('http://localhost:8131/app/www/index.html');t=time.time()
            for _ in range(60):
                g.clock.run_for(100);g.wait_for_timeout(20)
                if g.evaluate("document.querySelector('#stage').classList.contains('on')"):break
            for _ in range(20):g.clock.run_for(100);g.wait_for_timeout(5)
            g.screenshot(path=f'/tmp/app_{n}.png');print(n,round(time.time()-t,1),'s',er[:4]);g.close()
        b.close()

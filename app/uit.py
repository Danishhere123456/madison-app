# Walks through the app's screens the way a hand would, and photographs each.
import sys,time,json
from playwright.sync_api import sync_playwright
from shot import native,store
T='2026-12-26T16:40:00-06:00'
JOB="ok so i need to buy milk and eggs tomorrow, call mom at 5pm also finish the chem lab report by monday and um email professor mays about the lab hours then laundry"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader'])
    def page(W,H,h='',t=T,w='cloud',tasks=()):
        g=b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,timezone_id='America/Chicago',has_touch=True).new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)));g.add_init_script(native(store(w,tasks=list(tasks))));g.clock.install(time=t);g.goto('http://localhost:8131/app/www/index.html'+h)
        for _ in range(60):g.clock.run_for(60);g.wait_for_timeout(12)
        return g
    def run(g,n=12):
        for _ in range(n):g.clock.run_for(60);g.wait_for_timeout(10)
    want=sys.argv[1:] or['tasks','pray','set','land','quick']
    if 'pray' in want:
        g=page(384,832);g.click('#pray .pb button');run(g);g.screenshot(path='/tmp/u_pray.png');g.click('.five button:nth-child(4)');run(g,30);g.screenshot(path='/tmp/u_pray2.png');print('pray',g.er)
    if 'tasks' in want:
        g=page(384,832);g.click('#bTasks');run(g);g.fill('#say',JOB);run(g);g.screenshot(path='/tmp/u_tasks1.png');g.click('#go');run(g,20);g.screenshot(path='/tmp/u_tasks2.png');g.click('#list li:nth-child(1) .ck');run(g,4);g.screenshot(path='/tmp/u_tasks3.png');run(g,30);g.screenshot(path='/tmp/u_tasks4.png');print('tasks',g.er)
    if 'set' in want:
        g=page(384,832,t='2026-12-26T12:40:00-06:00',w='clear');g.click('#bSet');run(g);g.screenshot(path='/tmp/u_set.png');print('set',g.er)
    if 'land' in want:
        g=page(832,384);g.screenshot(path='/tmp/u_land.png');print('land',g.er)
    if 'quick' in want:
        g=page(384,832,'#quick');g.evaluate("document.documentElement.style.background='#445'");g.screenshot(path='/tmp/u_quick.png');print('quick',g.er)
    b.close()

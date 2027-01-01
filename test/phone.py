# Walks through the app and its widgets on a virtual phone, the way a hand would, and photographs each step.
import subprocess,time,re,os,sys,traceback
import xml.etree.ElementTree as X
os.makedirs('shots',exist_ok=True);LOG=open('shots/log.txt','w');P='com.danish.madison'
def say(*a):print(*a,flush=True);print(*a,file=LOG,flush=True)
def adb(*a,t=60):
    try:return subprocess.run(['adb',*a],capture_output=True,timeout=t).stdout
    except subprocess.TimeoutExpired:say('timeout',a);return b''
def sh(c,t=60):return adb('shell',c,t=t).decode('utf8','replace')
N=[0]
def shot(n):
    N[0]+=1;b=adb('exec-out','screencap','-p');open(f'shots/{N[0]:02d}_{n}.png','wb').write(b)
def ui():
    for _ in range(4):
        s=adb('exec-out','uiautomator','dump','/dev/tty',t=40).decode('utf8','replace');i=s.find('<?xml');j=s.rfind('</hierarchy>')
        if i>=0 and j>0:
            try:return [n.attrib for n in X.fromstring(s[i:j+12]).iter('node')]
            except Exception as e:say('parse',e)
        if not alive():return []
        time.sleep(1.5)
    return []
def mid(n):a=list(map(int,re.findall(r'-?\d+',n['bounds'])));return (a[0]+a[2])//2,(a[1]+a[3])//2,a
def find(t,every=False,**k):
    l=[n for n in ui() if any(re.search(t,n.get(k,''),re.I) for k in('text','content-desc','resource-id'))]
    return l if every else l[0] if l else None
def tap(x,y):sh(f'input tap {int(x)} {int(y)}')
def hit(t):
    n=find(t)
    if not n:say('NOT FOUND',t);return None
    m=mid(n);tap(m[0],m[1]);return m
def alive():return 'device' in adb('get-state',t=10).decode() and 'ok' in sh('echo ok',t=20)
def step(f):
    if not alive():
        say('the phone is not answering before',f.__name__);l=open('shots/full.txt',errors='replace').read().split('\n');open('shots/lastwords.txt','w').write('\n'.join(l[-1500:]));os._exit(0)
    say('---',f.__name__,time.strftime('%T'))
    try:f()
    except Exception:say(traceback.format_exc())
def prefs(k):
    s=sh(f'cat /data/data/{P}/shared_prefs/*.xml');m=re.search(r'name="'+k+r'"[^>]*>([^<]*)<',s);return m.group(1).replace('&quot;','"') if m else None

def install():
    global LC;adb('root');time.sleep(4);adb('wait-for-device');LC=subprocess.Popen('adb logcat -v time > shots/full.txt',shell=True);say(adb('install','-g','app/android/out/Madison.apk',t=200).decode());say(sh('getprop ro.build.version.release; wm size; wm density; dumpsys package com.google.android.webview | grep versionName | head -1; dumpsys package com.android.webview | grep versionName | head -1'));sh('logcat -c');sh('settings put system screen_off_timeout 1800000');sh('svc power stayon true')
def first():
    global WH;WH=tuple(map(int,re.findall(r'(\d+)x(\d+)',sh('wm size'))[-1]))
    shot('empty_home')
    say(sh(f'am start -W -n {P}/.Main'));time.sleep(3);shot('app_3s');say('alive',alive());time.sleep(12);shot('app_15s');say('alive',alive());say(sh('logcat -d | grep -iE "danish|chromium|AndroidRuntime|lowmem|Fatal" | tail -40'))
def touch():
    s=sh('wm size');w,h=map(int,re.findall(r'(\d+)x(\d+)',s)[-1]);say(w,h);global WH;WH=(w,h)
    tap(w*.72,h*.625);shot('building_tap');shot('building_tap_b');time.sleep(3);tap(w*.72,h*.625);time.sleep(.3);tap(w*.72,h*.625);time.sleep(1);shot('building_info');time.sleep(6);tap(w*.5,h*.75);shot('lake_tap')
def main():
    """The app's own screen with nothing open over it."""
    for _ in range(5):
        l=ui();t=[n['text'] for n in l]
        if 'Settings' in t and 'Tasks' in t and 'Close' not in t:return True
        c=[n for n in l if n['text']=='Close']
        if c:m=mid(c[0]);tap(m[0],m[1])
        else:sh(f'am start -n {P}/.Main')
        time.sleep(2.5)
    say('main not reached',t[:12]);return False
def prayers():
    main();n=[x for x in ui() if re.search('^(Isha|Fajr|Maghrib|Asr|Dhuhr)\\b.*(left|at|in)',x['text'])];say([(x['text'],x['bounds']) for x in n])
    if n:m=mid(n[0]);tap(m[0],m[1]);time.sleep(1.5);shot('prayers_open');tap(WH[0]*.5,WH[1]*.45);time.sleep(1)
def at(x,y):tap(WH[0]*x/430,WH[1]*y/955)
def tasks():
    sh(f'am start -n {P}/.Main -a tasks');time.sleep(12);at(150,149);time.sleep(4);shot('tasks_keyboard')
    [(sh(f'input text "{x}"'),time.sleep(2)) for x in('buy%smilk%sand%seggs%s','tomorrow,%scall%smom%s','at%s5pm%salso%sfinish%s','the%schem%slab%sreport%s','by%smonday%sand%sum%s','laundry')];time.sleep(5);shot('tasks_typed');sh('input keyevent 66');time.sleep(3);shot('tasks_added');say('tasks saved:',(prefs('tasks') or '')[:700])
    sh('input keyevent 4');time.sleep(2);sh('input keyevent 4');time.sleep(3);shot('tasks_closed')
def has(k):return len(re.findall(r'provider=ProviderId\{user:0, app:\d+, cmp:ComponentInfo\{'+P+'/'+P+r'\.'+k+r'\}\}',sh('dumpsys appwidget')))
def dialog():return 'AddItemActivity' in sh('dumpsys activity activities | grep -i resumed')
def settings():
    for i in range(6):
        if any('Close' in(n.get('text'),n.get('content-desc')) for n in ui()):return i
        at(393,85);time.sleep(4)
    return -1
def sett():sh(f'am start -n {P}/.Main -a settings');time.sleep(6)
def widgets():
    time.sleep(8);sett();shot('settings');w,h=WH
    for k,y in(('Left',.529),('Task',.639),('Right',.583),('View',.419),('Long',.475)):
        if k not in open('test/widgets.txt').read():continue
        for go in range(5):
            if not dialog():
                sett();tap(w*.3,h*y)
                for _ in range(6):
                    time.sleep(2)
                    if dialog():break
            if not dialog():continue
            time.sleep(2);at(330,897);time.sleep(6)
            if not dialog():break
        say(k,'tries',go+1,'placed',has(k+'Widget'))
    sh('input keyevent 3');time.sleep(45);shot('home');say('last error noted by the app:',prefs('lastError'))
def swipe(d):
    w,h=WH;sh(f'input swipe {int(w*(.85 if d>0 else .15))} {int(h*.62)} {int(w*(.15 if d>0 else .85))} {int(h*.62)} 250');time.sleep(2)
def home():
    for _ in range(2):sh('input keyevent 3');time.sleep(1.5)
def pages():
    home()
    for i in range(4):shot(f'page_{i}');swipe(1)
    for i in range(5):swipe(-1)
def where(rid):
    home()
    for i in range(5):
        l=[n for n in ui() if n.get('resource-id','').endswith(':id/'+rid) and n.get('package')!='x']
        if l:return l
        swipe(1)
    return []
def wtouch():
    for i in range(5):swipe(-1)
    l=where('pill');say('pill',[n['bounds'] for n in l])
    if not l:return
    shot('widget_found');m=mid(l[0]);tap(m[0],m[1]);time.sleep(2.5);shot('widget_five_open');k=[n for n in ui() if n['resource-id'].endswith(':id/p4')]
    if k:
        q=mid(k[0]);tap(q[0],q[1]);time.sleep(1.5);shot('widget_prayer_ticked');time.sleep(8);shot('widget_prayer_8s')
        z=[n for n in ui() if n['resource-id'].endswith(':id/shut')]
        if z:q=mid(z[0]);tap(q[0],q[1]);time.sleep(2);shot('widget_five_shut')
def words():
    """Two quick taps on a building in each half, then a picture now and again until the words have come and gone."""
    home();done=0
    for page in range(5):
        l=ui();g=[mid(n)[2] for n in l if n['resource-id'].endswith(':id/root')];p=[mid(n)[2] for n in l if n['resource-id'].endswith(':id/day')]
        if g and done<2:
            a,b,c,d=min(g,key=lambda q:q[1]);w,h=c-a,d-b;own=any(a<=k[0]<=c and b<=k[1]<=d for k in p);x,y=(.63,.47) if own else (.235,.45);X,Y=int(a+w*x),int(b+h*y);say('half',[a,b,c,d],'clocks',own,'at',X,Y);sh(f'input tap {X} {Y}; sleep 0.4; input tap {X} {Y}')
            for i in range(9):time.sleep(2);shot(f'words_{done}_{i}')
            done+=1
        swipe(1)
def oom(n):say(n,' / '.join(' '.join(x.split())[:110] for x in sh('dumpsys activity oom | grep -iE "danish|webview:sand"').split('\n') if x.strip()))
def film():
    """Two taps on the Capitol on the right-hand page, then one on the pavilion, all on film."""
    home();r=None
    for i in range(4):
        l=ui();g=[mid(n)[2] for n in l if n['resource-id'].endswith(':id/root')];p=[mid(n)[2] for n in l if n['resource-id'].endswith((':id/day',':id/list',':id/none',':id/greet'))]
        g=[q for q in g if not any(q[0]<=k[0]<=q[2] and q[1]<=k[1]<=q[3] for k in p)]
        if g:r=g[0];break
        swipe(1)
    say('right half',r);shot('right_page')
    if not r:return
    a,b,c,d=r;w,h=c-a,d-b;time.sleep(25);oom('idle');v=subprocess.Popen(['adb','shell','screenrecord --size 720x1600 --bit-rate 6000000 --time-limit 75 /data/local/tmp/v.mp4']);time.sleep(3)
    tap(a+w*.24,b+h*.45);time.sleep(1.2);tap(a+w*.24,b+h*.45);time.sleep(3);oom('+4 s');time.sleep(5);oom('+10 s');time.sleep(5);oom('+16 s');time.sleep(8);shot('info')
    time.sleep(8);tap(a+w*.42,b+h*.74);time.sleep(12);oom('pavilion +12 s');time.sleep(8)
    v.wait(timeout=80);time.sleep(2);adb('pull','/data/local/tmp/v.mp4','shots/touch.mp4',t=60)
def seam():
    """Slowly from the left page to the right one and back, on film."""
    home()
    for i in range(4):
        if any(n['resource-id'].endswith(':id/pill') for n in ui()):break
        swipe(1)
    shot('seam_left');w,h=WH;v=subprocess.Popen(['adb','shell','screenrecord --bit-rate 16000000 --time-limit 30 /data/local/tmp/s.mp4']);time.sleep(3)
    sh(f'input swipe {int(w*.92)} {int(h*.60)} {int(w*.08)} {int(h*.60)} 6000',t=40);time.sleep(3);shot('seam_right');sh(f'input swipe {int(w*.08)} {int(h*.60)} {int(w*.92)} {int(h*.60)} 6000',t=40)
    v.wait(timeout=70);time.sleep(2);adb('pull','/data/local/tmp/s.mp4','shots/seam.mp4',t=60)
def wtasks():
    l=where('list');say('list',[n['bounds'] for n in l])
    if not l:return
    shot('tasks_widget');r=[n for n in ui() if n['resource-id'].endswith(':id/row')]
    if r:
        m=mid(r[0]);tap(m[0],m[1]);time.sleep(1);shot('tasks_widget_ticked');time.sleep(7);shot('tasks_widget_8s')
    p=[n for n in ui() if n['resource-id'].endswith(':id/plus')]
    if p:
        m=mid(p[0]);tap(m[0],m[1]);time.sleep(4);shot('quick_add');sh('input text "water%sthe%splants%sand%scall%sthe%sbank%stomorrow"');time.sleep(2);shot('quick_typed');sh('input keyevent 66');time.sleep(4);shot('quick_done');time.sleep(6);shot('quick_done_widget')
def refresh():
    sh('input keyevent 3');a=prefs('lastPaint');w0=re.search(r'"at":(\d+)',prefs('madisonWx') or '');say('weather read at',w0 and w0.group(1),'now',int(time.time()*1000));say(sh('dumpsys alarm | grep -A4 "danish" | head -60'));time.sleep(320);w1=re.search(r'"at":(\d+)',prefs('madisonWx') or '');say('five minutes later: weather read at',w1 and w1.group(1),'now',int(time.time()*1000));shot('home_after_5min')
def alert():
    sh('settings put global auto_time 0');day=sh('date +%Y-%m-%d').strip();s=sh(f'cat /data/data/{P}/shared_prefs/*.xml');say('plan bit:',(prefs('plan') or prefs('pr') or '')[:700])
    al=sh('dumpsys alarm');m=re.findall(r'RTC_WAKEUP.*?'+P+r'.*?\n(?:.*\n){0,6}',al);say('wake alarm:',m[:2]);w=re.search(r'(?:type=RTC_WAKEUP|RTC_WAKEUP #).{0,400}?origWhen=(\S+ \S+)',al,re.S)
    q=re.findall(r'RTC_WAKEUP #\d+: Alarm\{\S+ type 0 origWhen (\d+) whenElapsed \d+ '+P,al);say('when',q)
    if q:
        t=int(q[0])/1000-6;say('set clock to',time.ctime(t),sh(f'date @{int(t)}'));sh('am broadcast -a android.intent.action.TIME_SET');time.sleep(14);sh('cmd statusbar expand-notifications');time.sleep(2);shot('prayer_alert');say(sh('dumpsys notification --noredact | grep -A25 "pkg='+P+'" | grep -E "title|text|channel" | head'));sh('cmd statusbar collapse');time.sleep(12);shot('home_after_alert')
def stress():
    """Leave the phone alone until Android puts the app to sleep, then touch a prayer. Again and again, each time after a little longer."""
    for k in(2,12,20,3,30,14,2,25):
        U=ui()
        if not any(n['resource-id'].endswith((':id/pill',':id/shut')) for n in U):where('zones');U=ui()
        z=[n for n in U if n['resource-id'].endswith(':id/shut')]
        if z:q=mid(z[0]);tap(q[0],q[1]);time.sleep(4)
        time.sleep(k);n=[n for n in ui() if n['resource-id'].endswith(':id/pill')];t0=time.time()
        if not n:say('no label',k);continue
        q=mid(n[0]);tap(q[0],q[1]);p=[]
        while time.time()-t0<20 and not p:p=[n for n in ui() if n['resource-id'].endswith(':id/p4')]
        t1=time.time()
        if p:q=mid(p[0]);tap(q[0],q[1])
        say('after',k,'s asleep: opened in',round(t1-t0,1) if p else 'never')
def onwall():return 'com.danish.madison' in sh("dumpsys wallpaper | grep -iE 'mWallpaperComponent|mCurrentWallpaper|component' | head -5")
def notes():return re.findall(r'NotificationRecord\(\S+: pkg=com.danish.madison \S+ id=(\d+)',sh('dumpsys notification'))
def sticky():
    """The 15 minute alert: swipe it, wait past the end, press Prayed. By place, because its running countdown never lets the screen be read as text."""
    t=int(time.time()*1000);d=sh('date +%Y-%m-%d').strip();w,h=WH
    def go(what,to):say(what,sh(f'am broadcast -n {P}/.Pray -a at --es what {what} --ei i 1 --es day {d} --el from {t-9000000} --el to {to}').strip()[-30:])
    home();go('soon',int(time.time()*1000)+45000);time.sleep(3);sh('cmd statusbar expand-notifications');time.sleep(3);shot('note')
    for k in range(2):sh(f'input swipe {int(w*.25)} {int(h*.285)} {int(w*.98)} {int(h*.285)} 160');time.sleep(3);say('after a swipe',notes());shot(f'note_swiped_{k}')
    time.sleep(max(0,t/1000+75-time.time()));go('end',t+45000);time.sleep(3);shot('note_ended')
    for y in(.377,.36,.39):
        tap(w*.19,h*y);time.sleep(4);say('after Prayed at',y,notes())
        if '21' not in notes():break
    say('done',(prefs('done') or '')[-160:],'left',prefs('stay'));shot('note_gone');sh('cmd statusbar collapse');say('error',prefs('lastError'))
def loopfilm():
    """The picture widgets by themselves, without the wallpaper: does the lake keep moving?"""
    where('pill');shot('loop_left');time.sleep(20)
    def do():time.sleep(9);swipe(1);time.sleep(9)
    reel('loopfilm',24,do);home()
def wallset():
    """Pick the live wallpaper the way a person does: Android's own page, then its button."""
    say(sh('am start -a android.service.wallpaper.CHANGE_LIVE_WALLPAPER --ecn android.service.wallpaper.extra.LIVE_WALLPAPER_COMPONENT com.danish.madison/.Wall'));time.sleep(25);shot('wall_preview')
    for go in range(8):
        l=ui();t=[n['text'] or n['content-desc'] for n in l if n['text'] or n['content-desc']];say('page',t[:14])
        if onwall():break
        b=[n for n in l if re.search('^(set wallpaper|set|home screen|home and lock screens?|set on home.*|apply)$',(n['text'] or n['content-desc']).strip(),re.I)]
        if b:
            b.sort(key=lambda n:0 if re.search('home and lock',n['text'],re.I) else 1 if re.search('home',n['text'],re.I) else 2);m=mid(b[0]);tap(m[0],m[1])
        time.sleep(6)
    say('is the wallpaper:',onwall());say(sh('dumpsys wallpaper | head -40'));home();time.sleep(30);shot('wall_home')
def wallpages():
    home()
    for i in range(3):shot(f'wall_page_{i}');swipe(1)
    for i in range(4):swipe(-1)
def reel(name,secs,do):
    r=subprocess.Popen(['adb','shell',f'screenrecord --time-limit {secs} --bit-rate 9000000 /sdcard/{name}.mp4']);time.sleep(2)
    try:do()
    finally:
        try:r.wait(timeout=secs+15)
        except Exception:r.kill()
        time.sleep(2);adb('pull',f'/sdcard/{name}.mp4',f'shots/{name}.mp4',t=90)
def slow(d,ms=1600):w,h=WH;sh(f'input swipe {int(w*(.88 if d>0 else .12))} {int(h*.62)} {int(w*(.12 if d>0 else .88))} {int(h*.62)} {ms}')
def wallfilm():
    home()
    def do():
        w,h=WH;time.sleep(3);[(tap(w*u,h*.745),time.sleep(.5)) for u in(.3,.5,.62)];time.sleep(3);slow(1);time.sleep(3);tap(w*.24,h*.65);time.sleep(4);slow(-1);time.sleep(3)
    reel('wallfilm',34,do)
def glass():
    """A touch through a clear widget, and its prayer label."""
    home();shot('glass_before');l=[mid(n)[2] for n in ui() if n['resource-id'].endswith(':id/root')];say('roots',l);wtouch();shot('glass_after')
def frame():
    """The live picture only inside the widget."""
    w,h=WH
    for k in range(4):
        sett();tap(w*.222,h*.186);time.sleep(4)
        if prefs('wallMode')=='frame':break
    say('mode',prefs('wallMode'));shot('frame_settings');home();time.sleep(20);swipe(1);time.sleep(3);shot('frame_hint');w,h=WH
    tap(w*.5,h*.27);time.sleep(4);say('frame',prefs('wallFrame'));time.sleep(25);shot('frame_live')
    def do():time.sleep(3);tap(w*.6,h*.27);time.sleep(4);slow(1,2200);time.sleep(4);slow(-1,900);time.sleep(3)
    reel('framefilm',30,do);swipe(1);shot('frame_page2');swipe(-1);say('frame now',prefs('wallFrame'),'still',prefs('wallStill'))
def quiet():
    """Behave like Samsung's home screen: never say which page is in front."""
    f=f'/data/data/{P}/shared_prefs/m.xml'
    for go in range(5):
        sh(f'am force-stop {P}; grep -q testQuiet {f} || sed "s#</map>#    <boolean name=\\"testQuiet\\" value=\\"true\\" /></map>#" {f} > /data/local/tmp/m.xml && test -s /data/local/tmp/m.xml && cat /data/local/tmp/m.xml > {f}; rm -f /data/local/tmp/m.xml');sh(f'am start -n {P}/.Main');time.sleep(12);n=sh(f'grep -c testQuiet {f}').strip();say('quiet:',n)
        if n=='1':break
    home();time.sleep(4)
def hushed():
    """Told before the app has ever run: play in the widget, and write down how fast."""
    d=f'/data/data/{P}/shared_prefs';u=sh(f'stat -c %u /data/data/{P}').strip()
    sh(f"mkdir -p {d}; echo '<?xml version=\"1.0\" encoding=\"utf-8\" standalone=\"yes\" ?><map><boolean name=\"test\" value=\"true\" /><string name=\"wallMode\">frame</string><string name=\"wallPages\">blind</string><string name=\"spotEvery\">2</string><string name=\"spotBag\">{{&quot;id&quot;:&quot;hill&quot;,&quot;left&quot;:[&quot;gym&quot;,&quot;bascom&quot;],&quot;till&quot;:{int(time.time()+6600)*1000}}}</string><int name=\"wallN\" value=\"3\" /><int name=\"wallP\" value=\"2\" /><string name=\"wallFrame\">{{&quot;for&quot;:&quot;ViewWidget&quot;,&quot;x&quot;:40,&quot;y&quot;:300,&quot;w&quot;:900,&quot;h&quot;:500,&quot;page&quot;:0}}</string></map>' > {d}/m.xml; chown -R {u}:{u} {d}; chmod 771 {d}; chmod 660 {d}/m.xml; restorecon -R {d}");say('prepared:',sh(f'cat {d}/m.xml'))
def films(t):say(t,'\n   '.join(x[31:] for x in sh('logcat -d -s Madison | grep -E "film" | tail -6').split('\n')))
LAU=lambda:sh('cmd package resolve-activity --brief -a android.intent.action.MAIN -c android.intent.category.HOME').strip().split('\n')[-1].split('/')[0]
def jank(t,do):
    l=LAU();sh(f'dumpsys gfxinfo {l} reset');do();q=sh(f'dumpsys gfxinfo {l}');say(t,l,' / '.join(re.findall(r'(Total frames rendered: \d+|Janky frames: \d+ \([\d.]+%\)|50th percentile: \d+ms|90th percentile: \d+ms)',q)[:4]))
def filmed():
    """The scene inside the widget: does it move, does it stay on its page, does it feel a finger?"""
    say('mode',prefs('wallMode'),'widget',num('filmId'),prefs('filmBox'));home();swipe(1);time.sleep(25);w,h=WH;shot('film_a');time.sleep(2);shot('film_b');films('left alone');used('film running',8)
    say('sizes',sh('dumpsys appwidget | grep -E "danish|min_size|sizes|appWidgetM" | head -20'))
    tap(w*.74,h*.41);time.sleep(2.5);shot('film_tap');say(sh('logcat -d -s Madison | grep touched | tail -3'));time.sleep(6);films('after a tap');say('box',prefs('filmBox'),'deaf',num('deaf'));time.sleep(8)
    jank('swipes',lambda:reel('pages',36,lambda:(time.sleep(2),slow(1,1500),time.sleep(3),slow(-1,1500),time.sleep(3),slow(1,250),time.sleep(3),slow(-1,250),time.sleep(3),slow(-1,250),time.sleep(3),slow(1,250),time.sleep(3))));shot('film_back')
    swipe(1);time.sleep(1);shot('film_next_page');swipe(-1);swipe(-1);time.sleep(1);shot('film_first_page');sh('input keyevent 3');time.sleep(2);shot('film_home_key')
    sh('am start -a android.settings.SETTINGS');time.sleep(6);used('behind another app',10);sh('input keyevent 3');time.sleep(3);swipe(1);time.sleep(4);shot('film_after_app');films('at the end');say('error',prefs('lastError'))
def dayw():
    """Today's schedule: it stands on its page and moves."""
    i,r=findw('back');say('schedule on page',i,r);time.sleep(3);shot('day_a');time.sleep(4);shot('day_b');jank('schedule in sight',lambda:time.sleep(6));used('schedule in sight',6);reel('day',10,lambda:time.sleep(8));say('error',prefs('lastError'))
def lock():
    """The film waits behind the lock screen and goes on when the phone is open."""
    sh('locksettings set-disabled false');home();swipe(1);time.sleep(3);used('home screen',6);sh('input keyevent 26');time.sleep(3);sh('input keyevent 26');time.sleep(4);say('locked?',sh('dumpsys window | grep -iE "mDreamingLockscreen|isKeyguardShowing|showing=" | head -4'));used('lock screen',6);shot('locked');sh('wm dismiss-keyguard');time.sleep(3);used('open again',6);shot('unlocked');time.sleep(3);shot('unlocked_b');films('after unlocking')
def geo(lat,lng,secs=1):
    global MOCK
    try:MOCK
    except NameError:
        MOCK=1;say('test place:',sh('appops set com.android.shell android:mock_location allow; appops set 0 android:mock_location allow; cmd location set-location-enabled true; cmd location providers add-test-provider network; cmd location providers set-test-provider-enabled network true; dumpsys location | grep -iE "provider|enabled" | head -12'))
    for i in range(secs):
        o=adb('emu','geo','fix',str(lng),str(lat)).decode();q=sh(f'cmd location providers set-test-provider-location network --location {lat},{lng} --accuracy 900')
        if i==0:say('geo',o.strip(),q.strip()[:120])
        time.sleep(1)
def noplace():
    """The phone is in Lahore when the app starts for the first time."""
    for k in('ACCESS_COARSE_LOCATION','ACCESS_BACKGROUND_LOCATION'):sh(f'pm revoke {P} android.permission.{k}')
    sh('settings put secure location_mode 3; settings put global auto_time_zone 0; cmd alarm set-timezone Asia/Karachi');say('zone',sh('getprop persist.sys.timezone').strip());geo(31.55,74.34,3)
def chicago():
    """The phone is in Chicago, with the widgets already out: name without a weekday, schedule without a note."""
    sh('cmd alarm set-timezone America/Chicago');geo(41.88,-87.63,3);sh(f'am start -n {P}/.Main');geo(41.88,-87.63,20);places_('Chicago');home();swipe(1);time.sleep(6);shot('widget_chi')
def inchi():
    """The phone is in Chicago from the start."""
    global SPOT;SPOT=(41.88,-87.63)
    for k in('ACCESS_COARSE_LOCATION','ACCESS_BACKGROUND_LOCATION'):sh(f'pm revoke {P} android.permission.{k}')
    sh('settings put secure location_mode 3; settings put global auto_time_zone 0; cmd alarm set-timezone America/Chicago');geo(*SPOT,3)
def seechi():home();swipe(1);time.sleep(6);shot('widget_chi');say('error',prefs('lastError'))
SPOT=(31.55,74.34)
def askloc():
    n=[x for x in ui() if x['text']];say('asked:',[x['text'] for x in n][:8]);shot('ask_place');l=[x for x in n if re.search('While using',x['text'])]
    if l:m=mid(l[0]);tap(m[0],m[1])
    geo(*SPOT,25);places_('after yes');shot('app_place')
def places_(t):
    pl=prefs('plan');say(t,'| place',prefs('place'),'| planAt',prefs('planAt'),'| by',re.findall('"by":"([^"]*)"',str(prefs('madPray'))),'| rule',re.findall('"rule":(\\[[^\\]]*\\])',str(prefs('madPray'))),'| weather',str(prefs('madisonWx'))[:60]);say('   clocks',[x['text'] for x in ui() if x['text'] and not x['text'].startswith('Set')][:14]);say('   plan',str(pl)[:220]);say('   alerts',notes(),re.findall(r'android.t(?:itle|ext)=String \(([^)]*)\)',sh('dumpsys notification --noredact | grep -A60 "pkg=com.danish.madison" | grep -E "android.title=|android.text="'))[:8])
def travel():
    """In Lahore the widget has Lahore first and Madison second; then the phone flies to Chicago."""
    global T0;home();swipe(1);time.sleep(5);shot('widget_lahore');say('widget says',[x['text'] for x in ui() if x['text']][:16])
    m=[x for x in ui() if x['resource-id'].endswith(':id/pill')]
    if m:q=mid(m[0]);tap(q[0]-60,q[1]);time.sleep(3);shot('five_lahore');tap(q[0],q[1]);time.sleep(1)
    time.sleep(660-300);sh('cmd alarm set-timezone America/Chicago');geo(41.88,-87.63,3);time.sleep(4);places_('landed, app closed');shot('landed');sh('cmd statusbar expand-notifications');time.sleep(3);shot('landed_note');sh('cmd statusbar collapse')
    time.sleep(200);sh(f'am start -n {P}/.Main');geo(41.88,-87.63,45);places_('app opened in Chicago');shot('app_chicago');sh('input keyevent 3');time.sleep(2);swipe(1);time.sleep(5);shot('widget_chicago');say('widget says',[x['text'] for x in ui() if x['text']][:16]);say('error',prefs('lastError'))
def coming():
    """The forecast as it is, then one of each kind put in by hand."""
    say('soon',prefs('soon'));say('day',prefs('dayWx'));home();swipe(1);time.sleep(2);shot('soon_real');t=int(time.time()*1000)
    for k,n,mn in(('blizzard','Snowstorm',185),('storm','Thunderstorm',25),('rain','Rain',63)):
        v='{\\"at\\":%d,\\"l\\":[{\\"k\\":\\"%s\\",\\"n\\":\\"%s\\",\\"at\\":%d,\\"to\\":%d,\\"hard\\":true,\\"say\\":\\"From 8 pm to 2 am, about 12 cm (5 in), 80%% likely.\\"}]}'%(t,k,n,t+mn*60000,t+(mn+300)*60000)
        say(sh(f'am broadcast -n {P}/.Act -a testset --es k soon --es v "{v}"').strip()[-40:]);time.sleep(3);shot('soon_'+k)
    l=[n for n in ui() if n['resource-id'].endswith(':id/soon')];say('symbol',[n['bounds'] for n in l])
    if l:m=mid(l[0]);tap(m[0],m[1]);time.sleep(1.2);shot('soon_said')
def over():
    """A prayer that ends by itself: its alert must survive a swipe while it is on, and be gone when the time is over."""
    d=sh('date +%Y-%m-%d').strip();w,h=WH;t=int(time.time()*1000);say('before',notes())
    sh(f'am broadcast -n {P}/.Pray -a at --es what start --ei i 1 --es day {d} --el from {t-1000} --el to {t+42000}');time.sleep(4);say('begun',notes());sh('cmd statusbar expand-notifications');time.sleep(3);shot('over_alert')
    l=[n for n in ui() if 'Dhuhr' in n['text']];y=mid(l[0])[1] if l else h*.285;sh(f'input swipe {int(w*.2)} {int(y)} {int(w*.98)} {int(y)} 160');time.sleep(3);say('after a swipe',notes());shot('over_swiped')
    time.sleep(max(0,t/1000+46-time.time()));say('4 s after the end',notes(),prefs('stay'));shot('over_gone');sh('cmd statusbar collapse')
def where_(t):say(t,'pages',prefs('wallPages'),'mode',prefs('wallMode'),'move',prefs('wallMove'))
def blindfull():
    home();where_('before');shot('blind_0');swipe(1);time.sleep(1.5);shot('blind_1');where_('after one swipe');swipe(-1);time.sleep(1.5);shot('blind_2');swipe(1);time.sleep(1.5);shot('blind_3')
    for k in range(3):swipe(-1)
    reel('blindfull',24,lambda:(time.sleep(2),slow(1,1500),time.sleep(3),slow(-1,1500),time.sleep(3),slow(1,400),time.sleep(3)))
def blindframe():
    w,h=WH
    for k in range(4):
        sett();tap(w*.222,h*.186);time.sleep(4)
        if prefs('wallMode')=='frame':break
    where_('frame');home();time.sleep(12)
    for k in range(4):
        home();swipe(1);time.sleep(3);shot(f'bf_hint{k}');tap(w*.5,h*.25);time.sleep(9)
        if prefs('wallFrame'):break
    time.sleep(20);say('frame',prefs('wallFrame'),'on page',k);shot('bf_w');swipe(-1);time.sleep(2);shot('bf_l');swipe(1);time.sleep(2);shot('bf_w2')
    for k in range(2):swipe(1);time.sleep(2);shot(f'bf_r{k}')
    where_('after the swipes');say('frame still',prefs('wallFrame'))
    reel('blindframe',24,lambda:(time.sleep(2),slow(-1,1500),time.sleep(3),slow(1,1500),time.sleep(3),slow(1,400),time.sleep(3)))
def five():
    """The prayer label under Madison: open the five, close them again."""
    home();swipe(1);time.sleep(3);shot('five_0')
    for x,y in((.25,.272),(.25,.262)):
        tap(WH[0]*x,WH[1]*y);time.sleep(4);shot(f'five_{y}')
        if 'open' in str(sh(f"grep '\"open' /data/data/{P}/shared_prefs/m.xml")):break
    say('open?',sh(f"grep '\"open' /data/data/{P}/shared_prefs/m.xml").strip())
def ticks():
    """Processor time used by the app and by its page's own process, in hundredths of a second."""
    t={}
    for l in sh("ps -A -o PID,NAME | grep -E 'danish|webview:sandboxed|webview_zygote'").split('\n'):
        q=l.split()
        if len(q)<2 or 'zygote' in q[1]:continue
        a=sh(f'cat /proc/{q[0]}/stat').rsplit(')',1)[-1].split()
        if len(a)>13:t[q[1][-24:]+' '+q[0]]=int(a[11])+int(a[12])
    return t
def used(name,secs):
    a=ticks();t=time.time();time.sleep(secs);b=ticks();d=time.time()-t;say(f'{name}: '+(', '.join(f'{k} {(b[k]-a.get(k,0))/d:.1f}%' for k in b if k in a) or 'nothing runs'))
def rest():
    """What it costs: in use, left alone, behind another app, with the screen off."""
    home();swipe(1);time.sleep(6);where_('rest');say('frame',prefs('wallFrame'));used('home screen, just touched',5);time.sleep(4);used('home screen, left alone',12);time.sleep(45);used('home screen, long alone',12);say(sh('dumpsys alarm | grep -iE -A4 "danish" | grep -iE "tag|type|when|RTC" | head -12'))
    sh('am start -a android.settings.SETTINGS');time.sleep(12);used('behind another app',20);sh('input keyevent 223');time.sleep(8);used('screen off',20);sh('input keyevent 224');time.sleep(2);sh('wm dismiss-keyguard');time.sleep(6);shot('awake')
def drift():
    w,h=WH;sett();shot('move_settings');tap(w*.222,h*.385);time.sleep(4);where_('drift?');shot('move_settings_b');home();swipe(1)
    for k in range(4):shot(f'drift_{k}');time.sleep(11)
def report():
    a=sh('dumpsys dropbox --print data_app_anr');i=a.find('"main"');say('no pulse:',prefs('noPulse'));say('--- main thread at the ANR:',a[i:i+5200] if i>=0 else 'none')
    say('last error noted by the app:',prefs('lastError'));say(sh(f'dumpsys meminfo {P} | grep -E "TOTAL|Graphics|Native Heap|Java Heap" | head'));l=open('shots/full.txt',errors='replace').read();open('shots/logcat.txt','w').write('\n'.join(x for x in l.split('\n') if re.search('freez|froze|ANR|Madison|danish|RemoteViews|AppWidget|appwidget|BroadcastQueue|FATAL',x))[-400000:]);say('\n'.join(x[6:230] for x in l.split('\n') if re.search('/Madison|^\\S+ \\S+ W/Madison|ANR in com.danish|FATAL|freezing.*(danish|webview)|unfroz|Keep',x))[-9000:]);say('crashes:',l.count('FATAL EXCEPTION'),'ANR:',l.count('ANR in '))
def seek(t,top=False):
    """The settings line with these words, brought into view."""
    w,h=WH;sett()
    for k in range(9):
        l=[n for n in ui() if re.search(t,n['text'] or n['content-desc'],re.I)]
        l=[n for n in l if mid(n)[2][3]-mid(n)[2][1]>12 and h*.14<mid(n)[1]<h*.76]
        if l:return l[0]
        sh(f'input swipe {int(w*.5)} {int(h*.72)} {int(w*.5)} {int(h*.40)} 500');time.sleep(2)
    say('NOT IN SETTINGS',t);shot('not_found');return None
def press(t):
    n=seek(t)
    if n:m=mid(n);say('pressing',(n['text'] or n['content-desc'])[:60],m);tap(m[0],m[1]);time.sleep(3)
    return bool(n)
def cal():
    """An Outlook calendar on this phone, as Outlook's own app keeps it, with a day in it."""
    U='content://com.android.calendar/';Q='?caller_is_syncadapter=true\\&account_name=me@wisc.edu\\&account_type=com.microsoft.office.outlook';B=lambda **k:' '.join(f'--bind {a}:{"i" if isinstance(v,int) else "s"}:"{v}"' for a,v in k.items())
    say(sh(f'content insert --uri {U}calendars{Q} '+B(account_name='me@wisc.edu',account_type='com.microsoft.office.outlook',name='Calendar',calendar_displayName='Calendar',calendar_color=-13668400,calendar_access_level=700,ownerAccount='me@wisc.edu',visible=1,sync_events=1,calendar_timezone='America/Chicago')));c=sh(f'content query --uri {U}calendars --projection _id:account_type:visible');say(c);i=re.search(r'_id=(\d+), account_type=com.microsoft',c)
    if not i:return
    i=int(i.group(1));d0=int(sh('date -d "$(date +%Y-%m-%d) 00:00:00" +%s').strip() or 0);T=lambda h:int((d0+h*3600)*1000)
    for t,a,b,col in(('Chem 109 lecture',8.8333,9.6667,-13668400),('Discussion',11,11.8333,-3390396),('Lab meeting, Mays lab',14.5,15.5,-13721765),('Dinner with Omar',18.5,19.5,-7712816)):sh(f'content insert --uri {U}events{Q} '+' '.join([B(title=t,eventTimezone='America/Chicago'),f'--bind calendar_id:l:{i} --bind dtstart:l:{T(a)} --bind dtend:l:{T(b)} --bind eventColor:i:{col}']))
    say(sh(f'content query --uri {U}events --projection title:dtstart:calendar_id'))
def putL():
    put('Long')
    if not has('LongWidget'):time.sleep(5);put('Long')
def putD():put('Day')
def putT():put('Task')
def put(only=''):
    """Add the widgets from the app's own settings."""
    time.sleep(12)
    for k,t in(('Day','^Add today'),('Long','^Add Madison'),('Task','^Add the tasks')):
        if only and k!=only:continue
        for go in range(4):
            if not dialog():press(t)
            for _ in range(5):
                if dialog():break
                time.sleep(2)
            if not dialog():continue
            time.sleep(2);shot('dialog_'+k);l=[n for n in ui() if re.search('^(add|add to home screen|add automatically|add widget)$',(n['text'] or n['content-desc']).strip(),re.I)]
            if l:m=mid(l[-1]);tap(m[0],m[1])
            else:at(330,897)
            time.sleep(6)
            if not dialog():break
        say(k,'placed',has(k+'Widget'))
    home();time.sleep(30);say('last error noted by the app:',prefs('lastError'))
def seen_():
    """Every page of the home screen."""
    home()
    for i in range(4):shot(f'page_{i}');swipe(1)
    for i in range(4):swipe(-1)
def findw(rid):
    home()
    for i in range(5):
        l=[n for n in ui() if n.get('resource-id','').endswith(':id/'+rid)]
        if l:return i,mid(l[0])[2]
        swipe(1)
    return None,None
def lifetest():
    """Bring the widget to life: touch it once, slide away and back, slowly and quickly, on film."""
    say('mode',prefs('wallMode'));home();swipe(1);time.sleep(3);w,h=WH;shot('live_hint');tap(w*.7,h*.33);time.sleep(6);say('frame',prefs('wallFrame'),'home',num('wallHome'));time.sleep(22);shot('live');tap(w*.54,h*.36);time.sleep(1.2);shot('tap_info');time.sleep(6)
    where_('before sliding');reel('live'+str(N[0]),40,lambda:(time.sleep(2),slow(1,1500),time.sleep(3),slow(-1,1500),time.sleep(4),slow(1,350),time.sleep(3),slow(-1,350),time.sleep(4),slow(-1,350),time.sleep(3),slow(1,350),time.sleep(4)));shot('live_after');where_('after sliding')
    swipe(1);time.sleep(1);shot('next_page');sh('am start -a android.settings.SETTINGS');time.sleep(6);sh('input keyevent 3');time.sleep(3);shot('home_after_app');swipe(1);time.sleep(3);shot('back_on_page')
def tickw():
    """Tick the first task in the widget: a check for a second, then it is gone for good."""
    home();swipe(1);swipe(1);time.sleep(3);w,h=WH;shot('list');say('tasks',len(re.findall('"text"',prefs('tasks') or '')));tap(w*.2,h*.445);time.sleep(.5);shot('list_ticked');time.sleep(3);shot('list_gone');say('after the tick',len(re.findall('"text"',prefs('tasks') or '')),prefs('doneN'),'done left over:',len(re.findall('"done":[1-9]',prefs('tasks') or '')))
def num(k):
    m=re.search(r'name="'+k+r'" value="([^"]*)"',sh(f'cat /data/data/{P}/shared_prefs/*.xml'));return m.group(1) if m else None
def flicks():
    """Quick flicks there and back, then the Home button, which must lead the picture right after one touch of the widget."""
    home();swipe(1);time.sleep(2);w,h=WH;tap(w*.7,h*.33);time.sleep(5);say('page',num('wallP'),'home',num('wallHome'),prefs('wallFrame'))
    f=lambda d:slow(d,130)
    reel('flick',38,lambda:(time.sleep(2),f(1),time.sleep(3),f(-1),time.sleep(3),f(-1),time.sleep(3),f(1),time.sleep(3),f(1),time.sleep(3),f(-1),time.sleep(3)));shot('flick_end');say('page',num('wallP'))
    sh('input keyevent 3');time.sleep(3);shot('home_key');sh('input keyevent 3');time.sleep(3);shot('home_key_2')
def places():
    """Choose a place in the app and see it in the widget."""
    sett();shot('places_list');n=[x for x in ui() if re.search('^(Bascom Hill|State Street|Tenney Park|The Red Gym|Monona Terrace)$',x['text'])];say('list',[x['text'] for x in n]);n=[x for x in n if mid(x)[2][2]-mid(x)[2][0]>60]
    if n:m=mid(n[-1]);tap(m[0],m[1]-60);time.sleep(4);say('picked',prefs('spotBag'));i,r=findw('pill');time.sleep(16);shot('place_changed')
def sched():
    i,r=findw('pic');say('schedule on page',i,r);time.sleep(3);shot('schedule')
    sh(f'am start -n {P}/.Main -a day');time.sleep(7);shot('schedule_settings')
def ends():
    """From the moment a prayer begins until Prayed: swipe it away, twice; then press the button."""
    d=sh('date +%Y-%m-%d').strip();w,h=WH;t=int(time.time()*1000)
    say('before',notes());say(sh(f'am broadcast -n {P}/.Pray -a at --es what start --ei i 1 --es day {d} --el from {t-1000} --el to {t+5400000}').strip()[-30:]);time.sleep(4);say('begun',notes());home();shot('alert_home');sh('cmd statusbar expand-notifications');time.sleep(3);shot('alert')
    for k in range(3):
        l=[n for n in ui() if re.search('^Time for|Prayed',n['text'])];say([(n['text'],n['bounds']) for n in l][:6]);y=mid(l[0])[1] if l else h*.285
        sh(f'input swipe {int(w*.2)} {int(y)} {int(w*.98)} {int(y)} 160');time.sleep(2.5);say('after a swipe',notes());shot(f'alert_swiped_{k}')
    b=[n for n in ui() if n['text'].strip().lower()=='prayed']
    for n in b[:1]:m=mid(n);tap(m[0],m[1]);time.sleep(4)
    say('after Prayed',notes());shot('alert_done');sh('cmd statusbar collapse')
def now_():return int(sh('date +%s').strip() or 0)
def at_():
    m=re.search(r'"at":(\d{13})[,}](?!.*"at":\d{13})',re.sub(r'"navy":\{.*?\}|"sky":\{.*?\}|"snow":\{.*?\}','',prefs('madisonWx') or ''));return int(m.group(1))//1000 if m else 0
def bag_():
    b=prefs('spotBag') or '';m=re.search(r'"id":"(\w+)"',b),re.search(r'"till":(\d+)',b);return (m[0].group(1) if m[0] else '?'),(int(m[1].group(1))//1000 if m[1] else 0),len(re.findall('"',b.split('"left"')[-1].split(']')[0]))//2
def jump(secs):sh(f'date @{now_()+int(secs)}')
def stays():
    """Upgraded from the two hour version: every hour another place, and the picture asks the sky again every five minutes. The clock is moved on by hand."""
    sh('svc power stayon true; settings put global auto_time 0; settings put system screen_off_timeout 1800000');kind='LIVE' if onwall() else 'PAINTED';home();swipe(1);time.sleep(20)
    i,t,l=bag_();say(kind,'every',prefs('spotEvery'),'place',i,'stays for another',round((t-now_())/60,1),'min, still to come',l);shot('stay_'+kind)
    for k in range(3):
        a=at_();jump(300);n=now_();go=time.time()
        while at_()==a and time.time()-go<100:time.sleep(3)
        say(kind,'five minutes on: asked again',at_()!=a,'after',round(time.time()-go),'s, news now',now_()-at_(),'s old, place',bag_()[0])
    seen=[bag_()[0]]
    for k in range(3):
        i,t,l=bag_();jump(t-now_()-20);time.sleep(10);early=bag_()[0];go=time.time()
        while bag_()[0]==i and time.time()-go<100:time.sleep(2)
        j,u,l2=bag_();say(kind,'20 s before the hour still',early==i,'| then',i,'->',j,'at most',round(time.time()-go),'s later, next one in',round((u-now_())/60,1),'min, still to come',l2);seen.append(j);time.sleep(25);shot(f'stay_{kind}_{j}')
    say(kind,'order',seen,'error',prefs('lastError'))
def picker():
    """Choose the time by hand in the settings."""
    sett();w,h=WH
    for _ in range(4):
        n=find('^How long each place stays$')
        if n and mid(n)[1]<h*.6:break
        sh(f'input swipe {int(w*.5)} {int(h*.62)} {int(w*.5)} {int(h*.42)} 700');time.sleep(1.5)
    shot('picker');say('says',[x['text'] for x in ui() if re.search('stays until|^Longer$|^Shorter$',x['text'] or x['content-desc'])])
    for b in('^Longer$','^30 min$','^Shorter$'):
        hit(b);time.sleep(2.5);i,t,l=bag_();say('after',b,'every',prefs('spotEvery'),'h,',i,'for another',round((t-now_())/60,1),'min')
    shot('picker_2');hit('^1 hour$');time.sleep(2);say('back to',prefs('spotEvery'),bag_())
ONLY=[x[5:] for x in open('test/parts.txt').read().split() if x.startswith('only:')]
def tour():
    """All ten places in the widget, one after another, from early afternoon into the night."""
    w,h=WH;d=sh('date -d "@$(( $(date +%s) + 86400 ))" +%Y-%m-%d').strip();sh('svc power stayon true; settings put global auto_time 0; settings put system screen_off_timeout 1800000')
    L=[('skyline','Madison skyline'),('terrace','Monona Terrace'),('bascom','Bascom Hall'),('state','State Street'),('tenney','Tenney Park'),('thai','Thai Pavilion'),('allen','Allen Centennial Garden'),('randall','Camp Randall'),('hill','Observatory Hill'),('gym','The Red Gym')];ids=[a for a,_ in L]
    T=['13:30','14:20','15:10','15:50','16:18','16:36','16:52','17:12','18:30','20:40'];seen=[]
    for k,(id_,n_) in enumerate(L):
        if ONLY and id_ not in ONLY:continue
        say(sh(f'date $(date -d "{d} {T[k]}:00" +%m%d%H%M%Y.%S)').strip());time.sleep(4);sett()
        for q in range(14):
            l=[x for x in ui() if (x['text'] or x['content-desc'])==n_];l=[mid(x) for x in l];l=[m for m in l if m[2][2]-m[2][0]>90 and 0<m[0]<w and h*.1<m[1]<h*.45]
            if l:tap(l[0][0],l[0][1]-60);time.sleep(3)
            now=bag_()[0]
            if now==id_:break
            if not l:
                r=ids.index(now)>k if now in ids and q<6 else q%2==0
                sh(f'input swipe {int(w*(.25 if r else .8))} {int(h*.225)} {int(w*(.8 if r else .25))} {int(h*.225)} 420');time.sleep(1)
        t=T[k];i=bag_()[0];seen.append(i);home();swipe(1);time.sleep(26);shot(f'tour_{k}_{i}');films(f'{i} at {t}')
        if k in(2,5,8):sh('logcat -c');jank('swipes over '+i,lambda:(slow(1,1500),time.sleep(2),slow(-1,1500),time.sleep(2),slow(1,250),time.sleep(2),slow(-1,250),time.sleep(2)))
    used('film running',8);say('all',seen,'error',prefs('lastError'))
def marks():
    """All five prayers of tomorrow already prayed, so that the tour shows their stars by day and by night. The app's own screen is photographed once at midday. Before the wallpaper is set: a forced stop takes it away."""
    d=sh('date -d "@$(( $(date +%s) + 86400 ))" +%Y-%m-%d').strip();sh('settings put global auto_time 0');sh(f'date $(date -d "{d} 13:10:00" +%m%d%H%M%Y.%S)');time.sleep(2)
    F=[x for x in sh(f'grep -l madisonWx /data/data/{P}/shared_prefs/*.xml').split() if x.endswith('.xml')]
    if not F:say('no settings file');return
    sh(f'am force-stop {P}');time.sleep(2);s=sh(f'cat {F[0]}');E=sh('date -d "@$(( $(date +%s) + 86400 ))" +%Y-%m-%d').strip();v='{'+','.join('&quot;'+q+'&quot;:{'+','.join('&quot;%s&quot;:1'%k for k in('fajr','dhuhr','asr','maghrib','isha'))+'}' for q in(d,E))+'}'
    s=re.sub(r'\s*<string name="done">[^<]*</string>','',s).replace('</map>','    <string name="done">'+v+'</string>\n</map>');open('marks.xml','w').write(s);adb('push','marks.xml','/data/local/tmp/marks.xml');sh(f'cat /data/local/tmp/marks.xml > {F[0]}')
    sh(f'am start -W -n {P}/.Main');time.sleep(25);shot('marks_app');say('done',prefs('done'))
PARTS=open('test/parts.txt').read().split()
for f in PARTS:
    if ':' not in f:step(globals()[f])
os.path.exists("shots/full.txt") and os.remove("shots/full.txt")

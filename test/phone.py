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
    if not alive():say('the phone is not answering before',f.__name__);return
    say('---',f.__name__,time.strftime('%T'))
    try:f()
    except Exception:say(traceback.format_exc())
def prefs(k):
    s=sh(f'cat /data/data/{P}/shared_prefs/*.xml');m=re.search(r'name="'+k+r'"[^>]*>([^<]*)<',s);return m.group(1).replace('&quot;','"') if m else None

def install():
    adb('root');time.sleep(4);adb('wait-for-device');say(adb('install','-g','app/android/out/Madison.apk',t=200).decode());say(sh('getprop ro.build.version.release; wm size; wm density; dumpsys package com.google.android.webview | grep versionName | head -1; dumpsys package com.android.webview | grep versionName | head -1'));sh('logcat -c');sh('settings put system screen_off_timeout 1800000');sh('svc power stayon true')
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
def tasks():
    main();hit('^Tasks$');time.sleep(2);e=[n for n in ui() if 'EditText' in n['class']];say('box',[n['bounds'] for n in e])
    if e:m=mid(e[0]);tap(m[0],m[1])
    time.sleep(3);shot('tasks_keyboard');sh('input text "buy%smilk%sand%seggs%stomorrow,%scall%smom%sat%s5pm%salso%sfinish%sthe%schem%slab%sreport%sby%smonday%sand%sum%slaundry"');time.sleep(2);shot('tasks_typed');[tap(*mid(n)[:2]) for n in ui() if n['text']=='Add' and 'Button' in n['class']][:1];time.sleep(2);shot('tasks_added');say('tasks saved:',(prefs('tasks') or '')[:700])
def widgets():
    for k,t in(('view','^Add the view'),('left','^Add the two-page view, left'),('right','^Add the two-page view, right'),('tasks','^Add the tasks')):
        if not find(t):main();hit('^Settings$');time.sleep(2)
        if k=='view':shot('settings')
        hit(t);time.sleep(4);shot('pin_'+k);b=find('^Add to home screen$|^Add automatically$|id/button1$')
        if b:m=mid(b);tap(m[0],m[1])
        else:say('no dialog',[(x['text'],x['content-desc']) for x in ui() if x['text'] or x['content-desc']][:20])
        time.sleep(5)
    sh('input keyevent 3');time.sleep(3);shot('home_first');time.sleep(12);shot('home_15s');time.sleep(15);shot('home_30s');say(sh('dumpsys appwidget | grep -B1 -A8 "hostId=" | grep -A8 -i danish | head -40'));say('last error noted by the app:',prefs('lastError'))
def swipe(d):
    w,h=WH;sh(f'input swipe {int(w*(.85 if d>0 else .15))} {int(h*.62)} {int(w*(.15 if d>0 else .85))} {int(h*.62)} 250');time.sleep(2)
def pages():
    for i in range(4):shot(f'page_{i}');swipe(1)
    for i in range(5):swipe(-1)
def where(rid):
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
    r=[mid(n)[2] for n in ui() if n['resource-id'].endswith(':id/root')];say('roots',r)
    if r:
        a,b,c,d=r[0];t0=time.time();tap(a+(c-a)*.745,b+(d-b)*.47)
        for i in range(6):shot(f'widget_shake_{i}');say('shake',i,round(time.time()-t0,2))
        time.sleep(1);tap(a+(c-a)*.745,b+(d-b)*.47);time.sleep(5);shot('widget_info');time.sleep(2);tap(a+(c-a)*.56,b+(d-b)*.70)
        for i in range(5):shot(f'widget_lake_{i}')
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
def report():
    say('last error noted by the app:',prefs('lastError'));say(sh(f'dumpsys meminfo {P} | grep -E "TOTAL|Graphics|Native Heap|Java Heap" | head'));l=sh('logcat -d -v time',t=60);open('shots/logcat.txt','w').write('\n'.join(x for x in l.split('\n') if re.search('Madison |AndroidRuntime|ANR|madison|Madison|chromium|RemoteViews|AppWidget|appwidget|BroadcastQueue|FATAL',x))[-400000:]);say('\n'.join(x[6:200] for x in l.split('\n') if '/Madison' in x)[-6000:]);say('crashes:',l.count('FATAL EXCEPTION'),'ANR:',l.count('ANR in '))
PARTS=open('test/parts.txt').read().split()
for f in PARTS:step(globals()[f])

// The phone fetches lightly: see LIGHT below.
const MAD_LIGHT=true;
// The phone side: talks to Android, keeps what is saved, and asks the live services. Without Android (in a browser) it falls back to simple stand-ins, for testing.
const N_=window.Native||null,mem_={},Droid={
  get:k=>{try{const v=N_?N_.get(k):mem_[k];return v?JSON.parse(v):null}catch(e){return null}},
  set:(k,v)=>{const s=JSON.stringify(v);if(N_)N_.set(k,s);else mem_[k]=s},
  call:(n,...a)=>{try{return N_&&N_[n]?N_[n](...a):undefined}catch(e){return undefined}}};
// Every request goes through Android, because some of the services do not answer web pages.
let netId=0;const waits=new Map;window.__net=(id,status,b64)=>{const w=waits.get(id);if(!w)return;waits.delete(id);if(!status)w[1](Error('offline'));else{const u=Uint8Array.from(atob(b64||''),c=>c.charCodeAt(0)),t=new TextDecoder().decode(u);w[0]({ok:status>=200&&status<300,status,text:async()=>t,json:async()=>JSON.parse(t)})}};
const net=(u,o)=>N_&&N_.fetch?new Promise((ok,no)=>{const id='n'+(++netId);waits.set(id,[ok,no]);o?.signal?.addEventListener('abort',()=>{if(waits.delete(id))no(Error('timeout'))});N_.fetch(id,u)}):fetch(u,o);
const LIVE=(()=>{const heard=[],chrome={storage:{local:{async get(k){const o={};for(const n of[].concat(k)){const v=Droid.get(n);if(v!=null)o[n]=v}return o},async set(o){const c={};for(const n in o){c[n]={newValue:o[n]};Droid.set(n,o[n])}for(const f of heard)f(c)}},onChanged:{addListener(f){heard.push(f)}}},runtime:{onMessage:{addListener(){}},getURL:n=>n,getManifest:()=>({version:''}),reload(){}},notifications:null,tabs:null},fetch=net;
//BACKGROUND
  return{weather,prayers,feasts,timesFor,onChange:f=>heard.push(f)}})();
const load=(()=>{let n=0;const idle=[];const f=async name=>{n++;try{const r=await fetch('img/'+name+'.webp');if(!r.ok)throw Error(name);return await createImageBitmap(await r.blob())}finally{if(--n===0)setTimeout_(()=>{if(n===0)idle.splice(0).forEach(g=>g())})}};f.busy=()=>n;f.done=()=>n?new Promise(r=>idle.push(r)):Promise.resolve();return f})();
// Timers sleep in a page nobody is looking at; a message to oneself does not.
function setTimeout_(g){const c=new MessageChannel;c.port1.onmessage=()=>{c.port1.close();g()};c.port2.postMessage(0)}
const CITY=['Lahore','Islamabad','Karachi'];
let F={pray:null,hol:null,done:{},set:{}},wx=null,TASKS=[];
function readAll(){F.done=Droid.get('done')||{};F.set={city:'Lahore',start:true,end:true,...(Droid.get('madSet')||{})};F.pray=Droid.get('madPray')||F.pray;F.hol=Droid.get('madHol')||F.hol;TASKS=Droid.get('tasks')||[];const w=Droid.get('madisonWx');if(w&&w.t!=null){wx=w;liveSky(wx.navy)}}
const timesOn=k=>F.pray?.days&&F.pray.school===(F.set.hanafi?1:0)&&sound(F.pray.days[k])?F.pray.days[k]:reckon(k,F.set.hanafi?1:0),today_=()=>chi(new Date()).key;
// What Android needs for its alarms and widgets: when each prayer begins and ends, yesterday to four days from now, in real time.
function plan(){const c=chi(new Date()),now=Date.now(),off=k=>{const[y,m,d]=k.split('-').map(Number),n=Date.UTC(y,m-1,d,12),z=chi(new Date(n));return n-z.min*6e4},out=[];for(let i=-1;i<5;i++){const k=dayKey(c.key,i),t=timesOn(k),o=off(k),w=[['fajr',t[0],t[1]],['dhuhr',t[2],t[3]],['asr',t[3],t[4]],['maghrib',t[4],t[5]],['isha',t[5],t[6]]];out.push({day:k,w:w.map(([id,a,b])=>[id,Math.round(o+a*6e4),Math.round(o+b*6e4)])})}Droid.set('plan',out)}
const got=w=>{if(!w||w.t==null)return;wx=w;liveSky(wx.navy);view?.set({wx:skyFrom(wx)})};
let pulling=null;function pull(){return pulling||(pulling=(async()=>{const day=today_();const[w,p]=await Promise.all([LIVE.weather(true).catch(()=>null),LIVE.prayers(Date.now()-(Droid.get('prayAt')||0)>12*36e5).then(p=>{if(p)Droid.set('prayAt',Date.now());return p}).catch(()=>null),LIVE.feasts(F.hol&&F.hol.day!==day).catch(()=>null)]);if(w)got(w);if(p)F.pray=p;F.hol=Droid.get('madHol');plan();return!!w})().finally(()=>{pulling=null}))}
LIVE.onChange(o=>{if(o.madisonWx)got(o.madisonWx.newValue)});
// Today's list: finished ones stay until the day is over.
const dayOf=t=>chi(new Date(t)).key,keepTasks=()=>{const d=today_(),l=TASKS.filter(t=>!t.done||dayOf(t.done)===d);if(l.length!==TASKS.length){TASKS=l;Droid.set('tasks',TASKS)}},doneToday=()=>TASKS.filter(t=>t.done&&dayOf(t.done)===today_()).length;
const rank=t=>(t.due||'9999-99-99')+String(t.time??(t.part?{morning:540,afternoon:840,evening:1080,night:1200}[t.part]:1500)).padStart(5,'0');
const inOrder=l=>[...l].sort((a,b)=>(!!a.done-!!b.done)||(a.done?b.done-a.done:rank(a)<rank(b)?-1:rank(a)>rank(b)?1:a.at-b.at));
const DAY3=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],MON3=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
function dueText(t){if(!t.due)return'';const n=daysTo(today_(),t.due),d=new Date(t.due+'T12:00:00Z'),w=n<-1?-n+' days late':n===-1?'Yesterday':n===0?(t.part==='night'?'Tonight':'Today'):n===1?'Tomorrow':n<7?DAY3[d.getUTCDay()]:d.getUTCDate()+' '+MON3[d.getUTCMonth()];return w+(t.time!=null?' '+clock(t.time).replace(':00',''):t.part&&w!=='Tonight'?' '+t.part:'')}
let nid=0;const saveTasks=()=>{for(const t of TASKS)t.label=dueText(t);Droid.set('tasks',TASKS);Droid.call('changed','tasks')},
 addTasks=text=>{const l=garble(text,(({key,min})=>({key,min}))(chi(new Date()))).map(o=>({id:Date.now().toString(36)+(++nid),...o,done:0,at:Date.now()+nid}));if(l.length){TASKS.push(...l);saveTasks()}return l};
// Fahrenheit, Celsius and what it feels like in Celsius. If the service gives no feels-like, the official wind chill rule fills in.
const deg=(v,u)=>String(Math.round(v)||0).replace('-','\u2212')+'\u00b0'+u,toC=f=>(f-32)*5/9,feelsF=w=>w.f!=null?w.f:w.t<=50&&w.w>3?35.74+.6215*w.t-35.75*Math.pow(w.w,.16)+.4275*w.t*Math.pow(w.w,.16):w.t,temps=w=>[deg(w.t,'F'),deg(toC(w.t),'C'),'Feels like '+deg(toC(feelsF(w)),'C')];
// Smoothness first: a phone that cannot keep up gets a slightly softer picture, never a slower one. One that has room to spare gets every pixel of its screen. What was found is kept for the next time.
// Something that repeats only while somebody can see it: out of sight, nothing here wakes the phone.
const every=(ms,f)=>{let t=0;const go=()=>{if(document.hidden){clearInterval(t);t=0}else if(!t)t=setInterval(f,ms)};document.addEventListener('visibilitychange',go);go()};
function keepPace(d,least,most){const K='madSharp'+Math.round(most*10);let bad=0,good=0,cap=most;try{const s=JSON.parse(localStorage.getItem(K)||'null');if(s){cap=Math.min(most,s+.31);d.v=Math.min(most,Math.max(least,s))}}catch(e){}const set=(v,why)=>{d.v=Math.min(most,Math.max(least,v));bad=good=0;try{localStorage.setItem(K,JSON.stringify(+d.v.toFixed(2)))}catch(e){}console.log('Madison: '+why+', '+d.v.toFixed(2))};
  every(4000,()=>{if(!view)return;const l=view.pace();bad=l>=2?bad+1:0;good=l===0?good+1:0;if(bad>=(l>=4?1:2)&&d.v>least){cap=d.v-.05;set(d.v-.3,'softer picture')}else if(good>=5&&d.v+.05<Math.min(cap,most))set(Math.min(d.v+.3,cap),'sharper picture')});return d}
const inZone=(t,z)=>{const o=Object.fromEntries(new Intl.DateTimeFormat('en-GB',{timeZone:z,weekday:'long',day:'numeric',month:'long',hour:'numeric',minute:'2-digit',hourCycle:'h23'}).formatToParts(t).map(p=>[p.type,p.value]));const h=+o.hour%24;return{h,time:(h%12||12)+':'+o.minute,ap:h<12?'am':'pm',day:o.weekday,date:`${o.weekday} ${o.day} ${o.month}`}};
let view=null;const NAME5={fajr:'Fajr',dhuhr:'Dhuhr',asr:'Asr',maghrib:'Maghrib',isha:'Isha'};
function showPrayers(){const q=prayerNow(timesOn),D_=F.done[q.day]||{};view?.prayers(P5.map((p,i)=>({on:!!D_[p],st:D_[p]?'done':q.cur&&q.cur[0]===p?'now':'',t:clock(q.t[[0,2,3,4,5][i]])})),q.day);return[q,D_]}

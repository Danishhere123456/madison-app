// Prayer times and holiday dates. They come from AlAdhan (ISNA method, Madison); the sums below are only a stand-in for when it can't be reached.
const LAT=43.0731,LNG=-89.4012,ZONE_='America/Chicago',P5=['fajr','dhuhr','asr','maghrib','isha'];
const chi=t=>{const o=Object.fromEntries(new Intl.DateTimeFormat('en-CA',{timeZone:ZONE_,year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',second:'2-digit',hourCycle:'h23'}).formatToParts(t).map(p=>[p.type,p.value]));return{key:`${o.year}-${o.month}-${o.day}`,y:+o.year,m:+o.month,d:+o.day,min:+o.hour*60+ +o.minute+ +o.second/60}};
const dayKey=(k,n)=>{const d=new Date(k+'T12:00:00Z');d.setUTCDate(d.getUTCDate()+n);return d.toISOString().slice(0,10)},daysTo=(a,b)=>Math.round((Date.parse(b+'T12:00:00Z')-Date.parse(a+'T12:00:00Z'))/864e5);
const hijri=k=>{try{const o=Object.fromEntries(new Intl.DateTimeFormat('en-u-ca-islamic-umalqura-nu-latn',{timeZone:'UTC',year:'numeric',month:'numeric',day:'numeric'}).formatToParts(new Date(k+'T12:00:00Z')).map(p=>[p.type,p.value]));return[+o.day,+o.month,parseInt(o.year)]}catch(e){return null}};
const HM=['Muharram','Safar','Rabi al-Awwal','Rabi al-Thani','Jumada al-Awwal','Jumada al-Thani','Rajab','Shaban','Ramadan','Shawwal','Dhul Qadah','Dhul Hijjah'];
// One day as minutes after midnight: fajr, sunrise, dhuhr, asr, maghrib, isha, middle of the night
function reckon(k,school){const R=Math.PI/180,[y,m,d]=k.split('-').map(Number),jd=Date.UTC(y,m-1,d)/864e5+2440587.500-LNG/360,D=jd-2451545,sd=a=>Math.sin(a*R),cd=a=>Math.cos(a*R),fix=(a,n)=>((a%n)+n)%n;
  const at=t=>{const n=D+t/24,g=357.529+.98560028*n,Q=280.459+.98564736*n,L=Q+1.915*sd(g)+.02*sd(2*g),e=23.439-.00000036*n,ra=Math.atan2(cd(e)*sd(L),cd(L))/R/15;return[Math.asin(sd(e)*sd(L))/R,fix(Q/15-fix(ra,24)+12,24)-12]};
  const noon=t=>12-at(t)[1],ang=(a,t,s)=>{const[dc]=at(t),x=(-sd(a)-sd(dc)*sd(LAT))/(cd(dc)*cd(LAT));return noon(t)+s*Math.acos(Math.max(-1,Math.min(1,x)))/R/15},asr=t=>{const[dc]=at(t);return ang(-Math.atan(1/((school?2:1)+Math.tan(Math.abs(LAT-dc)*R)))/R,t,1)};
  const off=(()=>{const t=new Date(k+'T18:00:00Z'),c=chi(t);return(c.min-18*60)/60})(),z=h=>Math.round((h+off-LNG/15)*60),o=[z(ang(15,5,-1)),z(ang(.833,6,-1)),z(noon(12)),z(asr(13)),z(ang(.833,18,1)),z(ang(15,18,1))];o.push(Math.round((o[4]+o[1]+1440)/2));return o}
const sound=a=>Array.isArray(a)&&a.length===7&&a.every((v,i)=>Number.isFinite(v)&&(!i||v>a[i-1]));
// The four holidays, by Islamic month and day
const FEAST=[['ramadan',9,1],['fitr',10,1],['adha',12,10],['mawlid',3,12]];
function feastsByRule(k,span=760){const o=[];for(let i=-32;i<span;i++){const g=dayKey(k,i),h=hijri(g);if(!h)return[];const f=FEAST.find(f=>f[1]===h[1]&&f[2]===h[0]);if(f)o.push([f[0],g])}return o}
// What is on now, what is next, and which day the ticks belong to (a day runs from one Fajr to the next).
function prayerNow(get,now=chi(new Date())){const T=get(now.key),Y=get(dayKey(now.key,-1)),N=get(dayKey(now.key,1)),m=now.min,wins=t=>[['fajr',t[0],t[1]],['dhuhr',t[2],t[3]],['asr',t[3],t[4]],['maghrib',t[4],t[5]],['isha',t[5],t[6]]];
  if(m<T[0]){const l=wins(Y),i=l[4];return{day:dayKey(now.key,-1),t:Y,m:m+1440,cur:m+1440<i[2]?i:null,next:['fajr',T[0]+1440,T[1]+1440],early:true}}
  const l=wins(T),cur=l.find(w=>m>=w[1]&&m<w[2])||null,next=l.find(w=>w[1]>m)||['fajr',N[0]+1440,N[1]+1440];return{day:now.key,t:T,m,cur,next}}
const clock=v=>{v=Math.round(((v%1440)+1440)%1440);const h=Math.floor(v/60),m=v%60;return`${h%12||12}:${String(m).padStart(2,'0')} ${h<12?'am':'pm'}`},span=v=>{v=Math.max(0,Math.ceil(v));const h=Math.floor(v/60),m=v%60;return h?m?`${h} h ${m} min`:`${h} h`:`${m} min`};
// Where the sun and the moon really are over Madison: height above the horizon, compass bearing (180 is south), and how much of the moon is lit.
const SKYR=Math.PI/180,days2000=t=>t/864e5-10957.500,place_=(ra,dec,d)=>{const H=(280.46062+360.98564737*d+LNG)*SKYR-ra,f=LAT*SKYR;return{alt:Math.asin(Math.sin(f)*Math.sin(dec)+Math.cos(f)*Math.cos(dec)*Math.cos(H))/SKYR,az:((Math.atan2(Math.sin(H),Math.cos(H)*Math.sin(f)-Math.tan(dec)*Math.cos(f))/SKYR+180)%360+360)%360}},eq_=(l,b)=>{const e=23.4397*SKYR;return[Math.atan2(Math.sin(l)*Math.cos(e)-Math.tan(b)*Math.sin(e),Math.cos(l)),Math.asin(Math.sin(b)*Math.cos(e)+Math.cos(b)*Math.sin(e)*Math.sin(l))]};
const sunLon=d=>{const M=(357.5291+.98560028*d)*SKYR;return M+(1.9148*Math.sin(M)+.02*Math.sin(2*M)+.0003*Math.sin(3*M)+282.9373+.0000470935*d)*SKYR};
function sunRaw(t){const d=days2000(+t),[ra,dec]=eq_(sunLon(d),0),p=place_(ra,dec,d);p.reach=180-Math.acos(Math.max(-1,Math.min(1,Math.sin(dec)/Math.cos(LAT*SKYR))))/SKYR;return p}
// The moon from the main terms of the standard lunar theory (Meeus), seen from Madison and not from the middle of the Earth: good to a minute or two at moonrise.
function moonRaw(t){const d=days2000(+t),k=SKYR,s=a=>Math.sin(a*k),c=a=>Math.cos(a*k),L=218.3164+13.17639648*d,D=297.8502+12.19074912*d,M=357.5291+.98560028*d,A=134.9634+13.06499295*d,F=93.2721+13.22935024*d,
  l=(L+6.2888*s(A)+1.2740*s(2*D-A)+.6583*s(2*D)+.2136*s(2*A)-.1851*s(M)-.1143*s(2*F)+.0588*s(2*D-2*A)+.0572*s(2*D-M-A)+.0533*s(2*D+A)+.0459*s(2*D-M)-.0410*s(M-A)-.0348*s(D)-.0305*s(M+A)+.0153*s(2*D-2*F)-.0125*s(A+2*F)+.0110*s(A-2*F))*k,
  b=(5.1282*s(F)+.2806*s(A+F)+.2777*s(A-F)+.1732*s(2*D-F)+.0554*s(2*D-A+F)+.0463*s(2*D-A-F)+.0326*s(2*D+F))*k,par=.9508+.0518*c(A)+.0095*c(2*D-A)+.0078*c(2*D)+.0028*c(2*A),[ra,dec]=eq_(l,b),p=place_(ra,dec,d),el=(((l-sunLon(d))/k)%360+360)%360;p.alt-=par*Math.cos(p.alt*k);p.lit=(1-Math.cos(el*k)*Math.cos(b))/2;p.wax=el<180;return p}
// The live reading from the US Naval Observatory (see background.js) is the truth; the formulas above only move it on from that minute to the next, and stand in
// if the observatory cannot be reached. L: {at, sun:[height, bearing]|null, moon:[height, bearing]|null, lit, rises:[], sets:[]}
let SKYLIVE_=null;const gap_=(a,b)=>((a-b)%360+540)%360-180;
function liveSky(L){SKYLIVE_=null;if(!L||!L.at)return;const n={at:L.at,rises:L.rises||[],sets:L.sets||[],sun:[0,0],moon:[0,0],lit:0},ok=v=>v.every(x=>Math.abs(x)<1.500);if(L.sun){const p=sunRaw(L.at),d=[L.sun[0]-p.alt,gap_(L.sun[1],p.az)];if(ok(d))n.sun=d}
  if(L.moon){const p=moonRaw(L.at),d=[L.moon[0]-p.alt,gap_(L.moon[1],p.az)];if(ok(d))n.moon=d}else{const r=n.rises.concat(n.sets).sort((a,b)=>Math.abs(a-L.at)-Math.abs(b-L.at))[0];if(r){const d=[-.833-moonRaw(r).alt,0];if(ok(d))n.moon=d}}if(L.lit!=null){const d=L.lit-moonRaw(L.at).lit;if(Math.abs(d)<.04)n.lit=d}SKYLIVE_=n}
const near__=t=>SKYLIVE_&&Math.abs(+t-SKYLIVE_.at)<36*36e5;
function sunAt(t){const p=sunRaw(t);if(near__(t)){p.alt+=SKYLIVE_.sun[0];p.az+=SKYLIVE_.sun[1]}return p}
function moonAt(t){const p=moonRaw(t);if(near__(t)){p.alt+=SKYLIVE_.moon[0];p.az+=SKYLIVE_.moon[1];p.lit=Math.max(0,Math.min(1,p.lit+SKYLIVE_.lit))}return p}
// The moon by name, and when it next comes up over Madison.
const phaseOf=(lit,wax)=>lit<.025?'New moon':lit>.972?'Full moon':lit>.46&&lit<.545?(wax?'First quarter':'Last quarter'):(wax?'Waxing ':'Waning ')+(lit<.5?'crescent':'gibbous');
function moonrise(now){const L=SKYLIVE_&&SKYLIVE_.rises.filter(t=>t>+now).sort((a,b)=>a-b)[0];if(L&&L-now<30*36e5)return L;let a=moonAt(now).alt;for(let i=1;i<=310;i++){const t=+now+i*3e5,b=moonAt(t).alt;if(a<-.83&&b>=-.83)return t-3e5*(b+.83)/(b-a);a=b}return null}

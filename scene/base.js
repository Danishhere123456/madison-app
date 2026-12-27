// Helpers, and the weather in Madison as the scene sees it.
const rgb=h=>[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)],css=(c,a)=>a==null?`rgb(${c[0]|0},${c[1]|0},${c[2]|0})`:`rgba(${c[0]|0},${c[1]|0},${c[2]|0},${(+a).toFixed(3)})`;
const hex3=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const mixC=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t),cap01=x=>Math.max(0,Math.min(1,x)),ramp=(x,a,b)=>{x=cap01((x-a)/(b-a));return x*x*(3-2*x)},RAD=Math.PI/180;
const TZ='America/Chicago',FMT_=new Intl.DateTimeFormat('en-CA',{timeZone:TZ,year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}),PM_=new Map,parts_=t=>{const k=Math.floor(+t/6e4);let v=PM_.get(k);if(!v){if(PM_.size>200)PM_.clear();PM_.set(k,v=Object.fromEntries(FMT_.formatToParts(t).map(p=>[p.type,p.value])))}return v};
const seasonNow=(t=new Date())=>{const m=+parts_(t).month;return m===12||m<3?'winter':m<6?'spring':m<9?'summer':'fall'};
const still=()=>matchMedia('(prefers-reduced-motion:reduce)').matches,rnd=s=>{let r=s;return()=>(r=r*16807%2147483647)/2147483647};
// What each forecast code brings down: [kind, how hard, notes]
const CODE={45:['fog',.75,''],48:['fog',.9,'rime'],51:['rain',.14,'dz'],53:['rain',.28,'dz'],55:['rain',.42,'dz'],56:['rain',.16,'dz fz'],57:['rain',.36,'dz fz'],61:['rain',.32,''],63:['rain',.6,''],65:['rain',1,''],66:['rain',.32,'fz'],67:['rain',.75,'fz'],71:['snow',.28,''],73:['snow',.6,''],75:['snow',1,''],77:['snow',.22,'gr'],80:['rain',.34,'sh'],81:['rain',.62,'sh'],82:['rain',1,'sh'],85:['snow',.4,'sh'],86:['snow',.9,'sh'],95:['storm',.75,''],96:['storm',.85,'hail'],99:['storm',1,'hail']};
const NORM=[[19,.6],[23,.55],[35,.6],[47,.55],[59,.5],[69,.45],[73,.4],[71,.4],[63,.45],[50,.5],[37,.65],[24,.65]];
// r: {t F, w mph, g mph, az, c %, code, sd cm or null, ice 0-1 or null}
function skyFrom(r){if(!r){const m=+parts_(new Date()).month-1;return{t:NORM[m][0],w:7,g:10,az:250,c:NORM[m][1]*.7,k:'',n:0,sd:null,ice:m<2?.8:0,est:true}}const C=CODE[r.code],f=C?C[2]:'',c=cap01((r.c??40)/100);return{t:r.t,w:r.w||0,g:Math.max(r.g||0,r.w||0),az:r.az??250,c:r.cc??(!C?c:f.includes('sh')?Math.max(.55,Math.min(c,.86)):C[0]==='fog'?Math.max(c,.6):Math.max(c,.92)),k:C?C[0]:'',n:C?C[1]:0,fg:C&&C[0]==='fog'?r.fog??.62:0,sh:f.includes('sh'),fz:f.includes('fz'),dz:f.includes('dz'),hail:f.includes('hail')?(r.code===99?2:1):0,rime:f.includes('rime'),gr:f.includes('gr'),soft:r.cc!=null,sd:r.sd??null,ice:r.ice??null,rise:r.rise??null,set:r.set??null}}
// Ice needs weeks of cold: count degrees of frost day by day, and let warm days take them back.
function iceFrom(means){let x=0;for(const t of means)if(t!=null)x=Math.max(-60,Math.min(500,x+(30-t)));return cap01((x-60)/120)}

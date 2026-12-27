// The painter behind the widgets. Android asks for a picture of a given size; this draws the real scene for this minute and hands back a few frames.
(()=>{const cv=document.createElement('canvas');const PH={size:()=>SZ,hold:false,fresh:true,twice:6000};let SZ=[344,170,2],lastTap=-1e9,clk=performance.now(),key='',chain=Promise.resolve(),out=document.createElement('canvas');readAll();
view=makeMadison(cv,()=>({sky:[[113,176,223],[175,216,236],[236,242,230]],hill:[128,177,130],px:0,moon:false,r:32,x:200,y:80}),load,()=>{},()=>[],PH);
const step=ms=>{clk+=ms;view.step(clk)},nap=ms=>new Promise(r=>setTimeout(r,ms));
async function settle(){for(let i=0;i<40;i++){step(40);if(load.busy())await load.done();else if(view.ready)return true;else await nap(30)}return view.ready}
// The lake, in motion: a couple of seconds of real water, a strip across the picture, with the end melted into the beginning so it can run round and round.
const strip=document.createElement('canvas'),big=document.createElement('canvas');async function lake(j,W,H){const p=view.parts();if(!p)return;const h=32,t=Math.max(0,Math.min(96,Math.round((p.wy+p.land)/2/j.h*128-16))),q=j.soft||1,w1=Math.round(W*q),h1=Math.round(H*h/128*q),M=6,N=j.lake;strip.width=w1;strip.height=h1;big.width=w1;big.height=Math.round(H*q);const x=strip.getContext('2d'),b=big.getContext('2d'),y0=Math.round(big.height*t/128),keep=[];
  for(let k=0;k<N+M;k++){if(window.__hurry)return;step(100);view.frame(b,w1,big.height);const put=(a)=>{x.globalAlpha=a;x.drawImage(big,0,y0,w1,h1,0,0,w1,h1);x.globalAlpha=1};put(1);if(k<M){const c=document.createElement('canvas');c.width=w1;c.height=h1;c.getContext('2d').drawImage(strip,0,0);keep.push(c);continue}
    // the last few pictures fade into the few that came before the first
    const e=k-N;if(e>=0){x.globalAlpha=(e+1)/(M+1);x.drawImage(keep[e],0,0);x.globalAlpha=1}Droid.call('frame',j.id,'lake',t,strip.toDataURL('image/jpeg',.9).slice(23));if(k%3===0)await nap(0)}}
const mini=document.createElement('canvas');async function job(j){readAll();if(j.kind==='data'){await Promise.race([pull(),nap(15000)]);plan();Droid.call('done',j.id,'{}');return}if(j.fresh)await Promise.race([pull(),nap(9000)]);Droid.call('beat');plan();PH.pano=!!j.pano;PH.nofall=!!j.lake;PH.left=j.left||undefined;PH.clear=j.clear||undefined;const k=[j.w,j.h,j.d,PH.pano].join();SZ=[j.w,j.h,j.d];if(wx)view.set({wx:skyFrom(wx)});if(j.when)view.set({when:j.when});view.pan(0);const lit=j.star>=0;if(!lit)showPrayers();const n=doneToday(),grow=j.kind==='tasks'&&j.grow;PH.fresh=false;if(k!==key||j.fresh||!grow)view.flowers(grow?Math.max(0,n-1):n);
  if(!await settle())throw Error('not ready');Droid.call('beat');if(k!==key){key=k;for(let i=0,n=j.x!=null||grow||lit?6:14;i<n;i++)step(220);await settle()}else step(400);
  const W=Math.round(j.w*j.d*(j.scale||1)),H=Math.round(j.h*j.d*(j.scale||1));if(out.width!==W||out.height!==H){out.width=W;out.height=H}const x=out.getContext('2d'),z=view.scale();let say=null;
  if(j.x!=null){/* a second tap is one that came soon after the first, however long the drawing took */if(j.at!=null){PH.twice=j.at-lastTap<4000?1e9:0;lastTap=j.at}const u=j.x*j.w*z,v=j.y*j.h*z;clk+=1;const now=performance.now;const got=view.take(u,v);if(!got&&view.onLake(v))for(const p of[[u,v],[u+26,v+5],[u-20,v+9]])view.tap(...p);else{const s=view.release();if(s&&s.id){const f=s.id==='sun'||s.id==='moon'?skyTip(s.id):WHO[s.id];if(f)say=f}}}
  if(grow){PH.fresh=true;view.flowers(n);PH.fresh=false}if(lit)showPrayers();
  const lively=j.x!=null&&!say||grow||lit,w2=Math.round(W*.7),h2=Math.round(H*.7);PH.hold=!lively;const T_=lively?j.act||12:0;
  const air=()=>{const p=view.parts(),day=view.ink()==='dark'?1:0;return{falls:PH.falls||'',n:PH.fallN||0,day,cloud:wx?wx.c:0}};
  const note=()=>JSON.stringify({air:air(),parts:view.parts(),ink:view.ink(),say,temp:wx?Math.round(wx.t):null,at:wx?wx.at:0});
  if(T_){mini.width=w2;mini.height=h2;const y=mini.getContext('2d');for(let i=0;i<T_;i++){step(68);view.frame(y,w2,h2);Droid.call('frame',j.id,'act',i,mini.toDataURL('image/jpeg',.86).slice(23))}}window.__hurry=0;
  if(T_){Droid.call('ready',j.id,'act');PH.hold=false;for(let i=0;i<5;i++)step(200);PH.hold=true}
  for(let i=0;i<j.frames;i++){if(i){await nap(0);if(window.__hurry)break}for(let k2=0;k2<3;k2++)step(220);view.frame(x,W,H);Droid.call('frame',j.id,'loop',i,out.toDataURL('image/jpeg',.93).slice(23));if(!i&&(j.frames>1||j.lake)&&!lively)Droid.call('first',j.id,note())}
  if(j.lake&&!window.__hurry)await lake(j,W,H);PH.hold=false;
  Droid.call('done',j.id,note())}
window.__job=s=>{const j=JSON.parse(s);chain=chain.then(()=>job(j)).catch(e=>{PH.hold=false;Droid.call('failed',j.id,String(e&&e.message||e))})};Droid.call('engineUp')})();

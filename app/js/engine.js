// The painter behind the widgets. Android asks for a picture of a given size; this draws the real scene for this minute and hands back a few frames.
(()=>{const cv=document.createElement('canvas');const PH={size:()=>SZ,hold:false,fresh:true,twice:6000};let SZ=[344,170,2],lastTap=-1e9,clk=performance.now(),key='',chain=Promise.resolve(),out=document.createElement('canvas');readAll();
view=makeMadison(cv,()=>({sky:[[113,176,223],[175,216,236],[236,242,230]],hill:[128,177,130],px:0,moon:false,r:32,x:200,y:80}),load,()=>{},()=>[],PH);
const step=ms=>{clk+=ms;view.step(clk)},nap=ms=>new Promise(r=>setTimeout(r,ms));
async function settle(){for(let i=0;i<40;i++){step(40);if(load.busy())await load.done();else if(view.ready)return true;else await nap(30)}return view.ready}
const mini=document.createElement('canvas');async function job(j){readAll();if(j.kind==='data'){await Promise.race([pull(),nap(15000)]);plan();Droid.call('done',j.id,'{}');return}if(j.fresh)await Promise.race([pull(),nap(9000)]);Droid.call('beat');plan();PH.pano=!!j.pano;PH.left=j.left||undefined;PH.clear=j.clear||undefined;const k=[j.w,j.h,j.d,PH.pano].join();SZ=[j.w,j.h,j.d];if(wx)view.set({wx:skyFrom(wx)});if(j.when)view.set({when:j.when});view.pan(0);const lit=j.star>=0;if(!lit)showPrayers();const n=doneToday(),grow=j.kind==='tasks'&&j.grow;PH.fresh=false;if(k!==key||j.fresh||!grow)view.flowers(grow?Math.max(0,n-1):n);
  if(!await settle())throw Error('not ready');Droid.call('beat');if(k!==key){key=k;for(let i=0,n=j.x!=null||grow||lit?6:14;i<n;i++)step(220);await settle()}else step(400);
  const W=Math.round(j.w*j.d*(j.scale||1)),H=Math.round(j.h*j.d*(j.scale||1));if(out.width!==W||out.height!==H){out.width=W;out.height=H}const x=out.getContext('2d'),z=view.scale();let say=null;
  if(j.x!=null){/* a second tap is one that came soon after the first, however long the drawing took */if(j.at!=null){PH.twice=j.at-lastTap<4000?1e9:0;lastTap=j.at}const u=j.x*j.w*z,v=j.y*j.h*z;clk+=1;const now=performance.now;const got=view.take(u,v);if(!got&&view.onLake(v))for(const p of[[u,v],[u+26,v+5],[u-20,v+9]])view.tap(...p);else{const s=view.release();if(s&&s.id){const f=s.id==='sun'||s.id==='moon'?skyTip(s.id):WHO[s.id];if(f)say=f}}}
  if(grow){PH.fresh=true;view.flowers(n);PH.fresh=false}if(lit)showPrayers();
  const lively=j.x!=null&&!say||grow||lit,w2=Math.round(W*.7),h2=Math.round(H*.7);PH.hold=!lively;const T_=lively?j.act||12:0;
  const note=()=>JSON.stringify({parts:view.parts(),ink:view.ink(),say,temp:wx?Math.round(wx.t):null,at:wx?wx.at:0});
  if(T_){mini.width=w2;mini.height=h2;const y=mini.getContext('2d');for(let i=0;i<T_;i++){step(68);view.frame(y,w2,h2);Droid.call('frame',j.id,'act',i,mini.toDataURL('image/jpeg',.86).slice(23))}}window.__hurry=0;
  if(T_){Droid.call('ready',j.id,'act');PH.hold=false;for(let i=0;i<5;i++)step(200);PH.hold=true}
  for(let i=0;i<j.frames;i++){if(i){await nap(0);if(window.__hurry)break}for(let k2=0;k2<3;k2++)step(220);view.frame(x,W,H);Droid.call('frame',j.id,'loop',i,out.toDataURL('image/jpeg',.93).slice(23));if(!i&&j.frames>1&&!lively)Droid.call('first',j.id,note())}PH.hold=false;
  Droid.call('done',j.id,note())}
window.__job=s=>{const j=JSON.parse(s);chain=chain.then(()=>job(j)).catch(e=>{PH.hold=false;Droid.call('failed',j.id,String(e&&e.message||e))})};Droid.call('engineUp')})();

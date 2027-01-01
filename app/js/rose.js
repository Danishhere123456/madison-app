  // ---- the five prayers by day: the star pattern that opens where the day sky is touched, five of them, one for each prayer. Twelve designs; another one every day, and none comes back before all have been.
  // Every design is built like the touch: a star drawn in white lines, a ring of cut pieces round it, and small marks at the edge. Outer size 20.5.
  const RG=(()=>{const T=PI*2,W_='255,255,255',
      // {n/k}: a star of straight lines, every k-th of n points joined
      star=(x,n,k,r,w=1.5,rot=0)=>{x.lineWidth=w;x.lineJoin='miter';x.miterLimit=3;const g=(a,b)=>b?g(b,a%b):a,d=g(n,k);for(let s=0;s<d;s++){x.beginPath();for(let i=0;i<n/d;i++){const a=rot+(s+i*k)*T/n;x.lineTo(Math.cos(a)*r,sin(a)*r)}x.closePath();x.stroke()}},
      turn=(x,n,f,o=0)=>{for(let i=0;i<n;i++){x.save();x.rotate((i+o)*T/n);f(i);x.restore()}},
      fil=(x,c,a=1)=>{x.fillStyle=`rgba(${c},${a})`;x.fill()},
      dot=(x,r,q,c,a)=>{x.beginPath();x.arc(r,0,q,0,7);fil(x,c,a)},
      gem=(x,r,l,w,c,b=.8)=>{x.beginPath();x.moveTo(r+l,0);x.lineTo(r,w);x.lineTo(r-l*b,0);x.lineTo(r,-w);x.closePath();fil(x,c)},
      petal=(x,r,l,w,c)=>{x.beginPath();x.moveTo(r-l,0);x.bezierCurveTo(r-l*.35,w*1.15,r+l*.45,w*1.05,r+l,0);x.bezierCurveTo(r+l*.45,-w*1.05,r-l*.35,-w*1.15,r-l,0);fil(x,c)},
      tear=(x,r,l,w,c)=>{x.beginPath();x.moveTo(r-l,0);x.bezierCurveTo(r-l*.2,w*.35,r+l*.15,w,r+l*.52,w);x.arc(r+l*.52,0,w,PI/2,-PI/2,true);x.bezierCurveTo(r+l*.15,-w,r-l*.2,-w*.35,r-l,0);fil(x,c)},
      arch=(x,r,l,w,c)=>{x.beginPath();x.moveTo(r-l,w);x.lineTo(r+l*.15,w);x.quadraticCurveTo(r+l*.72,w*.92,r+l,0);x.quadraticCurveTo(r+l*.72,-w*.92,r+l*.15,-w);x.lineTo(r-l,-w);x.closePath();if(c)fil(x,c)},
      moon=(x,r,q,c)=>{x.beginPath();x.arc(r,0,q,.72,T-.72);x.arc(r+q*.42,0,q*.74,T-1.06,1.06,true);x.closePath();fil(x,c)},
      tulip=(x,r,l,w,c)=>{x.beginPath();x.moveTo(r-l,0);x.bezierCurveTo(r-l*.9,w*1.25,r+l*.1,w*1.25,r+l*.9,w*.92);x.quadraticCurveTo(r+l*.42,w*.55,r+l*.34,w*.38);x.quadraticCurveTo(r+l*.75,w*.2,r+l*1.12,0);x.quadraticCurveTo(r+l*.75,-w*.2,r+l*.34,-w*.38);x.quadraticCurveTo(r+l*.42,-w*.55,r+l*.9,-w*.92);x.bezierCurveTo(r+l*.1,-w*1.25,r-l*.9,-w*1.25,r-l,0);fil(x,c)},
      bar=(x,a,b,w,c,o=1)=>{x.beginPath();x.moveTo(a,-w);x.lineTo(b,-w*.3);x.lineTo(b,w*.3);x.lineTo(a,w);x.closePath();fil(x,c,o)},
      hoop=(x,r,w,c,a=1)=>{x.lineWidth=w;x.strokeStyle=`rgba(${c},${a})`;x.beginPath();x.arc(0,0,r,0,7);x.stroke()};
    // [name, one colour for each prayer, a second colour, how the five stand together, the star, the ring, the edge]
    return[
     ['Khatam',['255,201,60','255,201,60','255,201,60','255,201,60','255,201,60'],'255,156,107','arc',
      (x,m)=>{star(x,8,2,8.4);dot(x,0,2,m)},(x,m)=>turn(x,8,i=>gem(x,13.5,4,1.9,i%2?m:W_)),(x,m,s)=>turn(x,8,i=>dot(x,19.5,1.15,i%2?W_:s),.5)],
     ['Shamsa',['88,132,232','255,190,40','255,146,48','240,88,108','118,90,206'],'255,222,128','rise',
      (x,m,s)=>{x.beginPath();x.arc(0,0,5.2,0,7);fil(x,m);star(x,16,6,8.6,.85);dot(x,0,1.9,W_)},(x,m)=>turn(x,16,i=>tear(x,12.9,3.5,i%2?1.15:1.45,i%2?W_:m)),(x,m,s)=>turn(x,16,i=>i%2?dot(x,18.4,.75,s):bar(x,17.6,20.6,.62,W_))],
     ['Girih',['46,196,178','34,176,198','42,150,214','66,122,218','96,98,214'],'255,208,84','wave',
      (x,m)=>{star(x,10,3,8.8,1.25);x.beginPath();for(let i=0;i<10;i++)x.lineTo(Math.cos(i*T/10)*2.7,sin(i*T/10)*2.7);x.closePath();fil(x,m)},(x,m,s)=>turn(x,10,i=>gem(x,13.6,4,2.15,i%2?W_:m,1)),(x,m,s)=>turn(x,10,i=>gem(x,18.6,1.7,1.15,s,1),.5)],
     ['Gulab',['255,150,172','250,116,156','236,86,146','212,70,148','180,66,154'],'255,216,140','ring',
      (x,m,s)=>{star(x,8,3,7.2,1.15);dot(x,0,1.9,s)},(x,m,s)=>{turn(x,8,i=>petal(x,12.6,5.4,4.3,m));turn(x,8,i=>petal(x,12.4,3.5,1.5,W_))},(x,m,s)=>{turn(x,8,i=>dot(x,17.6,1.15,s),.5);turn(x,8,i=>dot(x,20,.75,W_))}],
     ['Zellige',['128,204,70','68,188,98','28,170,124','20,152,152','28,130,172'],'255,214,92','grow',
      (x,m,s)=>{star(x,12,3,8.5,1.2);dot(x,0,2.2,s)},(x,m,s)=>turn(x,12,i=>gem(x,13.3,4.1,1.55,i%2?W_:m)),(x,m,s)=>turn(x,12,i=>i%2?dot(x,19.3,.9,W_):gem(x,18.9,1.6,1.1,s,1),.5)],
     ['Najm',['255,206,66','255,172,50','252,136,50','240,96,62','220,62,80'],'255,240,196','zig',
      (x,m,s)=>{x.beginPath();for(let i=0;i<10;i++){const a=i*T/10-PI/2,r=i%2?4:8.8;x.lineTo(Math.cos(a)*r,sin(a)*r)}x.closePath();x.lineJoin='round';fil(x,m);x.lineWidth=1.2;x.stroke();dot(x,0,1.5,W_)},(x,m,s)=>{x.rotate(-PI/2);turn(x,5,i=>petal(x,14.2,3.6,2.1,W_));turn(x,5,i=>gem(x,11.9,4.2,2.5,m),.5)},(x,m,s)=>{x.rotate(-PI/2);turn(x,10,i=>dot(x,19,i%2?1.2:.8,i%2?m:W_));turn(x,10,i=>dot(x,17.6,.7,s),.5)}],
     ['Mihrab',['104,160,246','72,130,232','52,106,214','46,88,194','56,74,174'],'255,200,76','fall',
      (x,m,s)=>{star(x,8,2,7.2,1.3);dot(x,0,1.9,s)},(x,m,s)=>turn(x,8,i=>{arch(x,13.1,4.5,3.3,m);x.lineWidth=.9;x.lineJoin='round';x.stroke();dot(x,12.5,1.15,s)}),(x,m,s)=>turn(x,8,i=>{dot(x,18.2,1,s);dot(x,20.3,.55,W_)},.5)],
     ['Hilal',['255,238,186','255,226,146','255,212,104','250,196,80','242,178,64'],'255,150,118','quince',
      (x,m,s)=>{star(x,8,3,7.6,1.15);dot(x,0,2,m)},(x,m,s)=>turn(x,8,i=>moon(x,13.3,3.5,i%2?W_:m)),(x,m,s)=>turn(x,8,i=>gem(x,18.8,1.8,.95,i%2?W_:s,1),.5)],
     ['Lale',['242,84,88','230,58,70','212,42,64','192,34,68','168,32,76'],'46,186,188','swag',
      (x,m,s)=>{star(x,8,2,6.8,1.2);dot(x,0,2.1,s)},(x,m,s)=>{turn(x,8,i=>gem(x,11,3.4,1.1,s),.5);turn(x,8,i=>{tulip(x,13.4,4,3,m);dot(x,12,1,W_)})},(x,m,s)=>{turn(x,8,i=>dot(x,17.4,1.05,W_),.5);turn(x,8,i=>dot(x,20.2,.7,s))}],
     ['Jali',['208,172,255','186,144,250','162,116,242','138,94,224','114,78,200'],'255,188,214','crescent',
      (x,m,s)=>{star(x,12,5,9.4,.95);dot(x,0,1.9,s)},(x,m,s)=>{hoop(x,10.9,.8,W_,.95);turn(x,12,i=>dot(x,14,1.85,m));turn(x,12,i=>dot(x,14,.7,W_))},(x,m,s)=>{turn(x,12,i=>gem(x,18,1.9,1.15,i%2?W_:s,1),.5)}],
     ['Anar',['255,198,160','255,170,140','255,140,126','246,112,124','226,92,132'],'255,242,204','line',
      (x,m,s)=>{star(x,10,4,6.4,.95);dot(x,0,1.7,s)},(x,m,s)=>{turn(x,10,i=>petal(x,13.9,4.4,2.5,m),.5);turn(x,10,i=>petal(x,11.1,3.7,2.1,W_));turn(x,10,i=>dot(x,11.9,.8,m))},(x,m,s)=>turn(x,10,i=>dot(x,19.6,.95,i%2?W_:s))],
     ['Tawus',['44,194,162','32,170,192','54,130,216','96,102,216','148,86,206'],'255,206,74','spiral',
      (x,m,s)=>{star(x,7,3,7.4,1.15,-PI/2);dot(x,0,1.9,s)},(x,m,s)=>{x.rotate(-PI/2);turn(x,7,i=>{tear(x,13.3,5,2.7,m);dot(x,15.5,1.5,W_);dot(x,15.5,.75,s)});turn(x,7,i=>gem(x,12,2.8,1,W_),.5)},(x,m,s)=>{x.rotate(-PI/2);turn(x,7,i=>{dot(x,16.6,1,s)},.5);turn(x,7,i=>dot(x,20.3,.7,W_))}]]})();
  // how five stand together: [x, y, size], one step is a little more than one star
  const RF_={arc:[[-2,.56,.86],[-1,.12,.95],[0,-.04,1.08],[1,.12,.95],[2,.56,.86]],swag:[[-2,-.5,.95],[-1,-.08,.9],[0,.08,1.05],[1,-.08,.9],[2,-.5,.95]],rise:[[-1.9,.62,.78],[-.98,.42,.88],[0,.1,1],[.98,-.3,1.06],[1.9,-.8,.96]],fall:[[-1.9,-.72,.96],[-.98,-.3,1.06],[0,.06,1],[.98,.36,.88],[1.9,.58,.78]],wave:[[-1.98,.1,.9],[-1,-.34,1],[0,.05,.94],[1,.4,1],[1.98,-.05,.9]],
    zig:[[-1.72,-.36,.95],[-.86,.38,.95],[0,-.36,1.04],[.86,.38,.95],[1.72,-.36,.95]],line:[[-1.86,0,.7],[-1.02,0,.9],[0,0,1.2],[1.02,0,.9],[1.86,0,.7]],grow:[[-1.72,.42,.62],[-1.06,.12,.76],[-.24,-.04,.92],[.76,-.04,1.1],[1.96,.14,1.3]],ring:[[0,-.96,1],[.94,-.28,1],[.58,.82,1],[-.58,.82,1],[-.94,-.28,1]],quince:[[-1.04,-.66,.86],[1.04,-.66,.86],[0,0,1.16],[-1.04,.66,.86],[1.04,.66,.86]],
    nest:[[-1,-.46,.96],[-.5,.44,.96],[0,-.46,.96],[.5,.44,.96],[1,-.46,.96]],tower:[[-.44,-1,.96],[.46,-.5,.96],[-.44,0,.96],[.46,.5,.96],[-.44,1,.96]],
    crescent:[[.62,-1.18,.74],[-.34,-.9,.94],[-.78,0,1.1],[-.34,.9,.94],[.62,1.18,.74]],spiral:[[.14,.1,.66],[-.66,-.34,.8],[.3,-.92,.96],[1.3,-.06,1.1],[.5,1.1,1.24]]};
  const roseOf=day=>{const n=Math.round(Date.parse(day+'T12:00:00Z')/864e5),N=RG.length,mix=b=>{const R=rnd(4111+b*13),a=RG.map((_,i)=>i);for(let i=N-1;i>0;i--){const j=Math.floor(R()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a},b=Math.floor(n/N),A=mix(b),Z=mix(b-1);if(A[0]===Z[N-1])A.push(A.shift());return A[n-b*N]};
  let rsN=0,rsK='',rsP=null,rsS=[],rsSK='',rsOn=null,rsAt=0,rsB='',rsQ=null,rsT=0;const setRose=day=>{if(day)rsN=roseOf(day)};
  const RO=20.5,STEP=50;
  // the three sheets of one star: lines, ring, edge. They take the light of the hour a little, so that at sunset they are warm and under grey clouds quiet, and a fine shade keeps the white readable on a pale sky.
  function rosePics(r,i){const g=RG[rsN],z=r/RO,R=RO+5,L=LIGHT_,G=[255,250,242],lo=cap01(horizon*(1-P.grey)),sh=mixC([24,52,110],[92,30,70],lo),c_=v=>{const c=v.split(',').map((n,j)=>+n*(L[j]*.26+G[j]*.74)/255),m=(c[0]+c[1]+c[2])/3,q=P.grey*.16;return c.map(n=>Math.round(Math.min(255,n+(m-n)*q))).join()},ink=c_('255,255,255');
    return[4,5,6].map(l=>{const c=document.createElement('canvas'),w=Math.ceil(R*2*z*D);c.width=c.height=w;const x=c.getContext('2d');x.scale(w/(R*2),w/(R*2));x.translate(R,R);x.shadowColor=css(sh,.42);x.shadowBlur=2.6*z*D;x.strokeStyle=`rgb(${ink})`;const f=x.fill.bind(x);x.fill=(...a)=>{if(x.fillStyle==='#ffffff')x.fillStyle=`rgb(${ink})`;f(...a)};g[l](x,c_(g[1][i]),c_(g[2]));return c})}
  const rsSize=()=>SP?PH.kind==='wide'?1.06:1.08:1.5*K;
  // where they stand: together, in the largest clear piece of sky. Never behind the words, never on the sun, the moon or a flag, and on a roof only where there is nothing else
  function roseBox(){const F0=RG[rsN][3],z0=rsSize(),key=[rsN,spot&&spot.id,W,H,fr.k,fr.y|0,PH.clear,PH.left,sun.x/10|0,sun.y/10|0,sun.v>.05,heavenly&&heavenly.M?heavenly.M.x/14|0:0].join();if(key===rsK&&rsP)return rsP;rsK=key;
    const N_=Math.ceil(W/4)+1,TP=new Float32Array(N_),LO=new Float32Array(N_),sky_=SP?0:Math.max(skyT()+10*Z_,70*Z_);for(let i=0;i<N_;i++){TP[i]=SP?under(i*4):sky_;LO[i]=SP?lowAt(i*4,3):PH.kind==='full'&&info.top>sky_+80?info.top-5*K:hz}
    if(SP&&fr.p.flag){const[u,v]=U_(fr.p.flag[0],fr.p.flag[1]),l=9*fr.p.flag[2]*fr.k,d=wind()<0?-1:1;for(let i=0;i<N_;i++){const q=(i*4-u)*d;if(q>-6&&q<l)LO[i]=Math.min(LO[i],v-8)}}
    const at=(A,u)=>A[Math.max(0,Math.min(N_-1,u/4|0))],top_=(u,q)=>Math.max(at(TP,u-q),at(TP,u),at(TP,u+q)),low_=(u,q)=>Math.min(at(LO,u-q*.8),at(LO,u-q*.4),at(LO,u),at(LO,u+q*.4),at(LO,u+q*.8)),base=SP?H-16:hz-8*K,S=sun.v>.05&&sun.x>-30&&sun.x<W+30?[sun.x,sun.y,(sun.r||34)]:null,M=heavenly&&heavenly.M,mo=M&&!heavenly.moon&&M.up>0?[M.x,M.y]:null,same=rsP&&rsP.k===[rsN,spot&&spot.id,W,H].join()?rsP:null,wide=SP&&PH.kind==='wide',x0=wide?(PH.left||204)*Z_:0;let best=null,bs=1e9;
    const flat={ring:'arc',quince:'zig',crescent:'swag',spiral:'grow'}[F0],SH=[[F0,1,0],...(flat?[[flat,1,.14],[flat,.6,.22],[flat,.25,.30]]:[[F0,.72,.08],[F0,.45,.16],[F0,.15,.24]]),[F0,-1,.05],['nest',1,.24],['nest',-1,.25],['tower',1,.29],['tower',-1,.30]];
    for(const f of[1,.92,.84,.76,.68,.60,.53,.47])for(const[n,sq,c0]of SH){const z=z0*f,c1=c0+(1-f)*(1-f)*2.6+(1-f)*.85;if(c1>=bs)continue;const Q=RF_[n].map(([u,v,s])=>[u*STEP*z,v*STEP*z*Math.abs(sq),s*RO*z]);if(sq<0){if(n==='nest')Q.forEach(p=>{p[1]=-p[1]});else if(n==='tower')Q.forEach(p=>{p[0]=-p[0]});else{Q.reverse();Q.forEach(p=>{p[0]=-p[0]})}}let tight=false;for(let i=0;i<5&&!tight;i++)for(let j=i+1;j<5;j++)if(Math.hypot(Q[i][0]-Q[j][0],Q[i][1]-Q[j][1])<(Q[i][2]+Q[j][2])*1.01){tight=true;break}if(tight)continue;
      const a0=x0+8-Math.min(...Q.map(p=>p[0]-p[2])),a1=W-9-Math.max(...Q.map(p=>p[0]+p[2]));for(let u=a0;u<=a1;u+=8){let t=-1e9,b=1e9,b0=1e9;for(const[p,q,r]of Q){t=Math.max(t,top_(u+p,r)+r+6-q);b=Math.min(b,low_(u+p,r)-r-6-q);b0=Math.min(b0,base-r-q)}if(t>b0)continue;const room=b-t;
        for(const h of[.5,.3,.15,.75,0,1]){const v=room>=0?t+room*h:Math.min(b0,t+(b0-t)*h*.5);let c=c1+Math.abs(h-.45)*.10+Math.abs(u-(x0+W)/2)/W*.30;if(room<0)for(const[p,q,r]of Q){const o=(v+q+r+3-low_(u+p,r))/(r*2);if(o>0)c+=.16+Math.min(1,o)*.5}
          if(S)for(const[p,q,r]of Q){const d=Math.hypot(u+p-S[0],v+q-S[1])-S[2]-r;if(d<5)c+=d<0?.5+Math.min(1,-d/30+.3):.12}if(mo)for(const[p,q,r]of Q)if(Math.hypot(u+p-mo[0],v+q-mo[1])<r+21)c+=.22;if(same)c+=Math.min(.22,Math.hypot(u-same.c[0],v-same.c[1])/W*.5+(same.z!==z?.05:0));if(c<bs){bs=c;best={P:Q.map(([p,q,r])=>[u+p,v+q,r]),c:[u,v],z}}}}}
    if(!best){const z=z0*.45,g=(W-16-x0)/5;best={P:[0,1,2,3,4].map(i=>[x0+8+g*(i+.5),Math.min(base-RO*z,top_(x0+8+g*(i+.5),RO*z)+RO*z+6),RO*z*.95]),c:[W/2,0],z}}best.k=[rsN,spot&&spot.id,W,H].join();return rsP=best}
  // when the sun comes their way they glide aside, they do not jump
  function roseStep(k){const b=roseBox();if(!rsQ||rsQ.k!==b.k||still()){rsQ={k:b.k,P:b.P.map(p=>p.slice())};return}const e=Math.min(1,k*1.6);rsQ.P.forEach((p,i)=>{for(let j=0;j<3;j++)p[j]+=(b.P[i][j]-p[j])*e})}
  const roseAt=i=>{const[u,v]=(rsQ&&rsQ.k===roseBox().k?rsQ:rsP).P[i],S0=still(),t=(last-t0)/1000,p=pst&&pst[i],z=rsP.z;return[u+(S0?0:1.5*z*sin(t*.23+i*.8))+(p&&p.ox||0),v+(S0?0:2.2*z*sin(t*.37+i*.9))+(p&&p.oy||0)]},roseR=i=>roseBox().P[i][2],roseC=i=>[`rgb(${RG[rsN][1][i]})`,'#ffffff',`rgb(${RG[rsN][2]})`];
  const roseA=()=>ramp(P.day,.24,.50)*(st.wx.k==='fog'?.86:1);
  const roseTap=i=>{const p=pst[i];p.tp=(last-t0)/1000;kick()},roseBusy=()=>!!pst&&pst.some(p=>p.b>0&&p.b<1||p.tp!=null||p.ox||p.oy||p.vx||p.vy);
  function sunRoses(x,t){if(!pst)return;const a=roseA();if(a<.01)return;const S0=still(),dt=Math.min(.2,Math.max(0,t-rsT));rsT=t;roseStep(dt);const B=rsP,k_=[rsN,B.P.map(p=>p[2].toFixed(2)),D.toFixed(3),LIGHT_.map(v=>v/14|0),P.grey*6|0,horizon*5|0].join();if(k_!==rsSK){rsSK=k_;rsS=B.P.map((p,i)=>rosePics(p[2],i))}
    const out=v=>1-Math.pow(1-cap01(v),3),Q=[0,1,2,3,4].map(roseAt),all=pst.every(p=>p.b>.99),ink=css(LIGHT_.map((v,j)=>Math.min(255,v*.26+[255,250,242][j]*.74)));x.save();
    // a small chain between two prayers that follow each other, as between two stars at night
    x.fillStyle=ink;x.shadowColor='rgba(40,48,96,.35)';x.shadowBlur=1.6*B.z*D;for(let i=0;i<4;i++){const e=Math.min(pst[i].b,pst[i+1].b);if(!(e>.6))continue;const A_=Q[i],C=Q[i+1],l=Math.hypot(C[0]-A_[0],C[1]-A_[1]),r0=B.P[i][2]+1.5*B.z,r1=l-B.P[i+1][2]-1.5*B.z,g=r1-r0;if(g<2*B.z)continue;const n=Math.max(1,Math.round(g/(6.5*B.z)));for(let j=0;j<n;j++){const s=(r0+g*(j+.5)/n)/l,w=n>1?.35+.65*sin(PI*(j+.5)/n):1;x.globalAlpha=a*.85*(e-.6)*2.5*w;x.beginPath();x.arc(A_[0]+(C[0]-A_[0])*s,A_[1]+(C[1]-A_[1])*s,1.25*B.z*(.6+.4*w),0,7);x.fill()}}
    for(let i=0;i<5;i++){const p=pst[i],[u,v]=Q[i],z=B.P[i][2]/RO;
      // not prayed yet: only a small white seed, which breathes when its time has come
      if(p.b<1){const due=p.st==='now';x.globalAlpha=a*(1-p.b)*(due?.95:.62);x.beginPath();x.arc(u,v,(due?2.5+(S0?0:.7*sin(t*2.4)):1.7)*B.z,0,7);x.fill()}}
    x.shadowColor='transparent';
    for(let i=0;i<5;i++){const p=pst[i],b=p.b;if(!(b>0))continue;const[u,v]=Q[i],g=RG[rsN],o=out(b/.42),o2=out((b-.10)/.50),o3=out((b-.20)/.62);let sp=0,w=1;
      if(p.tp!=null){const s=(t-p.tp)/1.15;if(s>=1||s<0||S0)p.tp=null;else{sp=out(s)*PI/2*(g[3]==='zig'?.8:g[0]==='Tawus'?8/7:g[0]==='Girih'||g[0]==='Anar'?.8:1);w=1+.20*sin(PI*Math.min(1,s*1.5))*(1-s)}}
      // all five prayed: now and then a wink of light goes from the first to the fifth
      if(all&&!S0){const s=(t%9-i*.22)/.8;if(s>0&&s<1)w+=.09*sin(PI*s)}
      if(pstAt===i)w*=1.08;x.save();x.translate(u,v);x.rotate((S0?0:t*.045*(i%2?-1:1))+.9*out(b)-.9+sp);x.globalAlpha=a*Math.min(1,b*6);
      [[o,0],[o2,S0?0:.035*sin(t*.5+i)],[o3,S0?0:-.05*sin(t*.5+i)]].forEach(([s,r],l)=>{if(s<=0)return;const c=rsS[i][l],h=c.width/D*s*w*(S0||l!==1?1:1+.018*sin(t*.9+i*1.3));if(l===2)x.globalAlpha=a*Math.min(1,o3*1.5)*(S0?1:.86+.14*sin(t*1.1+i*2));x.rotate(r);x.drawImage(c,-h/2,-h/2,h,h);x.rotate(-r)});x.restore()}x.restore()}
  // in the widget they have a small sheet of their own, in front of the picture
  function roseSheet(now,t,half){const on=!!pst&&roseA()>.01;if(on!==rsOn){rsOn=on;cvL.style.display=on?'':'none'}if(!on)return;const q=roseBusy();if(half&&!q||now-rsAt<(q?15:jolts.length?46:62))return;rsAt=now;const l=roseBox(),Q=rsQ&&rsQ.k===l.k?l.P.concat(rsQ.P):l.P,m=p=>p[2]*1.3+7,x0=Math.max(0,Math.floor(Math.min(...Q.map(p=>p[0]-m(p))))),y0=Math.max(0,Math.floor(Math.min(...Q.map(p=>p[1]-m(p))))),x1=Math.min(W,Math.max(...Q.map(p=>p[0]+m(p)))),y1=Math.min(H,Math.max(...Q.map(p=>p[1]+m(p)))),w=Math.ceil(Math.ceil((x1-x0)*D)/16)*16,h=Math.ceil(Math.ceil((y1-y0)*D)/16)*16,k=[x0,y0,w,h,D].join();if(k!==rsB){rsB=k;if(cvL.width!==w)cvL.width=w;if(cvL.height!==h)cvL.height=h;cvL.style.width=(w/D/Z_).toFixed(3)+'px';cvL.style.height=(h/D/Z_).toFixed(3)+'px';cvL.style.left=(x0/Z_).toFixed(3)+'px';cvL.style.top=(y0/Z_).toFixed(3)+'px'}xL.setTransform(D,0,0,D,0,0);xL.clearRect(0,0,w/D,h/D);xL.translate(-x0,-y0);xL.imageSmoothingQuality='high';sunRoses(xL,t)}

// The lake, simulated on the graphics card: wind waves, true-perspective reflections, sun and lamp glitter, and ripples that spread from
// boats, raindrops and the pointer. When it freezes, the same surface becomes ice with drifted snow and cracks.
const VS_='#version 300 es\nin vec2 p;out vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0.,1.);}';
// The surface itself: a height for every point of the lake, moved by the wave equation 90 times a second. Waves slow down and shrink towards
// the far shore, bounce off it, and die away at the open edges. Everything afloat reads its height and slope from here.
// lite: a coarser grid stepped 60 times a second instead of 90. The two cancel out, so waves travel and look the same at less than a third of the work.
function makeSim(lite=false){const GW=lite?256:384,GH=lite?86:128,HZ=lite?60:90,N=GW*GH,h=new Float32Array(N),v=new Float32Array(N),f=new Float32Array(N),tex=new Float32Array(N*2),CX=new Float32Array(GH),CY=new Float32Array(GH),DE=new Float32Array(GW),DR=new Float32Array(GH);let ar=6,acc=0,loud=0,calm=.9966,rows=GH;
  for(let j=0;j<GH;j++){const y=(j+.5)/GH,p=.30+.70*y;CX[j]=.23*p*p;CY[j]=(.12+.22*y)*p*p;DR[j]=j>GH-9?1-.05*(j-GH+9)/9:1}for(let i=0;i<GW;i++){const e=Math.min(i,GW-1-i);DE[i]=e<12?1-.07*(12-e)/12:1}
  const box=(u,y,r,fn)=>{const sq=.28+.5*y,rx=r*2.600/ar,ry=r*2.600*sq,i0=Math.max(0,Math.floor((u-rx)*GW)),i1=Math.min(GW-1,Math.ceil((u+rx)*GW)),j0=Math.max(0,Math.floor((y-ry)*GH)),j1=Math.min(GH-1,Math.ceil((y+ry)*GH));for(let j=j0;j<=j1;j++){const ey=((j+.5)/GH-y)/sq/r;for(let i=i0;i<=i1;i++){const ex=((i+.5)/GW-u)*ar/r,q=ex*ex+ey*ey;if(q<6.800)fn(j*GW+i,ex,ey,Math.exp(-q))}}};
  const step=()=>{const M=rows*GW;for(let j=0;j<rows;j++){const o=j*GW,up=j?-GW:0,dn=j<rows-1?GW:0,cx=CX[j],cy=CY[j],dr=calm*DR[j];for(let i=1;i<GW-1;i++){const k=o+i,c=h[k];v[k]=(v[k]+cx*(h[k-1]+h[k+1]-2*c)+cy*(h[k+up]+h[k+dn]-2*c))*dr*DE[i]}}let m=0;for(let k=0;k<M;k++){const w=v[k];let c=h[k]*.9992+w;c=c>1.700?1.700:c<-1.700?-1.700:c;h[k]=c;const a=w<0?-w:w;if(a>m)m=a;const g=a*7-.42;f[k]=g>f[k]?(g>1?1:g):f[k]*.982}for(let j=0;j<rows;j++){const o=j*GW;h[o]=h[o+1];h[o+GW-1]=h[o+GW-2]}loud=m};
  return{GW,GH,tex,get loud(){return loud},set(a,c,part=1){ar=a;calm=lite?Math.pow(c,1.5):c;rows=Math.max(8,Math.min(GH,Math.ceil(GH*part)+4))},
    add(u,y,r,s){box(u,y,r,(k,ex,ey,g)=>{h[k]+=s*(1-.55*(ex*ex+ey*ey))*g});loud=1},foam(u,y,r,s){box(u,y,r,(k,ex,ey,g)=>{const n=f[k]+s*g;f[k]=n>1?1:n})},
    push(u,y,dx,dy,r,s){const d=Math.hypot(dx,dy)||1;dx/=d;dy/=d;box(u,y,r,(k,ex,ey,g)=>{h[k]+=s*(ex*dx+ey*dy)*g*1.500});loud=1},
    at(u,y){const x=Math.max(0,Math.min(GW-1.001,u*GW-.5)),z=Math.max(0,Math.min(GH-1.001,y*GH-.5)),i=x|0,j=z|0,a=x-i,b=z-j,k=j*GW+i;return(h[k]*(1-a)+h[k+1]*a)*(1-b)+(h[k+GW]*(1-a)+h[k+GW+1]*a)*b},
    run(dt){acc+=Math.min(.1,dt);let n=0;while(acc>1/HZ&&n<6){acc-=1/HZ;n++;if(loud>1e-5)step()}if(n===6)acc=0;return n},
    // on ice the same sheet remembers where snow was brushed away; it slowly drifts back
    drift(dt){const k=Math.exp(-dt/26);for(let i=0;i<N;i++){f[i]*=k;h[i]=v[i]=0}},
    pack(){for(let k=0,o=0;k<N;k++){tex[o++]=h[k];tex[o++]=f[k]}return tex},hush(){h.fill(0);v.fill(0);f.fill(0)}}}
const DRAW_=`#version 300 es
precision highp float;precision highp int;precision highp sampler2D;in vec2 uv;out vec4 o;
uniform sampler2D R,S;uniform vec2 res,spx;uniform float K,T,chop,wind,dir,day,grey,ice,snow,glit,cx0,rainy,low,wm,wam,wy0;uniform vec3 w0,w1,w2,sunC,lit;uniform vec2 sun;
float h2(vec2 p){ivec2 c=ivec2(floor(p+.5));uvec2 q=uvec2(c+ivec2(32768))*uvec2(1597334673u,3812015801u);uint n=(q.x^q.y)*1597334673u;n^=n>>15;n*=2246822519u;n^=n>>13;return float(n>>8)*(1./16777216.);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*vn(p);p=p*2.03+vec2(17.1,9.2);a*=.5;}return s;}
vec2 wave(vec2 p,float ang,float len,float sp,float amp,vec2 fp){vec2 k=vec2(sin(ang),cos(ang))*6.2832/len;float f=exp(-dot(k*fp,k*fp)*.16);float ph=dot(p,k)+T*sp*sqrt(9.8*6.2832/len)*.55;return k*cos(ph)*amp*len*.159*f;}
vec3 sl_(vec3 b,vec3 s){vec3 d=mix(sqrt(b),((16.*b-12.)*b+4.)*b,step(b,vec3(.25)));return mix(b-(1.-2.*s)*b*(1.-b),b+(2.*s-1.)*(d-b),step(vec3(.5),s));}
// the low sun's warmth, falling off from where it stands
vec3 warm_(vec3 c,float x,float y){if(wm<.01)return c;float q=length(vec2(x-sun.x,y-wy0))/(res.x*.82);vec4 a=vec4(1.,.808,.431,.95),b=vec4(1.,.588,.329,.62),e=wam>.5?vec4(1.,.588,.549,.26):vec4(.886,.361,.471,.26),f=vec4(.471,.314,.627,.12);vec4 g=q<.3?mix(a,b,q/.3):q<.7?mix(b,e,(q-.3)/.4):mix(e,f,clamp((q-.7)/.3,0.,1.));c=clamp(c,0.,1.);return mix(c,sl_(c,g.rgb),g.a*wm);}
void main(){float y=(1.-uv.y)*res.y,x=uv.x*res.x,d=y/res.y;float h=y/K+9.;float dist=5400./h;vec2 P=vec2((x/K-cx0)/900.*dist,dist);vec2 fp=vec2(dist/900.,dist*dist/5400.);
 vec2 tx=vec2(uv.x,1.-uv.y);float a=(.10+wind*.55)*chop;
 if(ice<.5){
  vec2 n=vec2(0.);float w=dir;vec2 wv=vec2(sin(dir),cos(dir));float gu=vn(P*vec2(.020,.011)-wv*T*(.05+.22*wind));a*=mix(1.,mix(.52,1.42,smoothstep(.28,.72,gu)),smoothstep(.02,.25,wind)*.9);
  n+=wave(P,w,17.,1.,a*.30,fp)+wave(P,w+.5,9.7,1.,a*.32,fp)+wave(P,w-.7,5.3,1.,a*.34,fp)+wave(P,w+1.1,2.9,1.,a*.36,fp)+wave(P,w-.3,1.7,1.,a*.36,fp)+wave(P,w+.8,.93,1.,a*.34,fp)+wave(P,w-1.2,1.31,1.,a*.22,fp)+wave(P,w+.25,.61,1.,a*.24,fp);
  vec2 q=P*vec2(.55,.5)+vec2(T*.10,T*.22);float ff=exp(-fp.y*fp.y*.05);n+=(vec2(vn(q*2.1+3.)-vn(q*2.1+vec2(3.6,3.)),vn(q*2.1+7.)-vn(q*2.1+vec2(7.,7.6))))*a*1.1*ff;
  float sl=texture(S,tx-vec2(spx.x,0.)).r,sr=texture(S,tx+vec2(spx.x,0.)).r,su=texture(S,tx-vec2(0.,spx.y)).r,sb=texture(S,tx+vec2(0.,spx.y)).r;vec2 sf=texture(S,tx).rg;vec2 g=vec2(sr-sl,(su-sb)*.8)*3.4;g*=1./(1.+.55*length(g));n+=g*1.15;
  float cs=clamp(h/900.*1.25,0.,.4);float F=clamp(pow(1.-clamp(cs+n.y*.55,0.,1.),4.2),0.,1.);F=mix(.24,.97,F);
  vec2 off=vec2(n.x*(5.+58.*d),n.y*(5.+74.*d))*K;float bl=(1.2+wind*7.+d*4.)*K;vec3 r=vec3(0.);float tw=0.;
  for(int i=-2;i<=2;i++){float f=float(i);float ww=exp(-f*f*.35);vec2 q2=vec2(x+off.x,y+off.y+f*bl*(1.+2.*abs(n.y)));q2.y=abs(q2.y);r+=texture(R,vec2(q2.x/res.x,clamp(q2.y/res.y,.002,.998))).rgb*ww;tw+=ww;}r/=tw;
  vec3 body=mix(mix(w0,w1,smoothstep(0.,.35,d)),w2,smoothstep(.25,1.,d));float crest=clamp(n.y*2.2,-.6,1.);body+=lit*crest*(.10+.20*day)*smoothstep(.05,.5,d);
  vec3 c=mix(body,r,F*(1.-.18*grey));
  vec2 m=vec2((x-sun.x)/(K*900.)*.62,((-sun.y)-y)/(K*900.)*.36);vec2 nn=n+vec2(vn(P*6.+T*1.1)-.5,vn(P*7.-T*1.3)-.5)*(.10+.12*wind)*exp(-fp.y*.5);
  float s1=exp(-(dot(nn-m*vec2(-1.,1.)*1.,nn-m*vec2(-1.,1.)))/(.0011+.0040*wind));float tw2=.55+.45*sin(T*5.+vn(P*4.)*30.);c+=sunC*s1*glit*1.35*tw2;
  float path=exp(-pow((x-sun.x)/(K*(26.+150.*d)*(1.+wind)),2.));c+=sunC*path*glit*(.10+.30*smoothstep(.02,.22,n.y+.04))*(1.-.35*d);if(low>.05){float wob=vn(vec2(P.x*.7,P.y*.42-T*.5))-.5;float core=exp(-pow((x-sun.x+wob*K*(10.+46.*d))/(K*(15.+54.*d)),2.));float br=smoothstep(-.05,.12,n.y+n.x*.35);c=mix(c,mix(sunC,vec3(1.,.95,.78),.35+.35*br),core*low*(.30+.55*br)*(1.-.30*d));c=mix(c,c*vec3(1.10,.96,.90)+sunC*.05,low*.55*exp(-pow((x-sun.x)/(K*420.),2.)));}
  if(wind>.6){float cap=smoothstep(.62,.9,wind)*smoothstep(.60,.78,fb(P*vec2(.35,.9)+vec2(T*.5,T*.9)))*smoothstep(.02,.16,n.y);c=mix(c,vec3(.93,.96,.98)*mix(.32,1.,day),cap*.8);}
  float ed=clamp(g.y*1.25+g.x*.55*sign(sun.x-x),-1.,1.);c*=1.+min(ed,0.)*.42;c+=mix(lit,vec3(1.),.45)*pow(max(ed,0.),1.25)*.52*(.40+.60*day);c+=lit*clamp(sf.r,0.,.8)*.26*(.35+.65*day);c*=1.-.26*clamp(-sf.r,0.,.8);
  if(sf.g>.03){float fo=sf.g*smoothstep(.30,.72,fb(P*vec2(1.7,3.1)+vec2(T*.12,-T*.2))+sf.g*.42);c=mix(c,vec3(.95,.98,1.)*mix(.42,1.,day),clamp(fo,0.,1.)*.82);}
  c=mix(c,w0,smoothstep(.05,0.,d)*.30);o=vec4(warm_(c,x,y),1.);
 }else{
  float f1=fb(P*vec2(.13,.075)+4.),f2=fb(P*vec2(.6,.34)+11.);float sw=texture(S,tx).g;float sm=smoothstep(.60-.30*snow,.78-.20*snow,f1+(f2-.5)*.16*exp(-fp.y*.12)-sw*.8);
  float cw=max(.012,fp.x*.9);float c1=abs(fb(P*vec2(.16,.10)+31.)-.5),c2=abs(fb(P*vec2(.34,.2)+57.)-.47);float cr=((1.-smoothstep(0.,.006+cw*.10,c1))*.8+(1.-smoothstep(0.,.004+cw*.12,c2))*.5)*exp(-fp.y*.10);
  vec2 n=vec2(vn(P*1.6)-.5,vn(P*1.6+9.)-.5)*.05*exp(-fp.y*.2);vec3 r=vec3(0.);for(int i=-2;i<=2;i++)r+=texture(R,vec2(uv.x+n.x*.1,clamp((y+float(i)*3.*K+n.y*40.)/res.y,.002,.998))).rgb;r/=5.;
  vec3 am=lit;vec3 ib=mix(vec3(.62,.76,.86),vec3(.42,.62,.76),d)*am;vec3 c=mix(ib,r,mix(.62,.30,smoothstep(0.,.8,d)));c=mix(c,vec3(.93,.97,1.)*am*1.02,clamp(cr,0.,1.)*.62);
  float q0=exp(-fp.y*.09);vec2 dp=P*vec2(.16,.13);float dr=fb(dp+vec2(3.,8.)),dr2=fb(dp+vec2(3.10,8.09)),fine=(vn(P*vec2(1.1,.8))-.5)*exp(-fp.y*.55);vec3 sc=vec3(.955,.975,1.)*am*(1.+(dr-dr2)*1.5*q0*(.4+.6*day)+fine*.035);sc=mix(sc,sc*vec3(.84,.91,1.),smoothstep(.42,.72,dr)*.30);c=mix(c,sc,sm);
  float path=exp(-pow((x-sun.x)/(K*(60.+220.*d)),2.));c+=sunC*path*glit*(.10+.10*sm);float sp=step(.9965,h2(floor(P*vec2(9.,5.))))*pow(.5+.5*sin(T*2.+h2(floor(P*vec2(9.,5.))+3.)*40.),8.);c+=sp*exp(-fp.y*2.)*(.4+.6*day)*.8;
  c=mix(c,w0,smoothstep(.05,0.,d)*.25);o=vec4(warm_(c,x,y),1.);}
}`;
// keep: what is out of sight stays as it was last painted, instead of going black.
function makeWater(sim,keep=false){let still_=false;const cv=document.createElement('canvas'),gl=cv.getContext('webgl2',{alpha:false,antialias:false,depth:false,stencil:false,powerPreference:keep?'low-power':'high-performance',preserveDrawingBuffer:keep});if(!gl)return null;
  const prog=f=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,VS_],[gl.FRAGMENT_SHADER,f]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(h));gl.attachShader(p,h)}gl.bindAttribLocation(p,0,'p');gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));const u={};return{p,u:n=>n in u?u[n]:u[n]=gl.getUniformLocation(p,n)}};
  let B;try{B=prog(DRAW_)}catch(e){console.warn('Madison water:',e.message);return null}
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
  const{GW,GH}=sim,T_=()=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);return t},a=T_(),ref=T_();let lost=false;cv.addEventListener('webglcontextlost',e=>{e.preventDefault();lost=true});
  return{cv,get ok(){return!lost},draw(src,U,w,h,again){if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
      gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,a);if(!U.rest||!still_){gl.texImage2D(gl.TEXTURE_2D,0,gl.RG16F,GW,GH,0,gl.RG,gl.FLOAT,sim.pack());still_=!!U.rest}
      gl.useProgram(B.p);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,w,h);if(U.see){const[a_,b_,r_]=U.see,x0=Math.max(0,Math.floor(a_*w)),x1=Math.min(w,Math.ceil(b_*w)),hh=Math.min(h,Math.ceil(r_*h));gl.enable(gl.SCISSOR_TEST);gl.scissor(x0,h-hh,x1-x0,hh)}else gl.disable(gl.SCISSOR_TEST);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,ref);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);if(again)gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,src);gl.uniform1i(B.u('R'),1);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,a);gl.uniform1i(B.u('S'),0);const z=w/U.W;gl.uniform2f(B.u('res'),w,h);gl.uniform2f(B.u('spx'),1/GW,1/GH);gl.uniform1f(B.u('K'),U.K*z);gl.uniform2f(B.u('sun'),U.sun[0]*z,U.sun[1]*z);gl.uniform1f(B.u('wy0'),U.wy0*z);for(const k of['T','chop','wind','dir','day','grey','ice','snow','glit','cx0','low','wm','wam'])gl.uniform1f(B.u(k),U[k]);for(const k of['w0','w1','w2','sunC','lit'])gl.uniform3f(B.u(k),U[k][0]/255,U[k][1]/255,U[k][2]/255);gl.drawArrays(gl.TRIANGLES,0,3);return cv},
    end(){gl.getExtension('WEBGL_lose_context')?.loseContext()}}}

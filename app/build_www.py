import json,re,shutil,os,glob
S='/home/claude/madison/src5/';A='/home/claude/madison/app/';O=A+'www/';rd=lambda p:open(p).read()
pl={'far':[146,166],'water':305.2};os.makedirs(O+'img',exist_ok=True);os.makedirs(O+'fonts',exist_ok=True)
TAGS=re.search(r"TAGS=(\[.*?\])",rd('/home/claude/b3d/spotkit.py')).group(1).replace("'",'"')
base='\n'.join(rd(S+f) for f in ['times.js','base.js','wild.js','life.js','water.js','stars.js','scene.js']).replace('__PLATE__',json.dumps(pl,separators=(',',':'))).replace('/*FLARE*/',rd(A+'js/flare.js')).replace('/*ALIVE*/',rd(A+'js/alive.js').replace('/*CLOTH*/',rd(A+'js/flag_light.js')+rd(A+'js/cloth.js')))
f=rd(S+'faith.js');em=f[f.index('let emN=0;'):f.index("const fcss=")]
bg=rd(S+'background.js');bg=bg[:bg.index("const NAME={fajr:'Fajr'")]
core=rd(A+'js/core.js').replace('//BACKGROUND',bg)
common="'use strict';\n"+rd(A+'js/alive_data.js')+rd(A+'js/spots.js').replace('__TAGS__',TAGS)+'\n'+base+'\n'+rd(A+'js/garble.js').replace("if(typeof module!=='undefined')module.exports=garble;",'')+core+em+rd(A+'js/skytip.js')
import sys;sys.path.insert(0,A+'android');import wxicons as WI
ICONS='const WXI='+json.dumps({k:{m:WI.moving(k,m) for m in 'ld'} for k in WI.KINDS})+';\n'
open(O+'app.js','w').write('(()=>{'+common+ICONS+rd(A+'js/ui.js')+'})();');open(O+'engine.js','w').write('(()=>{'+common+rd(A+'js/engine.js')+'})();');open(O+'wall.js','w').write('(()=>{'+common+rd(A+'js/wall.js')+'})();')
for n in('index.html','engine.html','wall.html','app.css'):shutil.copy(A+n,O+n)
X='/tmp/npmf/';shutil.copy(X+'x_fontsource-instrument-serif-6.0.0.tgz/package/files/instrument-serif-latin-400-normal.woff2',O+'fonts/serif.woff2');shutil.copy(X+'x_fontsource-variable-inter-6.0.0.tgz/package/files/inter-latin-wght-normal.woff2',O+'fonts/inter.woff2')
W='/home/claude/madison/webp/';n=0
os.makedirs(O+'img/sp',exist_ok=True)
for p in glob.glob(O+'img/city_*')+glob.glob(O+'img/phoneb_*'):os.remove(p)
for p in glob.glob(W+'sp/*'):
    q=O+'img/sp/'+os.path.basename(p)
    if not os.path.exists(q) or os.path.getmtime(q)<os.path.getmtime(p):shutil.copy2(p,q)
for p in glob.glob(W+'far_*.webp')+glob.glob(W+'phone_*.webp')+glob.glob(W+'clouds_*.webp'):
    q=O+'img/'+os.path.basename(p)
    if not os.path.exists(q) or os.path.getmtime(q)<os.path.getmtime(p):shutil.copy2(p,q)
    n+=1
os.makedirs(O+'img/day',exist_ok=True)
for p in glob.glob(W+'day/*'):
    q=O+'img/day/'+os.path.basename(p)
    if not os.path.exists(q) or os.path.getmtime(q)<os.path.getmtime(p):shutil.copy2(p,q)
print('pictures',n,'size MB',round(sum(os.path.getsize(p) for p in glob.glob(O+'**',recursive=True) if os.path.isfile(p))/1e6,1))

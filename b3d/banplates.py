# The three cloths of Bascom Hall as a sheet of their own, lit by the same six lights in the same place; and one mask of what may show a cloth (all but the columns that stand before it). usage: banplates.py season | mask
import sys,json
season=sys.argv[1];MASK=season=='mask';sys.argv=['x'] if MASK else ['x','ban']
src=open('/home/claude/b3d/fronts.py').read().split("\nif __name__=='__main__':\n    import json")[0];exec(src)
R0,R1,U0,U1=300,548,630,900;O='/home/claude/madison/webp/sp/'
S.q='winter' if MASK else season;S.sc=1.6*(2 if MASK else 1);S.late=[];S.street=False;start(S.q,S.sc);FRONT['bascom']();r=bpy.context.scene.render;r.use_border=True;r.use_crop_to_border=True;r.border_min_x=U0/1500;r.border_max_x=U1/1500;r.border_max_y=1-(144+R0)/990;r.border_min_y=1-(144+R1)/990
s=bpy.context.scene;s.view_layers[0].use_pass_z=True;json.dump(POS,open('/home/claude/b3d/out/ban.json','w'));p=f'/home/claude/b3d/out/ban_{season}.exr'
from appplates import chan,MX,carry
from look import clean
import cv2
from PIL import Image
if MASK:
    s.cycles.max_bounces=0;finish(p,1);d=chan(p,'Depth');H,W_=d.shape
    # the depth of the sheet in which the cloths hang, for every column of the picture
    th=math.radians(36);ct,st=math.cos(th),math.sin(th);CX,CY=-2.9-8*st,56+8*ct;ly=-6.95;x0,y0=CX-ly*st,CY+ly*ct;u=(np.arange(W_)+.5)/W_*(U1-U0)+U0;k=(u-850)/1230.;t=(k*y0-x0)/(ct-k*st);Y=y0+t*st
    row=(np.arange(H)+.5)/H*(R1-R0)+R0;ray=np.sqrt(1+k[None]**2+((692-row)/1230.)[:,None]**2);far=(d>Y[None]*1.0-.05) if len(sys.argv)<9 else d/ray>Y[None];print('depth of a column',d[H//2].min(),Y.min(),Y.max());m=cv2.resize(far.astype(np.float32),(W_//2,H//2),interpolation=cv2.INTER_AREA);Image.fromarray((m*255+.5).astype(np.uint8)).convert('RGB').save(O+'bascom_ban.webp',quality=82,method=6);print(m.shape,m.mean())
else:
    finish(p,24);P,al=clean(p);i=chan(p,'IndexOB');i=chan(p,'Object Index') if i is None else i;k=(np.abs(i-TAGS.index('banner'))<.01).astype(np.float32);k=cv2.erode(k,np.ones((3,3),np.uint8))
    for g in MX:
        v=np.sqrt(np.clip(np.maximum(P[g],0)/MX[g],0,1)).astype(np.float32);v=np.clip(v+.3*(v-cv2.GaussianBlur(v,(0,0),.8)),0,1) if g!='lamp' else v;w=carry(v,k,2,14);Image.fromarray((w*255+.5).clip(0,255).astype(np.uint8)).save(f'{O}ban_{season}_{g}.webp',quality=84,method=6)
    print(season,v.shape,k.mean())

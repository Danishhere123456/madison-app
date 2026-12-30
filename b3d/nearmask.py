# what stands nearer to us than the driving cars: a mask as sharp as the picture, for the rows of the street only. usage: nearmask.py scene season row0 row1 distance out.webp
import sys,json,math
name,season,r0,r1,dist,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6];sys.argv=['x']
src=open('/home/claude/b3d/fronts.py').read().split("\nif __name__=='__main__':\n    import json")[0];exec(src)
S.q=season;S.sc=3.2;S.late=[];S.street=name=='state';start(season,3.2);FRONT[name]();r=bpy.context.scene.render;r.use_border=True;r.use_crop_to_border=True;r.border_min_x=0;r.border_max_x=1;r.border_max_y=1-(144+r0)/990;r.border_min_y=1-(144+r1)/990
s=bpy.context.scene;s.view_layers[0].use_pass_z=True;s.cycles.max_bounces=0;s.cycles.diffuse_bounces=0;s.cycles.glossy_bounces=0
for l in list(s.view_layers[0].lightgroups):s.view_layers[0].lightgroups.remove(l) if hasattr(s.view_layers[0].lightgroups,'remove') else None
s.view_layers[0].cycles.denoising_store_passes=False;p=f'/home/claude/b3d/out/near_{name}_{season}.exr';finish(p,1)
from appplates import chan
import cv2
from PIL import Image
d=chan(p,'Depth');m=(d<dist).astype(np.float32);w=2400;h=int(round((r1-r0)*1.6));m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA);Image.fromarray((m*255+.5).astype(np.uint8)).convert('RGB').save(out,quality=70,method=6);print(name,season,d.shape,m.mean())

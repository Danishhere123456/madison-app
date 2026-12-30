import sys
from peek import *
I='/home/claude/madison/webp/';S=2;se=sys.argv[1]
im=Image.fromarray(sky('day',1640*S,477*S,477*S,0).astype(np.uint8));f=Image.open(I+f'far_{se}_day.webp').resize((1640*S,166*S),Image.LANCZOS);w=Image.new('RGB',(im.width,172*S),(96,160,205));im.paste(w,(0,305*S));im.paste(f,(0,146*S),f)
r=im.crop((0,(305-120)*S,1640*S,305*S)).transpose(Image.FLIP_TOP_BOTTOM).resize((1640*S,70*S));im.paste(Image.blend(r,Image.new('RGB',r.size,(96,160,205)),.45),(0,305*S))
b=Image.open(I+'boats_day.webp');z=b.height/150;c=b.crop((0,0,int(150*z),b.height)).resize((90*S,90*S),Image.LANCZOS);im.paste(c,(900*S,270*S),c)
k=Image.open(I+f'near_{se}_day.webp').resize((1640*S,337*S),Image.LANCZOS);im.paste(k,(0,140*S),k)
c=im.crop((int(842*S),int(150*S),int(1212*S),int(384*S)));c=c.resize((360,228),Image.LANCZOS);c.save('/home/claude/madison/card.webp',quality=88);c.save('/tmp/card.png')

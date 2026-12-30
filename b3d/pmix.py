import sys
from plates import *
from PIL import Image
n=sys.argv[1];looks=sys.argv[2].split(',');P,al=clean(f'out/{n}.exr')
I=[]
for lk in looks:save(mix(P,al,lk,near=True,snow='snow' in n),f'/tmp/{n}_{lk}.webp',86);i=Image.open(f'/tmp/{n}_{lk}.webp').convert('RGBA');b=Image.new('RGB',i.size,(110,160,205) if lk in('day','afternoon') else (38,44,88));b.paste(i,(0,0),i);I.append(b)
w,h=I[0].size;o=Image.new('RGB',(w,h*len(I)));[o.paste(i,(0,k*h)) for k,i in enumerate(I)];o.save('/tmp/pt.png');print(o.size)

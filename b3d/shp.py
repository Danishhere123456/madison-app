import sys
from plates import *
from PIL import Image
I=[]
for n,lk,b in [(a.split(':')[0],a.split(':')[1],(110,160,205) if a.split(':')[1] in('day','morning') else (38,44,88)) for a in sys.argv[1:]]:
    P,al=clean(f'out/{n}.exr');save(mix(P,al,lk,near=True,snow='snow' in n),'/tmp/q.webp',86);i=Image.open('/tmp/q.webp').convert('RGBA');o=Image.new('RGB',i.size,b);o.paste(i,(0,0),i);I.append(o.crop((0,60,960,516)))
o=Image.new('RGB',(960,456*len(I)));[o.paste(i,(0,k*456)) for k,i in enumerate(I)];o.save('/tmp/pt.png')

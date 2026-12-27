# A small contact sheet of the pictures, printed into the run's own log in case they cannot be kept any other way.
import glob,io,base64
from PIL import Image
F=sorted(glob.glob('shots/*.png'));W=150;H=334;I=[]
for f in F:
    try:I.append(Image.open(f).convert('RGB').resize((W,H)))
    except Exception as e:print(f,e)
c=12;o=Image.new('RGB',(W*c,H*max(1,-(-len(I)//c))))
for i,k in enumerate(I):o.paste(k,(i%c*W,i//c*H))
b=io.BytesIO();o.save(b,'JPEG',quality=60);s=base64.b64encode(b.getvalue()).decode();print('SHEET',len(F),*F)
for i in range(0,len(s),4000):print('B64',s[i:i+4000])

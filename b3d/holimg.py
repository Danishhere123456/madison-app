from plates import *
import re,cv2
src=open('holiday.py').read();os.makedirs('/home/claude/madison/hol',exist_ok=True)
SK={'ramadan':('dusk',('#191a4d','#3f2f78','#b0628a'),1),'fitr':('sunrise',('#4f8fc4','#f3bd9c','#ffdfae'),0),'adha':('sunset',('#3d4788','#c97a74','#ffc58a'),.4),'mawlid':('dusk',('#06283a','#0f5a55','#6fae86'),1)}
for n in sys.argv[2:]:
    lk,sk,st=SK[n];P,al=clean(f'{sys.argv[1]}/h_{n}.exr');m=mix(P,al,lk,near=True);h,w=al.shape;c=[np.array([int(k[i:i+2],16) for i in(1,3,5)],float)/255 for k in sk];t=(np.arange(h)/h)[:,None,None];bg=np.where(t<.55,c[0]+(c[1]-c[0])*(t/.55),c[1]+(c[2]-c[1])*np.minimum(1,(t-.55)/.42));bg=np.ascontiguousarray(np.repeat(bg,w,1).astype(np.float32))
    r=np.random.default_rng(5)
    for i in range(int(130*st)):x,y=int(r.uniform(4,w-4)),int(r.uniform(4,h*.62));q=r.uniform(.7,1.9)*w/760;cv2.circle(bg,(x*8,y*8),int(q*8),tuple(float(v) for v in bg[y,x]+(1-bg[y,x])*r.uniform(.35,.95)),-1,cv2.LINE_AA,3)
    a=m[...,3:];im=m[...,:3]*a+bg*(1-a);L_=np.clip(im-.80,0,1)*2.2;bl=cv2.GaussianBlur(L_.astype(np.float32),(0,0),w/60)+.6*cv2.GaussianBlur(L_.astype(np.float32),(0,0),w/22);im=1-(1-im)*(1-np.clip(bl*(.55 if st else .18),0,1));Image.fromarray((np.clip(im,0,1)*255+.5).astype(np.uint8)).save(f'/home/claude/madison/hol/{n}.webp',quality=88,method=6);print(n,im.shape)

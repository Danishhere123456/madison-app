import sys
from plates import *
from PIL import Image
for n in sys.argv[1:]:
    P,al=clean(f'out/{n}.exr')
    for lk in LOOK:save(mix(P,al,lk,near=True,snow=n.endswith('snow')),IMG+f'{n}_{lk}.webp',84)
    print(n,al.shape,flush=True)

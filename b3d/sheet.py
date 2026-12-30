import cv2,sys,numpy as np
l=[cv2.imread(f) for f in sys.argv[2:]];w=max(i.shape[1] for i in l);cv2.imwrite(sys.argv[1],np.vstack([cv2.copyMakeBorder(i,0,8,0,w-i.shape[1],cv2.BORDER_CONSTANT) for i in l if i is not None]))

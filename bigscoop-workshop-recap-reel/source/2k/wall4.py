import sys; sys.path.insert(0,'/tmp/claude-0/s/294478665487/scratchpad/w4/py'); sys.path.insert(0,'/tmp/claude-0/s/294478665487/scratchpad/w4/k2'); import cv2,numpy as np,torch
from nets import *; from big import run
torch.set_num_threads(2); W='/tmp/claude-0/s/294478665487/scratchpad/w4/'; m=compact(W+'net/sr/general_x4v3.pth').to(memory_format=torch.channels_last)
w=np.load(W+'ov/wall_fit.npy'); x=cv2.resize(w,None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA)*255; h=x.shape[0]; out=np.zeros((h*4,x.shape[1]*4,3),np.float32)
for y in range(0,h,432):
    a,b=max(0,y-24),min(h,y+456); o=run(m,x[a:b]); out[y*4:min(h,y+432)*4]=o[(y-a)*4:(y-a)*4+(min(h,y+432)-y)*4]
o=cv2.resize(out,(2592,4608),interpolation=cv2.INTER_AREA)/255.
base=cv2.resize(w,(2592,4608),interpolation=cv2.INTER_CUBIC); o=o-cv2.GaussianBlur(o,(0,0),12)+cv2.GaussianBlur(base,(0,0),12)      # keep the exact colours
np.save(W+'ov2/wall_fit.npy',np.clip(o,0,1).astype(np.float32)); s=slice(1100,2300); cv2.imwrite(W+'tst/k2/wall.jpg',(np.hstack([base[s,200:1400],np.clip(o[s,200:1400],0,1)])*255).astype(np.uint8)[...,::-1])

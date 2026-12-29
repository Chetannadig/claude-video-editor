# hide the phone's key-frame "refresh": measure the local sharpness step and spread it over the 6 frames before and after it
import cv2,numpy as np,sys,os,shutil
cv2.setNumThreads(1); W='/tmp/claude-0/s/294478665487/scratchpad/w4/sr/'; k=sys.argv[1]; p=int(sys.argv[2]); M=6
pre=W+k+'_pre'; os.makedirs(pre,exist_ok=True)
for j in range(p-M,p+M):
    f=f'/{j:04d}.png'
    if not os.path.exists(pre+f): shutil.copy(W+k+f,pre+f)
rd=lambda j:cv2.imread(f'{pre}/{j:04d}.png')
def hp(a): y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32); return y-cv2.GaussianBlur(y,(0,0),2)
dm=lambda a:np.sqrt(cv2.GaussianBlur(hp(a)**2,(0,0),26)); lg=lambda j:np.log(dm(rd(j))+.6)
r=lg(p)-lg(p-1)-.5*((lg(p-1)-lg(p-2))+(lg(p+1)-lg(p))); r=np.clip(cv2.GaussianBlur(r,(0,0),10),-.32,.32)
S=lambda a:float(hp(a).std()); before=[];after=[]
for j in range(p-M,p+M):
    n=(p-1-j) if j<p else (j-p); s=.5 if j<p else -.5; g=np.exp(s*r*(1-n/M)*1.12)[...,None]
    im=rd(j); before.append(S(im)); f=im.astype(np.float32); b=cv2.GaussianBlur(f,(0,0),2); o=np.clip(b+(f-b)*g+.5,0,255).astype(np.uint8); after.append(S(o)); cv2.imwrite(f'{W}{k}/{j:04d}.png',o)
st=lambda s:np.round(100*np.diff(s)/np.array(s)[1:],1).tolist(); print(k,p,'\n  before',st(before),'\n  after ',st(after),flush=True)

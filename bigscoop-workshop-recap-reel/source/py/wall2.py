import sys; sys.path.insert(0,'/tmp/claude-0/s/294478665487/scratchpad/w4/py')
import numpy as np, cv2, foot
from concurrent.futures import ThreadPoolExecutor as TP
W4=foot.W4; cv2.setNumThreads(1)
L=cv2.imread(W4+'/../as/logo.png',cv2.IMREAD_UNCHANGED)
f0=484; raw=foot.decode('77',f0,150)[...,::-1]; old=np.load(W4+'/stab/wall.npz'); print(raw.shape)
sift=lambda im:cv2.SIFT_create(4000,contrastThreshold=.012).detectAndCompute(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),None)
with TP(3) as ex: F=list(ex.map(sift,raw))
def H(a,b,th=.8,mn=25,r=.75):
    m=cv2.BFMatcher().knnMatch(a[1],b[1],k=2); g=[x for x,y in m if x.distance<r*y.distance]
    if len(g)<mn: return None,0
    p=np.float32([a[0][x.queryIdx].pt for x in g]); q=np.float32([b[0][x.trainIdx].pt for x in g]); h,i=cv2.findHomography(p,q,cv2.USAC_MAGSAC,th,maxIters=20000,confidence=.9999); return h,int(i.sum())
ref=528+30-f0
with TP(3) as ex: Hs=list(ex.map(lambda i:H(F[i],F[ref]),range(len(raw))))
for i in range(ref-1,-1,-1):                       # frames far from the reference: step through a neighbour that matched well
    if Hs[i][1]<90:
        for j in range(i+1,min(i+7,ref)):
            h,n=H(F[i],F[j]); 
            if h is not None and n>90 and Hs[j][0] is not None: Hs[i]=(Hs[j][0]@h,min(n,200)); break
print('inliers',[(i+f0,n) for i,(_,n) in enumerate(Hs)][::8])
Hl=old['Hl']; S=1.2; CW,CH=1296,2304; lw=800*S; y0=340*S; k=lw/L.shape[1]; T=np.array([[k,0,(CW-lw)/2],[0,k,y0],[0,0,1.]])
h0,w0=raw.shape[1:3]; fe=np.minimum(np.minimum(np.arange(w0)+1,w0-np.arange(w0))[None],np.minimum(np.arange(h0)+1,h0-np.arange(h0))[:,None]).astype(np.float32); fe=np.clip(fe/50,0,1)**2
sh=np.array([cv2.Laplacian(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),cv2.CV_32F).var() for x in raw]); sh/=sh.max(); print('sharpness',sh[::10].round(2))
# match every frame's exposure to the running mosaic so that the joins do not show
use=[i for i in range(len(raw)) if Hs[i][0] is not None and Hs[i][1]>=60 and sh[i]>.18]; use.sort(key=lambda i:abs(i-ref)); print('frames used',len(use),'of',len(raw))
W={}; 
def w_(i): M=T@Hl@Hs[i][0]; return i,cv2.warpPerspective(raw[i].astype(np.float32),M,(CW,CH),flags=cv2.INTER_LANCZOS4),cv2.warpPerspective(fe,M,(CW,CH),flags=cv2.INTER_LINEAR)
A=np.zeros((CH,CW,3),np.float32); B=np.zeros((CH,CW,1),np.float32); gains={}
with TP(3) as ex:
    for s in range(0,len(use),9):
        for i,w,m in ex.map(w_,use[s:s+9]):
            ov=(m>.3)&(B[...,0]>.05)
            if ov.sum()>5000: mean=A[ov]/B[ov]; g=np.median(mean/np.maximum(w[ov],8),0)
            else: g=np.ones(3)
            gains[i]=g; m=(m*sh[i]**2)[...,None]; A+=w*g*m; B+=m
    mean=A/np.maximum(B,1e-9); A2=np.zeros_like(A); B2=np.zeros_like(B)
    for s in range(0,len(use),9):
        for i,w,m in ex.map(w_,use[s:s+9]):
            w=w*gains[i]; m=(m*sh[i]**2)[...,None]; m=m*np.exp(-(np.abs(w-mean).mean(2,keepdims=True)/14)**2)+m*1e-4; A2+=w*m; B2+=m
mean=(A2/np.maximum(B2,1e-9)).astype(np.float32); cov=(B[...,0]>.02).astype(np.uint8)*255
np.save(W4+'/stab/wall_mean2.npy',mean); cv2.imwrite(W4+'/tst/wall_cov2.png',cov); print('covered %.1f%%'%(100*(cov>0).mean()))
g=cv2.warpPerspective(L,T,(CW,CH),flags=cv2.INTER_AREA); al=g[...,3:]/255.; ov=mean*(1-al)+g[...,:3]*al
cv2.imwrite(W4+'/tst/wall2.jpg',cv2.resize(np.clip(np.hstack([mean,ov,np.dstack([cov]*3)]),0,255).astype(np.uint8),None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA))

# camera path smoothing: per shot, similarity transform (native px) that turns handheld motion into a smooth glide
import sys, os; sys.path.insert(0,'/tmp/claude-0/s/294478665487/scratchpad/w4/py')
import numpy as np, cv2, foot
from concurrent.futures import ProcessPoolExecutor
W4=foot.W4; os.makedirs(W4+'/stab',exist_ok=True); cv2.setNumThreads(1)
# id: clip, first frame, count, path model ('poly',deg) or ('gauss',sigma)
SHOTS={'s01':('53',0,108,('gauss',16)),'s02':('50',628,44,('poly',1)),'s03':('53',1259,44,('poly',2)),'s04':('68',140,44,('poly',2)),'s05':('85',458,44,('poly',1)),'s06':('41',279,44,('poly',2)),'s07':('54',161,44,('poly',1)),
 's08':('41',0,44,('poly',1)),'s09':('54',545,44,('poly',1)),'s10':('45',0,100,('poly',2)),'s11':('38',77,80,('poly',2)),'s12':('45',539,48,('poly',2)),'s13':('43',242,48,('poly',2)),'s14':('49',368,232,('gauss',34)),
 's15':('39',368,44,('poly',2)),'s16':('40',188,44,('poly',1)),'s17':('33',118,44,('poly',2)),'s18':('53',368,200,('gauss',14)),'s19':('77',540,50,('poly',1)),'s20':('85',1920,44,('poly',2)),'s21':('85',1788,44,('poly',2)),
 'g1':('121',557,97,('gauss',20)),'g2':('121',680,79,('poly',2)),'g3':('121',1799,79,('poly',2)),'g4':('121',1957,60,('gauss',7))}
# only the wooden wall is tracked; the free part of it changes sides when the child sits up
MASK={'s01':[(0,[(0,0,1,.15),(.62,0,1,.36)]),(56,[(0,0,1,.13),(0,0,.36,.36)])]}
def path(G,mask=None):
    h,w=G[0].shape
    def mk_(i):
        if not mask: return None
        m=[r for a,r in mask if a<=i][-1]; mk=np.zeros((h,w),np.uint8)
        for x0,y0,x1,y1 in m: mk[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]=255
        return mk
    P=[np.zeros(4)]; c=np.array([w/2,h/2])
    for i,(a,b) in enumerate(zip(G[:-1],G[1:])):
        p=cv2.goodFeaturesToTrack(a,900,.004,5,mask=mk_(i),blockSize=5); q,st,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(21,21),maxLevel=4); r,st2,_=cv2.calcOpticalFlowPyrLK(b,a,q,None,winSize=(21,21),maxLevel=4)
        ok=(st[:,0]==1)&(st2[:,0]==1)&(np.abs(r-p).reshape(-1,2).max(1)<.6); p=p[ok].reshape(-1,2)-c; q=q[ok].reshape(-1,2)-c
        M,inl=cv2.estimateAffinePartial2D(p,q,method=cv2.RANSAC,ransacReprojThreshold=.7,maxIters=4000,confidence=.999)
        P.append(np.array([M[0,2],M[1,2],np.arctan2(M[1,0],M[0,0]),np.log(np.hypot(M[0,0],M[1,0]))]))
    return np.cumsum(P,0)
def smooth(X,model):
    n=len(X); t=np.linspace(-1,1,n)
    if model[0]=='poly': return np.stack([np.polyval(np.polyfit(t,X[:,k],model[1]),t) for k in range(X.shape[1])],1)
    s=model[1]; r=int(3*s); k=np.exp(-.5*(np.arange(-r,r+1)/s)**2); k/=k.sum(); o=[]
    for c in range(X.shape[1]):
        x=X[:,c]; m=min(n-1,r); L=2*x[0]-x[1:m+1][::-1]; R=2*x[-1]-x[-m-1:-1][::-1]; L=np.pad(L,(r-m,0),'edge'); R=np.pad(R,(0,r-m),'edge'); o.append(np.convolve(np.concatenate([L,x,R]),k,'valid'))
    return np.stack(o,1)
def mat(p): s=np.exp(p[3]); a=p[2]; return np.array([[s*np.cos(a),-s*np.sin(a),p[0]],[s*np.sin(a),s*np.cos(a),p[1]],[0,0,1]])
def job(k):
    clip,f0,n,model=SHOTS[k]; raw=foot.decode(clip,f0,n)
    if raw.shape[2]>470 and clip!='121': raw=np.stack([cv2.resize(x,(464,round(464*x.shape[0]/x.shape[1])),interpolation=cv2.INTER_AREA) for x in raw])
    G=[foot.luma(x) for x in raw]; P=path(G,MASK.get(k)); S=smooth(P,model); h,w=G[0].shape
    # content motion P (scene -> frame i).  want frame i to sit at S[i]:  correction = S[i] * P[i]^-1 (centre based)
    C=np.stack([mat(S[i])@np.linalg.inv(mat(P[i])) for i in range(len(P))]); T=np.array([[1,0,w/2],[0,1,h/2],[0,0,1.]]); Ti=np.linalg.inv(T); C=np.stack([T@c@Ti for c in C])
    # zoom needed so no edge shows, about the centre
    need=1.
    for c in C:
        q=(np.linalg.inv(c)@np.array([[0,w,0,w],[0,0,h,h],[1,1,1,1.]]))[:2]-np.array([[w/2],[h/2]]); need=max(need,(np.abs(q[0])/(w/2)).max(),(np.abs(q[1])/(h/2)).max())
    j=np.diff(P,2,axis=0); js=np.diff(S,2,axis=0)
    np.savez(W4+f'/stab/{k}.npz',C=C,P=P,S=S,w=w,h=h); return f"{k} clip {clip} n={len(P)} size {w}x{h} drift x{S[-1,0]-S[0,0]:+.0f} y{S[-1,1]-S[0,1]:+.0f} rot{np.degrees(S[-1,2]-S[0,2]):+.1f} zoom{np.exp(S[-1,3]-S[0,3]):.3f} | shake rms {np.sqrt((j[:,:2]**2).mean()):.2f}->{np.sqrt((js[:,:2]**2).mean()):.3f} | min zoom {need:.3f}"
if __name__=='__main__':
    ks=sys.argv[1:] or list(SHOTS)
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(job,ks): print(r,flush=True)

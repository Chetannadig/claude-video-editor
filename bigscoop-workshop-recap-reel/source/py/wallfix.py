# remove the moire on the slatted wall in the first cafe shot: average only ALONG the slats, only on the wall
import cv2,numpy as np,sys
W='/tmp/claude-0/s/294478665487/scratchpad/w4/'; cv2.setNumThreads(2)
rd=lambda i:cv2.imread(W+f'sr/s02_orig/{i:04d}.png')
N=44; ref=rd(26); h,w=ref.shape[:2]
# the balloon cluster hangs on that wall, so it tells where the wall is in every frame
x0=928-300; bx,by,bw,bh=x0+125,230+165,120,150; T=ref[by:by+bh,bx:bx+bw]; pos=[]
for i in range(N):
    best=None
    f=rd(i)
    for s in (.96,.98,1.,1.02,1.04):
        t=cv2.resize(T,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); r=cv2.matchTemplate(f[200:700,500:],t,cv2.TM_CCOEFF_NORMED); _,v,_,l=cv2.minMaxLoc(r)
        if best is None or v>best[0]: best=(v,l[0]+500+t.shape[1]/2,l[1]+200+t.shape[0]/2,s)
    pos.append(best)
pos=np.array(pos)
if __name__=='__main__':
    for i in range(0,N,6): print(i,pos[i].round(3).tolist())
    print('min match',pos[:,0].min().round(3), 'size',w,h)

ORX,ORY=640,230                                   # crop origin the polygons below were drawn in (frame 26)
WALL=np.float32([[140,84],[300,26],[440,-20],[440,562],[212,562],[196,585],[184,600],[172,585],[168,548],[150,527],[104,527],[113,400]])
BALL=[((182,200),(34,36)),((143,242),(27,25)),((195,241),(37,36)),((170,288),(33,31))]
AC=np.float32([[276,20],[440,-40],[440,184],[330,169],[300,161],[285,153],[276,120]])
def maskof(i,ss=2):
    v,cx,cy,s=pos[i]; s=np.interp(i,range(N),np.convolve(np.pad(pos[:,3],6,'edge'),np.ones(13)/13,'valid')); c0=pos[26,1:3]
    T=lambda p:(((np.float32(p)+[ORX,ORY])-c0)*s+[cx,cy])*ss
    m=np.zeros((h*ss,w*ss),np.uint8); cv2.fillPoly(m,[np.int32(T(WALL).round())],255)
    for c,r in BALL: q=T([c])[0]; cv2.ellipse(m,(int(q[0]),int(q[1])),(int((r[0]+1.5)*s*ss),int((r[1]+1.5)*s*ss)),0,0,360,0,-1)
    cv2.fillPoly(m,[np.int32(T(AC).round())],0)
    return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def fix(i,sig=17.,lean=-.10):
    f=rd(i).astype(np.float32); m=maskof(i); x0,y0,x1,y1=600,180,w,860
    I=f[y0:y1,x0:x1]; M=m[y0:y1,x0:x1]
    # heads and hair in front of the wall are dark over a wide area; the wall is not
    L=cv2.GaussianBlur(I.mean(2),(0,0),5); M=M*np.clip((L-62)/22,0,1); num=np.zeros_like(I); den=np.zeros_like(M)+1e-6; hh=int(sig*2.6)
    P=cv2.merge([I[...,0]*M,I[...,1]*M,I[...,2]*M,M])
    for d in range(-hh,hh+1):
        g=np.exp(-.5*(d/sig)**2); q=cv2.warpAffine(P,np.float32([[1,0,-lean*d],[0,1,-d]]),(P.shape[1],P.shape[0]),flags=cv2.INTER_CUBIC if d%10 else cv2.INTER_NEAREST,borderMode=cv2.BORDER_CONSTANT)
        num+=g*q[...,:3]; den+=g*q[...,3]
    B=num/den[...,None]; F=cv2.GaussianBlur(M,(0,0),2.2); F=np.clip(np.minimum(F,M)*1.,0,1)[...,None]
    o=f.copy(); o[y0:y1,x0:x1]=I*(1-F)+B*F
    return np.clip(o+.5,0,255).astype(np.uint8),m
if __name__=='__main__' and len(sys.argv)>1:
    a=[]
    for i in (3,14,26,38):
        o,m=fix(i); a.append(np.vstack([rd(i)[200:840,600:],o[200:840,600:],cv2.merge([(m*255).astype(np.uint8)]*3)[200:840,600:]]))
    cv2.imwrite(W+'tst/wallfix.jpg',np.hstack(a),[1,92])
    if sys.argv[1]=='all':
        for i in range(N): cv2.imwrite(W+f'sr/s02/{i:04d}.png',fix(i)[0])
        print('all',N,'frames written')

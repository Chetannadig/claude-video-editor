import cv2,numpy as np,os
from scipy.interpolate import splprep,splev
os.chdir('/tmp/claude-0/s/294478665487/scratchpad')
def poly(shape,pts,sx,sy,smooth=True,soft=2.):
    p=np.array(pts,float)*[sx,sy]
    if smooth:
        q=np.vstack([p,p[:1]]); t,_=splprep(q.T,s=len(p)*4*sx*sx*.6,per=1); p=np.array(splev(np.linspace(0,1,900),t)).T
    m=np.zeros(shape[:2],np.uint8); cv2.fillPoly(m,[np.round(p*16).astype(np.int32)],255,cv2.LINE_AA,4); return cv2.GaussianBlur(m,(0,0),soft).astype(float)/255
u=cv2.imread('r2/up/c1.png'); h,w=u.shape[:2]
C=[(66,235),(74,182),(102,143),(150,129),(215,119),(285,111),(330,96),(395,86),(440,80),(475,86),(500,112),(525,160),(552,215),(575,275),(605,340),(630,400),(633,448),(612,486),(570,508),(480,527),(380,545),(260,564),(215,564),(186,548),(160,512),(141,460),(118,405),(94,345),(76,290)]
m=poly(u.shape,C,w/700,h/640,soft=1.6)
g=u.astype(float); L=g.sum(2)/3; cv2.imwrite('r2/w/choc.png',np.dstack([u,(m*255).astype(np.uint8)]))
M=cv2.imread('r2/w/bagm.png',0).astype(float)/255
body=[(552,95),(600,50),(700,46),(760,52),(830,62),(930,66),(1050,70),(1180,68),(1262,72),(1330,130),(1400,215),(1468,322),(1568,482),(1658,640),(1738,775),(1735,815),(1690,842),(1200,905),(740,966),(680,935),(640,870),(520,520),(475,300),(480,200)]
ropeR=[(1240,66),(1310,64),(1400,82),(1480,130),(1545,200),(1590,280),(1628,362),(1592,380),(1555,300),(1500,225),(1430,180),(1345,152),(1280,120)]
bead=[(1578,440),(1582,400),(1605,370),(1640,365),(1700,372),(1712,395),(1738,440),(1735,475),(1700,512),(1670,520),(1620,495),(1597,460)]
F={}
for n in('bag','bagfull'):
    b=cv2.imread(f'as/{n}.png',-1); h,w=b.shape[:2]; k=w/1914; mm=cv2.resize(M,(w,h),interpolation=cv2.INTER_CUBIC); mm=np.clip((mm-.35)/.45,0,1)
    # drop semi-transparent matte junk near rope gap; add traced parts
    z=np.zeros((h,w)); z[int(60*k):int(420*k),int(1290*k):int(1600*k)]=1; mm=np.where(z>0,0,mm); mm[:int(130*k),int(615*k):int(1300*k)]=0
    for p,sf in((body,1.5),(ropeR,1.5),(bead,1.2)): mm=np.maximum(mm,poly(b.shape,p,k,k,True,sf*k*.6))
    yy,xx=np.mgrid[0:h,0:w]/k; mm*=np.clip(1-(yy-(971-(xx-740)*.1375))/2,0,1)*(1.)+0; b[...,3]=(mm*255).astype(np.uint8)
    if b[...,3].shape: 
        s=cv2.imread('as/'+('pouch' if n=='bag' else 'pouch_full')+'.png',-1)
    cv2.imwrite(f'r2/w/{n}.png',b); F[n]=b
b=F['bag']; f=1/.55; P=np.float32([(903,405),(1180,368),(990,625),(1285,583)])*f; c=520; ox,oy=1500,1500
Q=np.float32([(ox,oy),(ox+c,oy),(ox,oy+c),(ox+c,oy+c)]); H=cv2.getPerspectiveTransform(P,Q)
pm=b.astype(float); pm[...,:3]*=pm[...,3:]/255; o=cv2.warpPerspective(pm,H,(3500,3000)); al=o[...,3:]; o[...,:3]=o[...,:3]/np.maximum(al/255,1e-3); o=np.clip(o,0,255).astype(np.uint8); cv2.imwrite('r2/w/top.png',o)

full=cv2.imread('r2/w/bagfull.png').astype(float); H0,W0=full.shape[:2]; k=W0/1658
def match(p,box,out,W):
    a=cv2.imread(p,-1).astype(float); x0,y0,x1,y1=[int(v*k) for v in box]; t=full[y0:y1,x0:x1].reshape(-1,3)
    A=a[...,:3]; sel=(a[...,3]>250)
    if out=='straw': f=lambda q:(q[...,2]>150)&(q[...,1]<90)
    else: f=lambda q:(q[...,2]<190)
    q=A[sel&f(A)]; tt=t[f(t)]; g=(A-q.mean(0))*np.clip(tt.std(0)/q.std(0),.8,1.25)+tt.mean(0)
    if out=='straw': wt=np.clip((A[...,2]-A[...,1]-70)/60,0,1)[...,None]; g=g*wt+A*(1-wt)
    a[...,:3]=np.clip(g,0,255); h=int(a.shape[0]*W/a.shape[1]); cv2.imwrite(f'web2/a/{out}.webp',cv2.resize(a.astype(np.uint8),(W,h),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,94]); print(out,W,h)
os.makedirs('web2/a',exist_ok=True)
match('r2/w/s4.png',(870,400,1020,495),'straw',1100); match('r2/w/choc.png',(1110,340,1270,455),'choc',1100)
cv2.imwrite('web2/a/top.webp',cv2.resize(o,None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,93]); cv2.imwrite('web2/a/full.webp',cv2.imread('r2/w/bagfull.png',-1),[cv2.IMWRITE_WEBP_QUALITY,94])
import shutil
for f in('latte','boba','berry','waffle','logo','p_r2','p_tl'): shutil.copy(f'web/a/{f}.webp','web2/a/')
shutil.copytree('r2/fonts','web2/fonts',dirs_exist_ok=True); shutil.copy('web/gsap.min.js','web2/')
def v(p,h,bg=(150,190,120)):
    a=cv2.imread(p,-1); m=a[...,3:]/255.; a=(a[...,:3]*m+np.array(bg)*(1-m)).astype(np.uint8); return cv2.resize(a,(int(a.shape[1]*h/a.shape[0]),h),interpolation=cv2.INTER_AREA)
cv2.imwrite('s.jpg',np.hstack([v('web2/a/'+x+'.webp',520) for x in('top','full','straw','choc')]))

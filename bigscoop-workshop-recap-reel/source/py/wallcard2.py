import sys; sys.path.insert(0,'/tmp/claude-0/s/294478665487/scratchpad/w4/py'); from comp import *
cv2.setNumThreads(2)
m=np.load(W4+'/stab/wall_mean2.npy')[...,::-1]/255.; h_,w_=m.shape[:2]; cov=(cv2.imread(W4+'/tst/wall_cov2.png',0)>0).astype(np.uint8); cov=cv2.erode(cov,np.ones((9,9)))>0
Y=m@np.array([.3,.5,.2]); sat=(m.max(2)-m.min(2))
# paper colour everywhere: robust smooth surface through bright, unsaturated blocks
bs=48; J,I=h_//bs,w_//bs; il=np.zeros((J,I,3)); ok=np.zeros((J,I),bool)
for j in range(J):
    for i in range(I):
        s=(slice(j*bs,(j+1)*bs),slice(i*bs,(i+1)*bs)); c=cov[s]
        if c.mean()<.9 or (i<3 and j<12): continue
        y=Y[s]; t=np.percentile(y,75); k=(y>=t-.02)&(sat[s]<.16)
        if k.sum()>300 and t>.5: il[j,i]=np.median(m[s][k],0); ok[j,i]=True
yy_,xx_=np.mgrid[0:J,0:I]; u=xx_/(I-1)*2-1; v=yy_/(J-1)*2-1; basis=lambda u,v:np.stack([np.ones_like(u),u,v,u*v,u*u,v*v,v**3,u*v*v,u*u*v],-1); B=basis(u.astype(float),v.astype(float)); wt=ok.astype(float)
for _ in range(15):
    C=[np.linalg.lstsq((B*wt[...,None])[ok],(il[...,c]*wt)[ok],rcond=None)[0] for c in range(3)]; e=(il-np.stack([B@c for c in C],-1)).mean(2); wt=np.where(ok,np.where(e<-.015,.05,1.)/(1+(np.abs(e)/.015)**2),0)
v2,u2=np.mgrid[0:h_,0:w_].astype(np.float32); u2=u2/(w_-1)*2-1; v2=v2/(h_-1)*2-1; IL=sum(basis(u2,v2)[...,k:k+1]*np.array([C[c][k] for c in range(3)],np.float32) for k in range(9))
r=np.clip(m/np.clip(IL,.3,1.2),0,1.1).astype(np.float32); print('paper fit residual',np.abs(e[ok]).mean().round(4))
# ink mask: anything clearly darker or more coloured than the paper; the rest becomes clean paper (hides the panel joint and lamp stains)
d=1-r@np.array([.3,.5,.2],np.float32); s_=r.max(2)-r.min(2); ink=((d>.115)|(s_>.13)).astype(np.uint8); ink[:560,:152]=0; ink[2225:]=0; ink[:, :8]=0
n,lab,stt,_=cv2.connectedComponentsWithStats(ink,connectivity=8); keep=stt[:,4]>40; keep[0]=False; ink=keep[lab].astype(np.uint8)
msk=cv2.GaussianBlur(cv2.dilate(ink,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))).astype(np.float32),(0,0),3.2); msk=np.clip(msk*1.25,0,1)[...,None]
f=np.clip(r,0,1)**1.10*CREAM; f=f*msk+CREAM*(1-msk)
cv_=cv2.GaussianBlur(cv2.erode(cov.astype(np.float32),np.ones((31,31))),(0,0),10)[...,None]; f=f*cv_+CREAM*(1-cv_)
l=f@np.array([.2126,.7152,.0722],np.float32); f=np.clip(f+np.clip((l-cv2.GaussianBlur(l,(0,0),1.5))*.8,-.12,.12)[...,None],0,1).astype(np.float32)
# a touch more colour so the print looks as fresh as the artwork
l=(f@np.array([.2126,.7152,.0722],np.float32))[...,None]; f=np.clip(l+(f-l)*1.10,0,1)
np.save(OV+'wall_clean.npy',f)
# ---- fit word / smile / tagline to the official artwork
A=cardassets(); L=cv2.resize(A['logo'],(960,328),interpolation=cv2.INTER_AREA); x0,y0=168,408; h,w=328,960; pad=100; R=(slice(y0-pad,y0+h+pad),slice(x0-pad,x0+w+pad)); HH,WW=h+2*pad,w+2*pad
ref=np.empty((HH,WW,3),np.float32); ref[:]=CREAM; a=L[...,3:]; ref[pad:pad+h,pad:pad+w]=ref[pad:pad+h,pad:pad+w]*(1-a)+L[...,:3]; big=f[R].copy()
inkf=lambda x:np.clip((.93-x@np.array([.3,.5,.2],np.float32))/.6,0,1); gx,gy=np.meshgrid(np.arange(WW,dtype=np.float32),np.arange(HH,dtype=np.float32)); ir,im=inkf(ref),inkf(big)
def fit(b):
    y1,y2,x1,x2=b; M=np.eye(2,3,dtype=np.float32); mk=np.zeros((HH,WW),np.uint8); mk[y1:y2,x1:x2]=255; mk[:pad+22,-pad-80:]=0
    for sg in (6,3,1.2): cc,M=cv2.findTransformECC(cv2.GaussianBlur(ir,(0,0),sg),cv2.GaussianBlur(im,(0,0),sg),M,cv2.MOTION_AFFINE,(3,300,1e-7),mk,1)
    print(b,'match %.4f'%cc); return np.dstack([M[0,0]*gx+M[0,1]*gy+M[0,2]-gx,M[1,0]*gx+M[1,1]*gy+M[1,2]-gy])
Fw,Fs,Ft=[fit(b) for b in ((pad-28,pad+164,pad-28,pad+w+28),(pad+148,pad+244,pad+374,pad+586),(pad+258,pad+h+22,pad+62,pad+w-42))]
wt=np.zeros((HH,WW),np.float32); wt[pad+252:]=1; wt=cv2.GaussianBlur(wt,(0,0),5); n,lab,stt,cen=cv2.connectedComponentsWithStats((ir>.25).astype(np.uint8)); ws=np.zeros((HH,WW),np.float32)
for i in range(1,n):
    if stt[i,4]>3000 and pad+157<cen[i,1]<pad+252 and stt[i,2]<300: ws[lab==i]=1
ws=np.clip(cv2.GaussianBlur(cv2.dilate(ws,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))),(0,0),4),0,1)*(1-wt); tot=(Fw*(1-wt-ws)[...,None]+Fs*ws[...,None]+Ft*wt[...,None]).astype(np.float32)
ed=np.zeros((HH,WW),np.float32); ed[34:-34,34:-34]=1; tot*=cv2.GaussianBlur(ed,(0,0),12)[...,None]
cur=cv2.remap(big,gx+tot[...,0],gy+tot[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); c=lambda q:np.corrcoef(cv2.GaussianBlur(inkf(q),(0,0),1.2)[pad:-pad,pad:-pad-60].ravel(),cv2.GaussianBlur(ir,(0,0),1.2)[pad:-pad,pad:-pad-60].ravel())[0,1]
print('outline match %.4f -> %.4f | largest shift %.1f px'%(c(big),c(cur),np.hypot(tot[...,0],tot[...,1]).max()))
out=f.copy(); out[R]=np.clip(cur,0,1); np.save(OV+'wall_fit.npy',out)
z=cv2.resize(out,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); save(W4+'/tst/wall3.jpg',z); save(W4+'/tst/align.jpg',np.vstack([cur*.5+ref*.5,cur]))

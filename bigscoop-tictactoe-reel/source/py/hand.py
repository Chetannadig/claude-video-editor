import cv2,numpy as np
h=cv2.imread('hand0.png'); K=2
def poly(pts,shape,f=1.2):
    from scipy.interpolate import splprep,splev
    m=np.zeros(shape,np.float32); cv2.fillPoly(m,[np.array(pts,np.int32)],1,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),f)
def smooth(pts,n=200,s=0):
    from scipy.interpolate import splprep,splev
    p=np.array(pts,float); t,u=splprep(p.T,s=s,k=3); return np.array(splev(np.linspace(0,1,n),t)).T
hs=cv2.cvtColor(h,cv2.COLOR_BGR2HSV)
S=h.shape[:2]
old=np.zeros(S,np.uint8)
cv2.fillPoly(old,[np.array([(180,400),(250,400),(390,395),(470,520),(455,600),(330,785),(280,785),(240,775),(130,630),(120,540),(150,470)],np.int32)],255)
# index finger
top=smooth([(-20,352),(0,357),(50,363),(100,374),(150,389),(200,407),(232,432),(250,470),(252,520),(238,570),(205,615),(160,640),(100,656),(50,667),(-20,680)])
reg=np.zeros(S,np.uint8); cv2.fillPoly(reg,[np.array([(178,395),(330,395),(330,700),(110,700),(118,600),(118,520),(140,460),(178,430)],np.int32)],255)
# drop everything outside the finger too, so only skin feeds the fill
out=((poly(top,S)<.98)*255).astype(np.uint8)
im=h.copy(); src=h.astype(np.float32); ok=((reg==0)&(out==0)).astype(np.float32); acc=np.zeros_like(src); w=np.zeros(S,np.float32)
for sg in (4,10,24,60):
    b=cv2.GaussianBlur(src*ok[...,None],(0,0),sg); k_=cv2.GaussianBlur(ok,(0,0),sg)
    use=(w==0)&(k_>.02); acc[use]=(b/np.maximum(k_,1e-6)[...,None])[use]; w[use]=1
fill=cv2.GaussianBlur(acc,(0,0),3); n_=np.random.default_rng(1).normal(0,2,S)[...,None]
a_=cv2.GaussianBlur((ok==0).astype(np.float32),(0,0),2)[...,None]; im=(h*(1-a_)+(fill+n_)*a_).clip(0,255).astype(np.uint8)
sp=np.zeros(S,np.uint8); cv2.circle(sp,(73,396),17,255,-1); cv2.circle(sp,(104,369),8,255,-1); im=cv2.inpaint(im,sp,5,cv2.INPAINT_TELEA)
def save(n,im,a,k=K):
    o=np.dstack([im,(a*255).clip(0,255).astype(np.uint8)]); cv2.imwrite(n,cv2.resize(o,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC))
save('as/finger.png',im,poly(top,S))
th=np.vstack([smooth([(-20,815),(0,806),(50,783),(100,764),(150,753),(200,750),(250,760),(300,775),(340,786),(370,806),(391,842),(397,880),(394,915),(378,952),(355,985),(335,1018),(308,1062),(270,1130)]),[(-20,1130)]])
red=((hs[...,0]<9)|(hs[...,0]>172))&(hs[...,1]>150)&(hs[...,2]>150); red=(red*255).astype(np.uint8); red[:700]=0; red[790:]=0; red[:,:200]=0; red[:,360:]=0
red=cv2.dilate(red,np.ones((9,9))); im=cv2.inpaint(h,red,7,cv2.INPAINT_TELEA); save('as/thumb.png',im,poly(th,S))
# tool
t=cv2.imread('fr/w0150.png'); m=np.zeros(S,np.float32)
cv2.circle(m,(228,427),24,1,-1,cv2.LINE_AA); cv2.fillPoly(m,[np.array([(236,408),(300,325),(445,122),(497,160),(400,272),(256,430)],np.int32)],1,cv2.LINE_AA)
cv2.fillPoly(m,[np.array([(446,124),(437,92),(441,55),(468,0),(624,0),(624,105),(545,170),(520,176),(505,170)],np.int32)],1,cv2.LINE_AA)
m=cv2.GaussianBlur(m,(0,0),.9)
ang=np.degrees(np.arctan2(60-427,530-228)); k=2
M=cv2.getRotationMatrix2D((228,427),ang,k); W,H=1500,420; M[0,2]+=80-228; M[1,2]+=210-427
o=np.dstack([t.astype(np.float32)*m[...,None],m]); r=cv2.warpAffine(o,M,(W,H),flags=cv2.INTER_CUBIC)
L=80+int(k*np.hypot(302,367))-10; print('L',L)
# mirror wood
n=min(120,L-20)
for x in range(L,W):
    j=(x-L)%(2*n); j=j if j<n else 2*n-1-j; c=r[:,L-1-j].copy(); y=np.where(c[:,3]>.5)[0]; e=np.where(r[:,L-1,3]>.5)[0]
    k_=(y[-1]-y[0])/(e[-1]-e[0]); yy=y[0]+(np.arange(H)-e[0])*k_
    for q in range(4): r[:,x,q]=np.interp(yy,np.arange(H),c[:,q],left=0,right=0)
a=r[...,3:].clip(1e-3,1); cv2.imwrite('as/tool.png',np.dstack([(r[...,:3]/a),r[...,3]*255]).clip(0,255).astype(np.uint8))

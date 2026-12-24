import cv2,numpy as np
R=lambda i:cv2.imread(f'fr/w{i:04d}.png').astype(np.float32)
A=R(232)
def clone(src,dst,x0,y0,x1,y1):
    mask=np.full((y1-y0,x1-x0),255,np.uint8)
    return cv2.seamlessClone(src[y0:y1,x0:x1],dst,mask,((x0+x1)//2,(y0+y1)//2),cv2.NORMAL_CLONE)
u=lambda x:x.clip(0,255).astype(np.uint8)
hs=[]
for c in (.17,.25,.33):
    U=u((R(239)-c*R(256))/(1-c)); hs.append(clone(U,u(A),85,752,500,955))
ds=[]
F1,T=R(1),R(12)
for a in (.05,.065,.08):
    ds.append(clone(u((F1-a*T)/(1-a)),u(F1),70,735,540,910))
for i,h in enumerate(hs): cv2.imwrite(f'hand{i}.png',h)
for i,h in enumerate(ds): cv2.imwrite(f'dish{i}.png',h)
cv2.imwrite('s.png',np.hstack([x[650:1112] for x in hs+ds])[:,:, :])
# text may be sliding: search dy and a minimising high-freq energy
F=F1; best=[]
mask=cv2.absdiff(R(12),R(8)).max(2)
def sticker(): 
    t=R(12); return t
t=sticker(); reg=(slice(745,900),slice(90,300))
g=lambda x:x-cv2.GaussianBlur(x,(0,0),4)
gf=g(F)[reg]
for dy in range(-30,31):
    s=g(np.roll(t,dy,0))[reg]; a=float((s*gf).sum()/(s*s).sum()); best.append((float(((gf-a*s)**2).sum()),dy,round(a,3)))
best.sort(); print(best[:4]); _,dy,a=best[0]
ds=[clone(u((F-k*np.roll(t,dy,0))/(1-k)),u(F),70,735,540,910) for k in (a,a*1.15,a*.85)]
for i,h in enumerate(ds): cv2.imwrite(f'dish{i}.png',h)
cv2.imwrite('s.png',np.hstack([x[400:1000] for x in ds]))
ds=[clone(u((F1-k*T)/(1-k)),u(F1),70,735,540,910) for k in (.018,.026,.034)]
for i,h in enumerate(ds): cv2.imwrite(f'dish{i}.png',h)
cv2.imwrite('s.png',np.hstack([x[640:950] for x in ds]))

# glossy liquid curtain that falls through the frame (one per colour) + steam loop
import numpy as np,os,sys
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf,zoom
W,H=540,960; N=26
COL=dict(cream=(255,236,205),cheese=(255,190,52),tomato=(206,44,26),choc=(78,30,16),taro=(112,64,190),mint=(12,138,118),mango=(255,160,26))
JOBS=sys.argv[1:] or list(COL)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def curtain(seed):
    r=np.random.default_rng(seed); D=[((i+.5+r.uniform(-.22,.22))*W/8,r.uniform(15,29),[90,260,140,330,110,220,300,150][(i*3+seed)%8]*r.uniform(.85,1.15),r.uniform(.8,1.25)) for i in range(8)]
    T=[((i+.5+r.uniform(-.3,.3))*W/5,r.uniform(45,80),r.uniform(50,190)) for i in range(5)]; n1=gf(r.normal(0,1,(H*3//6,W//6)),(20,5)); n2=gf(r.normal(0,1,(H*3//6,W//6)),(11,2.6)); nz=n1/n1.std()+.28*n2/n2.std(); nz=zoom(nz,(6,6),order=3)[:H*3,:W]
    return D,T,nz
def smin_front(x,base,D,t):
    f=np.full(W,base)
    for cx,w,l,s in D:
        d=np.abs(x-cx)/w; L=l*min(1,.25+1.1*t*s); f=np.maximum(f,np.where(d<1,base+L-w*(1-np.sqrt(np.clip(1-d*d,0,1))),-1e4))
        nk=np.exp(-((d-1).clip(0)/.55)**2)*L*.20; f=np.maximum(f,base+np.where(d>=1,nk,0))
    return f
def shade(mask,col,nz,off):
    d=edt(mask); R=30.; q=np.clip(d/R,0,1); h=R*np.sqrt(np.clip(1-(1-q)**2,0,1)); i0=int(H*1.4-off)%(H*2)
    h=gf(h,2.2)+nz[i0:i0+H]*10; gy,gx=np.gradient(h); gx*=.95; gy*=.95; n=1/np.sqrt(1+gx*gx+gy*gy); nx,ny=-gx*n,-gy*n
    rx,ry=2*n*nx,2*n*ny; rz=2*n*n-1
    dif=np.clip(.72*n-.45*ny-.28*nx,0,1)
    box=lambda cx,cy,sx,sy,k:1/(1+np.exp(-k*(1-np.maximum(np.abs(rx-cx)/sx,np.abs(ry-cy)/sy))))
    sp=box(-.45,-.62,.20,.26,9)*.95+box(.62,-.30,.06,.34,8)*.55; sp=gf(sp*(rz>-.2),.9)
    fres=(1-n)**2.2; c=np.array(col)/255.; base=c[None,None]**1.0*(.50+.66*dif[...,None]); base=base*(1-.35*fres[...,None])
    out=base+(1-base)*np.clip(sp,0,1)[...,None]*.9; return np.clip(out,0,1)
for name in JOBS:
    D,T,nz=curtain(sum(map(ord,name))); os.makedirs(f'liq/{name}',exist_ok=True); x=np.arange(W,dtype=np.float32)
    for i in range(N):
        t=i/(N-1); tl=min(1,t/.52); tr=max(0,(t-.50)/.50)
        b=-380+(H+430)*(tl**1.55); f=smin_front(x,b,D,tl)
        top=-420+(H+760)*tr**1.45 if tr>0 else -1e4
        tp=np.full(W,top)+10*np.sin(x/37.+2)+14*np.sin(x/71.)
        for cx,w,l in T: tp=tp-l*np.exp(-((x-cx)/w)**2)*(.4+tr)
        m=(yy<f[None])&(yy>tp[None]); M=np.zeros((H+80,W+80),bool); M[40:-40,40:-40]=m
        # extend past the borders so the frame edge is not treated as a rim
        M[:40]=M[40:41]; M[-40:]=M[-41:-40]; M[:,:40]=M[:,40:41]; M[:,-40:]=M[:,-41:-40]
        if not m.any(): Image.new('RGBA',(2,2)).save(f'liq/{name}/{i:02d}.webp'); continue
        nn=np.pad(nz,((0,0),(40,40)),mode='edge'); d=edt(M)
        H_,W_=M.shape; HH=H
        globals()['H']=H_; rgb=shade(M,COL[name],np.pad(nn,((0,400),(0,0)),mode='wrap'),b); globals()['H']=HH
        a=gf(M.astype(np.float32),.8); o=np.dstack([rgb,a])[40:-40,40:-40]
        Image.fromarray((o*255).astype('uint8'),'RGBA').save(f'liq/{name}/{i:02d}.webp',quality=90)

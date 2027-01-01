# looping steam plume, 60 frames
import numpy as np,os
from PIL import Image
from scipy.ndimage import gaussian_filter as gf,map_coordinates as mc
os.makedirs('steam',exist_ok=True); W,H,N=200,360,60; r=np.random.default_rng(2)
def tile(sy,sx):
    n=gf(r.normal(0,1,(H,W)),(sy,sx),mode='wrap'); return n/n.std()
a,b,c,e=tile(26,9),tile(13,5),tile(34,16),tile(40,20)
yy,xx=np.mgrid[0:H,0:W].astype(float); u=1-yy/H   # 0 bottom, 1 top
def s(t,y,x): return mc(t,[y%H,x%W],order=1,mode='grid-wrap')
for i in range(N):
    sh=H*i/N
    wx=(s(c,yy+sh,xx)*16+s(e,yy+2*sh,xx)*8)*(u**.8); X=xx+wx
    w1=1-np.abs(s(a,yy+sh,X)); w2=1-np.abs(s(b,yy+2*sh,X))
    f=np.clip(w1,0,1)**1.5*.55+np.clip(w2,0,1)**2*.25
    cx=W/2+10*np.sin(u*4); env=np.exp(-((xx-cx)/(20+44*u))**2)*np.clip(u/.10,0,1)*np.clip((1-u)/.62,0,1)**1.3
    al=np.clip((gf(f*env,6)*1.15)**1.25,0,1); o=np.full((H,W,4),255,np.uint8); o[...,3]=(al*255); Image.fromarray(o,'RGBA').save(f'steam/{i:02d}.webp',quality=85)

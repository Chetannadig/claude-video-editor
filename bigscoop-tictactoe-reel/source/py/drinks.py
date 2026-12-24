import sys; sys.path.insert(0,'py')
from cut import *
d=cv2.imread('drinks.png')
for n,(x0,x1) in dict(boba=(0,500),berry=(500,890),latte=(890,1912)).items():
    c=d[:,x0:x1]; a=matte(c); bg=np.array([246,220,234],np.float32) if 0 else d[5,900].astype(np.float32)
    aa=a[...,None]; f=((c-(1-aa)*bg)/np.maximum(aa,.15)).clip(0,255)
    cv2.imwrite(f'as/{n}.png',np.dstack([f,a*255]).astype(np.uint8))

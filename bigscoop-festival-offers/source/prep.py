from PIL import Image, ImageDraw, ImageFilter
import numpy as np, colorsys,sys
P=sys.argv[1]
def crop(n):
    im=Image.open(f'r/{n}.png').convert('RGBA'); return im.crop(im.getbbox())
for n in('rings','shots','brownie'): crop(n).save(f'{P}/{n}.webp',quality=92)
f=crop('fries'); L=Image.open(f'{P}/logo.webp').convert('RGBA'); L=L.crop(L.getbbox()); w=int(f.width*.52); L=L.resize((w,int(w*L.height/L.width)),3)
f.alpha_composite(L,((f.width-w)//2,int(f.height*.755))); f.save(f'{P}/fries.webp',quality=92)
b=Image.open('a/bigscoop-menu-reel/edit/composition/assets/img/d9.webp').convert('RGBA'); a=np.asarray(b).astype(float)/255; h,w,_=a.shape
rgb=a[...,:3]; mx,mn=rgb.max(-1),rgb.min(-1); sat=(mx-mn)/(mx+1e-6)
# liquid = pale pixels inside cup, below rim, outside label
green=np.clip((sat-.30)/.2,0,1)*np.clip((.86-mx)/.12+.0,0,1); 
lab=Image.new('L',(w,h),0); ImageDraw.Draw(lab).polygon([(136,780),(556,780),(554,948),(350,956),(132,948)],fill=255); lab=np.asarray(lab.filter(ImageFilter.GaussianBlur(1.5)))/255.
Y=np.arange(h)[:,None]; X=np.arange(w)[None]
m=np.clip((Y-215)/60,0,1)*(1-lab)*(1-green)
wedge=np.clip((1.02-np.sqrt(((X-592)/122)**2+((Y-590)/192)**2))/.04,0,1); m=m*(1-wedge)
grey=rgb.mean(-1,keepdims=True)
for n,c in dict(mosambi=(1,.93,.35),litchi=(1,.80,.86),peach=(1,.62,.36),lemontea=(.86,.45,.13)).items():
    k=(.35+.65*np.clip((Y-215)/500,0,1))[...,None]
    t=np.clip(grey*1.03,0,1)*(1-k+k*np.array(c)); o=a.copy(); o[...,:3]=rgb*(1-m[...,None])+t*m[...,None]
    Image.fromarray((o*255).round().astype('uint8')).save(f'{P}/{n}.webp',quality=92)
# hot chocolate from the coffee cup
c=np.asarray(Image.open(f'{P}/d8.webp').convert('RGBA')).astype(float)/255; r=c[...,:3]; H,W=r.shape[:2]; y=np.arange(H)[:,None]
mask=(np.clip((r[...,0]-r[...,2]-.06)/.1,0,1))*(y<H*.42)
mask=np.asarray(Image.fromarray((mask*255).astype('uint8')).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(2)))/255.
o=c.copy(); o[...,:3]=r*(1-mask[...,None])+(r**1.5*np.array([.62,.42,.36]))*mask[...,None]
Image.fromarray((o*255).round().astype('uint8')).save(f'{P}/hotchoc.webp',quality=92)

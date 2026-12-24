import sys; sys.path.insert(0,'py')
from cut import *
from scipy import ndimage as nd
# logo: remove white outside of the artwork only
L=cv2.imread('up/logo.png'); Lf=L.astype(np.float32); mn=Lf.min(2); white=(mn>200).astype(np.uint8)
l,k=nd.label(white); out=(l==l[2,2]); tag=np.zeros(out.shape,bool); tag[680:]=1
art=(~out)&~tag; art=nd.binary_opening(art,iterations=3); art=nd.binary_dilation(art,iterations=2)
# letter counters etc that touch only outline: keep. alpha
dark=np.clip((255-mn)/ (255-60),0,1); a=np.where(tag,dark,cv2.GaussianBlur(art.astype(np.float32),(0,0),1.6))
a=np.where(out&~tag,np.minimum(a,np.clip((255-mn)/90,0,1)),a)
col=((Lf-(1-a[...,None])*255)/np.maximum(a[...,None],.12)).clip(0,255); col[680:]=np.where(a[680:,:,None]>.02,np.array([92,8,28],np.float32),255)
ys,xs=np.where(a>.1); box=(xs.min()-8,ys.min()-8,xs.max()+8,ys.max()+8); print(box,L.shape)
o=np.dstack([col,a*255]).astype(np.uint8)[max(0,box[1]):box[3],max(0,box[0]):box[2]]; cv2.imwrite('as/logo.png',o)
# clay lumps
d=cv2.imread('dish1.png'); hs=cv2.cvtColor(d,cv2.COLOR_BGR2HSV); H,S,V=cv2.split(hs)
def blob(m,seed,n,hull):
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7))); l,k=nd.label(m); m=nd.binary_fill_holes(l==l[seed]).astype(np.uint8)
    if hull: cn=max(cv2.findContours(m,0,1)[0],key=cv2.contourArea); cv2.fillPoly(m,[cv2.convexHull(cn)],1)
    ys,xs=np.where(m); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.5); a=((a-.5)*4+.5).clip(0,1); y0,y1,x0,x1=ys.min()-6,ys.max()+6,max(0,xs.min()-6),xs.max()+6
    o=np.dstack([d,(a*255).astype(np.uint8)])[y0:y1,x0:x1]; cv2.imwrite(f'as/{n}.png',cv2.resize(o,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)); print(n,x0,y0,x1,y1)

def out(n,m,b):
    a=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.5); a=((a-.5)*3+.4).clip(0,1); x0,y0,x1,y1=b; cv2.imwrite(f'as/{n}.png',cv2.resize(np.dstack([d,(a*255).astype(np.uint8)])[y0:y1,x0:x1],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC))
m=np.zeros(H.shape,np.uint8); red=(((H<7)|(H>172))&(S>150)&(V>90)).astype(np.uint8); m[:]=2; m[480:800,85:385]=2; m[red>0]=3; m[(S<110)]=0; m[:,:88]=0; m[:,380:]=0; m[:480]=0; m[800:]=0
cv2.grabCut(d,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK); r=((m==1)|(m==3)).astype(np.uint8); r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(25,25))); r=cv2.morphologyEx(r,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(15,15)))
l,k=nd.label(r); r=nd.binary_fill_holes(l==l[600,230]); ys,xs=np.where(r); out('clay_red',r,(xs.min()-6,ys.min()-6,xs.max()+6,ys.max()+6)); print(xs.min(),xs.max(),ys.min(),ys.max())
m=np.full(H.shape,0,np.uint8); cv2.circle(m,(449,618),84,2,-1); cv2.circle(m,(449,618),60,1,-1); cv2.grabCut(d,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK); r=((m==1)|(m==3)).astype(np.uint8); r=cv2.morphologyEx(r,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(31,31))); ys,xs=np.where(r); out('clay_choc',r,(xs.min()-6,ys.min()-6,xs.max()+6,ys.max()+6)); print(xs.min(),xs.max(),ys.min(),ys.max())
w=cv2.imread('up/waf.png'); a=cv2.imread('as/waffle.png',-1)[...,3]/255.; a=np.where(a>.5,1,a); a[:70*4]=0; e=np.zeros(a.shape,np.float32); cv2.ellipse(e,(171*4,155*4),(159*4,77*4),4,0,360,1,-1,cv2.LINE_AA); a=np.maximum(a,cv2.GaussianBlur(e,(0,0),2)); cv2.imwrite('as/waffle2.png',np.dstack([w,(a*255).astype(np.uint8)]))

import sys; sys.path.insert(0,'py')
from cut import *
from scipy import ndimage as nd
P=cv2.imread('up/poster.png'); K=4
BB=dict(s1=(320,490,428,595),s2=(561,446,672,559),c1=(453,496,562,577),c2=(355,604,470,694),s3=(490,574,598,674),c3=(617,571,731,657),s4=(391,697,506,808),c4=(532,684,657,782),s5=(671,658,778,763),bead=(108,585,196,680))
full=np.zeros(P.shape[:2],np.uint8); meta={}
for n,(x0,y0,x1,y1) in BB.items():
    pad=6; c=P[(y0-pad)*K:(y1+pad)*K,(x0-pad)*K:(x1+pad)*K]; h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); H,S,V=h[...,0],h[...,1],h[...,2]
    if n[0] in 'sb': m=(((H<8)|(H>172))&(S>165)&(V>90))|((H>35)&(H<85)&(S>90))
    else: m=((S>118)&(V<186))|((S>145)&(V<215)&(H<14))
    m=m.astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9)))
    if n[0]=='c': m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(45,45)))
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(15,15)))
    l,k=nd.label(m); m=(l==1+np.argmax(nd.sum(m,l,range(1,k+1)))); m=nd.binary_fill_holes(m).astype(np.uint8)
    core=m if n[0]=='c' else (m&(((H<12)|(H>168))&(S>150)).astype(np.uint8)); core=cv2.morphologyEx(cv2.morphologyEx(core,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(41,41))),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(25,25)))
    l,k=nd.label(core); core=(l==1+np.argmax(nd.sum(core,l,range(1,k+1)))).astype(np.uint8)
    cn=max(cv2.findContours(core,0,1)[0],key=cv2.contourArea); cv2.fillPoly(m,[cv2.convexHull(cn)],1)
    a=cv2.GaussianBlur(m.astype(np.float32),(0,0),6); a=(a>.5).astype(np.float32); a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),1.3)
    cv2.imwrite(f'as/{n}.png',np.dstack([c,(a*255).astype(np.uint8)])); meta[n]=[(x0-pad),(y0-pad),(x1-x0+2*pad),(y1-y0+2*pad)]
    if n!='bead': full[(y0-pad)*K:(y1+pad)*K,(x0-pad)*K:(x1+pad)*K]|=m
import json; json.dump(meta,open('as/meta.json','w'))
# ---- empty board, computed at x2 for the fill then composited x4
x0,y0,x1,y1=40,412,890,860; C=P[y0*K:y1*K,x0*K:x1*K].copy(); F=full[y0*K:y1*K,x0*K:x1*K]
hole=cv2.dilate(F,cv2.getStructuringElement(2,(61,61))); 
# extra: shadows fall down-left of the pieces
hole|=np.roll(np.roll(cv2.dilate(F,cv2.getStructuringElement(2,(61,61))),16,0),-34,1)
hs=cv2.cvtColor(C,cv2.COLOR_BGR2HSV); line=((hs[...,1]>110)&(hs[...,2]<205)).astype(np.uint8); line[F>0]=0
# analytic grid lines (poster coords) protect the rope lines
L=[((425,498),(543,797)),((543,486),(688,777)),((320,609),(695,558)),((355,708),(757,650))]
gl=np.zeros_like(F)
for a,b in L: cv2.line(gl,tuple((np.array(a)-(x0,y0))*K),tuple((np.array(b)-(x0,y0))*K),1,34)
keep=(gl>0)&(cv2.dilate(F,np.ones((9,9)))==0)&~cv2.dilate(((hs[...,0]>30)&(hs[...,0]<90)&(hs[...,1]>60)).astype(np.uint8),np.ones((9,9))).astype(bool); 
hole[keep]=0
Cf=C.astype(np.float32); ok=((hole==0)&(cv2.dilate(gl,np.ones((15,15)))==0)&(line==0)).astype(np.float32)
# cloth only: rough polygon of bag body
body=np.zeros_like(F); cv2.fillPoly(body,[((np.array([(300,470),(600,470),(690,500),(835,760),(400,835),(345,790),(270,560)])-(x0,y0))*K).astype(np.int32)],1); okb=ok*body
def lowp(sg):
    d=8; s=lambda z:cv2.resize(z,None,fx=1/d,fy=1/d,interpolation=cv2.INTER_AREA); w=s(okb); b=cv2.GaussianBlur(s(Cf*okb[...,None]),(0,0),sg); k=cv2.GaussianBlur(w,(0,0),sg)
    return b,k
b1,k1=lowp(7); b2,k2=lowp(18); q=(b1+.02*b2)/(k1+.02*k2+1e-6)[...,None]; low=cv2.resize(q,(C.shape[1],C.shape[0]),interpolation=cv2.INTER_CUBIC)
hf=Cf-cv2.GaussianBlur(Cf,(0,0),14); R=64; rng=np.random.default_rng(3)
good=cv2.erode((okb>0).astype(np.uint8),np.ones((2*R+1,2*R+1))); gy,gx=np.where(good[::4,::4]); gy*=4;gx*=4; print('good',len(gy))
g=np.exp(-((np.mgrid[-R:R,-R:R]/(R*.42))**2).sum(0))[...,None]; acc=np.zeros_like(Cf); w2=np.zeros(C.shape[:2]+(1,),np.float32)
for yy in range(R,C.shape[0]-R,36):
    for xx in range(R,C.shape[1]-R,36):
        if hole[yy-R:yy+R,xx-R:xx+R].any():
            i=rng.integers(len(gy)); a,b=gy[i],gx[i]; acc[yy-R:yy+R,xx-R:xx+R]+=hf[a-R:a+R,b-R:b+R]*g; w2[yy-R:yy+R,xx-R:xx+R]+=g*g
fill=low+acc/np.sqrt(w2+1e-4); a=cv2.GaussianBlur(cv2.erode(hole,np.ones((5,5))).astype(np.float32),(0,0),7)[...,None]; ln=cv2.GaussianBlur(keep.astype(np.float32),(0,0),2)[...,None]; a=a*(1-ln)
E=(C*(1-a)+fill*a)
# redraw rope segments the pieces were covering
seg=((gl>0)&~keep); print('rope px hidden',seg.sum())
hz=np.zeros_like(F); 
for a,b in L[2:]: cv2.line(hz,tuple((np.array(a)-(x0,y0))*K),tuple((np.array(b)-(x0,y0))*K),1,30)
hz=(hz>0)&~keep; sh=np.roll(np.roll(E,-30,0),220,1); ha=cv2.GaussianBlur(hz.astype(np.float32),(0,0),2)[...,None]; E=E*(1-ha)+sh*ha
E=E.clip(0,255).astype(np.uint8)

# ---- text-free set
def field(ok,sig=26,d=16):
    sm=lambda z:cv2.resize(z,(P.shape[1]//d,P.shape[0]//d),interpolation=cv2.INTER_AREA); Pf=P.astype(np.float32); b=sm(Pf*ok[...,None]); w=sm(ok); q=0;kk=0
    for sg,wt in ((4,1),(12,1e-2),(40,1e-4)): q=q+wt*cv2.GaussianBlur(b,(0,0),sg); kk=kk+wt*cv2.GaussianBlur(w,(0,0),sg)
    return cv2.GaussianBlur(q/np.maximum(kk,1e-9)[...,None],(0,0),5)
ref=np.array([210,226,253],np.float32); blr=cv2.GaussianBlur(P,(0,0),3).astype(np.float32); dist=np.abs(blr-np.median(blr[700*4:745*4,905*4:945*4].reshape(-1,3),0)).max(2)
print('bg',np.median(blr[700*4:745*4,905*4:945*4].reshape(-1,3),0))
okbg=cv2.erode((dist<16).astype(np.uint8),np.ones((41,41))).astype(np.float32)
fs=field(okbg); bgf=cv2.resize(fs,(P.shape[1],P.shape[0]),interpolation=cv2.INTER_CUBIC)
cv2.imwrite('as/bgfield.png',fs.clip(0,255).astype(np.uint8))
tx=np.zeros(P.shape[:2],np.uint8); cv2.fillPoly(tx,[(np.array([(200,850),(395,850),(480,846),(560,838),(720,819),(900,800),(900,905),(200,905)])*K).astype(np.int32)],1)
hv=cv2.cvtColor(P,cv2.COLOR_BGR2HSV); tx=cv2.dilate(tx&(hv[...,2]<185).astype(np.uint8),np.ones((29,29))); q_=cv2.inpaint(cv2.resize(P,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),cv2.resize(tx,None,fx=.25,fy=.25,interpolation=cv2.INTER_NEAREST)*255,7,cv2.INPAINT_TELEA)
q_=cv2.resize(q_,(P.shape[1],P.shape[0]),interpolation=cv2.INTER_CUBIC); ta=cv2.GaussianBlur(tx.astype(np.float32),(0,0),3)[...,None]; P=(P*(1-ta)+q_*ta).astype(np.uint8)
Z=P.copy(); ZE=Z[y0*K:y1*K,x0*K:x1*K]; tb=tx[y0*K:y1*K,x0*K:x1*K]>0; E2=E.copy(); E2[tb]=ZE[tb]; Z[y0*K:y1*K,x0*K:x1*K]=E2
def poly(pts,f): 
    m=np.zeros(P.shape[:2],np.float32); cv2.fillPoly(m,[(np.array(pts)*K).astype(np.int32)],1); d=cv2.resize(m,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(d,(0,0),f),(P.shape[1],P.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1)
def sprite(n,src,pts,f,out,box=None):
    a=poly(pts,f); X0,Y0,X1,Y1=box; k=out/K
    o=np.dstack([src,(a*255).astype(np.uint8)])[Y0*K:Y1*K,X0*K:X1*K]; cv2.imwrite(f'as/{n}.png',cv2.resize(o,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)); meta[n]=[X0,Y0,X1-X0,Y1-Y0]
bag=[(66,700),(75,640),(96,577),(110,552),(130,486),(240,432),(290,424),(330,416),(400,421),(470,424),(620,427),(690,428),(745,455),(774,500),(778,548),(800,574),(840,592),(880,604),(900,700),(905,790),(880,826),(700,840),(560,850),(420,860),(300,858),(200,790),(190,770),(120,752),(80,740)]
sprite('bag',Z,bag,5,4,(50,404,920,876)); sprite('bagfull',P,bag,5,2.4,(50,404,920,876))
sprite('p_tl',P,[(-9,-9),(170,-9),(200,120),(218,200),(190,285),(120,286),(60,270),(-9,310)],8,2,(0,0,260,330))
sprite('p_straw',P,[(-5,270),(60,268),(130,285),(182,330),(186,440),(130,466),(50,450),(10,370)],7,2,(0,250,215,490))
sprite('p_mug',P,[(975,-9),(1130,-9),(1130,262),(1040,244),(975,190),(965,60)],8,2,(940,0,1122,290))
sprite('p_r1',P,[(990,258),(1050,235),(1130,240),(1130,415),(1070,400),(1030,378),(990,335)],7,2,(960,215,1122,440))
sprite('p_r2',P,[(965,740),(1040,665),(1130,665),(1130,945),(1040,945),(968,880)],7,2,(935,640,1122,975))
sprite('p_br',P,[(878,1370),(888,1325),(910,1314),(985,1322),(1000,1290),(1040,1262),(1075,1180),(1130,1170),(1130,1420),(880,1420)],7,2,(850,1145,1122,1402))
sprite('p_bl',P,[(-9,1210),(60,1222),(88,1234),(96,1264),(140,1284),(165,1312),(350,1345),(500,1340),(680,1385),(690,1420),(-9,1420)],7,2,(0,1190,720,1402))
sprite('p_ging',P,[(-9,680),(60,705),(200,790),(200,810),(110,940),(-9,1010)],7,2,(0,660,225,1040))
json.dump(meta,open('as/meta.json','w'))
# seedless strawberry + seed list, for the making shot
c=cv2.imread('as/s3.png',-1); h=cv2.cvtColor(c[...,:3],cv2.COLOR_BGR2HSV); sd=((h[...,1]<150)&(h[...,2]>170)&(cv2.erode(c[...,3],np.ones((13,13)))>200)).astype(np.uint8)
sd=cv2.morphologyEx(sd,cv2.MORPH_OPEN,np.ones((7,7))); l,k=nd.label(sd); seeds=[]
dil=np.zeros_like(sd)
for i in range(1,k+1):
    A=(l==i).sum(); ys,xs=np.where(l==i)
    if A>250 and ys.mean()>c.shape[0]*.3: seeds.append([float(xs.mean()),float(ys.mean()),int(A)]); dil|=(l==i).astype(np.uint8)
dil=cv2.dilate(dil,cv2.getStructuringElement(2,(25,25))); bald=c.copy(); bald[...,:3]=cv2.GaussianBlur(cv2.inpaint(c[...,:3],dil,9,cv2.INPAINT_TELEA),(0,0),1); cv2.imwrite('as/s3bald.png',bald); json.dump(dict(w=c.shape[1],h=c.shape[0],seeds=seeds),open('as/seeds.json','w')); print(c.shape,seeds)
B=cv2.resize(bgf,(561,701)); 
for n in ('p_tl','p_straw','p_mug','p_r1','p_r2','p_br','p_bl','p_ging','bag'):
    q=cv2.imread(f'as/{n}.png',-1); X,Y,W,H=[v//2 for v in meta[n]]; q=cv2.resize(q,(W,H),interpolation=cv2.INTER_AREA); a=q[...,3:]/255.; B[Y:Y+H,X:X+W]=B[Y:Y+H,X:X+W]*(1-a)+q[...,:3]*a
cv2.imwrite('s2.png',cv2.resize(B,None,fx=2.4,fy=2.4))

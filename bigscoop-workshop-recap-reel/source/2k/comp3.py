import sys; sys.path.insert(0,'/tmp/claude-0/s/294478665487/scratchpad/w4/py'); sys.path.insert(0,'/tmp/claude-0/s/294478665487/scratchpad/w4/k2')
from look2 import *; import os
import json
cv2.setNumThreads(1)
OV=W4+'/ov2/'; N=1584; ADD=288   # four bars longer: the game.  From the board of nine on, everything runs ADD frames later
# ---- edit list: shot id, timeline start, end, first SR frame used -------------
E=[('s01',0,72,27),('s02',72,108,3),('s03',108,144,3),('s20',144,180,3),('s21',180,216,8),('s06',216,252,3),('s07',252,288,3),('s08',288,315,0),('s09',315,342,4),
   ('s10',342,432,0),('s11',432,504,3),('s12',504,540,4),('s13',540,576,4),('s14',576,792,8),('s16',792,828,4),('s17',828,864,4),('g1',864,954,3),('g3',954,1026,3),('g2',1026,1098,3),('g4',1098,1152,4),('s15',1152,1188,4),('s18',1188,1224,2)]
DISS={}                    # straight cuts, always on the beat
LEN={'s14':232,'s18':190}
SK=dict(s01=.62,s02=.80,s03=.86,s20=.74,s21=.60,s06=.72,s07=.78,s08=.78,s09=.78,s10=.86,s11=.90,s12=.90,s13=.84)
def shot(k,t):
    a,b,k0=[(a,b,c) for i,a,b,c in E if i==k][0]; i=t-a+k0; n=(b-a)+k0+6; i=max(0,i)
    return render(k,i,LEN.get(k,n))
# ---- text --------------------------------------------------------------------------
META=json.load(open(OV+'w/meta.json')); _w={}
def word(id,i):
    if (id,i) not in _w:
        im=cv2.imread(f'{OV}w/{id}_{i}.png',-1); a=im[...,3]; ys,xs=np.where(a>0); m=round(40*K); y0,y1,x0,x1=max(0,ys.min()-m),min(H,ys.max()+m),max(0,xs.min()-m),min(W,xs.max()+m)
        c=im[y0:y1,x0:x1].astype(np.float32)/255.; c=np.dstack([c[...,2],c[...,1],c[...,0],c[...,3]]); c[...,:3]*=c[...,3:]; _w[(id,i)]=(c,x0,y0)
    return _w[(id,i)]
def eo(u,p=3): u=np.clip(u,0,1); return 1-(1-u)**p
def cap(im,id,t,t0,t1=None,stag=3,dur=15,rise=22):
    rise=rise*K
    for i in range(META[id]['n']):
        u=float(eo((t-t0-i*stag)/dur)); 
        if u<=0: continue
        a=u
        if t1 is not None: a*=float(1-ease((t-t1)/9))
        if a<=0.003: continue
        c,x,y=word(id,i); dy=(1-u)*rise; bl=(1-u)*6*K
        if bl>.25: c=cv2.GaussianBlur(c,(0,0),bl)
        if dy>.02: c=cv2.warpAffine(c,np.float32([[1,0,0],[0,1,dy]]),(c.shape[1],c.shape[0]),flags=cv2.INTER_LINEAR)
        s=im[y:y+c.shape[0],x:x+c.shape[1]]; s*=1-c[...,3:]*a; s+=c[...,:3]*a
    return im
_yy=np.linspace(0,1,H,dtype=np.float32)
SC=np.interp(_yy,[0,.53,.65,.705,.775,.86,1.],[0,0,.60,.84,.80,.42,.30]).astype(np.float32)[:,None,None]; SC=cv2.GaussianBlur(np.repeat(SC[...,0],3,1),(0,0),40*K)[:,:1,None]
# in the game shots the board lies just above the words: this shade starts lower, so the pieces keep their light
SCG=np.interp(_yy,[0,.63,.70,.735,.785,.86,1.],[0,0,.66,.86,.82,.42,.26]).astype(np.float32)[:,None,None]; SCG=cv2.GaussianBlur(np.repeat(SCG[...,0],3,1),(0,0),26*K)[:,:1,None]
def scrim(im,k,SC=SC):                                 # multiplies, so colours stay clean and blacks stay black
    return im*(1-SC*k*(1-np.array([.40,.315,.265],np.float32)))
GRAD=(1-.20*ease((np.arange(H,dtype=np.float32)/H-.46)/.24).astype(np.float32))[:,None,None]*np.array([1.,.995,.985],np.float32)
# ---- finishing -----------------------------------------------------------------------
xx,yy=np.meshgrid(np.linspace(-1,1,W,dtype=np.float32),np.linspace(-1,1,H,dtype=np.float32)); VG=1-.13*np.clip((xx**2*.75+yy**2*.85)-.35,0,1.4)[...,None]**1.3
_g=[]
def grain(im,t,amp=.0105):
    if not _g:
        r=np.random.default_rng(3)
        for _ in range(7): g=r.standard_normal((H+64,W+64)).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),.95); g/=g.std(); _g.append(g)
    r=np.random.default_rng(1000+t); g=_g[t%7]; a,b=r.integers(0,64,2); g=g[a:a+H,b:b+W]; g=g[::r.choice([-1,1]),::r.choice([-1,1])]
    L=im@np.array([.2126,.7152,.0722],np.float32); return im+(g*amp*(.55+.9*np.clip(L*(1-L)*4,0,1)))[...,None]
# ---- the board of nine ------------------------------------------------------------------
CELLS=[('39',312,dict(ex=1.0,wb=(1,1,1),z=1.10,f=(.62,.42))),('45',0,dict(ex=1.04,wb=(.99,1,1.04),z=1.0,f=(.5,.4))),('41',264,dict(ex=1.07,wb=(1,1,1),z=1.0,f=(.35,.45))),
       ('49',432,dict(ye=.80,yg=2.7,yt=.44,ex=1.06,wb=(.985,1,1.06),z=1.05,f=(.35,.42))),None,('43',204,dict(ex=1.04,wb=(.99,1,1.04),z=1.04,f=(.6,.5))),
       ('54',524,dict(ex=1.02,wb=(1,1,1),z=1.0,f=(.5,.4))),('50',560,dict(ex=1.0,wb=(1,1,1),z=1.02,f=(.5,.35))),('41',0,dict(ex=1.03,wb=(1,1,1),z=1.0,f=(.6,.5)))]
CW,CH=W/3.,H/3.
def cellimg(j,i):
    return render('s18',i+38,LEN['s18']) if j==4 else cv2.imread(f'{W4}/fr2/c{j}/{i:04d}.jpg')[...,::-1].astype(np.float32)/255.
def strokes():
    r=np.random.default_rng(11); L=[]
    for k,(vert,pos) in enumerate(((1,CW),(1,2*CW),(0,CH),(0,2*CH))):
        n=260; u=np.linspace(-.02,1.02,n); ln=H if vert else W
        def lf(a,c): 
            z=r.standard_normal(n); z=cv2.GaussianBlur(z.reshape(1,-1),(0,0),c).ravel(); return K*a*z/z.std()
        mid=lf(2.6,26); wd=9.6*K+lf(1.5,14)+lf(.7,1.6); e1=lf(.55,.9); e2=lf(.55,.9); tilt=(u-.5)*r.uniform(-9,9)*K; g1=1+lf(.035,26); g2=1+lf(.035,26)
        L.append((vert,pos+tilt+mid,wd,e1,e2,g1,g2,u*ln))
    return L
def poly(S,grow=0.):
    vert,c,wd,e1,e2,g1,g2,y=S; A=np.stack([c-wd+e1-grow*g1,y],1); B=np.stack([c+wd+e2+grow*g2,y],1); P=np.vstack([A,B[::-1]]); return P if vert else P[:,::-1]
ST=strokes()
PC={k:cv2.imread(f'{W4}/../web3/a/{k}.webp',-1).astype(np.float32)/255. for k in ('straw','choc')}
def sprite(im,k,cx,cy,size,rot=0.,a=1.,sh=.34):
    s=PC[k]; s=np.dstack([s[...,2],s[...,1],s[...,0],s[...,3]]); f=min(size/max(s.shape[:2])*2,1.6); s=s.copy(); s[...,:3]*=s[...,3:]; s=cv2.resize(s,None,fx=f,fy=f,interpolation=cv2.INTER_AREA)
    R=int(size*.95)+round(14*K); M=cv2.getRotationMatrix2D((s.shape[1]/2,s.shape[0]/2),rot,size/max(s.shape[:2])); x0=int(np.floor(cx))-R; y0=int(np.floor(cy))-R; M[0,2]+=cx-x0-s.shape[1]/2; M[1,2]+=cy-y0-s.shape[0]/2
    c=cv2.warpAffine(s,M,(2*R,2*R),flags=cv2.INTER_LINEAR); sd=cv2.GaussianBlur(np.roll(c[...,3],(int(size*.07),int(size*.03)),(0,1)),(0,0),max(.8,size*.055))*sh*a
    ya,yb,xa,xb=max(0,y0),min(H,y0+2*R),max(0,x0),min(W,x0+2*R)
    if ya>=yb or xa>=xb: return im
    q=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0)); d=im[ya:yb,xa:xb]; d*=1-sd[q][...,None]*np.array([.85,1.,1.1],np.float32); d*=1-c[q][...,3:]*a; d+=c[q][...,:3]*a; return im
T_B=936
def zoomcurve(t):          # 3 -> 1 : pulls away on the downbeat, long soft landing
    u=np.clip((t-T_B)/88.,0,1); e=1-(1-u)**4.2; a=np.clip((t-T_B)/7.,0,1); return float(np.exp(np.log(3)*(1-e*(a*a*(3-2*a)))))
T_W=1066; DG,DB=.22,.80; INK=np.array([.998,.955,.885],np.float32); COCOA=np.array([.150,.066,.030],np.float32)
def boardframe(t):
    i=min(t-T_B,152); s=zoomcurve(t); im=np.zeros((H,W,3),np.float32)
    for j in range(9):
        r,c=divmod(j,3); x0=(c*CW-W/2)*s+W/2; y0=(r*CH-H/2)*s+H/2; w,h=CW*s,CH*s
        if x0>=W or y0>=H or x0+w<=0 or y0+h<=0: continue
        src=cellimg(j,i); q=w/src.shape[1]
        while q<.52: src=cv2.resize(src,(src.shape[1]//2,src.shape[0]//2),interpolation=cv2.INTER_AREA); q=w/src.shape[1]
        if q<.98: src=cv2.GaussianBlur(src,(0,0),.42/q)
        X0,Y0,X1,Y1=int(max(0,np.floor(x0))),int(max(0,np.floor(y0))),int(min(W,np.ceil(x0+w))),int(min(H,np.ceil(y0+h)))
        qy=h/src.shape[0]; M=np.float32([[q,0,x0-X0+.5*q-.5],[0,qy,y0-Y0+.5*qy-.5]])
        im[Y0:Y1,X0:X1]=cv2.warpAffine(src,M,(X1-X0,Y1-Y0),flags=cv2.INTER_CUBIC if q>1.02 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    # from T_W on the painted lines swell until they have become the cafe wall
    v=np.clip((t-T_W+1)/20.,0,1); v=v**2.6*(1+1.6*(1-v)); grow=430.*K*v
    m=np.zeros((H,W),np.uint8)
    for S_ in ST:
        Q=(poly(S_,grow)-np.array([W/2,H/2]))*s+np.array([W/2,H/2]); cv2.fillPoly(m,[np.round(np.clip(Q,-6000,9000)*16).astype(np.int32)],255,lineType=cv2.LINE_AA,shift=4)
    m=m.astype(np.float32)/255.; sd=cv2.GaussianBlur(m,(0,0),7*K)*.42; im=np.clip(im,0,1)*(1-sd[...,None])
    for n,j in enumerate((4,0,5,2,7,1,6,3,8)):      # one clay piece lands in every square, each on a harp note; both sides end with three in a row
        t0=T_B+31+n*4.5; u=(t-t0)/9.
        if u<=0: continue
        r,c=divmod(j,3); cx=((c+.5)*CW+CW*.305-W/2)*s+W/2; cy=((r+.5)*CH+CH*.383-H/2)*s+H/2; w=min(1,u); pop=1-(1-w)**3+.22*np.sin(w*np.pi)
        im=sprite(im,'straw' if n%2==0 else 'choc',cx,cy-(1-w)**2*26*K,82*K*s*max(.05,pop),(-10,8,-6,12,-14,6,10,-8,4)[n],min(1,u*3))
    k=float(ease((t-1003)/18.)); ink=INK
    if k>0:
        # a light shade everywhere, a deeper soft band just behind the words; multiplied, so the picture stays colourful
        bnd=np.exp(-(np.abs(np.arange(H)/K-1103)/165.)**2.6).astype(np.float32)[:,None,None]; shade=np.clip(DG+(DB-DG)*bnd,0,1)*k; dim=lambda x,a=1.:x*(1-shade*a*(1-np.array([.36,.28,.235],np.float32)))
        im=dim(im); lift=float(ease((t-T_W)/9.)); ink=dim(np.broadcast_to(INK,im.shape),1-lift); q=float(ease((t-T_W-5)/10.))
        if q>0: ink=ink*(1-q)+cardframe(t)*q
    im=im*(1-m[...,None])+m[...,None]*ink
    return cap(im,'c9',t,1006,T_W-2,stag=5,dur=16,rise=26)
# ---- logo wall -> thank-you card -------------------------------------------------------------
_c={}
def cardassets():
    if not _c:
        _c['wall']=np.load(OV+('wall_fit.npy' if os.path.exists(OV+'wall_fit.npy') else 'wall_clean.npy' if os.path.exists(OV+'wall_clean.npy') else 'wall.npy')); L=cv2.imread(W4+'/../as/logo.png',-1).astype(np.float32)/255.; L=np.dstack([L[...,2],L[...,1],L[...,0],L[...,3]]); L[...,:3]*=L[...,3:]; _c['logo']=cv2.resize(L,(1920,round(764*1920/2238)),interpolation=cv2.INTER_AREA)
    return _c
CREAM=np.array([.992,.948,.880],np.float32)
def camera(t):              # canvas(1.2x) -> output ; logo ends 800 px wide, top at y=330
    u=np.clip((t-1068)/104.,0,1); e=1-(1-u)**3; s=1.0+(.8333-1.0)*e; return s*K
def frond(m,x,y,ang,L,curv,t,ph,pairs=15,wid=.034):
    """one areca-palm frond: a curved rib with long, clearly separated leaflets"""
    n=60; w=np.sin(t/30*.95+ph); a0=np.radians(ang+1.5*w); p=np.array([x,y],float); pts=[p.copy()]; an=[a0]
    for i in range(n): a0+=np.radians(curv)/n*(1+.06*w); p=p+L/n*np.array([np.cos(a0),np.sin(a0)]); pts.append(p.copy()); an.append(a0)
    pts=np.array(pts)
    for j in range(pairs):
        s=.10+.88*j/(pairs-1); i=int(s*n); l=L*.46*np.sin(np.pi*min(1,.16+.80*s))**.8
        for sg in (-1,1):
            a=an[i]+sg*np.radians(62-36*s+1.8*np.sin(t/30*1.35+ph+j*.5)); d=np.array([np.cos(a),np.sin(a)]); o=np.array([-d[1],d[0]]); b=pts[i]; W_=L*wid*(1.-.35*s)
            u=np.linspace(0,1,14); prof=np.sin(np.pi*u**.62)**.9*W_; droop=np.outer(u**2,np.array([0,l*.10])); c=b+np.outer(u*l,d)+droop
            q=np.vstack([c-o*prof[:,None]*.5,(c+o*prof[:,None]*.5)[::-1]]); cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],255,lineType=cv2.LINE_AA,shift=4)
    cv2.polylines(m,[np.round(pts*16).astype(np.int32)],False,255,3,cv2.LINE_AA,4)
def palms(t):
    a=np.zeros((960,540),np.uint8); b=np.zeros_like(a)
    frond(a,600,-60,132,560,30,t,0.); frond(b,640,190,163,470,-26,t,1.4)
    frond(a,-70,1010,-52,560,30,t,2.2); frond(b,-90,800,-20,430,24,t,3.1)
    a=cv2.GaussianBlur(a.astype(np.float32)/255,(0,0),5.0); b=cv2.GaussianBlur(b.astype(np.float32)/255,(0,0),8.5)
    return cv2.resize(1-(1-a*.135)*(1-b*.085),(W,H),interpolation=cv2.INTER_CUBIC)
def cardframe(t):
    A=cardassets(); s=camera(t); fx,fy=648.,408.+164.                              # logo centre in the canvas
    oy=((330+137)+(np.clip((1172-t)/104.,0,1)**3)*34)*K; M=np.float32([[s,0,W/2-s*fx],[0,s,oy-s*fy]])
    k=float(ease((t-1108)/30.))                                                     # wall -> clean card
    im=np.empty((H,W,3),np.float32); im[:]=CREAM
    if k<1:
        w=A['wall']; Mw=M.copy(); Mw[:,:2]/=2; Mw[:,2]+=np.array([-.25*s,-.25*s])*0; w=cv2.warpAffine(w,Mw,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=CREAM.tolist()); im=w*(1-k)+im*k
    g=1.012-.055*np.clip((xx*-.35+yy*.55)+.35,0,1.2)[...,None]; im=im*(1+(g-1)*max(.35,k))
    p=palms(t)*(.62+.38*k); im*=1-p[...,None]*np.array([.80,1.,1.16],np.float32)
    kl=float(ease((t-1100)/22.))
    if kl>0:
        q=s*960/1920; L=A['logo']; 
        if q<.98: L=cv2.GaussianBlur(L,(0,0),.30/q)
        ML=np.float32([[q,0,W/2-q*960+.5*q-.5],[0,q,oy-s*164+.5*q-.5]]); L=cv2.warpAffine(L,ML,(W,H),flags=cv2.INTER_LINEAR); im=im*(1-L[...,3:]*kl)+L[...,:3]*kl
    im=cap(im,'e1',t,1146,stag=6,dur=18,rise=30); im=cap(im,'e2',t,1168,stag=3,dur=15,rise=16)
    for n,(kk,cx,rot,t0) in enumerate((('straw',488,-8,1186),('choc',596,6,1204))):
        u=(t-t0)/12.
        if u>0: v=min(1,u); im=sprite(im,kk,cx*K,(1172-(1-v)**2*40)*K,104*K*max(.05,1-(1-v)**3+.16*np.sin(v*np.pi)),rot,min(1,u*3),.26)
    im=cap(im,'e3',t,1192,stag=2,dur=14,rise=12); im=cap(im,'e4',t,1200,stag=2,dur=14,rise=12)
    return im
# ---- whole frame ---------------------------------------------------------------------------------
CAPS=[('c1',6,None,(0,72)),('c2',76,None,(72,144)),('c2b',86,None,(72,144)),('c3',146,None,(144,216)),('c4',218,None,(216,288)),('c5',290,None,(288,342)),('c6',358,None,(342,432)),('c7',434,None,(432,504)),('c8',506,566,(504,576)),('c10',720,780,(576,792)),('c11',870,944,(864,954)),('c12',1104,None,(1098,1152))]
GSK={'g1':(864,944,.90),'g4':(1098,None,.80)}
def full(t):
    return ending(t-ADD) if t>=T_B+ADD else story(t)
def story(t):
    if 1:
        k=[i for i,a,b,c in E if a<=t<b][0]; im=shot(k,t)
        for d,(a,b) in DISS.items():
            if a<=t<b:
                prev=E[[e[0] for e in E].index(d)-1][0]; m=float(ease((t-a+.5)/(b-a))); im=shot(prev,t)*(1-m)+shot(d,t)*m
        sk=SK.get(k,0.)
        if 342<=t<432: sk*=float(ease((t-346)/16.))
        if k=='s14': sk=.86*float(ease((t-706)/22.)*(1-ease((t-778)/14.)))
        if k=='s17': im=im*GRAD   # the white paper in the lower half would outshine her smile
        if k in GSK: a,o,q=GSK[k]; im=scrim(im,q*float(ease((t-a+2)/14.))*(1 if o is None else float(1-ease((t-o)/10.))),SCG)
        if sk>0: im=scrim(im,sk)
        for id,a,o,(x,y) in CAPS:
            if x<=t<y: im=cap(im,id,t,a,o,stag=4 if META[id]['n']<3 else 3)
        v,g=1.,1.
    return finish(im,t,v,g)
def ending(t):
    if t<T_W+20: im=boardframe(t); m=float(ease((t-T_W)/18.)); v=1-m; g=1-.5*m
    else: im=cardframe(t); v,g=0.,.5
    return finish(im,t,v,g)
def finish(im,t,v,g):
    im=im*(1+(VG-1)*(.35+.65*v)); im=grain(im,t,.0045*g)
    return np.clip(im,0,1)
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='cells':
        j=int(sys.argv[2]); clip,f0,p=CELLS[j]; q=dict(D); q.update({k:v for k,v in p.items() if k not in('z','f')}); os.makedirs(f'{W4}/fr2/c{j}',exist_ok=True); OW,OH=960,1707
        for n in sorted(os.listdir(f'{W4}/cell4/{j}')):
            x=cv2.imread(f'{W4}/cell4/{j}/{n}')[...,::-1]; h,w=x.shape[:2]; z=p['z']*max(OW/w,OH/h); fx,fy=p['f']
            tx=min(0,max(OW-z*w,OW/2-z*w*fx if z*w>OW else 0)); ty=min(0,max(OH-z*h,OH/2-z*h*fy)); y=cv2.warpAffine(x,np.float32([[z,0,tx+.5*z-.5],[0,z,ty+.5*z-.5]]),(OW,OH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255.
            l=y@np.array([.2126,.7152,.0722],np.float32); d=l-cv2.GaussianBlur(l,(0,0),1.6); y=y+(.05*np.tanh(d*.7/.05))[...,None]; save(f'{W4}/fr2/c{j}/{n}',grade(np.clip(y,0,1.2),q))
        print('cell',j)
    elif mode=='stills':
        T=[int(x) for x in sys.argv[3].split(',')]; s=float(sys.argv[4]) if len(sys.argv)>4 else .33; F=[cv2.resize(full(t),None,fx=s,fy=s,interpolation=cv2.INTER_AREA) for t in T]; c=int(sys.argv[5]) if len(sys.argv)>5 else 6; F+=[np.ones_like(F[0])]*((-len(F))%c); save(sys.argv[2],np.vstack([np.hstack(F[i:i+c]) for i in range(0,len(F),c)]))
    elif mode=='seq':
        a,b=int(sys.argv[2]),int(sys.argv[3]); os.makedirs(W4+'/out3',exist_ok=True)
        for t in range(a,b): save(f'{W4}/out3/{t:04d}.jpg',full(t))
        print('seq',a,b,flush=True)

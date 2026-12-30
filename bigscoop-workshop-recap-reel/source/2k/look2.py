# SR frames -> stabilised, framed, graded 1080x1920
import sys, os; sys.path.insert(0,'/tmp/claude-0/s/294478665487/scratchpad/w4/py')
import numpy as np, cv2
W4='/tmp/claude-0/s/294478665487/scratchpad/w4'; W,H=1440,2560; K=W/1080.; cv2.setNumThreads(1)
def ease(t): t=np.clip(t,0,1); return t*t*(3-2*t)
# per shot: k0 = first SR frame used, zoom start/end, focus (0..1 of frame), exposure, wb (r,g,b), contrast, saturation, yellow tame
D=dict(z=(1.03,1.06),f=(.5,.45),fo=None,ex=1.0,wb=(1.,1.,1.),co=1.0,sat=1.0,ye=.42,yg=1.6,yt=.30,fill=0.,veil=0.)
LOOK={
 's01':dict(z=(1.10,1.12),f=(.45,.40),ex=1.02,wb=(.985,1.,1.06)),
 's02':dict(z=(1.02,1.06),f=(.5,.40),ex=1.00,wb=(1.0,1.,1.0)),
 's03':dict(z=(1.02,1.05),f=(.5,.45),ex=1.02,wb=(1.0,1.,1.02)),
 's04':dict(z=(1.03,1.06),f=(.45,.55),ex=1.0,wb=(.985,1.,1.06)),
 's05':dict(z=(1.04,1.08),f=(.5,.45),ex=1.0,wb=(.985,1.,1.07)),
 's06':dict(z=(1.02,1.07),f=(.4,.5),ex=1.06,wb=(1.0,1.,1.0)),
 's07':dict(z=(1.03,1.07),f=(.45,.55),ex=1.03,wb=(.985,1.,1.05)),
 's08':dict(z=(1.03,1.08),f=(.6,.6),ex=1.03,wb=(1.0,1.,1.0)),
 's09':dict(z=(1.02,1.06),f=(.62,.55),ex=1.03,wb=(.985,1.,1.05)),
 's10':dict(z=(1.02,1.08),f=(.55,.40),ex=1.04,wb=(.99,1.,1.04)),
 's11':dict(z=(1.02,1.04),f=(.6,.4),ex=1.03,wb=(.99,1.,1.04)),
 's12':dict(z=(1.02,1.05),f=(.5,.5),ex=1.03,wb=(.99,1.,1.03)),
 's13':dict(z=(1.02,1.06),f=(.55,.45),ex=1.04,wb=(.99,1.,1.04)),
 's14':dict(ye=.80,yg=2.7,yt=.44,z=(1.08,1.40),f=(.27,.41),ex=1.06,wb=(.985,1.,1.06)),
 's15':dict(z=(1.03,1.08),f=(.6,.42),ex=1.0,wb=(1.,1.,1.)),
 's16':dict(z=(1.02,1.06),f=(.45,.45),ex=1.03,wb=(.99,1.,1.05)),
 's17':dict(z=(1.02,1.06),f=(.45,.4),ex=1.08,wb=(1.0,1.,1.03)),
 's18':dict(z=(1.09,1.09),f=(.45,.4),ex=1.02,wb=(.985,1.,1.06)),
 's20':dict(z=(1.03,1.07),f=(.5,.40),ex=1.02,wb=(.985,1.,1.07)),
 's21':dict(z=(1.03,1.07),f=(.45,.72),ex=1.02,wb=(.985,1.,1.07)),
 # the game (window light behind the players, so the shaded side is lifted a little)
 'g1':dict(z=(1.05,1.15),f=(.42,.58),fo=(.47,.54),ex=1.05,wb=(1.0,1.,1.03),ye=.55,yt=.40,fill=.22,veil=.015),
 'g2':dict(z=(1.24,1.38),f=(.42,.62),fo=(.47,.50),ex=1.05,wb=(1.0,1.,1.03),ye=.55,yt=.40,fill=.18,veil=.015),
 'g3':dict(z=(1.06,1.13),f=(.46,.50),fo=(.48,.49),ex=1.06,wb=(1.0,1.,1.03),ye=.55,yt=.40,fill=.28,veil=.015),
 'g4':dict(z=(1.09,1.13),f=(.32,.48),fo=(.38,.47),ex=1.05,wb=(1.0,1.,1.03),ye=.55,yt=.40,fill=.28,veil=.015),
 's19':dict(z=(1.06,1.10),f=(.5,.3),ex=1.05,wb=(1.01,1.,.97)),
}
def par(k): d=dict(D); d.update(LOOK.get(k,{})); return d
def view(k,i,n,C,w,h,p=None):
    """native px -> output px for frame i of n"""
    p=p or par(k); z=p['z'][0]+(p['z'][1]-p['z'][0])*(ease(i/max(1,n-1))*.5+.5*i/max(1,n-1)); s=z*max(W/w,H/h); fx,fy=p['f']
    ox,oy=(p['fo'] or p['f']); tx=W*ox-s*w*fx; ty=H*oy-s*h*fy
    lim=lambda t,S,O: min(0,max(O-S,t))
    tx=lim(tx,s*w,W); ty=lim(ty,s*h,H)
    return np.array([[s,0,tx],[0,s,ty],[0,0,1.]])@C[i]
from scipy.interpolate import PchipInterpolator
_X=np.linspace(0,1.35,4097); _Y=PchipInterpolator([0,.04,.12,.25,.45,.65,.85,1.0,1.35],[.012,.045,.127,.268,.500,.714,.888,.972,.996])(_X).astype(np.float32)
def _curve(x): return np.interp(x,_X,_Y).astype(np.float32)
def _guided(I,r,eps):
    b=lambda a:cv2.blur(a,(2*r+1,2*r+1)); m=b(I); v=b(I*I)-m*m; a=v/(v+eps); return b(a)*I+b(m-a*m)
def fill(x,k,veil):
    """window behind the people: take a little lens haze off, then lift only the shaded areas (edge aware, so no glow around heads)"""
    if veil: x=np.clip((x-veil)/(1-veil),0,None)
    if k:
        l=x@np.array([.2126,.7152,.0722],np.float32); h,w=l.shape; s=cv2.resize(l,(w//4,h//4),interpolation=cv2.INTER_AREA); g=_guided(s,24,.004); g=cv2.resize(cv2.GaussianBlur(g,(0,0),2),(w,h),interpolation=cv2.INTER_LINEAR)
        m=np.clip(1-(g-.10)/.42,0,1); m=m*m*(3-2*m); m*=np.clip(g/.10,0,1)**.7; x=x*(1+k*m)[...,None]
    return x
def grade(x,p):
    """x float32 RGB 0..1"""
    x=x*np.array(p['wb'],np.float32)*p['ex']
    Y=x@np.array([.2126,.7152,.0722],np.float32)
    # tame the yellow-green cast of the cafe lamps: pull saturation of yellow hues only
    if p['ye']>0:
        mn=x.min(2); mx=x.max(2); sat=(mx-mn)/(mx+1e-4); g=x[...,1]; r=x[...,0]; b=x[...,2]
        yel=np.clip((np.minimum(r,g)-b)/(mx+1e-4)*p['yg']-.25,0,1)*np.clip(1-np.abs(r-g)/(mx*p['yt']+1e-4),0,1)
        k=(p['ye']*yel)[...,None]; x=x*(1-k)+(Y[...,None]*np.array([1.045,1.0,.93],np.float32))*k
    # film curve: matte toe, open creamy mids, rolled highlights (monotone spline)
    x=_curve(np.clip(x,0,1.35)); y=x
    # split tone: cocoa shadows, cream highlights
    L=np.clip(y@np.array([.2126,.7152,.0722],np.float32),0,1)[...,None]; sh=(1-L)**3; hi=L**2.2
    y=y+sh*np.array([.006,.001,-.003],np.float32)+hi*np.array([.010,.004,-.016],np.float32)
    L=(y@np.array([.2126,.7152,.0722],np.float32))[...,None]; y=L+(y-L)*(1.0*p['sat'])
    return np.clip(y,0,1).astype(np.float32)
_st={}
def st(k):
    if k not in _st: _st[k]=np.load(W4+f'/stab/{k}.npz')
    return _st[k]
def render(k,i,n,src=None,do_grade=True):
    """i = output frame index inside the shot, n = shot length used for the push-in"""
    s=st(k); C=s['C']; w,h=int(s['w']),int(s['h']); p=par(k); V=view(k,i,n,C,w,h,p)
    im=cv2.imread(f'{W4}/sr4/{k}/{i:04d}.jpg') if src is None else src; q=im.shape[1]/w     # any working size: 4x native normally
    A=V@np.array([[1/q,0,.5/q-.5],[0,1/q,.5/q-.5],[0,0,1.]])
    r=np.sqrt(abs(np.linalg.det(A[:2,:2])))
    if r<.8: im=cv2.GaussianBlur(im,(0,0),.42/r*.8)                                          # no shimmer when the picture gets smaller
    o=cv2.warpAffine(im,A[:2],(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    x=np.clip(o[...,::-1].astype(np.float32)/255.,0,1); LW=np.array([.2126,.7152,.0722],np.float32)
    # crispness in three sizes: hairlines, features, and gentle local contrast ("clarity"); limited so edges never get halos
    l=x@LW; g1=cv2.GaussianBlur(l,(0,0),1.3); g2=cv2.GaussianBlur(l,(0,0),3.6); s4=cv2.resize(l,(W//4,H//4),interpolation=cv2.INTER_AREA); g3=cv2.resize(cv2.GaussianBlur(s4,(0,0),11),(W,H),interpolation=cv2.INTER_LINEAR)
    d=l-g1; d=np.sign(d)*np.maximum(np.abs(d)-.004,0); soft=lambda v,m:m*np.tanh(v/m)
    x=x+(soft(d*SHP[0],.055)+soft((g1-g2)*SHP[1],.050)+soft((g2-g3)*SHP[2],.045))[...,None]
    if do_grade:
        x=grade(np.clip(fill(x,p['fill'],p['veil']),0,1.2),p)
        b=cv2.GaussianBlur(np.clip(cv2.resize(x,(270,480),interpolation=cv2.INTER_AREA)-.78,0,1),(0,0),9); x=1-(1-x)*(1-cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)*.15)
    return np.clip(x,0,1)
SHP=(.62,.26,.10)
def save(p,x): cv2.imwrite(p,(np.clip(x,0,1)*255+.5).astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,97,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111])

# SR frames -> stabilised, framed, graded 1080x1920
import sys, os; sys.path.insert(0,'/tmp/claude-0/s/294478665487/scratchpad/w4/py')
import numpy as np, cv2
W4='/tmp/claude-0/s/294478665487/scratchpad/w4'; W,H=1080,1920; cv2.setNumThreads(1)
def ease(t): t=np.clip(t,0,1); return t*t*(3-2*t)
# per shot: k0 = first SR frame used, zoom start/end, focus (0..1 of frame), exposure, wb (r,g,b), contrast, saturation, yellow tame
D=dict(z=(1.03,1.06),f=(.5,.45),fo=None,ex=1.0,wb=(1.,1.,1.),co=1.0,sat=1.0,ye=.42,yg=1.6,yt=.30)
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
_X=np.linspace(0,1.35,4097); _Y=PchipInterpolator([0,.04,.12,.25,.45,.65,.85,1.0,1.35],[.028,.060,.140,.278,.500,.708,.880,.965,1.0])(_X).astype(np.float32)
def _curve(x): return np.interp(x,_X,_Y).astype(np.float32)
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
    y=y+sh*np.array([.012,.002,-.004],np.float32)+hi*np.array([.010,.004,-.016],np.float32)
    L=(y@np.array([.2126,.7152,.0722],np.float32))[...,None]; y=L+(y-L)*(1.0*p['sat'])
    return np.clip(y,0,1).astype(np.float32)
_st={}
def st(k):
    if k not in _st: _st[k]=np.load(W4+f'/stab/{k}.npz')
    return _st[k]
def render(k,i,n,src=None,do_grade=True):
    """i = output frame index inside the shot, n = shot length used for the push-in"""
    s=st(k); C=s['C']; w,h=int(s['w']),int(s['h']); p=par(k); V=view(k,i,n,C,w,h,p)
    im=cv2.imread(f'{W4}/sr/{k}/{i:04d}.png') if src is None else src
    A=V@np.array([[.5,0,-.25],[0,.5,-.25],[0,0,1.]]); A[:2,2]+=0
    o=cv2.warpAffine(im,A[:2],(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    x=o[...,::-1].astype(np.float32)/255.
    l=x@np.array([.2126,.7152,.0722],np.float32); d=l-cv2.GaussianBlur(l,(0,0),1.5); d=np.sign(d)*np.maximum(np.abs(d)-.006,0); x=x+np.clip(d*.45,-.05,.05)[...,None]
    if do_grade:
        x=grade(np.clip(x,0,1),p)
        b=cv2.GaussianBlur(np.clip(cv2.resize(x,(270,480),interpolation=cv2.INTER_AREA)-.72,0,1),(0,0),9); x=1-(1-x)*(1-cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)*.35)
    return np.clip(x,0,1)
def save(p,x): cv2.imwrite(p,(np.clip(x,0,1)*255+.5).astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,97,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111])

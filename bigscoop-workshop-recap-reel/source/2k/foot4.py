# 4x rebuild of the footage.  foot4.py shot <id> <i0> <i1>   |   foot4.py cell <j> <i0> <i1>
import sys,os,time; sys.path.insert(0,'/tmp/claude-0/s/294478665487/scratchpad/w4/py'); import foot,cv2,numpy as np,torch
from nets import *; from stab import SHOTS
TH=int(os.environ.get('TH','2')); torch.set_num_threads(TH); cv2.setNumThreads(TH); W4=foot.W4; P=W4+'/net/sr/'
m=Compact(64,32,4); m.load_state_dict(dni(P+'general_x4v3.pth',P+'general_wdn_x4v3.pth',.70)); m=m.eval().to(memory_format=torch.channels_last)
def net(x):
    y=torch.from_numpy(np.clip(x,0,255).astype(np.float32)/255.).permute(2,0,1)[None].contiguous(memory_format=torch.channels_last)
    with torch.inference_mode(),torch.autocast('cpu',torch.bfloat16): o=m(y).float()
    return o[0].permute(1,2,0).numpy()*255
wr=lambda p,o:cv2.imwrite(p,np.clip(o+.5,0,255).astype(np.uint8)[...,::-1],[1,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111])
kind,k,i0,i1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
if kind=='cell':
    sys.path.insert(0,W4+'/k2'); import re; src=open(W4+'/py/comp.py').read(); CELLS=eval(re.search(r'^CELLS=(\[.*?\]) *\nCW',src,re.S|re.M).group(1)); clip,f0,_=CELLS[int(k)]; out=f'{W4}/cell4/{k}'
else: clip,f0=SHOTS[k][0],SHOTS[k][1]; out=f'{W4}/sr4/{k}'
os.makedirs(out,exist_ok=True); a=max(0,f0+i0-3); off=f0+i0-a; raw=foot.decode(clip,a,off+(i1-i0)+3)
if raw.shape[2]>470 and clip!='121': raw=np.stack([cv2.resize(x,(464,round(464*x.shape[0]/x.shape[1])),interpolation=cv2.INTER_AREA) for x in raw])
F=[x.astype(np.float32) for x in raw]; G=[foot.luma(x) for x in raw]; S={}; t0=time.time()
wf=None
if kind=='shot' and k=='s02': import wallfix as wf; wf.BALL=[(c,(r[0]+5,r[1]+5)) for c,r in wf.BALL]
def wall(d,i):                     # straight slats: average along them, before the enlargement
    i=min(max(i,0),wf.N-1); M=cv2.resize(wf.maskof(i),(464,832),interpolation=cv2.INTER_AREA); L=cv2.GaussianBlur(d.mean(2),(0,0),2.5); M=M*np.clip((L-62)/22,0,1); Q=np.dstack([d*M[...,None],M]).astype(np.float32); num=0; den=1e-6
    for s in range(-22,23): g=np.exp(-.5*(s/8.5)**2); q=np.dstack([cv2.warpAffine(Q[...,c],np.float32([[1,0,.10*s],[0,1,-s]]),(464,832),flags=cv2.INTER_CUBIC) for c in range(4)]); num=num+g*q[...,:3]; den=den+g*q[...,3]
    A=np.clip(np.minimum(cv2.GaussianBlur(M,(0,0),1.1),M),0,1)[...,None]; return d*(1-A)+num/np.maximum(den,1e-3)[...,None]*A
def sr(j):
    if j not in S:
        d=foot.mctf(F,G,j,2,8.5,.85)
        if wf: d=wall(d,j-off+i0)
        S[j]=net(d).astype(np.float32)
    return S[j]
for i in range(i0,min(i1,i0+len(F)-off)):
    p=f'{out}/{i:04d}.jpg'; j=off+i-i0
    if os.path.exists(p): continue
    if kind=='cell': wr(p,cv2.resize(sr(j),(1080,1080*raw.shape[1]//464),interpolation=cv2.INTER_AREA))
    else:
        lo,hi=max(0,j-1),min(len(F)-1,j+1); wr(p,foot.mctf([sr(q) for q in range(lo,hi+1)],G[lo:hi+1],j-lo,1,6.,.5,scale=4))
    for q in [q for q in S if q<j]: del S[q]
print(kind,k,i0,i1,round((time.time()-t0)/max(1,i1-i0),2),'s/frame',flush=True)

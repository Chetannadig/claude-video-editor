# decode -> motion-compensated temporal denoise -> SR blend -> temporal de-flicker.  usage: foot.py <id> <clip> <start_frame> <n> [outdir]
import sys, os, subprocess, json, time
import numpy as np, cv2
os.environ.setdefault('OMP_NUM_THREADS','4')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
W4=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def probe(clip):
    j=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate,nb_frames:stream_side_data=rotation','-of','json',f'{W4}/src/{clip}.mp4']))['streams'][0]
    w,h=j['width'],j['height']; rot=0
    for s in j.get('side_data_list',[]): rot=int(s.get('rotation',0))
    if abs(rot)==90: w,h=h,w
    a,b=map(int,j['r_frame_rate'].split('/')); return w,h,a/b,int(j['nb_frames'])
def decode(clip,f0,n):
    w,h,fps,nb=probe(clip); f0=max(0,f0); n=min(n,nb-f0)
    ss=max(0,(f0-0.5)/fps)
    cmd=['ffmpeg','-v','error','-ss',f'{ss:.5f}','-i',f'{W4}/src/{clip}.mp4','-frames:v',str(n),'-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=pc:flags=accurate_rnd+full_chroma_int+full_chroma_inp+lanczos,format=gbrp,format=rgb24','-fps_mode','passthrough','-f','rawvideo','-']
    r=subprocess.run(cmd,stdout=subprocess.PIPE,check=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,h,w,3).copy()
_dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); _dis.setFinestScale(1); _dis.setUseSpatialPropagation(True)
def flow(a,b): return _dis.calc(a,b,None)      # a(x) ~ b(x+flow)
def warp(img,f):
    h,w=f.shape[:2]; gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    return cv2.remap(img,gx+f[...,0],gy+f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def luma(x): return cv2.cvtColor(x,cv2.COLOR_RGB2GRAY)
def mctf(F,G,i,rad,sig,gain,scale=1):
    """F float32 frames list, G uint8 luma at flow resolution"""
    acc=F[i].copy(); wt=np.ones(acc.shape[:2],np.float32)
    for d in range(1,rad+1):
        for j in (i-d,i+d):
            if j<0 or j>=len(F): continue
            fl=flow(G[i],G[j])
            if scale!=1: fl=cv2.resize(fl,(F[i].shape[1],F[i].shape[0]),interpolation=cv2.INTER_LINEAR)*scale
            w=warp(F[j],fl); e=np.abs(w-F[i]).mean(2); e=cv2.GaussianBlur(e,(0,0),1.6*scale)
            k=gain*np.exp(-(e/sig)**2)/(1+.25*(d-1)); acc+=w*k[...,None]; wt+=k
    return acc/wt[...,None]
def main():
    import torch
    from nets import compact
    torch.set_num_threads(int(os.environ.get("TH","4"))); cv2.setNumThreads(int(os.environ.get("TH","4")))
    # shots that changed after the queue was started: do the useful work instead
    RE={('s19','77'):['s18x','53','424','40'],('s09','48'):['s09','54','545','44']}; sys.argv[1:5]=RE.get((sys.argv[1],sys.argv[2]),sys.argv[1:5])
    if len(sys.argv)<=5 and os.path.isdir(f'{W4}/sr/{sys.argv[1]}') and len(os.listdir(f'{W4}/sr/{sys.argv[1]}'))>0: print(sys.argv[1],'already handled',flush=True); return
    sid,clip,f0,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); out=sys.argv[5] if len(sys.argv)>5 else f'{W4}/sr/{sid}'
    mix=float(os.environ.get('MIX','.35')); os.makedirs(out,exist_ok=True)
    a=max(0,f0-3); raw=decode(clip,a,n+6+(f0-a-3)); off=f0-a
    P=f'{W4}/net/sr/'; m1=compact(P+'nomosuni_compact2x_ldl.pth').to(memory_format=torch.channels_last); m2=compact(P+'general_x4v3.pth').to(memory_format=torch.channels_last)
    F=[x.astype(np.float32) for x in raw]; G=[luma(x) for x in raw]; t0=time.time()
    if raw.shape[2]>470:   # 576x1024 source: bring to the common working width
        F=[cv2.resize(x,(464,round(464*x.shape[0]/x.shape[1])),interpolation=cv2.INTER_AREA) for x in F]; G=[luma(np.clip(x,0,255).astype(np.uint8)) for x in F]
    D={}; S={}
    def den(i):
        if i not in D: D[i]=mctf(F,G,i,2,float(os.environ.get('SIG','9')),.9)
        return D[i]
    def sr(i):
        if i in S: return S[i]
        x=torch.from_numpy(np.clip(den(i),0,255)/255.).permute(2,0,1)[None].contiguous(memory_format=torch.channels_last)
        with torch.inference_mode(), torch.autocast('cpu',torch.bfloat16):
            y1=m1(x).float(); y2=m2(x).float() if mix>0 else None
        y1=y1[0].permute(1,2,0).numpy()*255
        if y2 is not None:
            y2=y2[0].permute(1,2,0).numpy()*255; y2=cv2.resize(y2,(y1.shape[1],y1.shape[0]),interpolation=cv2.INTER_AREA)
            y2=y2-cv2.GaussianBlur(y2,(0,0),6)+cv2.GaussianBlur(y1,(0,0),6)
            y1=y1*(1-mix)+y2*mix
        S[i]=y1.astype(np.float32); return S[i]
    N=min(n,len(F)-off)
    for k in range(N):
        i=off+k; lo,hi=max(0,i-1),min(len(F)-1,i+1); FF=[sr(j) for j in range(lo,hi+1)]; GG=[G[j] for j in range(lo,hi+1)]
        o=mctf(FF,GG,i-lo,1,7.,.7,scale=2)
        cv2.imwrite(f'{out}/{k:04d}.png',cv2.cvtColor(np.clip(o+.5,0,255).astype(np.uint8),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_PNG_COMPRESSION,1])
        for q in [q for q in D if q<i-2]: del D[q]
        for q in [q for q in S if q<i-1]: del S[q]
    print(sid,N,'frames',round((time.time()-t0)/max(1,N),2),'s/frame',flush=True)
if __name__=='__main__': main()

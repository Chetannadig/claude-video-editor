# checks on the rendered frames: completeness, black or smeared borders, flashes, frozen frames, cut positions
import sys,os,cv2,numpy as np
from concurrent.futures import ProcessPoolExecutor as PP
O='/tmp/claude-0/s/294478665487/scratchpad/w4/out2/'; N=1296; cv2.setNumThreads(1)
def one(t):
    im=cv2.imread(f'{O}{t:04d}.jpg')
    if im is None or im.shape!=(2560,1440,3): return t,None
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); s=cv2.resize(g,(135,240),interpolation=cv2.INTER_AREA).astype(np.float32)
    e=[g[:3].mean(),g[-3:].mean(),g[:,:3].mean(),g[:,-3:].mean()]
    # smeared border = rows/columns next to the edge are identical (replicated) although the picture has detail there
    rep=[np.abs(g[0].astype(int)-g[6]).mean(),np.abs(g[-1].astype(int)-g[-7]).mean(),np.abs(g[:,0].astype(int)-g[:,6]).mean(),np.abs(g[:,-1].astype(int)-g[:,-7]).mean()]
    return t,(s,im.reshape(-1,3).mean(0),e,rep,float((g>=254).mean()),float((g<=6).mean()))
if __name__=='__main__':
    with PP(4) as ex: R=dict(ex.map(one,range(N),chunksize=24))
    miss=[t for t in range(N) if R[t] is None]; print('missing or wrong size:',miss[:10],len(miss))
    if miss: sys.exit()
    d=np.array([np.abs(R[t+1][0]-R[t][0]).mean() for t in range(N-1)]); cuts=[t+1 for t in range(N-1) if d[t]>14 and d[t]>3.0*max(np.median(d[max(0,t-8):t]) if t else 1,np.median(d[t+1:t+9]),1e-3)]
    print('hard cuts at',cuts); print('all on the beat grid (18 frames, or 9):',all(c%9==0 for c in cuts))
    fr=[t for t in range(N-1) if d[t]<.12]; print('almost identical neighbours:',len(fr),fr[:12])
    print('edge brightness minimum (top,bottom,left,right):',np.min([R[t][2] for t in range(N)],0).round(1),'at',np.argmin([R[t][2] for t in range(N)],0).tolist())
    rp=np.array([R[t][3] for t in range(N)]); print('edge smear check (0 = replicated) min:',rp.min(0).round(2),'at',rp.argmin(0).tolist())
    L=np.array([R[t][1].mean() for t in range(N)]); f=np.abs(L[2:]-2*L[1:-1]+L[:-2]); bad=[t+1 for t in np.argsort(-f)[:14]]; print('largest brightness flicker (value@frame):',[(round(float(f[t-1]),2),t) for t in bad])
    print('clipped white max %.3f  crushed black max %.3f'%(max(R[t][4] for t in range(N)),max(R[t][5] for t in range(N))))
    np.save(O+'../tst/diff2.npy',d)

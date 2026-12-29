# sharpness steps between neighbouring FINAL frames inside each shot (captions excluded)
import sys,re,cv2,numpy as np
from concurrent.futures import ProcessPoolExecutor as PP
W='/tmp/claude-0/s/294478665487/scratchpad/w4/'; cv2.setNumThreads(1)
E=eval(re.search(r"^E=(\[.*?\])\s*$",open(W+'py/comp.py').read(),re.S|re.M).group(1))
def f(t):
    g=cv2.imread(f'{W}out/{t:04d}.jpg',0); y=np.concatenate([g[:1000],g[1440:]]).astype(np.float32); return float((y-cv2.GaussianBlur(y,(0,0),2)).std())
if __name__=='__main__':
    A,B=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (0,936)
    with PP(int(sys.argv[3]) if len(sys.argv)>3 else 4) as ex: S=dict(zip(range(A,B),ex.map(f,range(A,B),chunksize=12)))
    for k,a,b,c in E:
        if a<A or b>B: continue
        s=np.array([S[t] for t in range(a,b)]); d=100*np.diff(s)/s[1:]; o=np.argsort(-np.abs(d))[:3]; print(k,[(a+int(i)+1,round(float(d[i]),1)) for i in o])

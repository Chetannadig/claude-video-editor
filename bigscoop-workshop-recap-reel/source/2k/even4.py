# even out sharpness pulsing (from the phone's compression / focus) across a shot: tiny per-frame gain on fine detail only
import cv2,numpy as np,sys,os,shutil
cv2.setNumThreads(1); W='/tmp/claude-0/s/294478665487/scratchpad/w4/sr4/'
k=sys.argv[1]; sig=float(sys.argv[2]) if len(sys.argv)>2 else 4.; y0=float(sys.argv[3]) if len(sys.argv)>3 else 0.
if not os.path.isdir(W+'../sr4orig/'+k): shutil.copytree(W+k,W+'../sr4orig/'+k)
F=sorted(os.listdir(W+'../sr4orig/'+k)); S=[]
def det(im): y=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); y=y[int(y0*y.shape[0]):]; return float((y-cv2.GaussianBlur(y,(0,0),4)).std())
for f in F: S.append(det(cv2.imread(W+'../sr4orig/'+k+'/'+f)))
L=np.log(np.array(S)); n=int(4*sig); g=np.exp(-.5*(np.arange(-n,n+1)/sig)**2); g/=g.sum()
P=np.concatenate([2*L[0]-L[1:n+1][::-1],L,2*L[-1]-L[-n-1:-1][::-1]]) if len(L)>n else np.pad(L,n,'edge'); T=np.convolve(P,g,'valid'); G=np.clip(np.exp(T-L),.78,1.30); O=[]
for f,a in zip(F,G):
    im=cv2.imread(W+'../sr4orig/'+k+'/'+f).astype(np.float32); b=cv2.GaussianBlur(im,(0,0),4); o=np.clip(b+(im-b)*a+.5,0,255).astype(np.uint8); cv2.imwrite(W+k+'/'+f,o,[1,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111]); O.append(det(o))
st=lambda s:100*np.abs(np.diff(s)/np.array(s)[1:]); print(k,'largest step before %.1f%% after %.1f%%'%(st(S).max(),st(O).max()),'gain range',G.min().round(2),G.max().round(2),'\nafter',np.round(O,1).tolist())

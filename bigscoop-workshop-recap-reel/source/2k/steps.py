import cv2,numpy as np,sys,os
cv2.setNumThreads(1); W='/tmp/claude-0/s/294478665487/scratchpad/w4/sr4/'
for k in sys.argv[1:]:
    F=sorted(os.listdir(W+k)); S=[]
    for f in F:
        y=cv2.imread(W+k+'/'+f,0)[::1,::1].astype(np.float32); S.append(float((y-cv2.GaussianBlur(y,(0,0),4)).std()))
    S=np.array(S); st=100*np.diff(S)/S[1:]; o=np.argsort(-abs(st))[:6]; print(k,len(F),'steps %:',[(int(F[i+1][:4]),round(float(st[i]),1)) for i in o],'median',round(float(np.median(abs(st))),2),'range',S.min().round(1),S.max().round(1),flush=True)

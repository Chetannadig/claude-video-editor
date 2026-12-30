import wave,numpy as np,sys
def rd(p):
    w=wave.open(p); n=w.getnframes(); b=np.frombuffer(w.readframes(n),np.uint8).reshape(-1,3).astype(np.int32); v=(b[:,0]|b[:,1]<<8|b[:,2]<<16); v=np.where(v>=1<<23,v-(1<<24),v)/8388608.; return v.reshape(-1,2),w.getframerate()
A='/tmp/claude-0/s/294478665487/scratchpad/w4/audio/'; x,sr=rd(A+'score2.wav'); o,_=rd(A+'score.wav'); print('length',len(x)/sr,len(o)/sr)
B=int(2.4*sr); db=lambda y:round(float(20*np.log10(np.sqrt((y**2).mean())+1e-9)),1)
print('new, rms per bar',[db(x[i*B:(i+1)*B]) for i in range(22)]); print('old, rms per bar',[db(o[i*B:(i+1)*B]) for i in range(18)])
h=int(.05*sr); e=np.sqrt((x[:len(x)//h*h]**2).mean(1).reshape(-1,h).mean(1)); print('quietest 50 ms before the final fade',round(float(20*np.log10(e[2:int(50.5/.05)].min())),1),'dB at',round(float((2+e[2:int(50.5/.05)].argmin())*.05),2),'s; last 60 ms',db(x[-int(.06*sr):]))
d=np.abs(np.diff(x,2,axis=0)).max(1); m=np.array([d[i:i+h].max() for i in range(0,len(d)-h,h)]); od=np.abs(np.diff(o,2,axis=0)).max(1); print('sharpest sample jump new/old',round(float(d.max()),4),round(float(od.max()),4),'at',round(float(d.argmax()/sr),2)); print('samples at ceiling',int((np.abs(x)>=.8317).sum()))
N='C C# D D# E F F# G G# A A# B'.split(); key={2,4,6,7,9,11,1}
exp={12:'D F# A',13:'A C# E',14:'B D F#',15:'G B D',16:'E G B',17:'A E D C#',18:'D F# A'}
for b in range(12,19):
    y=x[(b-1)*B:b*B].mean(1); Y=np.abs(np.fft.rfft(y*np.hanning(len(y))))**2; f=np.fft.rfftfreq(len(y),1/sr); k=(f>60)&(f<2000); pc=np.round(12*np.log2(f[k]/440)).astype(int)%12; c=np.bincount((pc+9)%12,Y[k],12); c/=c.sum(); t=np.argsort(-c)[:4]
    print('bar',b,'expect',exp[b],'| strongest',[f'{N[i]} {c[i]:.2f}' for i in t],'| outside the key',round(float(sum(c[i] for i in range(12) if i not in key)),3))
S=np.load(A+'st2.npz'); q=int(2.4*sr/12); print('part levels per bar 10..19 (dB)'); 
for k in S: print(f'{k:6s}',[round(float(20*np.log10(np.sqrt((S[k][i*q:(i+1)*q]**2).mean())+1e-6)),0) for i in range(9,19)])

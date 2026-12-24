import sys; sys.path.insert(0,sys.argv[1]+'/py'); sys.argv=[sys.argv[0],sys.argv[1],'k']+sys.argv[2:]
from tts import *
from scipy.signal import firwin2,fftconvolve,resample
v,sr=sf.read(S+'/vo.wav',dtype='float32'); v=v if v.ndim==1 else v.mean(1); v16,_=sf.read(S+'/vo16.wav',dtype='float32'); ref=emb(v16,16000)
print('user f0',f0(v16,16000),'self',[float(p@q) for p,q in zip(emb(v16[:16000*12],16000),emb(v16[16000*13:],16000))])
t=kok(); import os; os.makedirs(S+'/vo2',exist_ok=True)
def ltas(x):
    n=2048; f=[np.abs(np.fft.rfft(x[i:i+n]*np.hanning(n)))**2 for i in range(0,len(x)-n,n//2)]; f=np.array(f); e=f.sum(1); return f[e>np.median(e)*.5].mean(0)
L=ltas(v)
def say(txt,sid,speed=1.,dur=None,eq=False):
    for k in range(3):
        g=t.generate(txt,sid=sid,speed=speed); x=np.array(g.samples,np.float32); x=resample_poly(x,2,1); a=np.where(abs(x)>.01*abs(x).max())[0]; x=x[max(0,a[0]-400):a[-1]+1800]
        if dur is None or abs(len(x)/48000-dur)<.08: break
        speed=float(np.clip(speed*len(x)/48000/dur,.8,1.3))
    if eq:
        r=np.sqrt(L/(ltas(x)+1e-9)); r=np.convolve(np.log(r+1e-9),np.ones(41)/41,'same'); fr=np.linspace(0,1,len(r)); r=np.exp(r-np.median(r[10:300])); r=np.clip(r,.35,2.5); r[fr>.45]=r[int(.45*len(r))]; x=fftconvolve(x,firwin2(513,fr,r),'same')
    x=x/np.sqrt((x[abs(x)>.02*abs(x).max()]**2).mean())*np.sqrt((v[abs(v)>.02]**2).mean()); x=np.tanh(x*.95)/.95; return x,speed
for sid in (20,31):
    for j,txt in enumerate(['This Saturday, twenty sixth December.','Join us this Saturday, the twenty sixth of December!']):
        x,s=say(txt,sid,1.05,eq=True); y=resample_poly(x,1,3).astype(np.float32); print(sid,j,round(len(x)/48000,2),'sim',[round(float(p@q),3) for p,q in zip(emb(y,16000),ref)],'f0',f0(y,16000)); sf.write(f'{S}/vo2/date{sid}_{j}.wav',x,48000)
LINES=[("Who says clay modelling can't be deliciously cute?",2.7),("We're turning tiny strawberries and chocolates into the cutest little tic tac toe game.",4.55),("Join us at Big Scoop Cafe for a fun, hands-on, creative workshop, where you get to make your very own game pouch and adorable little pawns.",8.5),("And the best part? You get to take it all home!",2.2),("All this for just four hundred and ninety nine rupees, with food and drinks included.",4.2),("This Saturday, twenty sixth December.",2.2),("See you at eleven thirty A M!",1.5)]
for i,(txt,d) in enumerate(LINES):
    x,s=say(txt,31,1.0,d); sf.write(f'{S}/vo2/l{i}.wav',x,48000); print(i,round(len(x)/48000,2),round(s,2))

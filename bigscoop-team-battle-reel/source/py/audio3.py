import sys
import json
src=open('py/audio2.py').read(); i=src.rindex("b=.392"); j=src.rindex("# --- sfx"); k=src.rindex("for ev in json"); 
PA,PB=src[:i].replace("'DUR=25.0'","'DUR=26.0'"),src[j:k]
exec(PA); exec(PB)
for ev in json.load(open('sfx3.json')): put(fx,ev[0],S[ev[1]](*ev[4]),ev[2],ev[3])
a=open('py/audio.py').read(); exec(a[a.index("# --- room"):a.index("# --- voice")])
import subprocess; subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-vn','-ac','2','-ar','48000','vo3s.wav'],check=True)
v,_=sf.read('vo3s.wav')
# trim trailing codec silence, then let the clipped last word ring out in the room instead of chopping
e=np.abs(v).max(1); n=np.where(e>.01)[0][-1]; print('voice ends',n/SR); v=v[:n]; kk=int(.05*SR); v[-kk:]*=np.linspace(1,0,kk)[:,None]
tail=np.zeros((N,2)); seg=np.zeros((N,2)); m=int(.45*SR); w=np.linspace(0,1,m)**1.5; seg[n-m:n]=v[-m:]*w[:,None]
ir2=rng.normal(0,1,(int(SR*1.4),2))*np.exp(-np.arange(int(SR*1.4))/SR*4.2)[:,None]
for c in (0,1): h=filt(ir2[:,c],3800); h/=np.sqrt((h**2).sum()); tail[:,c]=fftconvolve(seg[:,c],h)[:N]
base=np.zeros((N,2)); base[:n]=v[:N]; base+=tail*.75
# key of the backing track, so the closing chime belongs to it
x=v[-3*SR:].mean(1); X=np.abs(np.fft.rfft(x*np.hanning(len(x)))); fr=np.fft.rfftfreq(len(x),1/SR); ch=np.zeros(12)
for q in range(60,86): f0_=f(q); ch[q%12]+=X[(fr>f0_*.99)&(fr<f0_*1.01)].max()
maj=[np.sum(ch[[(r_)%12,(r_+4)%12,(r_+7)%12]]) for r_ in range(12)]; r_=int(np.argmax(maj)); print('chime root',r_)
for i,d in enumerate((0,4,7,12)): put(tail:=np.zeros((N,2)),24.5+i*.05,bell(72+r_+d-(12 if r_>6 else 0),1.4),.05,.2); base+=tail
env=np.abs(base).max(1); print('fx rms',np.sqrt((fx[:N]**2).mean()),'voice rms',np.sqrt((v**2).mean()))
mix=base+fx[:N]*.085; fo=int(.3*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]; mix=np.tanh(mix*.9)/.9; sf.write('m3.wav',mix/np.abs(mix).max()*.89,SR)

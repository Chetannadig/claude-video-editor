import sys
import json
src=open('py/audio2.py').read(); i=src.rindex("b=.392"); j=src.rindex("# --- sfx"); k=src.rindex("for ev in json"); 
PA,PB=src[:i].replace("'DUR=25.0'","'DUR=26.0'"),src[j:k]
exec(PA); exec(PB)
for ev in json.load(open('sfx3.json')): put(fx,ev[0],S[ev[1]](*ev[4]),ev[2],ev[3])
a=open('py/audio.py').read(); exec(a[a.index("# --- room"):a.index("# --- voice")])
import subprocess; subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-vn','-ac','2','-ar','48000','vo3s.wav'],check=True)
v,_=sf.read('vo3s.wav')
# the file stops inside "register": end the voice on the complete "DM us" and carry the backing track to the end
from scipy.signal import resample_poly
I=resample_poly(sf.read('sep/ins.wav')[0],160,147); V=resample_poly(sf.read('sep/voc.wav')[0],160,147)
h=int(.005*SR); lo,hi=int(24.255*SR),int(24.31*SR); en=[(V[q:q+h]**2).mean() for q in range(lo,hi,h//2)]; tc=lo+int(np.argmin(en))*(h//2); print('voice cut',tc/SR,'residual dB',10*np.log10(min(en)+1e-12))
L_=int(2.5*SR); ref=I[tc-L_:tc].mean(1)[::12]; M=I.mean(1)[::12]; m0=len(ref); best=max(range(m0,int(22.4*SR)//12,4),key=lambda q:np.dot(ref,M[q-m0:q])/(np.linalg.norm(M[q-m0:q])+1e-6)); print('music continues from',best*12/SR,'match',np.dot(ref,M[best-m0:best])/np.linalg.norm(ref)/np.linalg.norm(M[best-m0:best]))
u=best*12; base=np.zeros((N,2)); base[:tc]=v[:tc]
xf=int(.012*SR); own=np.zeros((N,2)); e_=int(24.44*SR); own[:e_]=I[:e_]; cont=np.zeros((N,2)); k_=int(24.30*SR); cont[k_:]=I[u+(k_-tc):u+(k_-tc)+N-k_]
fadei=np.interp(np.arange(N)/SR,[24.30,24.43],[0,1])[:,None]; bed=own*np.cos(fadei*np.pi/2)+cont*np.sin(fadei*np.pi/2)
w=np.linspace(0,1,xf)[:,None]; base[tc-xf:tc]=base[tc-xf:tc]*(1-w)+bed[tc-xf:tc]*w; base[tc:]=bed[tc:]
g=np.interp(np.arange(N)/SR,[tc/SR,24.7,25.4,26],[1,2.6,2.6,0])[:,None]; base*=g
# key of the backing track, so the closing chime belongs to it
x=I.mean(1); X=np.abs(np.fft.rfft(x*np.hanning(len(x)))); fr=np.fft.rfftfreq(len(x),1/SR); ch=np.zeros(12)
for q in range(60,86): f0_=f(q); ch[q%12]+=X[(fr>f0_*.99)&(fr<f0_*1.01)].max()
maj=[np.sum(ch[[(r_)%12,(r_+4)%12,(r_+7)%12]]) for r_ in range(12)]; r_=int(np.argmax(maj)); print('chime root',r_)
for i,d in enumerate((0,4,7,12)): put(tail:=np.zeros((N,2)),24.62+i*.05,bell(72+r_+d-(12 if r_>6 else 0),1.4),.05,.2); base+=tail
env=np.abs(base).max(1); print('fx rms',np.sqrt((fx[:N]**2).mean()),'voice rms',np.sqrt((v**2).mean()))
mix=base+fx[:N]*.085; fo=int(.3*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]; mix=np.tanh(mix*.9)/.9; sf.write('m4.wav',mix/np.abs(mix).max()*.89,SR)

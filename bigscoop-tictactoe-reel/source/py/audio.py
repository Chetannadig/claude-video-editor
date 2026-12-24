import numpy as np, soundfile as sf
from scipy.signal import lfilter,butter,sosfilt,fftconvolve
SR=48000; DUR=35.0; N=int(SR*DUR); rng=np.random.default_rng(7)
mus=np.zeros((N+SR*3,2)); fx=np.zeros((N+SR*3,2)); vo=np.zeros((N+SR*3,2))
def put(b,t,x,g=1,p=0):
    i=int(t*SR); 
    if i<0 or i>=len(b): return
    x=x[:len(b)-i]; b[i:i+len(x),0]+=x*g*np.cos((p+1)*np.pi/4)*1.2; b[i:i+len(x),1]+=x*g*np.sin((p+1)*np.pi/4)*1.2
f=lambda m:440*2**((m-69)/12)
def filt(x,fc,k='low',o=2): return sosfilt(butter(o,fc,k,fs=SR,output='sos'),x)
cache={}
def uke(m,d=1.1):
    if m in cache: return cache[m]
    P=SR/f(m); n=int(SR*d); L=int(P); fr=P-L; ex=np.zeros(n); b=filt(rng.uniform(-1,1,L),5200); ex[:L]=b-np.roll(b,L//5)
    a=np.zeros(L+3); a[0]=1; g=.4965; a[L]=-g*(1-fr); a[L+1]=-g; a[L+2]=-g*fr
    y=lfilter([1],a,ex); y=y*np.exp(-np.arange(n)/SR*2.2); y+=.35*np.sin(2*np.pi*f(m)*np.arange(n)/SR)*np.exp(-np.arange(n)/SR*7)
    cache[m]=y/np.abs(y).max(); return cache[m]
def bell(m,d=1.4):
    t=np.arange(int(SR*d))/SR; w=2*np.pi*f(m)*t
    return (np.sin(w)*np.exp(-3.2*t)+.35*np.sin(3.93*w)*np.exp(-9*t)+.12*np.sin(9.2*w)*np.exp(-22*t))*np.minimum(1,t/.002)
def piz(m,d=.5):
    t=np.arange(int(SR*d))/SR; w=2*np.pi*f(m)*t
    return sum(np.sin(k*w)/k**1.5*np.exp(-t*(7+3*k)) for k in range(1,7))*np.minimum(1,t/.003)
def bass(m,d=.55):
    t=np.arange(int(SR*d))/SR; w=2*np.pi*f(m)*t; return (np.sin(w)+.25*np.sin(2*w))*np.exp(-4*t)*np.minimum(1,t/.006)
def kick():
    t=np.arange(int(SR*.22))/SR; return np.sin(2*np.pi*(48*t+38*(1-np.exp(-t*32))/32*2))*np.exp(-t*17)
def snap():
    t=np.arange(int(SR*.14))/SR; n=sosfilt(butter(2,[1500,5200],'band',fs=SR,output='sos'),rng.normal(0,1,len(t))); return n*(np.exp(-t*60)+.6*np.exp(-np.abs(t-.012)*220))
def shak(d=.07):
    t=np.arange(int(SR*d))/SR; return filt(rng.normal(0,1,len(t)),7000,'high')*np.exp(-t*60)*np.minimum(1,t/.008)
B=.6; CH={'C':[60,64,67,72],'G':[59,62,67,71],'Am':[60,64,69,72],'F':[60,65,69,72],'Em':[59,64,67,71],'Dm':[62,65,69,74]}; RT={'C':48,'G':43,'Am':45,'F':41,'Em':40,'Dm':50}
prog=['C','G','Am','F','C','Em','F','G','C','Am','F','G','C','G']
mel=[[(0,76),(1,79),(1.5,76),(2.5,72),(3,74)],[(0,74),(1.5,71),(2,74),(3,79)],[(0,76),(.5,77),(1,76),(2,72),(3,69)],[(0,72),(1,69),(2,72),(2.5,74),(3,76)],
[(0,79),(1,76),(1.5,79),(2.5,84),(3,83)],[(0,79),(1.5,76),(2,79),(3,83)],[(0,81),(.5,79),(1,77),(2,76),(3,77)],[(0,79),(1,74),(2,79),(2.5,81),(3,83)]]
for bar,c in enumerate(prog):
    t0=bar*4*B; full=bar>=1
    if t0>=33.6: 
        break
    for s,(e,ns) in enumerate([(0,'d'),(1,'d'),(1.5,'u'),(2.5,'u'),(3,'d'),(3.5,'u')]):
        if bar==0 and e<1.5 and False: continue
        notes=CH[c] if ns=='d' else CH[c][::-1]
        for i,m in enumerate(notes): put(mus,t0+e*B+i*.011+rng.uniform(0,.004),uke(m),(.17 if ns=='d' else .11)*rng.uniform(.88,1.05),-.3)
    put(mus,t0,bass(RT[c]),.42); put(mus,t0+2*B,bass(RT[c]+(7 if RT[c]<46 else -5)),.32); put(mus,t0+3.5*B,bass(RT[c]),.2)
    if full:
        for q in (0,2): put(mus,t0+q*B,kick(),.5)
        for q in (1,3): put(mus,t0+q*B,snap(),.10,.15)
        for q in range(8): put(mus,t0+q*B/2,shak(),.035 if q%2 else .02,.45)
    for q,m in mel[bar%8]:
        put(mus,t0+q*B,bell(m+12),.06,.35)
        if full: put(mus,t0+q*B,piz(m),.13,.1)
te=33.6
for i,m in enumerate([48,60,64,67,72,76,79,84]): put(mus,te+i*.035,uke(m,1.8) if m>50 else bass(48,1.4),.24 if m>50 else .5,-.2)
for i,m in enumerate([84,88,91,96]): put(mus,te+i*.07,bell(m),.09,.3)
put(mus,te,kick(),.5)
# --- sfx
def pop(f0=420,f1=1100,d=.09):
    t=np.arange(int(SR*d))/SR; fr=f0+(f1-f0)*(t/d)**.6; return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*np.minimum(1,t/d))**.7
def thock(p=1):
    t=np.arange(int(SR*.16))/SR; return (np.sin(2*np.pi*190*p*t)*np.exp(-t*38)+.5*np.sin(2*np.pi*430*p*t)*np.exp(-t*70)+.35*filt(rng.normal(0,1,len(t)),2600)*np.exp(-t*120))
def whoosh(d=.5,lo=400,hi=3800):
    n=int(SR*d); x=rng.normal(0,1,n); y=np.zeros(n); u=np.linspace(0,1,n); H=512; ph=0
    X=np.fft.rfft(x); parts=[]; bands=np.geomspace(lo,hi,9)
    for k in range(8):
        b=sosfilt(butter(2,[bands[k],bands[k+1]],'band',fs=SR,output='sos'),x); y+=b*np.exp(-((u-(.2+.6*k/7))/.17)**2)
    return y/np.abs(y).max()*np.sin(np.pi*u)**.8
def spark(k=5,base=96):
    y=np.zeros(int(SR*1.3)); 
    for i in range(k):
        b=bell(base+[0,4,7,12,16,19,24][i],.8); j=int(i*.055*SR); y[j:j+len(b)]+=b[:len(y)-j]*.6
    return y
def scrape(d=.35):
    n=int(SR*d); u=np.linspace(0,1,n); return sosfilt(butter(2,[900,3200],'band',fs=SR,output='sos'),rng.normal(0,1,n))*np.sin(np.pi*u)*(.6+.4*np.sin(2*np.pi*23*u*d*2))
S=dict(pop=pop,thock=thock,whoosh=whoosh,spark=spark,scrape=scrape)
import json
for e in json.load(open('sfx.json')):
    x=S[e[1]](*e[4]) if len(e)>4 else S[e[1]](); put(fx,e[0],x,e[2],e[3] if len(e)>3 else 0)
# --- room
ir=rng.normal(0,1,(int(SR*.9),2))*np.exp(-np.arange(int(SR*.9))/SR*6.5)[:,None]; ir=np.stack([filt(ir[:,k],5000) for k in (0,1)],1); ir/=np.sqrt((ir**2).sum(0))
rev=lambda b,g:b+g*np.stack([fftconvolve(b[:,k],ir[:,k])[:len(b)] for k in (0,1)],1)
mus=rev(mus,.22); fx=rev(fx,.18)
# --- voice
v,sr=sf.read('vo.wav'); v=v if v.ndim==1 else v.mean(1); assert sr==SR
for a,b,t in json.load(open('vo.json')):
    s=v[int(a*SR):int(b*SR)].copy(); k=int(.012*SR); s[:k]*=np.linspace(0,1,k); s[-k:]*=np.linspace(1,0,k); put(vo,t,s,1)
d,_=sf.read('vo2/date20_1.wav'); put(vo,28.2,d,.95)
env=np.abs(vo).max(1); env=sosfilt(butter(1,5,fs=SR,output='sos'),env); env=np.maximum.reduce([np.roll(env,-int(.1*SR)),env,np.roll(env,int(.15*SR))]); duck=1-.5*np.clip(env/.06,0,1); duck=sosfilt(butter(1,4,fs=SR,output='sos'),duck-1)+1
mus/=np.abs(mus).max(); 
for n,b in (('mus',mus),('fx',fx),('vo',vo)): print(n,'rms',20*np.log10(np.sqrt((b[:N]**2).mean())+1e-9),'pk',np.abs(b).max())
mix=vo*1.0+mus*.42*duck[:,None]+fx*.23
mix=mix[:N]; fo=int(.5*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]
mix=np.tanh(mix*.9)/.9; sf.write('mix.wav',mix/np.abs(mix).max()*.89,SR)
nv=(mus*.6+fx*.26)[:N]; nv[-fo:]*=np.linspace(1,0,fo)[:,None]; sf.write('mix_novo.wav',nv/np.abs(nv).max()*.8,SR)

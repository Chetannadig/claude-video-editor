# music (composed here, 113 BPM) + sound effects + voice -> mix.wav ; argv: voice-key for the 399 line, out file
import numpy as np,soundfile as sf,json,sys
from scipy.signal import lfilter,butter,sosfilt,fftconvolve
J=json.load(open('sfx.json')); S=J['S']; V=J['V']; K399,OUT=sys.argv[1:3]
SR=48000; DUR=S['end']; N=int(SR*DUR); rng=np.random.default_rng(7); B=.53
mk=lambda:np.zeros((N+SR*3,2)); mus,fx,vo=mk(),mk(),mk()
def put(b,t,x,g=1,p=0):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    if i>=len(b): return
    x=x[:len(b)-i]; b[i:i+len(x),0]+=x*g*np.cos((p+1)*np.pi/4)*1.3; b[i:i+len(x),1]+=x*g*np.sin((p+1)*np.pi/4)*1.3
f=lambda m:440*2**((m-69)/12); tt=lambda d:np.arange(int(SR*d))/SR
def filt(x,fc,k='low',o=2): return sosfilt(butter(o,fc,k,fs=SR,output='sos'),x)
nz=lambda d:rng.normal(0,1,int(SR*d))
def norm(x): return x/np.abs(x).max()
# instruments
def ep(m,d=.9):  # soft electric piano
    t=tt(d); w=2*np.pi*f(m)*t; return np.sin(w+1.6*np.exp(-t*5)*np.sin(w))*np.exp(-t*3.2)*np.minimum(1,t/.004)+.25*np.sin(4*w)*np.exp(-t*14)
def bell(m,d=1.3):
    t=tt(d); w=2*np.pi*f(m)*t; return (np.sin(w)*np.exp(-3.4*t)+.35*np.sin(3.93*w)*np.exp(-9*t)+.12*np.sin(9.2*w)*np.exp(-22*t))*np.minimum(1,t/.002)
def bass(m,d=.32):
    t=tt(d); w=2*np.pi*f(m)*t; x=sum(np.sin(k*w)/k*np.exp(-t*(3+5*k)) for k in range(1,7)); return np.tanh(1.5*x)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.03)
def pluck(m,d=.7):
    P=SR/f(m); L=int(P); n=int(SR*d); ex=np.zeros(n); ex[:L]=filt(rng.uniform(-1,1,L),4800); a=np.zeros(L+2); a[0]=1; fr=P-L; a[L]=-.495*(1-fr)-.0; a[L+1]=-.495*(1+fr)*1.0
    y=lfilter([1],a,ex)*np.exp(-tt(d)*3); return norm(y)
def kick(): t=tt(.26); return np.sin(2*np.pi*(46*t+110*(1-np.exp(-t*34))/34))*np.exp(-t*13)+.25*filt(nz(.26),3000)*np.exp(-t*190)
def clap(): t=tt(.22); n=sosfilt(butter(2,[1100,4800],'band',fs=SR,output='sos'),nz(.22)); return n*(np.exp(-t*26)*.5+sum(np.exp(-np.abs(t-k)*260) for k in(.0,.011,.023)))
def hat(d=.05): t=tt(d); return filt(nz(d),8000,'high')*np.exp(-t*80)
KK,CP=kick(),clap()
ch=dict(F=[65,69,72,76],G=[67,71,74,77],Em=[64,67,71,74],Am=[64,67,69,72],Dm=[62,65,69,72],C=[64,67,72,76]); rt=dict(F=41,G=43,Em=40,Am=45,Dm=38,C=36)
prog=['F','G','Em','Am','F','G','C','C','Dm','G','Em','Am','F','G','C','Am','F','G','C']
start=5  # beats: the hook has only a pulse, the groove lands with the logo
for q in range(0,5): put(mus,q*B,KK,.55); put(mus,q*B+B/2,hat(),.05)
for i in range(16): put(mus,(1+i*.25)*B,filt(nz(.06),900+i*420,'high')*np.exp(-tt(.06)*60),.02+.006*i)
bar=0; q0=start
while q0<66:
    c=prog[bar%len(prog)]; R=rt[c]; last=q0>=62
    for e in range(4):
        b=q0+e
        if b>=65: break
        put(mus,b*B,KK,.62)
        if e%2: put(mus,b*B,CP,.24,.08)
        for h,g in((0,.03),(.5,.07),(.75,.035)): put(mus,(b+h+(.03 if h==.75 else 0))*B,hat(.09 if h==.5 else .05),g,.35)
    for o,m,g in((0,0,.5),(.75,0,.34),(1.5,12,.34),(2,0,.46),(2.75,7,.34),(3.5,10 if c in('Em','Am','Dm') else 12,.3)):
        if q0+o<65: put(mus,(q0+o)*B,bass(R+m),g)
    for o in(.5,1.5,2.25,3.5):
        if q0+o<65:
            for k,m in enumerate(ch[c]): put(mus,(q0+o)*B+k*.004,ep(m),.085,-.25+.17*k)
    arp=ch[c]+ch[c][1:3]
    for k in range(8):
        if q0+k/2<65: put(mus,(q0+k/2)*B,pluck(arp[[0,2,1,3,2,4,3,5][k]%len(arp)]+12),.085,.45 if k%2 else -.45)
    if bar%2==0:
        for o,m in((0,ch[c][2]+12),(.75,ch[c][3]+12),(1.5,ch[c][1]+12)): put(mus,(q0+o)*B,bell(m),.045,.2)
    q0+=4; bar+=1
for i,m in enumerate([48,55,60,64,67,72,76,84]): put(mus,63.5*B+i*.03,ep(m,1.6),.14,-.3+.08*i)
# effects
def whoosh(d=.55):
    x=nz(d); u=np.linspace(0,1,len(x)); y=np.zeros(len(x)); bd=np.geomspace(260,4200,9)
    for k in range(8): y+=sosfilt(butter(2,[bd[k],bd[k+1]],'band',fs=SR,output='sos'),x)*np.exp(-((u-(.15+.65*k/7))/.17)**2)
    return norm(y)*np.sin(np.pi*u)**.8
def splat():  # wet glop
    y=np.zeros(int(SR*.6));
    for i in range(16):
        a=rng.uniform(0,.35); d=rng.uniform(.03,.09); t=tt(d); f0=rng.uniform(180,620); b=np.sin(2*np.pi*(f0*t+f0*2.2*t*t/d/2))*np.sin(np.pi*t/d)**1.5; j=int(a*SR); y[j:j+len(b)]+=b*rng.uniform(.3,1)*(1-a)
    return norm(y+.35*np.pad(filt(nz(.25),1400)*np.exp(-tt(.25)*16),(0,len(y)-int(SR*.25))))
def thud(): t=tt(.2); return norm(np.sin(2*np.pi*(95*t+30*(1-np.exp(-t*50))/50*3))*np.exp(-t*24)+.5*filt(nz(.2),1500)*np.exp(-t*70))
def crunch():
    y=np.zeros(int(SR*.34))
    for i in range(46):
        j=int(rng.beta(1.3,2.6)*.30*SR); d=rng.uniform(.002,.010); b=filt(nz(d),rng.uniform(1200,2600),'high')*np.exp(-tt(d)*rng.uniform(200,600)); y[j:j+len(b)]+=b[:len(y)-j]*rng.uniform(.3,1)
    return norm(y+.25*filt(y,700)*3)
def clink(): t=tt(.7); return norm(sum(a*np.sin(2*np.pi*h*t)*np.exp(-t*k) for h,a,k in((2637,1,9),(4120,.7,13),(6210,.5,18),(7910,.3,26)))+.2*filt(nz(.7),5000,'high')*np.exp(-t*200))
def ice():
    y=np.zeros(int(SR*.5))
    for i in range(5):
        t=tt(.14); h=rng.uniform(2300,5200); b=(np.sin(2*np.pi*h*t)+.5*np.sin(2*np.pi*h*1.53*t))*np.exp(-t*48); j=int(rng.uniform(0,.2)*SR); y[j:j+len(b)]+=b*rng.uniform(.4,1)
    return norm(y)
def slam(): t=tt(.5); return norm(np.sin(2*np.pi*(44*t+90*(1-np.exp(-t*26))/26))*np.exp(-t*8)+.5*filt(nz(.5),2400)*np.exp(-t*32))
def ding(): x=bell(91,1.1); y=bell(96,1.0); j=int(.07*SR); x[j:j+len(y)]+=.7*y[:len(x)-j]; return norm(x)
def spark():
    y=np.zeros(int(SR*1.3))
    for i in range(6): b=bell(88+[0,4,7,12,16,19][i],.8); j=int(i*.05*SR); y[j:j+len(b)]+=b[:len(y)-j]*.6
    return norm(y)
def pop(d=.09): t=tt(d); return np.sin(2*np.pi*np.cumsum(420+800*(t/d)**.6)/SR)*np.sin(np.pi*t/d)**.7
def sizzle(d=2.5):
    x=filt(nz(d),3200,'high')*.18; n=len(x)
    for i in range(420): j=rng.integers(0,n-400); x[j:j+300]+=filt(nz(300/SR),2500,'high')[:300]*np.exp(-np.arange(300)/rng.uniform(20,90))*rng.uniform(.2,1)
    u=np.linspace(0,1,n); return norm(x)*np.minimum(1,u*8)*np.minimum(1,(1-u)*5)
def fizz(d=1.3):
    x=filt(nz(d),5200,'high')*.3; n=len(x)
    for i in range(120): dd=rng.uniform(.008,.02); t=tt(dd); b=np.sin(2*np.pi*rng.uniform(1800,4600)*t)*np.sin(np.pi*t/dd); j=rng.integers(0,n-len(b)); x[j:j+len(b)]+=b*rng.uniform(.1,.5)
    return norm(x)*np.exp(-np.linspace(0,1,n)*2.6)
def stretch(d=1.1):
    t=tt(d); ph=2*np.pi*np.cumsum(170+150*t/d+14*np.sin(2*np.pi*9*t))/SR; return filt(np.sin(ph)*(.5+.5*np.sin(2*np.pi*31*t))+.2*nz(d),1300)*np.sin(np.pi*t/d)*.9
G=dict(whoosh=.40,splat=.42,thud=.62,crunch=.62,clink=.26,ice=.24,slam=.62,ding=.16,spark=.16,pop=.26,sizzle=.16,fizz=.22,stretch=.14)
for t,n,g,p in J['SFX']: put(fx,t,globals()[n](),g*G[n],p)
# room
ir=rng.normal(0,1,(int(SR*.8),2))*np.exp(-np.arange(int(SR*.8))/SR*7)[:,None]; ir=np.stack([filt(ir[:,k],5200) for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
rev=lambda b,g:b+g*np.stack([fftconvolve(b[:,k],ir[:,k])[:len(b)] for k in(0,1)],1)
mus,fx=rev(mus,.16),rev(fx,.14)
# voice: presence lift + gentle compression
for k,t in V.items():
    x,_=sf.read(f"vo/A/{K399 if k=='o399' else k}.wav"); x=x+.35*filt(x,2800,'high',1); e=np.sqrt(filt(x*x,12,'low',1).clip(1e-9)); x=x*np.clip(.14/e.clip(.02),.6,2.2)**.45
    put(vo,t-(.03 if K399=='o399b' and k=='o399' else 0),x,1)
vo=rev(vo,.035); vo*=.9/np.abs(vo).max()
env=np.abs(vo).max(1); env=filt(env,6,'low',1); a,b=int(.10*SR),int(.18*SR); env=np.maximum.reduce([np.roll(env,-a),env,np.roll(env,b)]); duck=filt(1-.58*np.clip(env/.07,0,1)-1,5,'low',1)+1
mus/=np.abs(mus).max(); mix=vo*1.0+mus*.50*duck[:,None]+fx*.62*(.55+.45*duck[:,None]); mix=mix[:N]; fo=int(.35*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]
mix=np.tanh(mix*1.05); sf.write(OUT,mix/np.abs(mix).max()*.89,SR)
sel=env[:N]>.03; r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); print('while speaking: voice',round(r(vo[:N][sel]),1),'music',round(r((mus*.5*duck[:,None])[:N][sel]),1),'fx',round(r((fx*.62)[:N][sel]),1))

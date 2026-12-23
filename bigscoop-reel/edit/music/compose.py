import numpy as np, mido, random, subprocess, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR=48000; B=.6; N=int(30*SR); rng=np.random.default_rng(4); random.seed(4)
def t2(b): return b*B
# ---------- harmony: section and chord changes sit on the picture cuts ----------
C=[(0,4,'D',38,[57,61,64,66]),(4,5,'A',33,[57,59,62,64]),
(5,9,'D',38,[57,61,64,66]),(9,13,'Bm',35,[57,61,62,66]),(13,14,'A',33,[57,59,62,64]),
(14,18,'G',31,[57,59,62,66]),(18,20,'Em',40,[55,59,62,66]),(20,22,'A',33,[55,59,61,66]),
(22,25,'Bm',35,[57,61,62,66]),(25,28,'G',31,[57,59,62,66]),
(28,30,'D',38,[57,61,64,66]),(30,32,'F#m',42,[57,61,64,68]),(32,34,'G',43,[59,62,66,69]),(34,36,'A',33,[57,61,64,71]),(36,38,'Bm',35,[57,62,66,69]),(38,39,'A',33,[57,59,62,64]),
(39,41,'G',31,[59,62,66,69]),(41,43,'A',33,[57,61,64,71]),(43,44,'A',33,[57,59,62,64]),(44,50,'D',38,[57,62,64,66])]
stops=[(4,5),(13,14),(38,39),(43,44)]   # one-beat breaths before the big wipes
grid=[(5,13),(14,28),(28,38),(39,43)]   # drums restart with each picture section
# ---------- sampled instruments ----------
stems={}
def note(st,ch,p,b,d,v,h=.006):
    stems.setdefault(st,[]).append((max(0,b+random.uniform(-h,h)),d,ch,p,int(np.clip(v+random.uniform(-6,6),1,127))))
for a,b,_,bs,c in C:
    last=a>=44
    if last:
        for k,p in enumerate([50]+c+[69,74]): note('keys',0,p,a+k*.03,5.5,66,0)
        continue
    x=a
    if a<4: 
        for p in c: note('keys',0,p,0,3.6,44)
        continue
    while x<b-.01:                       # lazy off-beat e-piano comping
        for p in c: note('keys',0,p,x,.85,64)
        if x+1.5<b:
            for p in c: note('keys',0,p,x+1.5,.4,52)
        x+=2
for a,b,_,bs,c in C:                     # nylon guitar sixteenth/eighth picking
    if a<5 or a>=44: continue
    pat=[0,2,1,3,2,1,3,2]; k=0; x=a
    while x<b-.01: note('gtr',1,c[pat[k%8]]+12,x,.45,60 if k%2==0 else 46); x+=.5; k+=1
hook=[(0,78,.75),(.75,81,.25),(1,83,.5),(1.5,81,.5),(2.5,78,.5),(3,76,1)]
hook2=[(0,74,.75),(.75,78,.25),(1,81,.5),(1.5,78,.5),(2.5,76,.5),(3,74,1)]
def mel(b,h,v=74):
    for o,p,d in h: note('mar',2,p,b+o,d,v); note('kal',3,p,b+o,d,v-16)
mel(5,hook); mel(9,hook2); mel(14,[(0,83,.75),(.75,81,.25),(1,78,.5),(1.5,81,.5),(2.5,83,.5),(3,86,.8)]); mel(18,[(0,83,.75),(.75,79,.25),(1,78,.5),(1.5,76,.5),(2,81,.5),(2.5,79,.5),(3,76,.5),(3.5,73,.5)])
mel(22,[(0,74,1),(1.5,78,.5),(2,81,1),(3,83,.75),(3.75,81,.25),(4,78,.5),(5,74,1)],66)
for i,(b,p) in enumerate([(28,(78,81)),(30,(80,85)),(32,(83,86)),(34,(81,85)),(36,(83,90))]):   # one phrase per dish card
    for o,q,d in [(0,p[1],.5),(.5,p[0],.25),(.75,p[1],.25),(1.25,p[0],.5)]: note('mar',2,q,b+o,d,80); note('kal',3,q,b+o,d,62)
mel(39,[(0,83,.5),(.5,81,.5),(1,78,.5),(1.5,81,.5),(2,85,.5),(2.5,83,.5),(3,81,.75)],78)
# picture details: falling pearls, ticks, reveals
pen=[93,90,88,86,83,81,78,76,74]
for i in range(16): note('kal',3,pen[min(8,int(i*.55))]+random.choice([0,0,-12]),.05+i*.125+random.uniform(0,.05),.3,70-i*1.5,.02)
for b,ps in {1:(74,78,81,85),9:(81,86,90),14:(78,83,86),18:(79,83,90),28:(81,85,90),39:(83,86,90)}.items():
    for k,p in enumerate(ps): note('vib',4,p,b+k*.06,2.2,58,0)
for b,p in {6:86,7:90,8:93,24:86,24.5:90,25:93,42:90}.items(): note('vib',4,p,b,1,62,0)
for i in range(12): note('kal',3,pen[::-1][i%9]+(12 if i>8 else 0),44.6+i*.2,.4,58,.03)
for k,p in enumerate([74,78,81,85,88,93]): note('vib',4,p,44+k*.25,5,64,0); note('mar',2,p,44+k*.25,1,56,0)
for k,p in enumerate([81,86,90]): note('vib',4,p,47+k*.12,3,50,0)
prog={'keys':(0,4),'gtr':(1,24),'mar':(2,12),'kal':(3,108),'vib':(4,11)}; stem={}
procs=[]
for s,ev in stems.items():
    m=mido.MidiFile(ticks_per_beat=960); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=600000)); ch,pg=prog[s]; tr.append(mido.Message('program_change',channel=ch,program=pg))
    q=[]
    for b,d,c_,p,v in ev: q+=[(b,1,mido.Message('note_on',channel=c_,note=p,velocity=v)),(b+d,0,mido.Message('note_off',channel=c_,note=p))]
    t=0
    for b,_,e in sorted(q,key=lambda z:(z[0],z[1])): k=round(b*960); tr.append(e.copy(time=k-t)); t=k
    m.save(s+'.mid'); procs.append(subprocess.Popen(['fluidsynth','-ni','-g','0.8','-r',str(SR),'-R','0','-C','0','-F',s+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',s+'.mid'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL))
for p in procs: p.wait()
def fit(x): 
    o=np.zeros((N,2)); n=min(N,len(x)); o[:n]=x[:n]; return o
for s in stems: x,_=sf.read(s+'.wav'); stem[s]=fit(x)
# ---------- synthesised rhythm, bass, pads and transitions ----------
def filt(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x,axis=0)
    if hi: x=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x,axis=0)
    return x
def add(buf,x,b,g=1,pan=0):
    i=int(b*B*SR) if b>=0 else 0
    if x.ndim==1: x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.414
    n=min(len(x),N-i); 
    if n>0: buf[i:i+n]+=x[:n]*g
T=lambda d: np.arange(int(d*SR))/SR
t=T(.32); kick=np.tanh(1.6*np.sin(2*np.pi*(46*t+ (150-46)*.028*(1-np.exp(-t/.028))))*np.exp(-t/.11))
t=T(.22); clap=filt(rng.normal(0,1,len(t)),900,6500)*(sum(np.exp(-np.clip(t-o,0,9)/.006)*(t>=o) for o in(0,.011,.022))*.5+np.exp(-t/.05)*(t>.022)*.7)
snap=filt(rng.normal(0,1,len(t)),1800,4200)*np.exp(-t/.018)
t=T(.06); hat=filt(rng.normal(0,1,len(t)),7500)*np.exp(-t/.012); t=T(.09); shk=filt(rng.normal(0,1,len(t)),5000,11000)*np.minimum(t/.018,1)*np.exp(-t/.025)
dr=np.zeros((N,2)); kk=[]
for a,b in grid:
    n=0
    while a+n<b:
        x=a+n
        if n%2==0: add(dr,kick,x,.62); kk.append(x)
        else: add(dr,clap,x,.17,.1); add(dr,snap,x,.13,-.15)
        if n%4==2 and x+.5<b: add(dr,kick,x+.5+.25,.36); kk.append(x+.75)
        for k in range(4):
            if x+k*.25<b: add(dr,shk,x+k*.25+(.03 if k%2 else 0),[.1,.055,.12,.055][k],.35)
        add(dr,hat,x+.5,.13,-.3); n+=1
for a,b in stops[1:]:                     # little fill in each breath
    for k,g in enumerate([.10,.13,.17]): add(dr,snap,a+.25+k*.25,g,(-.3,.3,0)[k])
bass=np.zeros((N,2))
def bn(p,b,d,g):
    t=T(d*B); f=440*2**((p-69)/12); e=np.minimum(t/.006,1)*np.minimum((t[-1]-t)/.03,1)*(.55+.45*np.exp(-t/.25)); add(bass,np.tanh(1.8*(np.sin(2*np.pi*f*t)+.28*np.sin(4*np.pi*f*t)))*e,b,g)
for a,b,_,bs,c in C:
    p=bs if bs>=33 else bs+12
    if a>=44:
        t=T(3.6); f=440*2**((38-69)/12); add(bass,np.tanh(1.8*(np.sin(2*np.pi*f*t)+.28*np.sin(4*np.pi*f*t)))*np.minimum(t/.006,1)*np.exp(-t/.95),44,.34); continue
    if a<5: continue
    if b-a==1: bn(p,a,.45,.30); continue
    x=a
    while x<b-.01:
        bn(p,x,.7,.34)
        if x+.75<b: bn(p,x+.75,.2,.22)
        if x+1.5<b: bn(p+(7 if p<40 else 12) ,x+1.5,.4,.26)
        x+=2
pad=np.zeros((N,2))
for a,b,_,bs,c in C:
    d=(b-a)*B+(.35 if a<44 else 0); t=T(d); e=np.minimum(t/.12,1)*np.minimum((d-t)/.35,1)
    for p in c:
        f=440*2**((p-69)/12)
        for ch,dt in((0,-.0025),(1,.0025)):
            w=sum(np.sin(2*np.pi*f*(1+dt)*k*t+k+ch)/k**1.6 for k in range(1,6)); z=np.zeros((len(t),2)); z[:,ch]=w*e; add(pad,z,a,.03)
env=np.ones(N)                             # gentle pump from the kick
for x in kk:
    i=int(x*B*SR); n=int(.26*SR); u=np.arange(n)/n; m=min(n,N-i); env[i:i+m]=np.minimum(env[i:i+m],(1-.42*(1-u)**2)[:m])
fx=np.zeros((N,2))
def swell(b,d,g,lo,hi,pan0=0,pan1=0,tail=.18):  # noise that opens up into a cut, then falls away
    n=int(d*SR); m=int(tail*SR); x=rng.normal(0,1,n+m); L=len(x); u=np.arange(L)/n; out=np.zeros(L); w=2048; h=np.hanning(w)
    for i in range(0,L-w,w//2):
        q=min(1,(i+w/2)/n); fc=lo*(hi/lo)**q; F=np.fft.rfft(x[i:i+w]*h); fr=np.fft.rfftfreq(w,1/SR); out[i:i+w]+=np.fft.irfft(F*np.exp(-(np.log2(np.maximum(fr,20)/fc))**2/.5),w)
    e=np.where(u<1,u**2.4,np.exp(-(u-1)*n/SR/.05)); out*=e/ (np.abs(out).max()+1e-9); p=pan0+(pan1-pan0)*np.clip(u,0,1); st=np.stack([out*np.cos((p+1)*np.pi/4),out*np.sin((p+1)*np.pi/4)],1); add(fx,st,b-d/B,g)
for b in(5,22,39): swell(b,.95,.15,400,5200)
for b in(14,18,28,44): swell(b,.6,.12,1500,8500,-.7,.7)
for i,b in enumerate((30,32,34,36)): swell(b-.05,.24,.10,900,3600,*((.1,-.8) if i%2==0 else (-.1,.8)),tail=.1)
t=T(.9); boom=np.sin(2*np.pi*(40*t+30*.05*(1-np.exp(-t/.05))))*np.exp(-t/.26)
for b,g in{5:.30,14:.2,22:.32,28:.24,39:.24,44:.34}.items(): add(fx,boom,b,g)
t=T(2.2); cym=filt(rng.normal(0,1,(len(t),2)),4200,13000)*(np.exp(-t/.55)*np.minimum(t/.004,1))[:,None]
for b,g in{5:.045,22:.035,28:.045,39:.045,44:.05}.items(): add(fx,cym,b,g)
# ---------- space and mix ----------
ir_t=T(1.7); ir=filt(rng.normal(0,1,(len(ir_t),2))*np.exp(-ir_t/.34)[:,None],250,6500); ir/=np.sqrt((ir**2).sum(0)); 
def rv(x): return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
def norm(x,g): return x/(np.sqrt((x**2).mean())+1e-9)*g
def pan(x,p): return x*np.array([np.cos((p+1)*np.pi/4),np.sin((p+1)*np.pi/4)])*1.414
ke=norm(filt(stem['keys'],140,6500),.036)*env[:,None]; gt=pan(norm(filt(stem['gtr'],180,9000),.022),.3); ma=pan(norm(stem['mar'],.036),-.12); ka=pan(norm(filt(stem['kal'],250),.017),.2); vi=pan(norm(filt(stem['vib'],300),.021),-.25)
pd=norm(filt(pad,170,3200),.020)*env[:,None]; 
intro=np.interp(np.arange(N)/SR,[0,3,3.01,30],[1.0,1.0,1,1])
wet=rv(ke*.25+gt*.35+ma*.4+ka*.7+vi*.8+pd*.4+dr*.05+fx*.25)
mix=ke+gt+ma+ka+vi+pd+dr*.62+bass*.40*env[:,None]+fx*.8+wet*.55
mix=filt(mix,28); mix[:int(.004*SR)]*=np.linspace(0,1,int(.004*SR))[:,None]
f=int(1.0*SR); mix[-f:]*=(np.cos(np.linspace(0,np.pi,f))*.5+.5)[:,None]
sf.write('raw.wav',mix/abs(mix).max()*.7,SR,subtype='FLOAT')
for n,x in dict(keys=ke,gtr=gt,mar=ma,kal=ka,vib=vi,pad=pd,drums=dr*.62,bass=bass*.4,fx=fx*.8,wet=wet*.55).items(): print(n,round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1),end=' | ')

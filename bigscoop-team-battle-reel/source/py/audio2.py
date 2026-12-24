import json,sys
src=open('py/audio.py').read(); a=src.index("B=.6; CH="); b=src.index("# --- sfx"); c=src.index("S=dict(pop"); d=src.index("# --- room"); e=src.index("# --- voice")
exec(src[:a].replace('DUR=35.0','DUR=25.0')); exec(src[b:c])
T=lambda d:np.arange(int(SR*d))/SR
def pizz(m,g,t,p=0): put(mus,t,piz(m,.45),g,p)
def clar(m,d):  # soft reed
    t=T(d); w=2*np.pi*f(m)*t+.05*np.sin(2*np.pi*5*t)*np.minimum(1,t/.2); return (np.sin(w)+.45*np.sin(3*w)+.18*np.sin(5*w))*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)
def whis(m,d,m0=None):
    t=T(d); fr=f(m)*(1+.012*np.sin(2*np.pi*5.5*t)*np.minimum(1,t/.25)); 
    if m0: fr=fr*(f(m0)/f(m))**np.exp(-t*22)
    return (np.sin(2*np.pi*np.cumsum(fr)/SR)+.04*filt(rng.normal(0,1,len(t)),3000,'high'))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08)
def brush(): t=T(.16); return filt(rng.normal(0,1,len(t)),3500,'high')*np.exp(-t*22)*np.minimum(1,t/.01)
def ep(m,d=1.2): t=T(d); w=2*np.pi*f(m)*t; return np.sin(w+1.3*np.exp(-t*5)*np.sin(w))*np.exp(-t*2.6)*np.minimum(1,t/.004)
def tom(p=90,d=.5): t=T(d); return np.sin(2*np.pi*(p*t+p*.5*(1-np.exp(-t*18))/18))*np.exp(-t*8)
b=.392  # 153 swing: 12 beats = 4.7s
sw=lambda q:(int(q)+(.64 if q%1 else 0))
# 1 diva: strutting swing in C, clarinet + bells
for bar,(rt,ch) in enumerate([(48,[64,67,71]),(45,[64,67,72]),(43,[65,69,71])]):
    t0=bar*4*b
    for q in range(4): put(mus,t0+q*b,bass(rt+[0,4,7,9][q] if bar!=1 else rt+[0,3,7,5][q],.36),.42)
    for q in (1,3):
        put(mus,t0+q*b,snap(),.16,.2)
        for m in ch: put(mus,t0+q*b,uke(m,.5) if False else piz(m,.25),.10,-.3)
    for q in (0,1,1.5,2,3,3.5): put(mus,t0+sw(q)*b,brush(),.045,.4)
for q,m,dd in [(0,79,.3),(.5,80,.15),(1,81,.5),(2.5,79,.15),(3,76,.5),(4,72,.3),(4.5,76,.15),(5,79,.7),(7,84,.4),(8,83,.3),(8.5,81,.15),(9,79,.3),(9.5,77,.15),(10,74,.6)]: put(mus,sw(q)*b,clar(m,dd),.085,.15); put(mus,sw(q)*b,bell(m+12),.025,.5)
# 2 noir: walking minor bass, lonely muted phrase, cuts dead at the lights
for i,m in enumerate([45,48,51,52,45,43,41,40]): 
    t=4.95+i*b*.95
    if t<7.9: put(mus,t,bass(m,.6),.55); 
    if i%2 and t<7.9: put(mus,t,snap(),.12,.3)
for t,m,dd in ((5.05,69,.7),(5.8,72,.3),(6.15,75,.9),(7.1,74,.6)): put(mus,t,clar(m-12,dd),.10,-.2)
for t,m in ((8.0,60),(8.25,None),(8.45,64),(8.7,60),(8.95,55),(9.15,48)): 
    if m: pizz(m,.3,t)
# 3 stand-off: whistle, low drone toms
for t,m,dd,m0 in ((9.45,81,.14,None),(9.6,86,.14,None),(9.75,81,.14,None),(9.9,86,.14,None),(10.05,81,.75,79),(10.95,77,.35,None),(11.3,79,.35,None),(11.7,74,.9,76)): put(mus,t,whis(m,dd,m0),.13,.1)
for t in (9.4,10.02,10.42,10.85,11.6,12.3,12.6): put(mus,t,tom(70),.5)
for i in range(4): put(mus,9.45+i*.85,uke(50,1.4),.2,-.4); put(mus,9.45+i*.85+.05,uke(57,1.4),.16,-.4)
# match: scampering chase, stops at block
k=.17
for i in range(11):
    t=12.92+i*k
    if t>14.62: break
    pizz([57,64,60,64,57,65,62,65,59,67,64][i],.34,t,-.2+.04*i); put(mus,t,shak(),.06,.4)
    if i%2==0: put(mus,t,bass([45,45,50,50,43,43][i//2],.25),.4)
for i in range(16): put(mus,13.75+i*.055,tom(150,.1),.05+.012*i)
for i,m in enumerate((65,62,59,56)): put(mus,14.75+i*.13,clar(m,.14 if i<3 else .4),.13)
# umpire tension: clock + low tremolo
for i in range(7): put(mus,15.45+i*.2,piz(84 if i%2 else 79,.12),.12,.3); put(mus,15.45+i*.2,bass(40+(i//2),.2),.35)
for i,m in enumerate((60,64,67,72,76)): put(mus,16.87+i*.05,ep(m),.2); put(mus,16.87+i*.05,bell(m+12),.07,.3)
for t,m in ((17.35,71),(17.55,72),(17.85,67),(18.1,65)): pizz(m,.3,t); pizz(m-12,.25,t)
# 4+5 cafe bossa: warm EP, resolves
q=.29; t0=18.4
for bar,(rt,ch) in enumerate([(41,[57,64,67,72]),(43,[59,65,69,74]),(48,[59,64,67,74]),(45,[60,64,67,71]),(41,[57,64,67,72])]):
    tb=t0+bar*4*q
    if tb>24.0: break
    put(mus,tb,bass(rt,.6),.5); put(mus,tb+1.5*q,bass(rt+7,.3),.32); put(mus,tb+2*q,bass(rt+7,.6),.42); put(mus,tb+3.5*q,bass(rt,.25),.3)
    for h in (0,1.5,2.5,3.5) if bar%2 else (0,1,2.5):
        for m in ch: put(mus,tb+h*q,ep(m,.8),.075,-.25)
    for h in range(8): put(mus,tb+h*q/2,shak(),.05 if h%2==0 else .03,.45)
    for h in (0,1.5,3): put(mus,tb+h*q,thock(2.2),.07,.35)
for h,m in [(0,76),(1,79),(1.5,81),(3,79),(4,77),(5.5,79),(7,83),(8,79),(9.5,76),(10,79),(12,84),(13.5,83),(14,79),(16,81),(17,79),(17.5,76)]: put(mus,t0+h*q,bell(m,1.2),.075,.3); put(mus,t0+h*q,clar(m-12,.24),.05)
for i,m in enumerate((48,55,64,71,74,79)): put(mus,24.25+i*.03,ep(m,1.4),.18); 
put(mus,24.25,bass(36,1),.5)
# --- sfx
def slap(): return thock(1.7)+.5*np.pad(snap(),(0,int(SR*.16)-int(SR*.14)))
def thud(): t=T(.3); return tom(75,.3)*1.1+.4*filt(rng.normal(0,1,len(t)),900)*np.exp(-t*40)
def shutter():
    y=np.zeros(int(SR*.3)); 
    for a0,g in ((0,1),(.075,.8)): n=filt(rng.normal(0,1,int(SR*.05)),1800,'high')*np.exp(-T(.05)*110); i=int(a0*SR); y[i:i+len(n)]+=n*g
    t=T(.3); return y+.12*np.sin(2*np.pi*(2500+5000*t)*t)*np.exp(-t*12)
def slide(): return scrape(.4)
def boing(): t=T(.55); fr=190+150*np.exp(-t*3)*np.sin(2*np.pi*11*t)+160*t; return np.sin(2*np.pi*np.cumsum(fr)/SR+.8*np.sin(2*np.pi*np.cumsum(fr)*2/SR))*np.exp(-t*5.5)
def tip(): return pop(500,820,.07)*.8+.4*thock(2.4)[:int(SR*.07)]
def click(): y=np.zeros(int(SR*.2)); a=thock(3.2); y[:len(a)]+=a*1.2; n=filt(rng.normal(0,1,int(SR*.03)),2500,'high')*np.exp(-T(.03)*200); y[:len(n)]+=n; return y
def blind():
    y=np.zeros(int(SR*.6))
    for i in range(12): a=thock(1.6+i*.08); j=int((.02+i*.028)*SR); y[j:j+len(a)]+=a*.45
    return y
def zipp(): return pop(300,1500,.4)*.6
def sting(): t=T(.45); return (np.sin(2*np.pi*98*t)+np.sin(2*np.pi*103.8*t)+.5*np.sin(2*np.pi*196*t))*np.exp(-t*7)*.6+np.pad(thud(),(0,len(t)-int(SR*.3)))*.6
def rew(): t=T(.45); fr=700+900*np.sin(2*np.pi*14*t)*np.exp(-t)+1400*(1-t/.45); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*t/.45)*.5
def beep(): t=T(.09); return np.sin(2*np.pi*1100*t)*np.minimum(1,t/.004)*np.minimum(1,(.09-t)/.01)*.6
def ding(): y=bell(84,1.6)+.8*bell(91,1.6); return y
def aww():
    t=T(1.2); y=0
    for i in range(9):
        f0=f(rng.choice([64,67,69,72])-rng.uniform(0,.4))*(1-.10*t/1.2)*(1+.01*np.sin(2*np.pi*rng.uniform(4,6)*t+i)); ph=2*np.pi*np.cumsum(f0)/SR+i
        src_=sum(np.sin(h*ph)/h for h in range(1,14)); y=y+src_
    y=sosfilt(butter(2,[500,1100],'band',fs=SR,output='sos'),y)+.25*filt(y,500); return y/np.abs(y).max()*np.sin(np.pi*np.minimum(1,t/1.2))**.7
S=dict(pop=pop,whoosh=whoosh,slap=slap,thud=thud,shutter=shutter,slide=slide,boing=boing,tip=tip,click=click,blind=blind,zip=zipp,sting=sting,rew=rew,beep=beep,ding=ding,aww=aww)
for ev in json.load(open('sfx2.json')): put(fx,ev[0],S[ev[1]](*ev[4]),ev[2],ev[3])
exec(src[d:e])
VO=dict(a1=.12,a2=1.5,a3=3.0,b1=4.95,b2=6.27,b3=8.0,c1=9.55,c2=10.9,d1=13.15,d2=14.72,d3=15.64,d4=16.95,e1=18.55,f1=20.55,f2=22.62)
L=json.load(open('r2/vo21/len.json')); ks=sorted(VO,key=VO.get)
for x,y in zip(ks,ks[1:]): 
    if VO[x]+L[x]>VO[y]-.03: print('OVERLAP',x,VO[x]+L[x],y,VO[y])
print('end',VO['f2']+L['f2'])
for n,t in VO.items(): v,_=sf.read(f'r2/vo21/{n}.wav'); v=filt(v,90,'high'); kk=int(.05*SR); v=v[:-700]; v[-kk:]*=np.linspace(1,0,kk)**1.5; put(vo,t,v,1)
env=np.abs(vo).max(1); env=filt(env,5,o=1); env=np.maximum.reduce([np.roll(env,-int(.08*SR)),env,np.roll(env,int(.1*SR))]); duck=1-.55*np.clip(env/.05,0,1); duck=filt(duck-1,5,o=1)+1
mus/=np.abs(mus).max(); 
for n,z in (('mus',mus),('fx',fx),('vo',vo)): print(n,'rms',round(20*np.log10(np.sqrt((z[:N]**2).mean())+1e-9),1),'pk',round(np.abs(z).max(),2))
fo=int(.35*SR)
def out(m,p): m=m[:N].copy(); m[-fo:]*=np.linspace(1,0,fo)[:,None]; m=np.tanh(m*.9)/.9; sf.write(p,m/np.abs(m).max()*.89,SR)
out(vo*1.15+mus*.5*duck[:,None]+fx*.2*(.55+.45*duck[:,None]),'m2.wav'); out(mus*.6+fx*.24,'m2n.wav')

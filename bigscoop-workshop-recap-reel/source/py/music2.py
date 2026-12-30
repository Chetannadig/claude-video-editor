import sys; sys.path.insert(0,'/tmp/claude-0/s/294478665487/scratchpad/w4/py')
from band import *
BT=.6; END=52.8; LEN=END+3
# four bars were added for the game: bars 112..115 are played as 12..15, and the old bars from 12 on move back by four
def at(bar,b): bar=bar-100 if bar>=100 else bar+4 if bar>=12 else bar; return (bar-1)*4+b           # position in beats
B={k:bus(LEN) for k in ('piano','vln','vla','vc','cb','horn','pizz','harp','glock','flute','perc','air')}
def jit(ms=5): return float(rng.normal(0,ms/1000))
# ---- piano -------------------------------------------------------------
def pno(bar,b,note,v,until,rel=.38,j=4):
    m=M(note) if isinstance(note,str) else note; tag='vl2' if v<.40 else 'vl3' if v<.62 else 'vl4'
    d=choose('piano',m,lay(tag)); x=load(d['p'],m-d['note']-d['cents']/100)
    base={'vl2':.30,'vl3':.50,'vl4':.72}[tag]; g=(v/base)**1.25*level(d,'piano',tag,.45)
    t=at(bar,b)*BT+jit(j); n=int(max(.12,(until*BT-t)+rel)*SR); y=pan(fade(x,0,rel,n)*g*(1+rng.normal(0,.03)),(m-62)/90,.50)
    add(B['piano'],y,max(0,t-d['on']))
def arp(bar,b0,notes,v,until,step=.5):
    for i,q in enumerate(notes):
        if q: pno(bar,b0+i*step,q,v*(1.08 if i%4==0 else .94 if i%2 else 1.),until)
# ---- bowed strings / horn / flute ----------------------------------------
def bow(key,bn,bar,b,dur,note,v=1.,tag=None,p=0.,att=.10,rel=.26,two=True,lead=.05):
    m=M(note) if isinstance(note,str) else note
    for r in ((0,1) if two else (0,)):
        d=choose(key,m,lay(tag) if tag else None,r)
        if abs(d['note']-m)>5: continue
        x=load(d['p'],m-d['note']-d['cents']/100+(r*2-1)*.022*(1 if two else 0))
        skip=max(0,d['on']-lead-.02*r); x=x[int(skip*SR):]; t=at(bar,b)*BT-lead+.012*r+jit(5)
        n=int((dur*BT+lead+rel)*SR); y=fade(x,att,rel,n)*v*level(d,key,tag or '',.75)*(.72 if two else 1.)
        add(B[bn],pan(y,p+(.14 if r else -.10),.9),t)
def pz(key,bar,b,note,v,p,tag='v1'):
    m=M(note); L=[d for d in T[key] if tag in os.path.basename(d['p']).lower() and abs(d['cents'])<26 and d['oct']==12]
    L=sorted(L,key=lambda d:(abs(d['note']-m),rng.random())); d=L[0]; x=load(d['p'],m-d['note']-d['cents']/100)
    add(B['pizz'],pan(fade(x,0,.08),p,.8)*v*(np.median([q['pk'] for q in L])/d['pk'])**.8,at(bar,b)*BT-d['on']+jit(5))
def hp(bar,b,note,v,p=-.35,until=None):
    m=M(note); d=choose('harp',m); x=load(d['p'],m-d['note']-d['cents']/100); L=min(3.2,max(.5,((until if until else at(bar,b)+5.3)-at(bar,b))*BT+.45)); add(B['harp'],pan(fade(x,0,.42,int(L*SR)),p,.7)*v*level(d,'harp','',.6),at(bar,b)*BT-d['on']+jit(4))
def gl(bar,b,note,v,p=.3):
    m=M(note); d=choose('glock',m,lay('soft' if v<.6 else 'medium')); x=load(d['p'],m-d['note']-d['cents']/100); add(B['glock'],pan(x,p,.7)*v*level(d,'glock','soft' if v<.6 else 'medium',.8),at(bar,b)*BT-d['on'])
def smp(path,bar,b,v,p=0.,align='on',semi=0.,n=None,rel=.1,bn='perc'):
    x=load(path,semi); e=np.abs(x).max(1); pk=e.max(); i=int(np.argmax(e>pk*.25)) if align=='on' else int(np.argmax(e)); y=x if n is None else fade(x,0,rel,int(n*SR))
    add(B[bn],pan(y/pk,p,.8)*v,at(bar,b)*BT-i/SR+(jit(4) if align=='on' else 0))
SH=[S+f"VSCO 1 Percussion/varWood/Camo's Shaker/shake{i}.wav" for i in range(1,9)]
FD=[V+f'Membranophones/Struck Membranophones/Frame Drum/HDrumL_Hit_v2_rr{i}_Sum.wav' for i in (1,2)]
CL=[V+f'Idiophones/Struck Idiophones/Claps/Clap_rr{i}.wav' for i in range(1,7)]
CY=V+'Idiophones/Struck Idiophones/Suspended Cymbal 1/susCymb1_cresc_2s.wav'; MT=V+'Idiophones/Struck Idiophones/Mark Trees/Legacy/windchimes_slowAsc1.wav'
# ================= A  bars 1-5 : the plan (playful) =========================
arp(1,0,'D3 A3 D4 A3 F#4 A3 D4 A3'.split(),.34,at(2,0)); arp(2,0,'C#3 A3 E4 A3 C#4 A3 E4 A3'.split(),.34,at(3,0))
arp(3,0,'B2 F#3 D4 F#3 A3 F#3 D4 F#3'.split(),.36,at(4,0)); arp(4,0,'G2 D3 B3 D3 F#3 D3 B3 D4'.split(),.37,at(5,0)); arp(5,0,'A2 E3 D4 E3 A3 E3'.split(),.38,at(5,2.9))
MEL=[(1,0,'D5',1.5,.56),(1,1.5,'E5',.5,.50),(1,2,'F#5',2,.60),(2,0,'E5',1,.55),(2,1,'C#5',1,.50),(2,2,'A4',1.5,.50),(2,3.5,'A4',.5,.44),
     (3,0,'D5',1.5,.58),(3,1.5,'E5',.5,.52),(3,2,'F#5',1,.60),(3,3,'A5',1,.62),(4,0,'F#5',1.5,.61),(4,1.5,'E5',.5,.53),(4,2,'D5',1.5,.56),(4,3.5,'D5',.5,.48),
     (5,0,'E5',1.5,.60),(5,1.5,'D5',.5,.53),(5,2,'C#5',.9,.56)]
for bar,b,n,d,v in MEL: pno(bar,b,n,v,at(bar,b)+d+(.25 if (bar,b)!=(5,2) else 0))
for bar,b,n in ((1,0,'A4'),(1,2,'A4'),(2,0,'A4'),(2,2,'E4'),(3,0,'F#4'),(3,2,'A4'),(3,3,'D5'),(4,0,'B4'),(4,2,'F#4'),(5,0,'A4'),(5,2,'E4'),(5,2,'A4')): pno(bar,b,n,.40,at(bar,b)+.95)
for bar,rt in ((3,('B2','F#2')),(4,('G2','D3')),(5,('A2',None))):
    pz('vcp',bar,0,rt[0],.9,.22)
    if rt[1]: pz('vcp',bar,2,rt[1],.75,.22)
for bar,(a,c) in ((3,('F#4','D5')),(4,('D4','B4')),(5,('E4','A4'))):
    for b in ((1,3,3.5) if bar!=5 else (1,)):
        pz('vlnp',bar,b,a,.62,-.3); pz('vlnp',bar,b,c,.55,-.18)
pz('vcp',5,2,'A2',.8,.22)
for i,n in enumerate('G3 B3 D4 F#4 A4 B4 D5 F#5'.split()): hp(4,i*.5,n,.55+.03*i,until=at(5,0))
for i,n in enumerate('A3 D4 E4 A4 D5 E5 A5'.split()): hp(5,i*.25,n,.6,until=at(5,2.9))
for bar,b,n in ((3,0,'D6'),(3,2,'F#6'),(4,0,'F#6'),(4,2,'D6'),(5,0,'E6'),(5,2,'C#6')): gl(bar,b,n,.5)
k=0
for bar in (3,4,5):
    for h in range(8):
        if bar==5 and h>4: break
        smp(SH[k%8],bar,h*.5,(.20 if h%4==2 else .11 if h%2 else .14),.42,n=.30); k+=1
# ================= B  bars 6-8 : nobody planned this (one piano, then cello) =====
for i,(n,v) in enumerate((('G2',.36),('D3',.30),('B3',.31),('F#4',.32),('A4',.35))): pno(6,i*.045,n,v,at(7,0),j=1)
pno(6,2,'D5',.44,at(7,0)); pno(6,3,'E5',.43,at(7,0))
arp(7,0,'F#2 D3 A3 D4 A3 D4 A3 D4'.split(),.30,at(8,0)); 
for b,n,d,v in ((0,'F#5',1.5,.50),(1.5,'E5',.5,.42),(2,'D5',1,.46),(3,'A4',1,.41)): pno(7,b,n,v,at(7,b)+d+.4)
arp(8,0,'E2 B2 G3 D4'.split(),.33,at(8,2)); arp(8,2,'A2 E3 D4 C#4'.split(),.37,at(9,0))
for b,n,d,v in ((0,'B4',1,.44),(1,'D5',1,.48),(2,'E5',1,.52),(3,'A4',.5,.44),(3.5,'C#5',.5,.52)): pno(8,b,n,v,at(8,b)+d+.3)
# bowed parts: (bar,beat,dur, contrabass, cello pair, viola pair, violin 2)
CH=[(7,0,4,None,('D3',),('A3',),()),(8,0,2,None,('E3',),('G3',),()),(8,2,1,None,('A2','E3'),('D4',),('A4',)),(8,3,1,None,('A2','E3'),('C#4',),('A4',)),
 (9,0,4,'G1',('G2','D3'),('B3','D4'),('F#4',)),(10,0,4,'A1',('A2','E3'),('C#4','E4'),('A4',)),(11,0,2,'F#1',('F#2','C#3'),('A3','E4'),('C#5',)),(11,2,2,'B1',('B2','F#3'),('A3','D4'),('D5',)),
 (12,0,4,'E1',('E2','B2'),('G3','D4'),('B4',)),(13,0,2,'A1',('A2','E3'),('D4','E4'),('A4',)),(13,2,2,'A1',('A2','E3'),('C#4','E4'),('A4',)),
 (14,0,4,'D2',('D3','A2'),('D4','F#4'),('D5',)),(15,0,2,'B1',('B2','F#3'),('D4','F#4'),('A4',)),(15,2,2,'A1',('A2','F#3'),('D4','F#4'),('D5',)),
 (16,0,2,'G1',('G2','D3'),('B3','F#4'),('D5',)),(16,2,2,'G1',('G2','D3'),('Bb3','E4'),('D5',)),(17,0,5.4,'D2',('D3','A2'),('A3','F#4'),('D5',))]
for bar,b,d,cb,vc,va,v2 in CH:
    soft=bar<9 or bar==17
    if cb: bow('cb','cb',bar,b,d,cb,.9,'_v1_',.12,att=.09,two=False)
    for i,n in enumerate(vc): bow('vc','vc',bar,b,d,n,.95 if i==0 else .7,'v1' if soft else 'v3',.38,att=.14 if soft else .09)
    for i,n in enumerate(va): bow('vla','vla',bar,b,d,n,.75,'v1' if soft else 'v2',.16,att=.14)
    for n in v2: bow('vln','vla',bar,b,d,n,.95,'v1' if soft else 'v2',-.2,att=.14)
VL=[(9,0,3,'D5'),(9,3,.5,'E5'),(9,3.5,.5,'F#5'),(10,0,2,'E5'),(10,2,1,'C#5'),(10,3,1,'A4'),(11,0,2,'A5'),(11,2,2,'F#5'),(12,0,1.5,'G5'),(12,1.5,.5,'F#5'),(12,2,1,'E5'),(12,3,1,'D5'),
    (13,0,1,'E5'),(13,1,1,'D5'),(13,2,1,'C#5'),(13,3,1,'E5'),(14,0,1.5,'A5'),(14,1.5,.5,'F#5'),(14,2,1,'D5'),(14,3,1,'F#5'),(15,0,1,'D5'),(15,1,1,'E5'),(15,2,1,'F#5'),(15,3,1,'A5'),
    (16,0,2,'B5'),(16,2,2,'Bb5'),(17,0,5,'A5')]
for bar,b,d,n in VL:
    bow('vln','vln',bar,b,d,n,1.,'v2' if bar!=17 else 'v1',-.34,att=.07 if d<1 else .10,rel=.20 if d<=1 else .30,lead=.055)
    if bar in (11,14,15,16): bow('vln','vln',bar,b,d,M(n)-12,.62,'v2',-.12,att=.09,rel=.25)
for bar,b,d,n in ((9,0,4,'B3'),(10,0,4,'A3'),(11,0,2,'A3'),(11,2,2,'B3'),(12,0,4,'B3'),(13,0,2,'D4'),(13,2,2,'C#4'),(14,0,4,'A3'),(15,0,2,'B3'),(15,2,2,'A3'),(16,0,2,'B3'),(16,2,2,'Bb3')): bow('horn','horn',bar,b,d,n,.8,'v2',.24,att=.12,two=False)
for bar,b,d,n in ((14,0,1.5,'A5'),(14,1.5,.5,'F#5'),(14,2,1,'D5'),(14,3,1,'F#5'),(15,0,1,'D5'),(15,1,1,'E5'),(15,2,1,'F#5'),(15,3,1,'A5'),(16,0,2,'B5'),(16,2,2,'Bb5')): bow('flute','flute',bar,b,d,n,.9,None,-.05,att=.06,rel=.18,two=False)
# ================= C/D  bars 9-16 piano, harp, joy rhythm ===================
P=[(9,0,'G2 D3 B3 D4 F#4 D4 B3 D4',.42),(10,0,'A2 E3 C#4 E4 A4 E4 C#4 E4',.43),(11,0,'F#2 C#3 A3 E4',.47),(11,2,'B2 F#3 D4 A4',.47),(12,0,'E2 B2 G3 D4 G4 D4 B3 G3',.45),(13,0,'A2 E3 D4 E4',.46),(13,2,'A2 E3 C#4 E4',.49),
   (14,0,'D2 A2 F#3 A3 D4 A3 F#4 A4',.54),(15,0,'B2 F#3 D4 F#4',.52),(15,2,'A2 F#3 A3 D4',.53),(16,0,'G2 D3 B3 F#4',.50),(16,2,'G2 D3 Bb3 E4',.46)]
for bar,b,s,v in P: s=s.split(); arp(bar,b,s,v,at(bar,b)+len(s)*.5)
for bar,b,d,n in VL:
    if bar<17: pno(bar,b,n,.50 if bar<11 else .58,at(bar,b)+d+.2); 
    if bar in (11,14,15,16) : pno(bar,b,M(n)-12,.44,at(bar,b)+d+.1)
for bar,s in ((9,'D4 F#4 B4 D5 F#5 D5 B4 F#4'),(10,'C#4 E4 A4 C#5 E5 C#5 A4 E4')):
    for i,n in enumerate(s.split()): hp(bar,i*.5+.25,n,.38,until=at(bar+1,0))
for bar,b,s in ((14,0,'D4 F#4 A4 D5 F#5 A5 D6 A5 F#5 D5 A4 D5 F#5 A5 D6 F#6'),(15,0,'B3 D4 F#4 B4 D5 F#5 B5 F#5'),(15,2,'A3 D4 F#4 A4 D5 F#5 A5 F#5'),(16,0,'G3 B3 D4 F#4 B4 D5 F#5 B5'),(16,2,'G3 Bb3 D4 E4 Bb4 D5 E5 Bb5')):
    for i,n in enumerate(s.split()): hp(bar,b+i*.25,n,.42,until=at(bar,b+(4 if bar==14 else 2)))
for bar,b,n in ((12,0,'G6'),(12,2,'D6'),(13,0,'E6'),(13,2,'C#6'),(14,0,'A6'),(14,1.5,'F#6'),(14,2,'D6'),(14,3,'F#6'),(15,0,'D6'),(15,1,'E6'),(15,2,'F#6'),(15,3,'A6'),(16,0,'B6'),(16,2,'A#6')): gl(bar,b,n,.62)
for bar,b,n in ((12,0,'E2'),(12,1.5,'E2'),(12,2,'B2'),(12,3.5,'B2'),(13,0,'A2'),(13,1.5,'A2'),(13,2,'E3'),(13,3,'A2'),(14,0,'D3'),(14,1.5,'D3'),(14,2,'A2'),(14,3.5,'A2'),(15,0,'B2'),(15,1.5,'B2'),(15,2,'A2'),(15,3.5,'A2'),(16,0,'G2')): pz('vcp',bar,b,n,1.,.24,'v2')
for bar in (12,13,14,15):
    for h in range(8): smp(SH[k%8],bar,h*.5,(.24 if h%4==2 else .12 if h%2 else .16),.42,n=.30); k+=1
    for j,b in enumerate((0,2)): smp(FD[(bar+j)%2],bar,b,.40 if b==0 else .30,-.05,n=1.2,rel=.4)
    if bar==13: smp(FD[0],bar,3.5,.22,-.05,n=.8,rel=.3)
    for j,b in enumerate((1,3)): smp(CL[(bar*2+j)%6],bar,b,.13,.10); smp(CL[(bar*2+j+3)%6],bar,b,.10,-.30)
smp(FD[0],16,0,.34,-.05,n=1.6,rel=.8)
smp(CY,14,0,.17,-.1,align='pk',bn='air'); smp(MT,16,1.2,.085,.15,bn='air')
# ================= E  bars 17-18 : thank you ==================================
for i,(n,v) in enumerate((('D2',.46),('A2',.40),('D3',.40),('F#3',.38),('A3',.38),('E4',.36),('A4',.42))): pno(17,i*.06,n,v,at(18,9),j=1)
for i,n in enumerate('D3 A3 D4 F#4 A4 D5 F#5'.split()): hp(17,.15+i*.25,n,.45)
for b,n,v in ((2,'D5',.46),(3,'E5',.43)): pno(17,b,n,v,at(18,9))
pno(18,0,'F#5',.46,at(18,9)); pno(18,0.05,'D4',.34,at(18,9)); pno(18,0,'D3',.33,at(18,9)); gl(18,1,'A6',.42)
# ================= G  bars 12-15 (112..115) : the game - the opening tune comes back, played by everyone =====
arp(112,0,'D3 A3 D4 A3 F#4 A3 D4 A3'.split(),.42,at(113,0)); arp(113,0,'C#3 A3 E4 A3 C#4 A3 E4 A3'.split(),.44,at(114,0)); arp(114,0,'B2 F#3 D4 F#3 A3 F#3 D4 F#3'.split(),.45,at(115,0)); arp(115,0,'G2 D3 B3 D3 F#3 D3 B3 D4'.split(),.47,at(116,0))
for bar,b,n,d,v in MEL:
    if bar<5:
        q=bar+111; pno(q,b,n,v+.11,at(q,b)+d+.2); pno(q,b,M(n)-12,.42,at(q,b)+d+.1); pz('vlnp',q,b,n,1.15,-.26); bow('flute','flute',q,b,d,n,.80,None,-.05,att=.06,rel=.16,two=False)
for bar,b,n in ((112,0,'A4'),(112,2,'A4'),(113,0,'A4'),(113,2,'E4'),(114,0,'F#4'),(114,2,'A4'),(114,3,'D5'),(115,0,'B4'),(115,2,'F#4')): pno(bar,b,n,.44,at(bar,b)+.95)
for bar,b,n in ((112,0,'D3'),(112,2,'A2'),(113,0,'C#3'),(113,1.5,'C#3'),(113,2,'A2'),(113,3.5,'A2'),(114,0,'B2'),(114,1.5,'B2'),(114,2,'F#2'),(114,3.5,'A2'),(115,0,'G2'),(115,1.5,'G2'),(115,2,'D3'),(115,3.5,'F#2')): pz('vcp',bar,b,n,1.25,.22,'v2')
for bar,(a,c) in ((112,('F#4','A4')),(113,('E4','A4')),(114,('F#4','D5')),(115,('D4','B4'))):
    for b in ((1,3) if bar==112 else (1,2.5,3)): pz('vlnp',bar,b,a,.80,.12); pz('vlnp',bar,b,c,.74,.02)
for bar,s_ in ((112,'D4 F#4 A4 D5 F#5 D5 A4 F#4'),(113,'C#4 E4 A4 C#5 E5 C#5 A4 E4'),(114,'B3 D4 F#4 B4 D5 B4 F#4 D4'),(115,'G3 B3 D4 F#4 A4 B4 D5 F#5')):
    for i,n in enumerate(s_.split()): hp(bar,i*.5+.25,n,.40,until=at(bar+1,0))
for bar,b,n in ((112,0,'D6'),(112,2,'F#6'),(113,0,'E6'),(113,1,'C#6'),(113,2,'A5'),(114,0,'D6'),(114,2,'F#6'),(114,3,'A6'),(115,0,'F#6'),(115,2,'D6')): gl(bar,b,n,.58)
for bar in (112,113,114,115):
    for h in range(8): smp(SH[k%8],bar,h*.5,(.22 if h%4==2 else .11 if h%2 else .15),.42,n=.30); k+=1
    if bar==112: smp(FD[0],bar,0,.30,-.05,n=1.2,rel=.4); continue
    for j,b in enumerate((0,2)): smp(FD[(bar+j)%2],bar,b,.36 if b==0 else .27,-.05,n=1.2,rel=.4)
    for j,b in enumerate((1,3)): smp(CL[(bar*2+j)%6],bar,b,.11,.10); smp(CL[(bar*2+j+3)%6],bar,b,.085,-.30)
for bar,b,d,cb,vc,va in ((112,0,4,'D2',('D3','A2'),('F#4','A4')),(113,0,4,'C#2',('C#3','A2'),('E4','A4')),(114,0,4,'B1',('B2','F#3'),('D4','F#4')),(115,0,4,'G1',('G2','D3'),('B3','D4'))):
    bow('cb','cb',bar,b,d,cb,.8,'_v1_',.12,att=.09,two=False)
    for i,n in enumerate(vc): bow('vc','vc',bar,b,d,n,1.15 if i==0 else .85,'v1',.38,att=.12)
    for n in va: bow('vla','vla',bar,b,d,n,1.1,'v1',.16,att=.14)
for bar,b,d,n in ((112,0,2,'D5'),(112,2,2,'A4'),(113,0,4,'A4'),(114,0,2,'F#4'),(114,2,2,'A4'),(115,0,2,'B4'),(115,2,1,'D5'),(115,3,1,'F#5')): bow('vln','vln',bar,b,d,n,1.1,'v1' if bar<115 else 'v2',-.34,att=.10,rel=.28,lead=.055)
# ================= mix ==========================================================
n=len(B['piano'])
swell=curve([(0,0),(at(7,0),.17),(at(8,0),.26),(at(8,2),.36),(at(9,0),.66),(at(10,0),.72),(at(11,0),.95),(at(112,0),1.),(at(113,0),1.05),(at(115,0),1.05),(at(115,3.6),.95),(at(12,0),.80),(at(13,0),.78),(at(13,3.7),.96),(at(14,0),1.),(at(15,0),.92),(at(16,0),1.),(at(16,2),.84),(at(17,0),.72),(at(17,3),.42),(at(18,1),.12),(at(18,2),0),(at(20,0),0)],n,BT)
for q in ('vln','vla','vc','cb','horn','flute'): B[q]*=swell
EQ={'piano':[('hp',45,.7,0),('pk',260,.9,-1.5),('hs',6000,.7,1.5)],'vln':[('hp',190,.7,0),('pk',2700,1.0,-2.),('hs',9000,.7,1.)],'vla':[('hp',130,.7,0),('pk',350,.9,-1.)],'vc':[('hp',55,.7,0),('pk',260,.9,-1.5)],'cb':[('hp',38,.7,0),('lp',1800,.7,0)],
    'horn':[('hp',110,.7,0),('lp',3800,.7,0)],'pizz':[('hp',70,.7,0),('pk',2500,.8,1.5)],'harp':[('hp',130,.7,0),('hs',7000,.7,1.5)],'glock':[('hp',500,.7,0),('lp',11000,.7,0)],'flute':[('hp',250,.7,0)],'perc':[('hp',50,.7,0),('hs',9000,.7,-1.5)],'air':[('hp',900,.7,0)]}
#            dry target rms(dBFS over its active part), reverb send
LV={'piano':(-21.5,.26),'vln':(-21.0,.42),'vla':(-28.0,.44),'vc':(-26.5,.36),'cb':(-29.5,.18),'horn':(-33.5,.50),'pizz':(-29.0,.34),'harp':(-32.0,.42),'glock':(-36.5,.50),'flute':(-33.5,.45),'perc':(-31.0,.22),'air':(-41.0,.5)}
ir=hall(); dry=np.zeros((n,2),np.float32); wet=np.zeros((n,2),np.float32); ST={}
for q,x in B.items():
    for e in EQ[q]: x=biq(x,*e)
    r=np.sqrt(np.add.reduceat((x**2).mean(1),np.arange(0,n,SR//20))/(SR//20)); a=r[r>r.max()*.08]; g=10**(LV[q][0]/20)/max(1e-6,np.sqrt((a**2).mean())); x=x*g; ST[q]=x
    dry+=x; wet+=x*LV[q][1]
wet=biq(biq(rev(wet,ir),'hp',220,.7),'lp',9000,.7)
mix=dry+wet*1.15
m_=mix.mean(1,keepdims=True); s_=(mix[:,:1]-mix[:,1:])*.5; s_=biq(s_,'hp',180,.7); mix=np.concatenate([m_+s_*.80,m_-s_*.80],1).astype(np.float32)
np.save(W4+'/audio/stems.npy',{q:ST[q][::1] for q in ()},allow_pickle=True)
mix=biq(mix,'hp',30,.7); mix=biq(mix,'pk',330,.8,-1.8); mix=biq(mix,'pk',3200,.7,1.4); mix=biq(mix,'hs',7000,.7,2.4)
# glue compressor (slow, gentle)
def comp(x,th=-20.,ratio=1.8,att=.030,rel=.35):
    e=np.sqrt(sosfilt(butter(1,9,'low',fs=SR,output='sos'),(x**2).mean(1)).clip(1e-9)); db=20*np.log10(e); over=np.maximum(0,db-th); gr=-over*(1-1/ratio)
    st=SR//400; g=gr[::st]; o=np.zeros_like(g); a=0; ka=np.exp(-1/(400*att)); kr=np.exp(-1/(400*rel))
    for i,v in enumerate(g): a=ka*a+(1-ka)*v if v<a else kr*a+(1-kr)*v; o[i]=a
    return x*(10**(np.interp(np.arange(len(x)),np.arange(len(o))*st,o)/20))[:,None].astype(np.float32)
ride=curve([(0,.97),(at(4,0),.99),(at(5,2.9),1.0),(at(6,0),.86),(at(7,0),.88),(at(8,2),1.),(at(20,0),1.)],n,BT); mix=mix*ride; mix=comp(mix)
import pyloudnorm as pl
N=int(END*SR); mix=mix[:N]; t=np.arange(N)/SR
f=np.ones(N); a=END-1.9; k=t>a; f[k]=np.cos((t[k]-a)/(END-.06-a)*np.pi/2).clip(0)**1.4; f[t>=END-.06]=0; f[:240]*=np.linspace(0,1,240); mix=mix*f[:,None]
meter=pl.Meter(SR); target=-14.
def limit(x,ceil=10**(-1.6/20)):
    up=soxr.resample(x,SR,SR*4,quality='HQ'); pk=np.abs(up).max(1); pk=pk[:len(x)*4].reshape(-1,4).max(1) if len(pk)>=len(x)*4 else np.abs(x).max(1)
    g=np.minimum(1,ceil/np.maximum(pk,1e-9)); from scipy.ndimage import minimum_filter1d, uniform_filter1d
    L=int(.004*SR); g=minimum_filter1d(g,2*L+1); g=uniform_filter1d(g,2*L+1); r=np.empty_like(g); a=1.; k=np.exp(-1/(.12*SR/16)); gg=g[:len(g)//16*16].reshape(-1,16).min(1); o=np.empty_like(gg)
    for i,v in enumerate(gg): a=v if v<a else k*a+(1-k)*v; o[i]=a
    s=np.interp(np.arange(len(x)),np.arange(len(o))*16+8,o); return x*np.minimum(s,g)[:,None].astype(np.float32)
for _ in range(4): mix=mix*10**((target-meter.integrated_loudness(mix))/20)
out=mix
for _ in range(3): out=limit(mix); d=target-meter.integrated_loudness(out); mix=mix*10**(d/20)
out=limit(mix); print('LUFS',round(meter.integrated_loudness(out),2),'peak dB',round(20*np.log10(np.abs(out).max()),2))
w=wave.open(W4+'/audio/score2.wav','wb'); w.setnchannels(2); w.setsampwidth(3); w.setframerate(SR); q=(np.clip(out,-1,1)*8388607).astype(np.int32); by=np.stack([q&255,(q>>8)&255,(q>>16)&255],-1).astype(np.uint8); w.writeframes(by.tobytes()); w.close()
np.savez(W4+'/audio/st2.npz',**{q:(x[:N:12].mean(1)) for q,x in ST.items()})

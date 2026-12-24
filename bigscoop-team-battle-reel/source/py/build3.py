import re,json,cv2,shutil
s=open('web2/r.html').read(); meta=json.load(open('as/meta.json'))
b=cv2.imread('r2/w/bag.png',-1); f=cv2.imread('r2/w/bagfull.png',-1); cv2.imwrite('web3/a/bag.webp',cv2.resize(b,(f.shape[1],f.shape[0]),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,94])
for n in 's1 s2 s3 s4 s5 c1 c2 c3 c4'.split(): shutil.copy(f'web/a/{n}.webp','web3/a/')
i1=s.index('/* ================= 1 STRAW'); i2=s.index('/* ================= 2 CHOCO'); i3=s.index('/* ================= 3a'); i4=s.index('/* ================= 3b'); i5=s.index('/* ================= 4 THE'); i6=s.index('/* ================= 5 THE'); i7=s.index("tl.to({}, {duration:.01},25)")
H,S1,S2,S3,S4,S5,S6,T=s[:i1],s[i1:i2],s[i2:i3],s[i3:i4],s[i4:i5],s[i5:i6],s[i6:i7],s[i7:]
def R(x,*prs):
    for a,b in prs:
        assert a in x,a[:80]; x=x.replace(a,b)
    return x
H=R(H,("const grain=","""const FIT=[],fit=(d,w,txt,f='D',wt=400)=>{FIT.push(()=>{const c=document.createElement('canvas').getContext('2d');c.font=`${wt} 100px ${f}`;d.style.fontSize=100*w/c.measureText(txt).width+'px'});return d};
const line=(p,txt,w,y,col,sh,st={})=>fit(el(p,txt,{left:0,width:1080,top:y,textAlign:'center',fontFamily:'D',color:col,textShadow:sh,lineHeight:1,...st}),w,txt);
const cap=(s,txt,t,t2,bg='#fff6e8',fg='#d92743',r=-2,y=1625,sz=74)=>{const w=el(s,'',{left:0,top:y,width:1080,display:'flex',justifyContent:'center',opacity:0});const l=el(w,txt,{position:'relative',background:bg,color:fg,fontSize:sz},'lab');l.style.position='relative';tl.set(w,{opacity:1},t).set(w,{opacity:0},t2).fromTo(l,{rotation:r-7,scale:1.3},{rotation:r,scale:1,duration:.2,ease:'back.out(2.2)'},t);fx(t+.02,'slap',.3)};
const punch=(d,t)=>tl.to(d,{scale:1.05,duration:.08,ease:'power2.out'},t).to(d,{scale:1,duration:.4,ease:'elastic.out(1.1,.45)'},t+.08);
const GR=[];
const grain="""),("function drawPawns(k){","function drawPawns(k){for(const g of GR){g.d.style.display=g.v>.5?'block':'none';g.d.style.transform=`translate(${g.x}px,${g.y-g.h}px) rotate(${g.r}deg)`}"))
CUT="for(let i=0;i<12;i++){const b=el(s,'',{left:0,top:i*162-2"
# ---- 1
a=S1.index("const nm=el("); z=S1.index("// stage"); 
S1=S1[:a]+"const nm=line(s,'Strawberry',960,400,'#fff3e4','0 11px 0 #d8405f,0 24px 34px rgba(150,20,50,.35)');nm.style.zIndex=0;punch(nm,2.62);\n"+S1[z:]
a=S1.index("pose(1.3"); z=S1.index("// press flashes"); S1=S1[:a]+"pose(.92,-14,520);pose(1.42,13,562);pose(2.6,-9,530);\n"+S1[z:]
a=S1.index("// chocolate photobombs"); z=S1.index("tl.fromTo(c,{scale:1.0},{scale:1.17")
S1=S1[:a]+"""st1.to(C,{x:985,r:-4,duration:.28,ease:'power2.in'},2.92).to(S,{x:400,r:-20,duration:.1},3.18);fx(2.92,'slide',.3,.6);fx(3.17,'boing',.45,.2);
cap(s,'Okay…',.15,.95);cap(s,'important question.',.95,2.02,'#d92743','#fff6e8',2);cap(s,'Are you Team Strawberry…',2.05,3.4,'#fff6e8','#d92743',-2,1625,66);
"""+S1[z:]
S1=R(S1,("scene(0,4.72)","scene(0,3.4)"),("'straw',690,{x:540,y:1392","'straw',800,{x:540,y:1400"),("duration:4.7","duration:3.4"),("[[.9,120,1560],[1.45,940,1640],[1.9,220,1700],[2.35,860,1560],[2.8,90,1650],[3.05,980,1700]]","[[.7,120,1560],[1.75,940,1500],[2.3,130,1500]]"),("{scale:1.17","{scale:1.1"))
# ---- 2  (shift: 4.7->3.38, lights 7.95->4.58)
a=S2.index("const nm=el("); z=S2.index("const stripes="); S2=S2[:a]+"const nm=line(s,'Chocolate?',960,400,'#ffe6c8','0 11px 0 #4a1e10,0 24px 34px rgba(20,5,0,.5)');punch(nm,3.84);\n"+S2[z:]
a=S2.index("st1.set(S,{x:60"); z=S2.index("// the measurements"); S2=S2[:a]+"st1.to(S,{x:-30,r:18,duration:.3},3.95).to(S,{x:110,r:24,duration:.2},4.36);fx(4.0,'tip',.3,-.7);fx(4.4,'tip',.3,-.6);st1.to(S,{r:12,duration:.1},4.9).to(S,{x:-460,r:-30,duration:.3},5.1);fx(5.1,'slide',.25,-.6);\n"+S2[z:]
a=S2.index("lab(s,'Dark.'"); z=S2.index("tl.fromTo(c,{scale:1.2"); S2=S2[:a]+"cap(s,'…or Team Chocolate?',3.45,4.58,'#fff1dc','#5a2413',2);cap(s,'Basically… a square.',4.66,5.47,'#d92743','#fff6e8',-2);\n"+S2[z:]
S2=R(S2,("scene(4.7,9.42)","scene(3.38,5.48)"),("L=7.95","L=4.58"),("ease:'none'},4.7-.0)","ease:'none'},3.0)"),("{opacity:1},4.7)","{opacity:1},3.38)"),("{y:40,duration:4.7,ease:'none'},4.7)","{y:20,duration:2,ease:'none'},3.38)"),("fx(4.72,'blind'","fx(3.38,'blind'"),("duration:3.25,ease:'none'},4.7)","duration:1.2,ease:'none'},3.38)"),("ease:'power2.in'},4.72+","ease:'power2.in'},3.38+"),
 ("{opacity:1},8.2)","{opacity:1},4.68)"),("duration:.45,ease:'power2.inOut'},8.2)","duration:.3,ease:'power2.inOut'},4.68)"),("fx(8.2,'zip'","fx(4.68,'zip'"),("color:'#8a4a2c',textShadow:'0 14px 0 #f7d9c1","color:'#8a4a2c',textShadow:'0 11px 0 #f7d9c1"),("insertBefore(lit,nm)","insertBefore(lit,c.children[1])"),("const fl=c.children[3];",""),("[c.children[3],c.children[4]]","[...c.children].slice(2,4)"))
S2=S2.replace("const lit=el(","s.appendChild(nm);const lit=el(")
# ---- 3a  9.4->5.46 .. 8.2
S3=R(S3,("scene(9.4,12.92)","scene(5.46,8.22)"),("duration:2.0,ease:'none'},10.85)","duration:1.7,ease:'none'},6.6)"),("},10.85+i*.5)","},6.6+i*.42)"),("},11.1+i*.5)","},6.81+i*.42)"),("[11.1-.25,11.35,11.85,12.35]","[6.62,7.02,7.44,7.86]"),("},9.55).to(C","},5.52).to(C"),("},9.75);fx(9.6","},5.66);fx(5.55"),("fx(9.8,","fx(5.7,"),("},12.35).to(C","},7.8).to(C"),("},12.4);","},7.9);"),("duration:3.5,ease:'none'},9.4)","duration:2.8,ease:'none'},5.46)"),("cu(10.02,10.42","cu(5.95,6.26"),("cu(10.42,10.82","cu(6.26,6.57"),("ease:'power3.out'},9.4)","ease:'power3.out'},5.46)"),
 ("T('Nobody blinked.',9.55,10.84,100);T('Mostly because<br>they have no eyes.',10.9,12.92,84)","T('A tiny competition…',5.56,7.05,98);T('…at BigScoop Café.',7.1,8.22,98)"))
# ---- 3b shift -4.7 for clay
a=S4.index("/* replay room */"); m1,m2=S4[:a],S4[a:]
def sh(x,d): return re.sub(r'\b(1[2-5]\.\d+)\b',lambda m:f"{float(m[1])-d:.2f}",x)
m1=sh(m1,4.7).replace("scene(8.20,18.37)","scene(8.20,12.78)")
assert "scene(8.20,18.37)" not in m1; m1=m1.replace("scene(8.20,","scene(8.2,").replace("18.37","12.78").replace("{opacity:0},10.72)","{opacity:0},10.4)")
S4=m1+R(m2,("15.42","10.4"),("duration:1.45,ease:'none'},15.43","duration:.75,ease:'none'},10.41"),("},15.5+i*.25)","},10.42+i*.15)"),("duration:.45},15.95)","duration:.3},10.55)"),("[15.7,15.98,16.26,16.54]","[10.5,10.65]"),("const dp=el(u,'Hmm…'","const dp=el(u,'Too cute to call!'"),("fontSize:130,textAlign:'center',lineHeight:'172px'});","fontSize:112,textAlign:'center',lineHeight:'176px'});tl.fromTo(dp,{scale:0},{scale:1,duration:.2,ease:'back.out(2)'},10.45);"),("16.87","11.2"),
 ("['Too','cute','to call'].forEach","['Make','them','both!'].forEach"),("},11.2+i*.17)","},[11.72,11.98,12.18][i])"),("17.0+i*.32","11.3+i*.32"),("fx(17.05,'aww',.5)","fx(12.2,'aww',.22)"),("duration:1.5,ease:'none'","duration:1.6,ease:'none'"))+""
S4=S4.rstrip(); assert S4.endswith('}'); S4=S4[:-1]+";cap(s,'Two adorable teams.',8.28,9.3);cap(s,'One little tic-tac-toe game.',9.6,10.4,'#5a2413','#ffe3c9',2,1625,68);cap(v,'And you get to…',11.24,12.78,'#fff6e8','#d92743',-2,1700)}\n\n"
S4=R(S4,("A.v=1;","A.v=0;st2.set(A,{v:1},9.33);"),("A=N('straw',{x:-60,y:930","A=N('straw',{x:-60,y:1010"))
# ---- 4 cafe: build it, take it
sc=json.dumps({n:meta[n] for n in 's1 c1 s2 c2 s3 c3 s4 c4 s5'.split()})
a=S5.index("im(g2,'full'"); z=S5.index("const st=[0,1,2]"); 
S5=S5[:a]+"""
const G={x:0,y:0,h:0,r:0,v:1};g2.style.transformOrigin='540px 1500px';G.d=g2;GR.push(G);im(g2,'bag',-10,1130,1100);const K=1100/870,MT="""+sc+""";
Object.entries(MT).forEach(([n,[x,y,w,h]],i)=>{const d=el(g2,'',{});im(d,n,-10+(x-50)*K,1130+(y-404)*K,w*K);const o={x:0,y:0,h:900,r:0,v:0,d};GR.push(o);const t=14.75+i*.17;st1.set(o,{v:1},t).to(o,{h:0,duration:.17,ease:'power2.in'},t);fx(t+.16,'thud',.32,(i%3-1)*.4)});
st1.to(G,{h:50,r:-3,duration:.12},16.62).to(G,{h:0,r:0,duration:.1},16.74).to(G,{h:130,x:180,r:4,duration:.14},16.88).to(G,{h:0,x:380,r:0,duration:.12},17.02).to(G,{h:170,x:800,r:8,duration:.16},17.14).to(G,{h:0,x:1300,duration:.16},17.3);fx(16.9,'boing',.4);fx(17.14,'boing',.4,.5);
"""+S5[z:]
a=S5.index("tl.fromTo(c,{scale:2.05"); S5=S5[:a]+"""
tl.fromTo(c,{scale:1.5,x:0,y:-160},{scale:1,x:0,y:0,duration:.9,ease:'power3.out'},12.76).to(c,{scale:1.22,x:-10,y:-150,duration:1.7,ease:'power2.inOut'},14.5).to(c,{scale:1.02,x:0,y:0,duration:.4,ease:'power2.inOut'},16.4);
const tx=(h,w,y,col,t,t2)=>{const d=line(s,h,w,y,col,'0 0 34px #fff3e4,0 0 14px #fff3e4',{opacity:0});tl.set(d,{opacity:1},t).fromTo(d,{y:40,scale:.9},{y:0,scale:1,duration:.26,ease:'back.out(1.8)'},t).set(d,{opacity:0},t2)};
tx('Join us!',560,220,'#d92743',12.86,14.78);tx('Miniature Clay Workshop',970,410,'#5a2413',13.6,14.78);
tx('Create your own',820,230,'#5a2413',15.0,16.44);tx('little game',600,370,'#d92743',15.75,16.44);tx('& take it home!',900,280,'#d92743',16.46,17.5);fx(12.72,'whoosh',.35);
const ws=el(s,'',{inset:0,background:'#ff8fa0'});tl.fromTo(ws,{x:0},{x:-1180,duration:.26,ease:'power3.in'},12.74)}

/* ================= 4b THE PRICE ================= 17.48–21.6 */
{const s=scene(17.48,21.6),c=s.cam;
el(c,'',{inset:'-200px',background:'radial-gradient(900px 900px at 50% 28%,#fff6e6,#ffd9d6 70%,#fbbcc4)'});
el(c,'',{left:-200,top:1190,width:1480,height:1000,background:'repeating-linear-gradient(90deg,rgba(236,92,120,.32) 0 74px,rgba(236,92,120,0) 74px 148px),repeating-linear-gradient(0deg,rgba(236,92,120,.32) 0 74px,rgba(236,92,120,0) 74px 148px),#fff3ea'});
el(c,'',{left:-200,top:1180,width:1480,height:90,background:'linear-gradient(rgba(150,40,50,.25),rgba(150,40,50,0))'});
const P={x:-1150,y:0,h:0,r:0,v:1};P.d=el(c,'',{left:0,top:0,width:1080,height:900});GR.push(P);
fit(el(P.d,'₹499',{left:0,width:1080,top:640,textAlign:'center',fontFamily:'B,R',fontWeight:800,color:'#5a2413',lineHeight:1,textShadow:'0 14px 0 #e8a08c,0 34px 34px rgba(120,40,30,.3)'}),860,'₹499','B, R',800);
const S=pawn(c,'straw',330,{x:-1010,y:1330}),C=pawn(c,'choc',340,{x:-700,y:1360});
// the two rivals finally cooperate: they shove the price on stage
st1.to(P,{x:-560,duration:.35},17.55).to(P,{x:-520,duration:.12},17.9).to(P,{x:0,duration:.55,ease:'power1.in'},18.02).to(P,{r:3,duration:.08},18.57).to(P,{r:0,duration:.1},18.65);
[[S,-430,60,190],[C,-120,360,480]].forEach(([p,a,b,e],i)=>{st1.to(p,{x:a,r:14,duration:.35},17.55).to(p,{x:a+40,r:4,duration:.12},17.9).to(p,{x:b,r:16,duration:.55,ease:'power1.in'},18.02).to(p,{r:0,duration:.12},18.6)});fx(17.55,'slide',.35,-.6);fx(18.05,'slide',.4,-.3);fx(18.6,'thud',.7);
st1.to(S,{x:165,duration:.25},19.0).to(S,{h:80,duration:.12},19.0).to(S,{h:0,duration:.12},19.12).to(C,{x:915,duration:.3},19.1).to(C,{h:110,duration:.15},19.1).to(C,{h:0,duration:.15},19.25);
const t0=line(s,'All this for just',760,300,'#d92743','none',{opacity:0});tl.set(t0,{opacity:1},17.6).fromTo(t0,{y:30},{y:0,duration:.2,ease:'back.out(2)'},17.6);
cap(s,'per person',19.72,19.98,'#d92743','#fff6e8',-3,1040,62);cap(s,'per person',19.98,21.7,'#d92743','#fff6e8',-3,772,58);
[['boba',240,900,300,20.0],['latte',470,1185,400,20.22],['waffle',90,1395,390,20.44],['berry',760,910,226,20.66]].forEach(([n,x,y,w,t],i)=>{const o={x:0,y:0,h:1500,r:0,v:0};o.d=el(c,'',{});const ar={boba:1.46,latte:.714,waffle:.75,berry:1.87}[n];el(o.d,'',{left:x+w*.02,top:y+w*ar-w*.13,width:w*1.0,height:w*.2,borderRadius:'50%',background:'rgba(120,30,40,.35)',filter:'blur(14px)'});im(o.d,n,x,y,w);GR.push(o);st1.set(o,{v:1},t).to(o,{h:0,duration:.22,ease:'power2.in'},t).to(o,{h:26,duration:.09},t+.22).to(o,{h:0,duration:.09},t+.31);fx(t+.21,'thud',.45,(i-1.5)*.35)});
// food needs room
st1.to(S,{x:-260,r:-14,duration:.25},19.95).to(C,{x:1340,r:14,duration:.25},20.0).to(P,{y:-190,duration:.2},19.92);
cap(s,'Food & beverages included',20.2,21.7,'#5a2413','#ffe3c9',-1.5,1690,70);
tl.fromTo(c,{scale:1},{scale:1.03,duration:4.1,ease:'none'},17.48)}

"""
S5=R(S5,("scene(18.35,20.5)","scene(12.76,17.5)"),("duration:2.15,ease:'none'},18.35)","duration:4.7,ease:'none'},12.76)"),("duration:2.1,ease:'none'},18.35)","duration:4.7,ease:'none'},12.76)"),("left:250,top:1300,width:760,height:330","left:270,top:1310,width:740,height:320"))
# ---- 5
S6=R(S6,("scene(20.45,99)","scene(21.58,99)"),("E=20.45","E=21.58"),("[2.1,3.2].forEach","[2.45,3.3].forEach"),("E+2.7,60","E+2.9,60"),("E+3.0);","E+3.16);"),("[E+3.0,E+3.9]","[E+2.42,E+3.3]"),("'B',E+2.2)","'B',E+2.0)"),("E+1.85)","E+1.65)"),("'B',E+1.65);\nT('₹","'B',E+1.5);\nT('₹"),("'B',E+1.45)","'B',E+1.3)"),("'B',E+1.25)","'B',E+1.1)"),("'B',E+2.0,600)","'B',E+1.8,600)"),("E+.85,400)","E+.7,400)"),("E+.6,400)","E+.5,400)"),("E+.9).to(C","E+.75).to(C"),("},E+.9)","},E+.75)"),("fx(E+1.18","fx(E+1.03"),("[.1,.85,1.25,1.45,1.65,1.85,2.0,2.2]","[.1,.7,1.1,1.3,1.5,1.65,1.8,2.0]"))
T=R(T,("},25)","},26)"),("t<15.42?t:14.25+(t-15.42)*.52","t<10.4?t:9.68+(t-10.4)*.75"),("t<15.42?12:24","t<10.4?12:20"),("...imgs.map(i=>i.decode())]);","...imgs.map(i=>i.decode())]).then(()=>FIT.forEach(f=>f()));"))
open('web3/r.html','w').write(H+S1+S2+S3+S4+S5+S6+T)

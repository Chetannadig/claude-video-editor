/* Seven scenes on one timeline. Cuts sit on a 100 BPM grid; reveals sit on the spoken words. */
(function(){
const {COL,cl,mix,ss,$,el,img,text,rise,drop,Ring,Burst,Drift}=K, tl=gsap.timeline({paused:true}), END=43.8, HOLD=1.2; /* HOLD: extra time on the nine-drink frame, added at the very end */
const T={s2:4.8,s3:18,s4:25.8,s5:30,s6:34.8,s7:38.4};
const show=(s,a,b)=>{tl.set(s,{visibility:"visible"},a);if(b)tl.set(s,{visibility:"hidden"},b)};
tl.set({}, {}, END);
const amb=new Drift($("#amb"),["p-magenta","p-dark","p-gold","p-dark","p-cyan"],{n:10,seed:12});
tl.fromTo(amb,{t:0},{t:END+HOLD,duration:END+HOLD,ease:"none"},0);

/* ---------- logo: opening, header, finale ---------- */
const L=$("#logo"), LW=900, LH=305;
const lp=(x,y,s)=>({x:x-LW/2,y:y-LH/2,scale:s});
gsap.set(L,{...lp(540,318,.37),transformOrigin:"50% 50%"});
/* the logo is on screen from the first frame: it hangs above the pearl, then lands in the rings */
tl.to(L,{y:"-=14",duration:.08,ease:"power2.out"},.42).to(L,{y:"+=14",duration:.3,ease:"back.out(3)"},.5);
tl.to(L,{...lp(540,830,1.02),duration:.42,ease:"power3.in"},1.38).fromTo(L,{scale:.86},{scale:1.02,duration:.8,ease:"elastic.out(1,.5)",immediateRender:false},1.8);
tl.to(L,{scale:1.06,duration:1.9,ease:"none"},2.55);
tl.to(L,{...lp(540,318,.37),duration:.6,ease:"expo.inOut"},4.42);
tl.to(L,{...lp(540,905,.70),duration:.75,ease:"expo.inOut"},T.s7-.25);
tl.to(L,{scale:.735,duration:4.6,ease:"none"},T.s7+.55);

/* ---------- 1. one pearl becomes the logo ---------- */
{const S=$("#s1"); S.style.visibility="visible"; tl.set(S,{visibility:"hidden"},5.05);
 const sh=el(S,"a sh",{width:300,height:60}); sh.style.width="300px";sh.style.height="60px";
 const p=img(S,"p-dark",{w:190,x:540,y:430,z:6}), G=985-95, B=p.H/2;
 gsap.set(sh,{x:390,y:965,scale:.2,opacity:0});
 tl.fromTo(p,{y:402,scaleY:1.06,scaleX:.96},{y:G-B+95,duration:.42,ease:"power2.in"},0).to(p,{scaleY:.72,scaleX:1.22,duration:.06,ease:"power1.out"},.42)
   .to(p,{y:G-B-250,duration:.27,ease:"power2.out"},.48).to(p,{scaleY:1.06,scaleX:.96,duration:.12},.48).to(p,{y:G-B+95,duration:.25,ease:"power2.in"},.75).to(p,{scaleY:.6,scaleX:1.34,duration:.06},1.0).to(p,{scale:0,duration:.08},1.06);
 tl.to(sh,{scale:1,opacity:1,duration:.42,ease:"power2.in"},0).to(sh,{scale:.55,opacity:.5,duration:.27,ease:"power2.out"},.48).to(sh,{scale:1,opacity:1,duration:.25,ease:"power2.in"},.75).to(sh,{scale:0,opacity:0,duration:.2},1.05);
 /* three rings burst out of it, tumble, and close in on the three O's of the logo */
 const tx=[463,540,612], ts=[96,134,96];
 ["magenta","gold","cyan"].forEach((c,i)=>{const r=new Ring(S,c,{x:540,y:905,s:1,tilt:70,roll:i*60-60,o:0});
  tl.set(r,{o:1},1.05).to(r,{s:[690,960,820][i],tilt:[24,8,40][i],roll:[40,-30,150][i],duration:.42,ease:"power3.out"},1.05)
    .to(r,{x:tx[i],y:792,s:ts[i],tilt:0,roll:[-90,0,90][i],duration:.36,ease:"power3.in"},1.44).set(r,{o:0},1.8)});
 new Burst(S,["g-lime","g-chilli","g-basil","g-tomato","g-cookie","g-mint","g-straw","g-bean","g-capsicum","g-paneer","p-orange","p-red","p-blue"],{x:540,y:900,n:26,seed:8,v:[900,1700],g:900,size:[70,190],life:1.35,spin:420,blur:6,z:7}).go(tl,1.05);
 const a=text(S,"One café.",{y:1040,size:118}), b=text(S,"Many cravings.",{y:1172,size:118});
 rise(tl,a,2.32); rise(tl,b,3.28);
 /* the menu leans in from the edges */
 [["f1",470,170,1650,-500,300,-10],["f4",430,925,1640,500,300,16],["d1",250,545,1660,0,620,0],["f5a",250,158,560,-420,-60,-14],["f9",260,935,545,420,-60,12]].forEach(([k,w,x,y,dx,dy,r],i)=>{const e=img(S,k,{w,x,y,z:4}),q=gsap.getProperty(e,"x"),v=gsap.getProperty(e,"y");
  tl.fromTo(e,{x:q+dx,y:v+dy,rotation:r*4,scale:.5},{x:q,y:v,rotation:r,scale:1,duration:.7,ease:"back.out(1.4)"},3.02+i*.08).to(e,{rotation:r*.3,duration:1,ease:"none"},3.8).to(e,{x:q+dx*1.6,y:v+dy*1.6,scale:.7,duration:.4,ease:"power3.in"},4.4+i*.02)});
 drop(tl,a,4.42); drop(tl,b,4.46);
}

/* ---------- 2. every drink family, always all nine in frame ---------- */
{const S=$("#s2"); show(S,4.55,T.s3+.4);
 const F=[["d1","Milk Boba","Taro  ·  Rose  ·  Thai  ·  Matcha","#EBDDF8","p-dark","magenta"],["d2","Popping Boba Fizz","Passion Fruit  ·  Berry Burst  ·  Blue Blush","#FFEBC2","p-orange","gold"],["d3","Boba Cream Shakes","Oreo  ·  Taro  ·  Biscoff Bliss  ·  Nutella","#ECEAF3","p-dark","cyan"],["d4","Boba Slush","Cool Blue  ·  Green Apple  ·  Strawberry Slurp","#CDEEFF","p-blue","magenta"],["d5","Coffee Boba","Iced Coffee  ·  Iced Mocha  ·  Belgian Chocolate","#F2E0CD","p-dark","gold"],["d6","Fruity Boba","Loving Litchi  ·  Cool Cranberry","#FFD5DB","p-red","cyan"],["d7","Cold Coffee & Shakes","Frappes  ·  Brownie Burst  ·  French Vanilla","#EBDFD8","g-cookie","magenta"],["d8","Hot & Iced Coffee","Cappuccino  ·  Cafe Latte  ·  Filter Coffee","#F8E8D3","g-bean","gold"],["d9","Refreshers & Tea","Virgin Mojito  ·  Iced Tea  ·  Chai","#DEF4CF","g-lime","cyan"]];
 const at=[6.62,7.85,8.95,10.12,11.46,12.4,13.46,14.38,15.18], N=9, V0=6.6;
 const h0=text(S,"Let's start with a sip!",{y:408,size:80}); rise(tl,h0,4.95); drop(tl,h0,6.32);
 /* pastel stage behind the front cup */
 const disc=el(S,"a disc",{width:"640px",height:"640px",zIndex:1,background:"#fff"}); gsap.set(disc,{x:220,y:790,scale:0});
 tl.to(disc,{scale:1,backgroundColor:F[0][3],duration:.6,ease:"back.out(1.4)"},4.95);
 F.forEach((f,i)=>{if(i)tl.to(disc,{backgroundColor:f[3],duration:.3},at[i]-.18);tl.fromTo(disc,{scale:.86},{scale:1,duration:.5,ease:"back.out(2.2)",immediateRender:false},at[i]-.1)});
 /* carousel: slot 0 is the front, the rest curve up and away behind it */
 const X=[0,352,446,345,128,0],Y=[1446,1330,1070,858,770,762],H=[655,392,292,226,196,190];
 const cat=(a,u)=>{const i=Math.min(4,Math.floor(u)),t=u-i,g=n=>n<0?(a===X?-a[-n]:a[-n]):n>5?a[5]:a[n],p0=g(i-1),p1=g(i),p2=g(i+1),p3=g(i+2);return .5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t*t*t)};
 const GX=[215,540,865],GY=[745,1078,1411];
 const cups=F.map((f,i)=>{const w=el(S,"a",{zIndex:5}),s=el(w,"a sh",{width:"420px",height:"76px"}),e=img(w,f[0],{h:f[0]==="d8"?385:Math.min(655,(d=>395*d[1]/d[0])(DIM[f[0]]||DIM.d1)),x:0,y:0,b:1});gsap.set(s,{x:-190,y:-46});
  const gd=el(S,"a disc",{width:"250px",height:"250px",zIndex:2,background:f[3]});gsap.set(gd,{x:GX[i%3]-125,y:GY[i/3|0]-195,scale:0});tl.to(gd,{scale:1,duration:.5,ease:"back.out(1.8)"},16.42+i*.035);
  const lb=el(S,"lab",{left:GX[i%3]-170+"px",width:"340px",top:GY[i/3|0]+72+"px",fontSize:f[1].length>18?"27px":"29px"});lb.textContent=f[1];tl.fromTo(lb,{opacity:0,y:24},{opacity:1,y:0,duration:.35,ease:"power3.out"},16.62+i*.035);return{w,e}});
 const car={_p:-3.2,_g:0,_i:0,_t:0,draw(){cups.forEach((c,i)=>{let u=((i-this._p)%N+N)%N;if(u>N/2)u-=N;const a=Math.abs(u),x=540+Math.sign(u)*cat(X,a),y=cat(Y,a),h=cat(H,a),s=h/655,ap=cl(this._i*1.9-i*.1),ea=1-Math.pow(1-ap,3);
   const g=ss(this._g*1.55-(i%3+(i/3|0))*.13),bob=Math.sin(this._t*2.6+i*1.3)*(1-g)*(a<.5?7:5),G2=cl(this._g*3-2)*Math.sin(this._t*5-i*.7)*7;
   const gx=GX[i%3],gy=GY[i/3|0]+44,gs=(F[i][0]==="d8"?.42:.345);
   const px=mix(x,gx,g),py=mix(y+(1-ea)*900+bob,gy+G2,g)-Math.sin(g*Math.PI)*60,sc=mix(s*(F[i][0]==="d8"&&a>=.5?1.15:1),gs,g)*mix(.3,1,ea);
   c.w.style.transform=`translate(${px}px,${py}px) rotate(${(1-ea)*(u<0?-40:40)+Math.sin(g*Math.PI)*(u<0?-14:14)}deg) scale(${sc})`;c.w.style.zIndex=g>.5?6:Math.round(20-a*3);c.w.style.opacity=ap>0?1:0;const bl=g>.2?0:a>2.4?2.2:0;c.e.style.filter=bl?`blur(${(bl/s)*.55}px)`:"none"})}};
 [["phi","_p"],["grid","_g"],["intro","_i"],["time","_t"]].forEach(([k,q])=>Object.defineProperty(car,k,{get(){return this[q]},set(v){this[q]=v;this.draw()}})); car.draw();
 tl.fromTo(car,{time:0},{time:15.4,duration:15.4,ease:"none"},4.6).fromTo(car,{intro:0},{intro:1,duration:1.25,ease:"none"},4.62);
 tl.fromTo(car,{phi:-3.2},{phi:0,duration:1.75,ease:"power3.inOut"},4.95);
 for(let i=1;i<N;i++)tl.to(car,{phi:i,duration:.5,ease:"back.inOut(1.25)"},at[i]-.36);
 tl.to(disc,{scale:0,duration:.4,ease:"power3.in"},16.2); tl.to(car,{grid:1,duration:1.0,ease:"power2.inOut"},16.22);
 /* ring that hugs the front cup */
 const ringF=["magenta","gold","cyan"].map(c=>new Ring(S,c,{x:540,y:1330,s:560,tilt:72,o:0,z:[4,24]}));
 F.forEach((f,i)=>{const r=ringF[i%3],a=at[i];tl.set(r,{o:1},a-.12).fromTo(r,{y:1500,s:200,roll:i%2?-10:10},{y:1330,s:560,roll:i%2?8:-8,duration:.42,ease:"back.out(1.6)",immediateRender:false},a-.12);const z=i<8?at[i+1]-.14:16.2;tl.to(r,{y:740,s:120,duration:.24,ease:"power2.in"},z-.24).set(r,{o:0},z);
  new Burst(S,[f[4]],{x:540,y:1230,n:14,seed:20+i,v:[650,1250],g:2300,size:f[4][0]==="g"?[54,96]:[26,62],life:1.0,dir:-90,spread:150,z:i%2?3:25}).go(tl,a-.04);
  const n=text(S,f[1],{y:398,size:f[1].length>16?80:92}),s=el(S,"sub",{top:"510px",zIndex:5});s.textContent=f[2];rise(tl,n,a-.12,{s:.012,d:.4});tl.fromTo(s,{opacity:0,y:22},{opacity:1,y:0,duration:.3,ease:"power3.out"},a+.05);const x=i<8?at[i+1]-.24:16.12;drop(tl,n,x-.06,{s:.003,d:.18});tl.to(s,{opacity:0,y:-18,duration:.16},x-.04)});
 const hq=text(S,"What's your sip?",{y:402,size:100}); rise(tl,hq,16.45,{s:.015}); drop(tl,hq,T.s3-.28);
 tl.to(S,{y:1920,duration:.55,ease:"expo.in"},T.s3-.4);
}

/* ---------- 3. Korean: a giant wheel swings each dish up ---------- */
{const S=$("#s3"); show(S,T.s3-.3,T.s4+.35);
 const big=text(S,"GO|KOREAN",{y:760,size:212}); big.style.lineHeight="1.02"; rise(tl,big,T.s3+.12,{s:.035,d:.6}); tl.fromTo(big,{scale:1},{scale:1.05,duration:1.1,ease:"none"},T.s3+.5);
 drop(tl,big,19.18,{s:.008,d:.2});
 new Burst(S,["g-chilli","p-red","p-orange","g-chilli","p-gold"],{x:540,y:980,n:22,seed:5,v:[900,1500],g:1500,size:[60,150],life:1.3,z:4,blur:5}).go(tl,T.s3+.3);
 const disc=el(S,"a disc",{width:"800px",height:"800px",zIndex:0,background:"#FFE0D6"}); gsap.set(disc,{x:140,y:600,scale:0}); tl.to(disc,{scale:1,duration:.6,ease:"back.out(1.3)"},19.3);
 const W=el(S,"a",{width:"0px",height:"0px",zIndex:3}); gsap.set(W,{x:540,y:2300,rotation:72});
 const D=[["f1",1040,"Fiery Ramen","Kimchi  ·  Gochujang  ·  Dan Dan",19.62,"magenta","#FFE0D6",147,1330],["f2t",690,"Ramen Corn Dogs","Cheese Ramen  ·  Cheese Pull  ·  Peri Peri",20.8,"gold","#FFEFC9",0,1300,700],["f3",900,"Gochujang Momos","Paneer  ·  K-Spice Fire  ·  Chilli Cheese",22.72,"cyan","#FFD9DC"]];
 const shd=el(S,"a sh",{width:"760px",height:"110px",zIndex:1}); gsap.set(shd,{x:160,y:1330,opacity:0}); tl.to(shd,{opacity:1,duration:.3},19.7);
 const r3=D.map(d=>new Ring(S,d[5],{x:540,y:1200,s:1000,tilt:72,o:0,z:[2,5]}));
 D.forEach((d,i)=>{const h=el(W,"a",{width:"0px",height:"0px"}); gsap.set(h,{rotation:i*62}); const e=img(h,d[0],{w:d[1],x:d[7]||0,y:-1290});
  const a=d[4]; tl.to(W,{rotation:-i*62,duration:.62,ease:"back.out(1.15)"},a-.3); if(i)tl.to(disc,{backgroundColor:d[6],duration:.3},a-.2);
  tl.fromTo(e,{scale:.72},{scale:1,duration:.6,ease:"back.out(1.6)"},a-.22).to(e,{scale:1.05,rotation:i===1?3:-2,duration:(D[i+1]?D[i+1][4]:25.5)-a-.62,ease:"none"},a+.4);
  const r=r3[i],z=D[i+1]?D[i+1][4]-.3:25.35; tl.set(r,{o:1},a-.16).fromTo(r,{s:240,roll:20,y:1480},{s:d[9]||1000,roll:-7,y:d[8]||1200,duration:.5,ease:"back.out(1.4)",immediateRender:false},a-.16).to(r,{roll:7,tilt:66,duration:z-a-.4,ease:"sine.inOut"},a+.36).to(r,{s:160,y:900,duration:.22,ease:"power2.in"},z-.2).set(r,{o:0},z+.02);
  new Burst(S,i===1?["p-gold","p-orange","g-paneer"]:i?["p-red","g-chilli","g-capsicum"]:["g-chilli","p-red","p-orange"],{x:540,y:1160,n:16,seed:40+i,v:[800,1500],g:2200,size:[40,110],life:1.1,spread:170,z:i===1?2:6}).go(tl,a);
  const n=text(S,d[2],{y:398,size:94}),s=el(S,"sub",{top:"510px",zIndex:5}); s.textContent=d[3]; rise(tl,n,a-.08,{s:.014,d:.42}); tl.fromTo(s,{opacity:0,y:22},{opacity:1,y:0,duration:.3,ease:"power3.out"},a+.14); const x=D[i+1]?D[i+1][4]-.26:25.38; drop(tl,n,x-.06,{s:.004,d:.2}); tl.to(s,{opacity:0,y:-18,duration:.18},x-.04)});
 tl.to(W,{rotation:-124-60,duration:.5,ease:"power3.in"},25.32).to([disc,shd],{scale:0,duration:.35,ease:"power3.in"},25.38);
}

/* ---------- 4. pizza rolls in and opens like a flower ---------- */
{const S=$("#s4"); show(S,T.s4-.35,T.s5+.3);
 const cy=1085,R=700,bd=img(S,"board",{w:950,x:540,y:cy,z:2}),wrap=el(S,"a",{width:R+"px",height:R+"px",zIndex:4}); gsap.set(wrap,{x:540-R/2,y:cy-R/2,transformOrigin:"50% 50%"});
 const arcs=[[1006,16,0],[1046,9,60]].map(([d,w,o])=>{const e=el(S,"a arc",{width:d+"px",height:d+"px",zIndex:1});e.style.setProperty("--w",w+"px");gsap.set(e,{x:540-d/2,y:cy-d/2,rotation:o,scale:0});return e});
 tl.fromTo(bd,{scale:0,rotation:-40},{scale:1,rotation:0,duration:.55,ease:"back.out(1.5)"},25.62);
 const sp=el(wrap,"a",{width:R+"px",height:R+"px"}); gsap.set(sp,{transformOrigin:"50% 50%"});
 tl.fromTo(wrap,{x:1250,rotation:0},{x:540-R/2,rotation:-420,duration:.85,ease:"power3.out"},25.62);
 tl.fromTo(sp,{rotation:0},{rotation:-46,duration:3.6,ease:"none"},26.4);
 const n=PIZZA_CUTS.length; for(let i=0;i<n;i++){const w=el(sp,"wedge",{backgroundImage:"url(assets/img/f4.webp)"}),p=["50% 50%"],a0=PIZZA_CUTS[i],da=((PIZZA_CUTS[(i+1)%n]-a0+360)%360)||360;for(let k=0;k<=6;k++){const a=(a0+da*k/6)*Math.PI/180;p.push(`${50+75*Math.cos(a)}% ${50+75*Math.sin(a)}%`)}w.style.clipPath=`polygon(${p.join(",")})`;
  const m=(a0+da/2)*Math.PI/180,o={x:Math.cos(m)*40,y:Math.sin(m)*40};
  tl.to(w,{...o,duration:.5,ease:"back.out(2.6)"},26.52+i*.035).to(w,{x:o.x*.35,y:o.y*.35,duration:.4,ease:"power2.inOut"},27.6+i*.03).to(w,{x:o.x*1.25,y:o.y*1.25,duration:.45,ease:"back.out(2)"},28.05+i*.03)}
 arcs.forEach((e,i)=>tl.to(e,{scale:1,rotation:i?-200:240,duration:.9,ease:"back.out(1.2)"},26.4+i*.06).to(e,{rotation:i?-420:470,duration:2.6,ease:"none"},27.3+i*.06));
 new Burst(S,["g-basil","g-olive","g-tomato","g-capsicum","g-paneer","g-chilli"],{x:540,y:cy,n:24,seed:61,v:[900,1600],g:1300,size:[60,130],life:1.35,z:6,blur:4}).go(tl,26.5);
 const h=text(S,"Pizza, 5 ways",{y:386,size:104}); rise(tl,h,25.9);
 ["Double Cheese Margherita","Corn & Cheese","K-Pop","Garden Fresh Veg","Tandoori Paneer"].forEach((t,i)=>{const p=el(S,"pill",{top:"520px",zIndex:9,fontSize:"40px",lineHeight:"50px",padding:"7px 34px"}); p.textContent=t; const a=26.62+i*.56; gsap.set(p,{xPercent:-50}); tl.fromTo(p,{y:70,opacity:0,scale:.8},{y:0,opacity:1,scale:1,duration:.26,ease:"back.out(1.8)"},a); if(i<4)tl.to(p,{y:-60,opacity:0,scale:.85,duration:.16,ease:"power2.in"},a+.42)});
 drop(tl,h,T.s5-.38); tl.to(S.querySelectorAll(".pill"),{scale:0,duration:.25,ease:"power2.in"},T.s5-.36);
 tl.to(wrap,{scale:0,rotation:-700,duration:.45,ease:"power3.in"},T.s5-.42).to(bd,{scale:0,duration:.35,ease:"power3.in"},T.s5-.36).to(arcs,{scale:0,duration:.35,ease:"power3.in"},T.s5-.38);
}

/* ---------- 5. burger and sandwich, layer by layer ---------- */
{const S=$("#s5"); show(S,T.s5-.2,T.s6+.35);
 const disc=el(S,"a disc",{width:"760px",height:"760px",zIndex:0,background:"#FFEBC2"}); gsap.set(disc,{x:160,y:700,scale:0}); tl.to(disc,{scale:1,duration:.5,ease:"back.out(1.5)"},T.s5-.1).to(disc,{backgroundColor:"#DEF4CF",duration:.3},31.95);
 const h1=text(S,"Stacked high",{y:396,size:116}),h2=text(S,"Layer by layer",{y:396,size:112}); rise(tl,h1,30.72); drop(tl,h1,31.72); rise(tl,h2,32.9); 
 const stack=(key,scale,xs)=>{const M=LAYERS[key],g=el(S,"a",{width:"0px",height:"0px",zIndex:4}),n=M.length; const e=M.map((m,i)=>{const q=img(g,m.k,{w:m.w*scale,x:m.dx*scale,y:0,z:20-i});q.shut=m.shut*scale-q.H/2;q.open=m.open*scale-q.H/2;return q});return{g,e,n}};
 const B=stack("burger",LSC.burger), W=stack("sandwich",LSC.sandwich);
 const s1=el(S,"a sh",{width:"640px",height:"100px",zIndex:1}),s2=el(S,"a sh",{width:"640px",height:"100px",zIndex:1}); gsap.set([s1,s2],{x:220,y:1398,scale:0});
 const flag=(x,z)=>{const f=img(S,"flag",{h:235,x:540,y:x,b:1,z});gsap.set(f,{rotation:0});return f};
 /* burger: layers are tossed in from both sides, clear of the logo, and squash together */
 gsap.set(B.g,{x:540,y:1080}); tl.to(s1,{scale:1,duration:.4},30.05);
 [...B.e].reverse().forEach((e,i)=>{const a=30.02+i*.13,bx=gsap.getProperty(e,"x"); tl.fromTo(e,{x:bx+(i%2?1050:-1050),rotation:i%2?40:-40},{x:bx,rotation:0,duration:.34,ease:"power2.out"},a).fromTo(e,{y:e.shut-190},{y:e.shut,duration:.34,ease:"power3.in"},a).to(e,{scaleY:.86,scaleX:1.05,duration:.06},a+.34).to(e,{scaleY:1,scaleX:1,duration:.3,ease:"elastic.out(1.2,.5)"},a+.4)});
 const f1=flag(LAYERS.flagB,3), f2=flag(LAYERS.flagS,7); const fy=e=>gsap.getProperty(e,"y");
 const q1=fy(f1),q2=fy(f2); tl.fromTo(f1,{y:q1-150,opacity:0},{y:q1,opacity:1,duration:.3,ease:"power3.in"},31.0).to(f1,{rotation:5,duration:.08},31.3).to(f1,{rotation:0,duration:.5,ease:"elastic.out(1,.35)"},31.38);
 /* it opens for a beat, then swaps for the sandwich */
 const rb=new Ring(S,"magenta",{x:540,y:1310,s:200,tilt:70,o:0,z:[2,6]}); tl.set(rb,{o:1},31.0).to(rb,{s:860,duration:.45,ease:"back.out(1.6)"},31.0).to(rb,{roll:-8,duration:.7},31.45).to(rb,{y:800,s:20,duration:.25,ease:"power2.in"},31.86).set(rb,{o:0},32.12);
 tl.to([B.g,f1],{x:"-=1100",rotation:-25,duration:.42,ease:"power3.in"},31.72).to(s1,{scale:0,duration:.3},31.72);
 gsap.set(W.g,{x:540,y:1080}); tl.to(s2,{scale:.8,opacity:.7,duration:.4},32.05);
 W.e.forEach((e,i)=>{const bx=gsap.getProperty(e,"x");tl.fromTo(e,{x:bx+(i%2?1100:-1100),y:e.open,rotation:i%2?50:-50},{x:bx,y:e.open,rotation:i%2?3:-3,duration:.55,ease:"back.out(1.25)"},31.88+i*.05);tl.to(e,{y:e.open+(i%2?14:-14),duration:.6,ease:"sine.inOut"},32.7)});
 [...W.e].reverse().forEach((e,i)=>{const a=33.12+i*.1;tl.to(e,{y:e.shut,rotation:0,duration:.24,ease:"power3.in"},a).to(e,{scaleY:.88,duration:.05},a+.24).to(e,{scaleY:1,duration:.25,ease:"elastic.out(1.1,.5)"},a+.29)}); tl.to(s2,{scale:1,opacity:1,duration:.5},33.2).to(W.g,{scale:1.4,duration:.55,ease:"back.out(1.5)"},33.66);
 const ez=33.12+W.n*.1+.2; tl.fromTo(f2,{y:q2-150,opacity:0},{y:q2,opacity:1,duration:.26,ease:"power3.in"},ez).to(f2,{rotation:-5,duration:.08},ez+.26).to(f2,{rotation:0,duration:.5,ease:"elastic.out(1,.35)"},ez+.34);
 const rs=new Ring(S,"cyan",{x:540,y:1310,s:200,tilt:70,o:0,z:[2,30]}); tl.set(rs,{o:1},ez).to(rs,{s:880,duration:.4,ease:"back.out(1.6)"},ez).to(rs,{roll:8,duration:.5},ez+.4).to(rs,{s:1,duration:.25,ease:"power2.in"},T.s6-.3).set(rs,{o:0},T.s6-.04);
 new Burst(S,["g-basil","g-tomato","g-capsicum","g-paneer"],{x:540,y:1080,n:16,seed:71,v:[800,1300],g:2000,size:[50,110],life:1,spread:200,z:2}).go(tl,30.95);
 new Burst(S,["g-mint","g-tomato","g-paneer","g-basil"],{x:540,y:1080,n:16,seed:72,v:[800,1300],g:2000,size:[50,110],life:1,spread:200,z:2}).go(tl,ez);
 drop(tl,h2,T.s6-.3); tl.to([W.g,f2],{y:"+=1300",duration:.36,ease:"power3.in"},T.s6-.3).to([disc,s2],{scale:0,duration:.32,ease:"power3.in"},T.s6-.28);
}

/* ---------- 6. sides and sweets, three quick hits ---------- */
{const S=$("#s6"); show(S,T.s6-.15,T.s7+.4);
 [["f7",400,305,715,"Honey|Chilli|Fries",35.02,"#FFE0D6","magenta",590,566,82],["f8",372,752,1068,"Waffles",36.2,"#F2E0CD","gold",84,1016,92],["f9",400,305,1410,"Sundaes",36.98,"#FFD5DB","cyan",590,1358,90]].forEach(([k,h,x,y,t,a,c,rc,lx,ly,fs],i)=>{
  const d=el(S,"a disc",{width:"400px",height:"400px",zIndex:1,background:c}); gsap.set(d,{x:x-200,y:y-200}); tl.fromTo(d,{scale:0},{scale:1,duration:.45,ease:"back.out(1.7)"},a-.2);
  const r=new Ring(S,rc,{x,y,s:60,tilt:74,o:0,z:[2,2]}); tl.set(r,{o:1},a-.14).to(r,{s:452,tilt:0,roll:i%2?60:-60,duration:.6,ease:"back.out(1.6)"},a-.14).to(r,{roll:i%2?100:-100,tilt:16,duration:T.s7-a-.75,ease:"sine.inOut"},a+.46);
  const e=img(S,k,{h,x,y:y-14,z:4}); tl.fromTo(e,{scale:0,rotation:i%2?50:-50},{scale:1,rotation:0,duration:.5,ease:"back.out(1.9)"},a-.16).to(e,{scale:1.06,rotation:i%2?-3:3,duration:T.s7-a-.7,ease:"none"},a+.34);
  const n=text(S,t,{y:ly,size:fs,z:6}); n.style.left=lx+"px";n.style.width="auto";n.style.textAlign="left"; rise(tl,n,a+.02,{s:.02,d:.42});
  new Burst(S,[["g-chilli","p-red"],["g-cookie","p-gold"],["g-straw","g-cookie"]][i],{x,y,n:12,seed:80+i,v:[600,1100],g:1900,size:[40,90],life:.95,z:3}).go(tl,a);
  tl.to([d,e],{scale:0,duration:.3,ease:"power3.in"},T.s7-.32+i*.03).to(r,{s:1,duration:.28,ease:"power3.in"},T.s7-.32+i*.03).set(r,{o:0},T.s7+.02+i*.03); drop(tl,n,T.s7-.36);
 });
}

/* ---------- 7. the whole menu circles the logo ---------- */
{const S=$("#s7"); show(S,T.s7-.1);
 const keys=["d1","f1","d4","f5a","d7","f4","d6","f2t","d9","f6a","d5","f9","d8","f3"],sz=[116,320,108,170,104,236,108,176,122,176,138,150,230,250];
 const O=keys.map((k,i)=>{const e=img(S,k,{w:sz[i],x:0,y:0});return{e,h:e.H,w:sz[i]}});
 const orb={_a:0,_r:0,_t:0,draw(){O.forEach((q,i)=>{const th=this._a+i/O.length*Math.PI*2,x=540+Math.cos(th)*445*this._r,y=905+Math.sin(th)*600*this._r,dep=(Math.sin(th)+1)/2,s=mix(.66,1.12,Math.abs(Math.sin(th)))*cl(this._r*1.6),bob=Math.sin(this._t*2+i)*8;q.e.style.transform=`translate(${x-q.w/2}px,${y-q.h/2+bob}px) rotate(${Math.cos(th)*10}deg) scale(${s})`;q.e.style.zIndex=Math.round(10+dep*10)})}};
 [["ang","_a"],["rad","_r"],["time","_t"]].forEach(([k,q])=>Object.defineProperty(orb,k,{get(){return this[q]},set(v){this[q]=v;this.draw()}})); orb.draw();
 tl.fromTo(orb,{rad:0},{rad:1,duration:1.0,ease:"back.out(1.25)"},T.s7+.1).fromTo(orb,{time:0},{time:5.6,duration:5.6,ease:"none"},T.s7);
 tl.fromTo(orb,{ang:-2.6},{ang:.15,duration:1.6,ease:"power3.out"},T.s7+.1).to(orb,{ang:.95,duration:END-T.s7-1.7,ease:"none"},T.s7+1.7);
 [[800,14,0],[846,8,70],[884,5,150]].forEach(([d,w,o],i)=>{const e=el(S,"a arc",{width:d+"px",height:d+"px",zIndex:3});e.style.setProperty("--w",w+"px");gsap.set(e,{x:540-d/2,y:905-d/2,rotation:o,scale:0});tl.to(e,{scale:1,rotation:o+(i%2?-260:260),duration:1.1,ease:"back.out(1.3)"},T.s7+.1+i*.06).to(e,{rotation:o+(i%2?-620:620),duration:END-T.s7-1.3,ease:"none"},T.s7+1.25+i*.06)});
 const glow=el(S,"a disc",{width:"900px",height:"900px",zIndex:2,background:"radial-gradient(closest-side,#fff 62%,rgba(255,255,255,0))"}); gsap.set(glow,{x:90,y:455,scale:0}); tl.to(glow,{scale:1,duration:.6},T.s7+.15);
 new Burst(S,["p-magenta","p-gold","p-cyan","p-dark","g-mint","g-chilli","g-straw","g-cookie"],{x:540,y:905,n:34,seed:91,v:[900,1700],g:1000,size:[40,120],life:1.4,z:25,blur:4}).go(tl,T.s7+.15);
 const h=text(S,"Come hungry!",{y:662,size:86,z:26}); rise(tl,h,40.42);
 const p=el(S,"pill",{top:"1056px",zIndex:26,fontSize:"38px",lineHeight:"56px",padding:"10px 36px"}); p.textContent="@bigscoopcafe.shivamogga"; gsap.set(p,{xPercent:-50}); tl.fromTo(p,{scale:0},{scale:1,duration:.5,ease:"back.out(1.7)"},39.5);
 const a=el(S,"sub",{top:"1138px",zIndex:26,fontWeight:600,fontSize:"34px"}); a.textContent="Kuvempu Nagar, Shivamogga"; tl.fromTo(a,{opacity:0,y:20},{opacity:1,y:0,duration:.4,ease:"power3.out"},39.75);
}
tl.shiftChildren(HOLD,true,T.s3-.45);
window.__timelines=window.__timelines||{};window.__timelines["main"]=tl;
})();

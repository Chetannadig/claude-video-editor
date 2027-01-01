/* every time is in seconds and locked to the hum of the audio */
const ui=document.getElementById("ui"),tag=document.getElementById("tag"),tl=gsap.timeline({paused:true});
const f=n=>n/30;                                                   // cut points are whole frames
function add(cls,html,css){const e=document.createElement("div");e.className=cls;e.innerHTML=html;Object.assign(e.style,css||{});ui.appendChild(e);gsap.set(e,{autoAlpha:0});return e}
const on=(e,a,b)=>{tl.set(e,{autoAlpha:1},a);if(b)tl.set(e,{autoAlpha:0},b)};

/* ---- hook: the dry "Hmm.." reply ---- */
const ask=add("bub out","Where are we eating?",{right:"60px",top:"520px",fontSize:"70px",transformOrigin:"100% 100%"});
gsap.set(ask,{autoAlpha:1}); tl.to(ask,{y:-14,duration:3.2,ease:"none"},0);
const say=(t,a,b,o={})=>{const e=add("say",t,{top:"880px",...o});on(e,a,b);tl.fromTo(e,{scale:.86,y:16},{scale:1,y:0,duration:.16,ease:"back.out(2)"},a);return e};
const w1=say("When I say",0,.68); gsap.set(w1,{autoAlpha:1});
const dry=(a,top,keep,at=840)=>{const e=add("bub in","Hmm..",{left:"70px",top:at+"px",fontSize:"176px",lineHeight:"1.1",padding:"30px 66px",borderRadius:"70px",borderBottomLeftRadius:"16px",transformOrigin:"0% 100%"});on(e,a);tl.fromTo(e,{scale:.2},{scale:1,duration:.22,ease:"back.out(1.9)"},a).to(e,{scale:.38,y:top-at,duration:.2,ease:"power3.inOut"},keep);return e};
const b1=dry(.69,604,1.26); say("It's not",1.36,2.06); const b2=dry(2.10,712,2.94,884);
const w3=say("It's",3.06,f(103),{fontSize:"270px",top:"830px"}); tl.to(w3,{scale:1.5,duration:.2,ease:"power2.in"},3.22);
tl.to([ask,b1,b2],{autoAlpha:0,duration:.14},3.06).set([ask,b1,b2],{autoAlpha:0},f(102));

/* ---- one "Hmm" per dish: font, size, colour, outline, glow ---- */
const H=[
 [103,142,"Hmmm...","Shrikhand",250,"#fff","#5B1FB8","#B14CFF","Boba"],
 [142,155,"Hmmm...","Chango",190,"#E9FBFF","#0A56A8","#1FC3FF","Popping Boba Fizz"],
 [155,167,"Hmmm...","Pacifico",220,"#FFE3EE","#8E0A3C","#FF3F7F","Popping Boba Fizz"],
 [167,179,"Hmmm...","Lobster",260,"#FFF3DD","#4A2412","#FFB55E","Shakes"],
 [179,197,"Hmmm...","Titan One",220,"#FFD93B","#9C1C0C","#FF7A1F","Burgers"],
 [197,215,"Hmmm...","Oleo",260,"#FFF7E6","#9A3B06","#FF9D2E","Sandwiches"],
 [215,253,"Hmmm...","Ultra",190,"#FFF1C9","#A3130B","#FF5A1F","Pizza"],
 [253,290,"Hmmm...","Righteous",250,"#FFE9DC","#A30A0A","#FF2E1F","Korean Ramen"],
 [290,302,"Hmmm...","Chicle",270,"#FFE45C","#7A2E05","#FFA51F","Corn Dogs"],
 [302,314,"Hmmm...","Playball",260,"#FFF2EC","#7E150C","#FF6A3D","Momos"],
 [314,326,"Hmmm...","Bagel",230,"#FFF0B8","#B14A05","#FF8A1F","Fries"],
 [326,363,"ಹ್ಮ್ಮ್...","Tamma",230,"#fff","#5B1FB8","#B14CFF",""],
];
let lastLab=null;
const FIT={"Shrikhand": 0.205, "Chango": 0.166, "Pacifico": 0.26, "Lobster": 0.281, "Titan One": 0.22, "Oleo": 0.252, "Ultra": 0.181, "Righteous": 0.265, "Chicle": 0.341, "Playball": 0.287, "Bagel": 0.252, "Tamma": 0.198};
H.forEach(([a,b,t,font,size,col,edge,glow,label],i)=>{
  size=(font==="Tamma"?700:800)*FIT[font]; const kn=font==="Tamma", yc=kn?1235:1322; const chars=[...new Intl.Segmenter("kn",{granularity:"grapheme"}).segment(t)].map(s=>s.segment), A=f(a),B=f(b),D=B-A, big=D>1;
  const e=add("hmm",chars.map(c=>`<span>${c}</span>`).join(""),{top:(yc-size*.575)+"px",width:"1030px",fontFamily:`"${font}"`,fontSize:size+"px",color:col,WebkitTextStroke:`14px ${edge}`,paintOrder:"stroke fill",filter:`drop-shadow(0 0 20px ${glow}) drop-shadow(0 7px 8px rgba(0,0,0,.30))`});
  on(e,A,B); tl.fromTo(e,{scale:big?1.3:1.22,rotation:i%2?-4:4},{scale:1,rotation:i%2?1.5:-1.5,duration:.2,ease:"back.out(1.8)"},A).to(e,{scale:big?1.06:1.03,rotation:0,duration:D-.2,ease:"none"},A+.2);
  /* the letters hum: a wave runs through them */
  [...e.children].forEach((s,k)=>{tl.fromTo(s,{y:0},{y:-size*.085,duration:.15,ease:"sine.inOut",repeat:Math.max(1,Math.round(D/.15)-1),yoyo:true},A+.03*k)});
  if(label){const l=add("lab",`<b>${label}</b>`,{top:"1452px",width:"1030px"}); on(l,A,B);
  if(label!==lastLab) tl.fromTo(l,{y:-26,scale:.8},{y:0,scale:1,duration:.18,ease:"back.out(2)"},A+.03)} lastLab=label;
});

/* ---- silence, then the hit: the logo lands on it ---- */
const HIT=12.6;
tl.to(tag,{scale:.9,duration:.4,ease:"power2.in"},HIT-.42).to(tag,{scale:2.55,y:330,duration:.17,ease:"power4.out"},HIT).to(tag,{scale:2.4,duration:.5,ease:"elastic.out(1,.45)"},HIT+.17).to(tag,{scale:2.46,duration:2.9,ease:"none"},HIT+.67);
const q=add("end","What's your <span style='font-family:Shrikhand;font-weight:400;color:#FFC93C'>Hmm?</span>",{top:"850px",fontSize:"96px",fontWeight:"800",textShadow:"0 4px 24px rgba(0,0,0,.5)"});
on(q,13.0); tl.fromTo(q,{y:50,opacity:0},{y:0,opacity:1,duration:.32,ease:"power3.out"},13.0);
const send=add("bub out","Send this to your \u201CHmm..\u201D friend",{left:"540px",top:"1030px",fontSize:"52px",transformOrigin:"100% 100%"});
gsap.set(send,{xPercent:-50}); on(send,13.5); tl.fromTo(send,{scale:.3},{scale:1,duration:.3,ease:"back.out(1.7)"},13.5);
const loc=add("end",`<svg width="46" height="58" viewBox="0 0 46 58" style="vertical-align:-10px;margin-right:16px"><path fill="#FFC93C" d="M23 0C10 0 0 10 0 23c0 16 23 35 23 35s23-19 23-35C46 10 36 0 23 0zm0 32a9.500 9.500 0 1 1 0-19 9.500 9.500 0 0 1 0 19z"/></svg>Kuvempu Nagar, Shivamogga`,{top:"1200px",fontSize:"54px",fontWeight:"700",textShadow:"0 3px 18px rgba(0,0,0,.6)"});
on(loc,13.95); tl.fromTo(loc,{y:36,opacity:0},{y:0,opacity:1,duration:.3,ease:"power3.out"},13.95);
tl.set({}, {}, 16.2);
window.__timelines=window.__timelines||{}; window.__timelines.main=tl;

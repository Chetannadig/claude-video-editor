/* Motion kit. Every value is set through properties, so any frame can be drawn from the timeline position alone. */
(function(){
const COL=["#F03CE0","#F8B820","#22D8E8"], cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)), mix=(a,b,t)=>a+(b-a)*t, ss=t=>{t=cl(t);return t*t*(3-2*t)};
const rng=a=>()=>{a=(a+0x6d2b79f5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296};
const $=s=>document.querySelector(s);
function el(p,cls,css){const e=document.createElement("div");e.className=cls;Object.assign(e.style,css||{});p.appendChild(e);return e}
/* image placed by its centre (or its base, with b:1) */
function img(p,k,o={}){const d=DIM[k]||DIM.d1,e=document.createElement("img");e.className="a";e.src="assets/img/"+(DIM[k]?k:"d1")+".webp";const w=o.w||o.h*d[0]/d[1],h=w*d[1]/d[0];e.width=Math.round(w);e.height=Math.round(h);e.style.width=w+"px";e.style.height=h+"px";e.style.zIndex=o.z??"auto";p.appendChild(e);gsap.set(e,{x:(o.x??540)-w/2,y:(o.y??960)-(o.b?h:h/2),transformOrigin:o.b?"50% 100%":"50% 50%"});e.W=w;e.H=h;return e}
/* headline: letters rise from a mask, every O is a ring from the logo */
let oi=0;
function text(p,s,o={}){const e=el(p,"t"+(s===s.toUpperCase()?" up":""),{top:o.y+"px",fontSize:(o.size||100)+"px",zIndex:o.z??5,color:o.color||""});
  s.split("|").forEach((ln,li)=>{const L=el(e,"");ln.split(" ").forEach((w,i)=>{if(i)L.appendChild(document.createTextNode(" "));const m=document.createElement("span");m.className="m";[...w].forEach(ch=>{const c=document.createElement("span");c.className="c";if((ch==="o"||ch==="O")&&!o.plain){const r=document.createElement("span");r.className="o";r.style.setProperty("--o",COL[oi++%3]);c.appendChild(r)}else c.textContent=ch;m.appendChild(c)});L.appendChild(m)})});
  e.ch=e.querySelectorAll(".c");e.ws=e.querySelectorAll(".m");return e}
function rise(tl,e,at,o={}){tl.fromTo(e.ch,{yPercent:130},{yPercent:0,duration:o.d||.55,ease:o.ease||"back.out(1.5)",stagger:o.s??.022},at)}
function drop(tl,e,at,o={}){tl.to(e.ch,{yPercent:-130,duration:o.d||.28,ease:"power2.in",stagger:o.s??.008},at)}
/* 3D ring: 36 rendered tilts; the lower half passes in front, the upper half behind */
class Ring{constructor(p,c,o={}){const z=o.z||[1,5];this.v={x:540,y:960,s:600,tilt:0,roll:0,o:1,...o};this.b=el(p,"a ring",{zIndex:z[0]});this.f=el(p,"a ring",{zIndex:z[1]});for(const e of[this.b,this.f]){e.style.backgroundImage=`url(assets/img/ring-${c}.webp)`;e.style.width=e.style.height="560px"}this.b.style.clipPath="inset(0 0 49.9% 0)";this.f.style.clipPath="inset(50% 0 0 0)";this.u()}
  u(){const v=this.v,i=cl(Math.round(v.tilt/2.2),0,35),bp=`${(i%6)*20}% ${Math.floor(i/6)*20}%`;for(const e of[this.b,this.f]){e.style.backgroundPosition=bp;e.style.opacity=v.o;e.style.visibility=v.o<=0||v.s<2?"hidden":"inherit";e.style.transform=`translate(${v.x-280}px,${v.y-280}px) rotate(${v.roll}deg) scale(${v.s/510})`}}}
["x","y","s","tilt","roll","o"].forEach(k=>Object.defineProperty(Ring.prototype,k,{get(){return this.v[k]},set(n){this.v[k]=n;this.u()}}));
/* things thrown from a point, with gravity; animate .t in seconds */
class Burst{constructor(p,keys,o){this.o={x:540,y:960,n:12,seed:1,v:[700,1300],g:1500,size:[40,90],life:1.4,spread:360,dir:-90,spin:300,z:4,blur:0,...o};const R=rng(this.o.seed);this.it=[];for(let i=0;i<this.o.n;i++){const k=keys[i%keys.length],s=mix(...this.o.size,R()),e=img(p,k,{w:s,x:0,y:0,z:this.o.z});if(this.o.blur&&R()<.4)e.style.filter=`blur(${this.o.blur}px)`;const a=(this.o.dir+(this.o.spread===360?i/this.o.n*360+R()*20:(R()-.5)*this.o.spread))*Math.PI/180,v=mix(...this.o.v,R());this.it.push({e,s,h:e.H,vx:Math.cos(a)*v,vy:Math.sin(a)*v,r:R()*360,w:(R()-.5)*2*this.o.spin,d:R()*.06})}this._t=-1;this.t=-1}
  get t(){return this._t}set t(v){this._t=v;for(const q of this.it){const t=v-q.d,on=t>0&&t<this.o.life;q.e.style.visibility=on?"inherit":"hidden";if(!on)continue;const x=this.o.x+q.vx*t,y=this.o.y+q.vy*t+.5*this.o.g*t*t,s=cl(t/.12)*cl((this.o.life-t)/.18);q.e.style.transform=`translate(${x-q.s/2}px,${y-q.h/2}px) rotate(${q.r+q.w*t}deg) scale(${s})`}}
  go(tl,at){tl.fromTo(this,{t:0},{t:this.o.life+.1,duration:this.o.life+.1,ease:"none"},at)}}
/* pearls drifting at three depths, so white space never sits still */
class Drift{constructor(p,keys,o){this.o={n:9,seed:3,size:[22,70],sp:[-90,-30],z:0,...o};const R=rng(this.o.seed);this.it=[];for(let i=0;i<this.o.n;i++){const dep=R(),s=mix(...this.o.size,dep),e=img(p,keys[i%keys.length],{w:s,x:0,y:0,z:this.o.z});if(dep>.72)e.style.filter="blur(5px)";const side=i%2;this.it.push({e,s,x:side?mix(900,1090,R()):mix(-10,180,R()),y:R()*2100,v:mix(...this.o.sp,dep),p:R()*6.3})}this.t=0}
  get t(){return this._t}set t(v){this._t=v;for(const q of this.it){const y=((q.y+q.v*v)%2100+2100)%2100-90;q.e.style.transform=`translate(${q.x+Math.sin(v*.9+q.p)*22-q.s/2}px,${y-q.s/2}px)`}}}
window.K={COL,cl,mix,ss,rng,$,el,img,text,rise,drop,Ring,Burst,Drift};
})();

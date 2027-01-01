// node shot.js at t1 t2 ... | fx | range start end step   (env HM, OUT, SUB=1 for motion-blur subframes)
const {chromium}=require('playwright'),fs=require('fs');const D=__dirname;
(async()=>{const [mode,...a]=process.argv.slice(2);const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>/missing|ERR_FILE/.test(m.text())||console.log(m.text()));
await p.goto('file://'+D+'/web/r.html'+(process.env.HM?'?hm='+encodeURIComponent(process.env.HM):''));await p.evaluate(()=>ready.then(()=>1));
const info=await p.evaluate(()=>({S,V,SFX}));
if(mode=='fx'){fs.writeFileSync(D+'/sfx.json',JSON.stringify(info));console.log(info.SFX.length)}
if(mode=='at')for(const t of a){await p.evaluate(t=>seek(t),+t);await p.screenshot({path:`${D}/pv/${(+t).toFixed(2).padStart(5,'0')}.jpg`,type:'jpeg',quality:82})}
if(mode=='range'){const [s,e,st]=a.map(Number),O=process.env.OUT||'out';const t0=Date.now();
 for(let i=s;i<e;i+=st){const t=i/30;
  // fast action gets 3 sub-frames for natural motion blur
  const fast=process.env.SUB&&(Object.entries(info.S).some(([k,x])=>k!='hook'&&k!='end'&&t>x-.45&&t<x+.9)||info.SFX.some(f=>['thud','crunch','clink','ice','slam','whoosh','pop'].includes(f[1])&&t>f[0]-.36&&t<f[0]+.16));
  const fall=process.env.SUB&&(info.SFX.some(x=>['thud','ice','crunch','clink'].includes(x[1])&&t>x[0]-.32&&t<x[0]+.07)||(t>info.V.o499+1.48&&t<info.V.o499+2.2));
  const n=fall?8:fast?4:1;for(let k=0;k<n;k++){await p.evaluate(t=>seek(t),t+k/30*.55/n);await p.screenshot({path:`${D}/${O}/${String(i).padStart(4,'0')}_${k}.jpg`,type:'jpeg',quality:95})}}
 console.log('done',s,Math.round((Date.now()-t0)/1000)+'s')}
await b.close()})()

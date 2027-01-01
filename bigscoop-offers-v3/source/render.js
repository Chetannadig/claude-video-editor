// node render.js [outDir] [scale] [other name for the 399 offer]
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
(async()=>{
  const [,,out=path.join(__dirname,'..'),scale=2,hm]=process.argv;
  fs.mkdirSync(out,{recursive:true});
  const slug=(hm||'Happy Meal').toLowerCase().replace(/ /g,'-');
  const names=['carousel-1-cover','carousel-2-treat-treasure-499',`carousel-3-${slug}-399`,'carousel-4-quick-treat-299','carousel-5-dual-deal-199','carousel-6-solo-sips-79','poster-all-offers'+(hm?'-'+slug:'')];
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:+scale});
  await p.goto('file://'+path.join(__dirname,'posters.html')+(hm?'?hm='+encodeURIComponent(hm):''));
  await p.evaluate(()=>document.fonts.ready);await p.waitForLoadState('networkidle');
  const s=await p.$$('.s');
  for(let i=0;i<s.length;i++) if(!hm||i===2||i===6) await s[i].screenshot({path:path.join(out,names[i]+'.png')});
  await b.close();
})();

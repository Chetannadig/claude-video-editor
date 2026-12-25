const {chromium}=require('playwright'),path=require('path');(async()=>{const b=await chromium.launch(),scale=+process.argv[3]||2,out=process.argv[2]||path.join(__dirname,'..');
const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:scale});await p.goto('file://'+path.join(__dirname,'posters.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForLoadState('networkidle');
const n=['carousel-1-cover','carousel-2-rs499','carousel-3-rs399','carousel-4-rs299','carousel-5-rs199','carousel-6-rs79','poster-all-offers'];
const s=await p.$$('.s');for(let i=0;i<s.length;i++)await s[i].screenshot({path:path.join(out,n[i]+'.png')});await b.close()})()

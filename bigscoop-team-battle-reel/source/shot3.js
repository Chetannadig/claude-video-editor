const {chromium}=require('playwright'),fs=require('fs');const S=__dirname;
(async()=>{const [mode,...a]=process.argv.slice(2);const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text()));
await p.goto('file://'+S+'/web3/r.html'+(process.env.LOGO?'#logo':''));await p.evaluate(()=>ready.then(()=>1));
if(mode=='fx'){const f=await p.evaluate(()=>FXL);fs.writeFileSync(S+'/sfx3.json',JSON.stringify(f));console.log(f.length)}
if(mode=='at'){for(const t of a){await p.evaluate(t=>seek(t),+t);await p.screenshot({path:`${S}/pv3/${(+t).toFixed(2).padStart(5,'0')}.jpg`,type:'jpeg',quality:80})}}
if(mode=='range'){const [s,e,step]=a.map(Number);const t0=Date.now();for(let i=s;i<e;i+=step){await p.evaluate(t=>seek(t),i/30);await p.screenshot({path:`${S}/${process.env.OUT||'out3'}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:96})}console.log('done',s,Date.now()-t0)}
await b.close()})()

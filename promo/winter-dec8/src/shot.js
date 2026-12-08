const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const P=JSON.parse(fs.readFileSync('/tmp/w3/pages.json'));
const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const k of P){await p.goto('file:///tmp/w3/html/'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);
await p.locator('.c').screenshot({path:'/tmp/w3/out/'+k+'.jpg',type:'jpeg',quality:90});}
await b.close();})();

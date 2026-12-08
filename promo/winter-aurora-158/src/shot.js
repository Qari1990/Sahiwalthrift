const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const P=JSON.parse(fs.readFileSync('/tmp/w4/pages.json'));
const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const k of P){await p.goto('file:///tmp/w4/html/'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);
const out='/tmp/w4/out/'+k+'.jpg';fs.mkdirSync(path.dirname(out),{recursive:true});
await p.locator('.c').screenshot({path:out,type:'jpeg',quality:90});}
await b.close();})();

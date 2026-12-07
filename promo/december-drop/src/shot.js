const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const P=JSON.parse(fs.readFileSync('/tmp/w/dd/pages.json'));
for(const [k,[w,h]] of Object.entries(P)){const p=await b.newPage({viewport:{width:w,height:h}});
await p.goto('file:///tmp/w/dd/html/'+k.replace('/','__')+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const out='/tmp/w/dd/out/'+k+(k.startsWith('reel')?'.png':'.jpg');fs.mkdirSync(require('path').dirname(out),{recursive:true});
await p.locator('.c').screenshot({path:out,...(out.endsWith('.jpg')?{type:'jpeg',quality:92}:{})});await p.close();}
await b.close();})();

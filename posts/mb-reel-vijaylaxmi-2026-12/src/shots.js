const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const items=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const it of items){await p.setContent(it.html,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);
 const el=await p.$('#w');await el.screenshot({path:it.out,omitBackground:true});}
await b.close();})();

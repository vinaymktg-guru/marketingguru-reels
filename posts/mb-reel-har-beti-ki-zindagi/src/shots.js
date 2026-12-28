const {chromium}=require('playwright');
(async()=>{const [,,html,out,step]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);
const dur=await p.evaluate(()=>window.DUR);const fps=30;const st=+(step||1);let k=0;
for(let f=0;f<Math.round(dur*fps);f+=st){await p.evaluate(t=>render(t),f/fps);await p.screenshot({path:`${out}/f${String(k++).padStart(4,'0')}.png`});}
await b.close();console.log(k)})();

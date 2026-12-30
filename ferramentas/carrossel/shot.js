const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=1;i<=7;i++){await p.goto('file://'+process.cwd()+`/s${i}.html`);await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`carrossel-${i}.png`});}await b.close();})();

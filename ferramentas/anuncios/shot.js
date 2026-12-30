const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
for (const [k,h] of [['feed',1350],['story',1920]]){const p=await b.newPage({viewport:{width:1080,height:h}});
await p.goto('file://'+process.cwd()+'/'+process.argv[2]+'_'+k+'.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:process.argv[2]+'_'+k+'.png'});await p.close();}
await b.close();})();

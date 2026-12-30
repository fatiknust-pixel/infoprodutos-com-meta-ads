const { chromium, devices } = require('playwright');
(async () => {
  const D='/tmp/claude-0/-home-user/f08fe6c9-d05d-5ef7-abf7-cbc222274b0a/scratchpad/';
  const b = await chromium.launch(); const p = await b.newPage({...devices['iPhone 12']});
  const errs=[]; p.on('pageerror', e=>errs.push(e.message)); p.on('requestfailed', r=>errs.push('fail '+r.url().slice(0,80)));
  await p.goto('http://localhost:8765/?utm_source=fb'); await p.click('#go'); await p.click('#skip');
  for (let i=0;i<8;i++){ await p.locator('.opt').nth(3).click(); await p.click('#nx'); }
  await p.waitForTimeout(4200); await p.click('#cta'); await p.waitForLoadState('networkidle');
  console.log('url', p.url());
  for (const y of [0]) {}
  for(let y=0;y<12000;y+=500){await p.evaluate(v=>scrollTo(0,v),y);await p.waitForTimeout(80);} await p.evaluate(()=>scrollTo(0,0)); await p.waitForTimeout(400); await p.evaluate(()=>document.getElementById('sticky').style.display='none'); await p.screenshot({path:D+'o_full.png', fullPage:true});
  const ov = await p.evaluate(()=>document.documentElement.scrollWidth - innerWidth);
  const h = await p.evaluate(()=>document.body.scrollHeight);
  console.log('overflowX', ov, 'height', h, 'cta', await p.locator('.cta').nth(1).getAttribute('href'), errs);
  await b.close();
})();

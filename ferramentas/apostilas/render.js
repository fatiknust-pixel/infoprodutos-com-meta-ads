const { chromium } = require('playwright');
(async () => {
  const [,, html, pdf, outd, shots] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  await p.goto('file://' + html, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => document.querySelectorAll('.rascunho').forEach(e => { if (e.getBoundingClientRect().height < 75) e.remove(); }));
  const over = await p.evaluate(() => [...document.querySelectorAll('.page')]
    .map((e, i) => [i + 1, e.scrollHeight - e.clientHeight]).filter(x => x[1] > 2));
  const n = await p.evaluate(() => document.querySelectorAll('.page').length);
  console.log('pages', n, 'overflow', JSON.stringify(over));
  if (shots) {
    const els = await p.$$('.page');
    for (const i of shots.split(',').map(Number)) await els[i - 1].screenshot({ path: `${outd}/p${i}.png` });
  }
  await p.pdf({ path: pdf, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();

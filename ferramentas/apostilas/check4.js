const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  await p.goto('file://' + process.argv[2], { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => { const o = []; document.querySelectorAll('.page').forEach((pg, i) => { const R = pg.getBoundingClientRect(), m = 30;
    pg.querySelectorAll('img,span,div,p,h1,h2,h3').forEach(e => { if (e.closest('.strip')) return; const q = e.getBoundingClientRect(); if (!q.width) return;
      if (q.left < R.left + m - 2 || q.right > R.right - m + 2) o.push(`p${i + 1} <${e.tagName.toLowerCase()} ${e.className}> perto/fora da borda (${Math.round(q.left - R.left)}..${Math.round(R.right - q.right)})`); }); });
    return [...new Set(o)]; });
  console.log(r.length ? r.join('\n') : 'nada na borda'); await b.close(); })();

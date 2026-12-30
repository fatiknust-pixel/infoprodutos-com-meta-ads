const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  await p.goto('file://' + process.argv[2], { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const out = [];
    const boxes = '.ex,.som,.gb,.texto,.ibal,.balao,.hero,.premio,.receita,.bilhete,.poema,.tip,.band,.ab-hist,.ab-dica,.banco,.cert,.selo,.rec td,.plano td,.card,.page';
    document.querySelectorAll('.page').forEach((pg, i) => {
      pg.querySelectorAll(boxes).forEach(c => {
        const R0 = c.getBoundingClientRect(), cs = getComputedStyle(c); const cr = {left: R0.left + parseFloat(cs.paddingLeft) - 2, right: R0.right - parseFloat(cs.paddingRight) + 2, top: R0.top + parseFloat(cs.paddingTop) - 2, bottom: R0.bottom - parseFloat(cs.paddingBottom) + 2};
        c.querySelectorAll('*').forEach(e => {
          const er = e.getBoundingClientRect();
          if (!er.width || !er.height) return;
          const tol = 1.5;
          if (er.right > cr.right + tol || er.left < cr.left - tol || er.bottom > cr.bottom + tol || er.top < cr.top - tol) {
            out.push(`p${i + 1} [${c.className}] <${e.tagName.toLowerCase()} ${e.className}> "${(e.textContent || '').trim().slice(0, 25)}" dx=${Math.round(Math.max(er.right - cr.right, cr.left - er.left))} dy=${Math.round(Math.max(er.bottom - cr.bottom, cr.top - er.top))}`);
          }
        });
      });
      // text overlapping between siblings: footer vs corpo
      const f = pg.querySelector('.foot'), co = pg.querySelector('.corpo');
      if (f && co) { const a = co.getBoundingClientRect(), c = f.getBoundingClientRect(); const last = [...co.querySelectorAll('*')].reduce((m, e) => Math.max(m, e.getBoundingClientRect().bottom), 0); if (last > c.top + 1) out.push(`p${i + 1} corpo invade rodapé ${Math.round(last - c.top)}px`); }
    });
    return out;
  });
  console.log(r.length ? r.join('\n') : 'nenhum problema');
  await b.close();
})();

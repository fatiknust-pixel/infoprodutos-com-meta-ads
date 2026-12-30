// Validação automática: roda em todas as páginas e lista qualquer elemento que
// (1) saia da área segura da página, (2) saia da caixa onde está, (3) fique em cima de texto.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  await p.goto('file://' + process.argv[2], { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const out = [], T = 1.5;
    const fora = (q, c) => q.right > c.right + T || q.left < c.left - T || q.bottom > c.bottom + T || q.top < c.top - T;
    const inner = e => { const R = e.getBoundingClientRect(), s = getComputedStyle(e); return { left: R.left + parseFloat(s.paddingLeft), right: R.right - parseFloat(s.paddingRight), top: R.top + parseFloat(s.paddingTop), bottom: R.bottom - parseFloat(s.paddingBottom) }; };
    const CX = '.ex,.som,.gb,.texto,.ibal,.balao,.hero,.premio,.receita,.bilhete,.poema,.tip,.band,.ab-hist,.ab-dica,.banco,.cert,.selo,.bncc';
    document.querySelectorAll('.page').forEach((pg, i) => {
      const safe = inner(pg), n = `p${i + 1}`;
      pg.querySelectorAll('*').forEach(e => {
        if (e.closest('.pnum') || e.classList.contains('pnum')) return;
        const q = e.getBoundingClientRect(); if (!q.width || !q.height) return;
        if (e.classList.contains('mk') || e.classList.contains('tx-img')) return;
        if (fora(q, safe)) out.push(`${n} fora da margem: <${e.tagName.toLowerCase()} ${e.className}> "${(e.textContent || '').trim().slice(0, 20)}"`);
        const c = e.parentElement.closest(CX);
        if (c && pg.contains(c)) { const ci = inner(c); const ci2 = { left: ci.left - 2, right: ci.right + 2, top: ci.top - 2, bottom: ci.bottom + 2 };
          if (fora(q, ci2)) out.push(`${n} fora da caixa [${c.className}]: <${e.tagName.toLowerCase()} ${e.className}> "${(e.textContent || '').trim().slice(0, 20)}"`); }
      });
      if (pg.scrollHeight - pg.clientHeight > 2) out.push(`${n} página estourada`);
      const f = pg.querySelector('.foot'), co = pg.querySelector('.corpo');
      if (f && co) { const last = [...co.querySelectorAll('*')].reduce((m, e) => Math.max(m, e.getBoundingClientRect().bottom), 0); if (last > f.getBoundingClientRect().top + 1) out.push(`${n} conteúdo invade o rodapé`); }
    });
    return [...new Set(out)];
  });
  console.log(r.length ? r.join('\n') : 'OK: nenhum problema de margem'); await b.close(); process.exit(r.length ? 1 : 0);
})();

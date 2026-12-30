const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  await p.goto('file://' + process.argv[2], { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const out = []; const pages = [...document.querySelectorAll('.page')];
    pages.forEach((pg, i) => {
      // collect text line rects and image/box rects, report overlaps between text and things not containing it
      const w = document.createTreeWalker(pg, NodeFilter.SHOW_TEXT); const tr = [];
      while (w.nextNode()) { const n = w.currentNode; if (!n.textContent.trim()) continue; const rg = document.createRange(); rg.selectNodeContents(n); for (const q of rg.getClientRects()) tr.push([q, n.parentElement]); }
      const objs = [...pg.querySelectorAll('img, .lb, .sb, .tile, .lac, .linha, .ck, .vfb, .dot')].map(e => [e.getBoundingClientRect(), e]);
      for (const [t, te] of tr) for (const [o, oe] of objs) {
        if (oe.contains(te)) continue;
        const ix = Math.min(t.right, o.right) - Math.max(t.left, o.left), iy = Math.min(t.bottom, o.bottom) - Math.max(t.top, o.top);
        if (ix > 3 && iy > 3 && !(oe.className.includes('linha'))) out.push(`p${i + 1} texto "${te.textContent.trim().slice(0, 30)}" sobre <${oe.tagName.toLowerCase()} ${oe.className}>`);
      }
      // texts overlapping each other
      for (let a = 0; a < tr.length; a++) for (let c = a + 1; c < tr.length; c++) {
        const t = tr[a][0], o = tr[c][0]; if (tr[a][1] === tr[c][1]) continue;
        const ix = Math.min(t.right, o.right) - Math.max(t.left, o.left), iy = Math.min(t.bottom, o.bottom) - Math.max(t.top, o.top);
        if (ix > 2 && iy > 4) out.push(`p${i + 1} textos sobrepostos: "${tr[a][1].textContent.trim().slice(0, 20)}" x "${tr[c][1].textContent.trim().slice(0, 20)}"`);
      }
    });
    return [...new Set(out)];
  });
  console.log(r.length ? r.join('\n') : 'nenhuma sobreposição'); await b.close();
})();

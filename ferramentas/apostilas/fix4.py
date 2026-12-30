p='gerar_leitura.py'; s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt, (s.count(a),a); s=s.replace(a,b)
R("grid(g2), 'lia')","grid(g2, 1), 'lia')")
R("import os, hashlib","import os, hashlib, re\nBW = os.environ.get('BW') == '1'")
R("mx}'.encode()).hexdigest()","mx}{BW}'.encode()).hexdigest()")
R("        im = _PI.open(p); im.thumbnail((mx, mx), _PI.LANCZOS)\n",
  "        im = _PI.open(p); im.thumbnail((mx, mx), _PI.LANCZOS)\n        if BW: im = im.convert('LA') if im.mode in ('RGBA', 'LA', 'P') else im.convert('L')\n")
R("CSS = open(SP + 'up/leitura.css').read()",
"""CSS = open(SP + 'up/leitura.css').read()
if BW: CSS += open(SP + 'up/bw.css').read()""")
R("json.dump(GAB,", """if BW:
    def _g(m):
        h = m.group(1); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4)); y = .299 * r + .587 * g + .114 * b
        y = y if y < 90 else 255 - (255 - y) * .45
        return '#%02x%02x%02x' % ((int(y),) * 3)
    html = open(OUT).read(); html = re.sub(r'#([0-9A-Fa-f]{6})\\b', _g, html); open(OUT, 'w').write(html)
json.dump(GAB,""")
open(p,'w').write(s); print('ok')

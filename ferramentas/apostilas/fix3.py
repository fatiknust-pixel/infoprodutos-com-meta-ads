p='gerar_leitura.py'; s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt, (s.count(a),a); s=s.replace(a,b)
R("H = {'lia':","LA = {k: SP + 'up/la/' + v + '.png' for k, v in {'grama': '01-grama', 'pedra': '02-pedra', 'madeira': '03-madeira', 'ouro': '04-ouro'}.items()}\nH = {'lia':")
# pauta in early writing lines (Mundo 2 M3 & M5)
R('''=</span><span class="linha"></span>' for e, p in jun]''','''=</span><span class="linha pauta"></span>' for e, p in jun]''')
R('''<span class="seta">→</span><span class="linha"></span>' for e, p, m in emb]''','''<span class="seta">→</span><span class="linha pauta"></span>' for e, p, m in emb]''')
# gabarito 3 pages with lists
old=s[s.index('def gabhtml(items):'):s.index('# ============ CONTRACAPA')]
new='''def gabhtml(items):
    out = ''
    for t, rs in items:
        if rs == ['__CPGRID__']:
            out += f'<div class="gb"><h4>{t}</h4>{cpgrid(True).replace("class=\\\\"cp\\\\"", "class=\\\\"cp small\\\\"")}</div>'
            continue
        out += f'<div class="gb"><h4>{t}</h4><ul>' + ''.join(f'<li>{r}</li>' for r in rs) + '</ul></div>'
    return out
for k, (a, b) in enumerate([(0, 16), (16, 24), (24, len(GAB))], 1):
    page(f'<div class="kicker">PARA OS PAIS</div><h2 class="pt">Gabarito (parte {k} de 3)</h2><div class="gbs">{gabhtml(GAB[a:b])}</div>')

'''
s=s.replace(old,new)
open(p,'w').write(s); print('ok')

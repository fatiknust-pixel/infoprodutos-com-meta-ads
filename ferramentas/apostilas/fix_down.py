p='gerar_leitura.py'; s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt, (s.count(a),a); s=s.replace(a,b)
R("BW = os.environ.get('BW') == '1'",
"""BW = os.environ.get('BW') == '1'
DOWN = os.environ.get('DOWN') == '1'   # versão Essencial (downsell): 4 missões por mundo
KEEP = {1: [1, 3, 6, 8], 2: [2, 3, 7, 8], 3: [1, 3, 7, 8], 4: [1, 4, 6, 8]}
NM = 4 if DOWN else 8
_ST = {'skip': False, 'n': None}""")
R("GAB = []   # (titulo, [respostas])","""class _Gab(list):
    def append(self, x):
        if _ST['skip']: return
        t, rs = x
        if DOWN and t.startswith('Mundo') and _ST['n']: t = t.split(' · ')[0] + f' · Missão {_ST["n"]}'
        super().append((t, rs))
GAB = _Gab()   # (titulo, [respostas])""")
R("""def missao(w, k, titulo, nivel, instr, corpo, quem='theo'):
""","""def missao(w, k, titulo, nivel, instr, corpo, quem='theo'):
    if DOWN:
        if k not in KEEP[w['n']]:
            _ST['skip'] = True; return
        k = KEEP[w['n']].index(k) + 1
    _ST['skip'] = False; _ST['n'] = k
""")
R('<div class="capa-m">LEITURA E ESCRITA</div>','<div class="capa-m">LEITURA E ESCRITA</div>{"<div class=ess>EDIÇÃO ESSENCIAL</div>" if DOWN else ""}')
R("""<h3 class="h3">Plano sugerido: cerca de 5 semanas, 1 a 2 missões por dia</h3>
<table class="plano"><tr><th>Semana 1</th><th>Semana 2</th><th>Semana 3</th><th>Semana 4</th><th>Semana 5</th></tr>
<tr><td>Mundo 1<br><span>Letras e sons</span></td><td>Mundo 2<br><span>Sílabas</span></td><td>Mundo 3<br><span>Palavras e frases</span></td><td>Mundo 4<br><span>Histórias</span></td><td>Missão final<br><span>+ refazer as missões mais difíceis</span></td></tr></table>""",
"""{PLANO}""")
R("page(f'''<div class=\"kicker\">GUIA DA FAMÍLIA</div>","""PLANO = ('''<h3 class="h3">Plano sugerido: cerca de 3 semanas, 1 missão por dia</h3>
<table class="plano"><tr><th>Semana 1</th><th>Semana 2</th><th>Semana 3</th></tr>
<tr><td>Mundos 1 e 2<br><span>Letras, sons e sílabas</span></td><td>Mundos 3 e 4<br><span>Palavras, frases e histórias</span></td><td>Missão final<br><span>+ refazer as missões mais difíceis</span></td></tr></table>''' if DOWN else '''<h3 class="h3">Plano sugerido: cerca de 5 semanas, 1 a 2 missões por dia</h3>
<table class="plano"><tr><th>Semana 1</th><th>Semana 2</th><th>Semana 3</th><th>Semana 4</th><th>Semana 5</th></tr>
<tr><td>Mundo 1<br><span>Letras e sons</span></td><td>Mundo 2<br><span>Sílabas</span></td><td>Mundo 3<br><span>Palavras e frases</span></td><td>Mundo 4<br><span>Histórias</span></td><td>Missão final<br><span>+ refazer as missões mais difíceis</span></td></tr></table>''')
page(f'''<div class="kicker">GUIA DA FAMÍLIA</div>""")
R("Cada mundo tem 8 missões.","Cada mundo tem {NM} missões.")
R("for _ in range(8)) + '</tr>'","for _ in range(NM)) + '</tr>'")
R("""<td colspan="7"></td></tr>'""","""<td colspan="' + str(NM - 1) + '"></td></tr>'""")
R("for i in range(1, 9))}</tr>","for i in range(1, NM + 1))}</tr>")
R("""for k, (a, b) in enumerate([(0, 8), (8, 16), (16, 24), (24, len(GAB))], 1):
    page(f'<div class="kicker">PARA OS PAIS</div><h2 class="pt">Gabarito (parte {k} de 4)</h2>""",
"""_parts = [(0, 8), (8, len(GAB))] if DOWN else [(0, 8), (8, 16), (16, 24), (24, len(GAB))]
for k, (a, b) in enumerate(_parts, 1):
    page(f'<div class="kicker">PARA OS PAIS</div><h2 class="pt">Gabarito (parte {k} de {len(_parts)})</h2>""")
R("MISSÃO BLOCOS · LEITURA E ESCRITA · {i}","MISSÃO BLOCOS · LEITURA E ESCRITA{' ESSENCIAL' if DOWN else ''} · {i}")
open(p,'w').write(s); print('ok')

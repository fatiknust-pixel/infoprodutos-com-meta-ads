import random, sys, json
OUT = sys.argv[1]
SP = '/tmp/claude-0/-home-user/f08fe6c9-d05d-5ef7-abf7-cbc222274b0a/scratchpad/'
M = '/home/user/missao-blocos/'
I = {k: M + 'itens-novos/' + v + '.png' for k, v in {
    'grama': '01-grama', 'pedra': '02-pedra', 'madeira': '03-madeira', 'ouro': '04-ouro', 'terra': '05-terra',
    'cristal': '06-cristal', 'lava': '07-lava', 'bau': '08-bau', 'tocha': '09-tocha', 'picareta': '10-picareta',
    'coracao': '11-coracao', 'esmeralda': '12-esmeralda'}.items()}
LA = {k: SP + 'up/la/' + v + '.png' for k, v in {'grama': '01-grama', 'pedra': '02-pedra', 'madeira': '03-madeira', 'ouro': '04-ouro'}.items()}
H = {'lia': SP + 'hd/01-lia-acenando.png', 'theo': SP + 'hd/02-theo-acenando.png', 'lia2': M + 'herois-novos/03-lia-ideia.png',
     'theo2': M + 'herois-novos/04-theo-apontando.png', 'festa': SP + 'hd/05-theo-lia-comemorando.png',
     'trofeu': M + 'herois-novos/06-theo-lia-trofeu.png', 'theoF': SP + 'hd/theo-ficha.png', 'liaF': SP + 'hd/lia-ficha.png'}
C = {'golem': M + 'chefoes-novos/01-golem-soma.png', 'aranha': M + 'chefoes-novos/02-aranha-subtracao.png',
     'dragao': M + 'chefoes-novos/03-dragao-multiplicacao.png', 'rei': M + 'chefoes-novos/04-rei-magma.png'}
S = {'capa': SP + 'hd/01-capa.png', 'mapa': M + 'cenas-novas/02-mapa.jpg', 'm1': M + 'cenas-novas/03-mundo1-floresta.jpg',
     'm2': M + 'cenas-novas/04-mundo2-caverna.jpg', 'm3': M + 'cenas-novas/05-mundo3-castelo.jpg',
     'm4': M + 'cenas-novas/06-mundo4-vulcao.jpg', 'fim': M + 'cenas-novas/07-final-portal.jpg'}
AL = [M + 'aldeoes-novos/0%d' % i + n for i, n in enumerate(['-menina-laco.png', '-vovo-oculos.png', '-menino-bone.png', '-menina-chapeu.png', '-menino-gorro.png', '-vovo-coque.png'], 1)]

import os, hashlib, re
BW = os.environ.get('BW') == '1'
DOWN = os.environ.get('DOWN') == '1'   # versão Essencial (downsell): 4 missões por mundo
KEEP = {1: [1, 2, 6, 8], 2: [2, 5, 7, 8], 3: [1, 3, 5, 8], 4: [1, 4, 6, 8]}
NM = 4 if DOWN else 8
_ST = {'skip': False, 'n': None}
from PIL import Image as _PI
SMALL = {'si', 'fi', 'ci', 'rb', 'selo-img'}
MID = {'ib-img', 'ab-li', 'bal-img', 'tx-img', 'ab-bi', 'pr-img'}
def _asset(p, cls):
    scene = p.endswith('.jpg') or p.endswith('01-capa.png')
    mx = 1800 if scene else 170 if cls in SMALL else 520 if cls in MID else 1000
    out = SP + 'up/assets/' + hashlib.md5(f'{p}{mx}{BW}'.encode()).hexdigest() + ('.jpg' if scene else '.png')
    if not os.path.exists(out):
        os.makedirs(SP + 'up/assets', exist_ok=True)
        im = _PI.open(p); im.thumbnail((mx, mx), _PI.LANCZOS)
        if BW: im = im.convert('LA') if im.mode in ('RGBA', 'LA', 'P') else im.convert('L')
        if scene and BW:
            from PIL import ImageEnhance
            im = ImageEnhance.Contrast(ImageEnhance.Brightness(im.convert('L')).enhance(1.15)).enhance(.85)
        if scene: im.convert('L' if BW else 'RGB').save(out, quality=86, optimize=True)
        else: im.save(out, optimize=True)
    return out
def img(p, cls='', style=''):
    return f'<img src="file://{_asset(p, cls)}" class="{cls}" style="{style}">'
def emo(e, cls='em'):
    return f'<span class="{cls}">{e}</span>'
def boxes(n, cls='lb'):
    return '<span class="lbs">' + ''.join(f'<span class="{cls}"></span>' for _ in range(n)) + '</span>'

pages = []
class _Gab(list):
    def append(self, x):
        if _ST['skip']: return
        t, rs = x
        if DOWN and t.startswith('Mundo') and _ST['n']: t = t.split(' · ')[0] + f' · Missão {_ST["n"]}'
        super().append((t, rs))
GAB = _Gab()   # (titulo, [respostas])
def page(body, cls='', num=True, style=''):
    pages.append((body, cls, num, style))

WORLDS = [
    dict(n=1, nome='A Floresta das Letras', cor='#3FA34D', bg='#EEF7EC', bloco='grama', cena='m1', guard='golem', gnome='Golem', art='o',
         hist='Uma ventania espalhou as letras do Grande Livro da Vila dos Blocos! Muitas caíram na Floresta. Theo e Lia precisam encontrar todas, e o Golem, que agora é amigo deles, vai ajudar.',
         dica='Cada letra tem um nome e um som. O B se chama "bê" e faz o som de BOLA. Quando você junta os sons, nasce uma palavra!'),
    dict(n=2, nome='A Caverna das Sílabas', cor='#5B7083', bg='#EEF2F6', bloco='pedra', cena='m2', guard='aranha', gnome='Aranha', art='a',
         hist='Na Caverna, as letras se juntaram em pedacinhos chamados sílabas. A Aranha, que vive lá, guarda os pedaços e só deixa passar quem souber montar as palavras.',
         dica='Sílaba é cada pedacinho que a gente fala de uma vez. Bata palmas: BO-LA são 2 palmas, 2 sílabas!'),
    dict(n=3, nome='O Castelo das Palavras', cor='#B9772F', bg='#FBF1E6', bloco='madeira', cena='m3', guard='dragao', gnome='Dragão', art='o',
         hist='As palavras chegaram ao Castelo, mas estão todas fora do lugar. O Dragão precisa de ajuda para escrever nomes, montar frases e arrumar a biblioteca.',
         dica='Toda frase começa com letra MAIÚSCULA. No final, pode ter ponto final (.), de interrogação (?) ou de exclamação (!). Exemplos: O gato dorme. O gato dorme? Que gato bonito!'),
    dict(n=4, nome='O Vulcão das Histórias', cor='#E0571B', bg='#FDEEE6', bloco='ouro', cena='m4', guard='rei', gnome='Rei Magma', art='o',
         hist='Com as letras, sílabas e palavras de volta, falta o mais importante: as histórias! O Rei Magma vai contar histórias da aldeia e perguntar o que você entendeu.',
         dica='Leia a história duas vezes. Muitas respostas estão escritas no texto: procure! Em outras perguntas, você vai pensar e dar a sua opinião, e aí não existe uma resposta só.'),
]

strip = lambda n=24: '<div class="strip">' + ''.join(img(I[k], 'si') for k in (['grama', 'pedra', 'madeira', 'ouro', 'cristal'] * 6)[:n]) + '</div>'

# ============ CAPA ============
page(f'''{strip()}
<div class="capa">
 <div class="capa-sub">APOSTILA DE AVENTURA PARA IMPRIMIR</div>
 <h1 class="capa-t">MISSÃO<br>BLOCOS</h1>
 <div class="capa-m">LEITURA E ESCRITA</div>{"<div class=ess>EDIÇÃO ESSENCIAL</div>" if DOWN else ""}
 <div class="capa-abc"><span>A</span><span>B</span><span>C</span></div>
 {img(S['capa'], 'capa-img')}
 <div class="capa-desc">Letras, sílabas, palavras e histórias numa aventura no mundo dos blocos</div>
 <div class="capa-idade">Para crianças de 6 a 9 anos (1º ao 3º ano)</div>
 <div class="dono">Este caderno pertence ao(à) aventureiro(a): ______________________________</div>
</div>{strip()}''', 'p-capa', False)

# ============ PAIS ============
PLANO = ('''<h3 class="h3">Plano sugerido: cerca de 3 semanas, 1 missão por dia</h3>
<table class="plano"><tr><th>Semana 1</th><th>Semana 2</th><th>Semana 3</th></tr>
<tr><td>Mundos 1 e 2<br><span>Letras, sons e sílabas</span></td><td>Mundos 3 e 4<br><span>Palavras, frases e histórias</span></td><td>Missão final<br><span>+ refazer as missões mais difíceis</span></td></tr></table>''' if DOWN else '''<h3 class="h3">Plano sugerido: cerca de 5 semanas, 1 a 2 missões por dia</h3>
<table class="plano"><tr><th>Semana 1</th><th>Semana 2</th><th>Semana 3</th><th>Semana 4</th><th>Semana 5</th></tr>
<tr><td>Mundo 1<br><span>Letras e sons</span></td><td>Mundo 2<br><span>Sílabas</span></td><td>Mundo 3<br><span>Palavras e frases</span></td><td>Mundo 4<br><span>Histórias</span></td><td>Missão final<br><span>+ refazer as missões mais difíceis</span></td></tr></table>''')
page(f'''<div class="kicker">GUIA DA FAMÍLIA</div><h2 class="pt">Para os pais: como usar esta apostila</h2>
<ol class="pais">
<li><b>15 minutos por dia</b> rendem mais que 2 horas no sábado. {'Faça 1 missão por dia' if DOWN else 'Faça de 1 a 2 missões por dia'}, sempre no mesmo horário.</li>
<li><b>Siga a ordem dos mundos:</b> Letras → Sílabas → Palavras e frases → Histórias. Cada mundo usa o que veio antes.</li>
<li><b>Leia em voz alta junto.</b> Nas primeiras missões, você lê a instrução e a criança faz. Aos poucos, ela passa a ler sozinha.</li>
<li><b>Diga o nome das figuras.</b> Se a criança chamar uma figura por outro nome (capela em vez de igreja, macaquinho em vez de macaco), diga o nome esperado antes de ela responder.</li>
<li><b>Fale o som, não só o nome da letra.</b> "B" faz /b/ de BOLA. Ao juntar sons, a criança descobre a palavra.</li>
<li><b>Bata palmas nas sílabas.</b> CA-VA-LO = 3 palmas. Isso ajuda muito a ler e a escrever.</li>
<li><b>Nos textos do Mundo 4,</b> leia duas vezes e peça que a criança mostre no texto onde está a resposta.</li>
<li><b>Errar faz parte da aventura.</b> Ao concluir uma missão, a criança pinta um bloco na Tabela de Recompensas.</li>
</ol>
<div class="balao">{img(H['lia'], 'bal-img')}<div><p><b>Níveis:</b> ★ fácil (6 a 7 anos) · ★★ médio (7 a 8 anos) · ★★★ desafio (8 a 9 anos). A idade é só uma referência: observe também o quanto a criança já lê e escreve. Se ela ainda está começando, fique no ★ e no ★★ e volte ao ★★★ depois.</p>
<p class="small">Imprima quantas vezes quiser, para irmãos ou para refazer. As respostas estão no gabarito, no final.</p></div></div>
{PLANO}
<div class="tip"><b>Na hora de corrigir:</b> elogie primeiro o que deu certo. Depois aponte só 1 erro de cada vez ("Olha esta palavra de novo, falta uma letrinha"). Deixe a criança descobrir o erro sozinha.</div>
<div class="bncc"><b>Habilidades da BNCC trabalhadas</b> (Língua Portuguesa, anos iniciais): reconhecer letras e o alfabeto, relacionar letras e sons, segmentar e formar palavras por sílabas, escrever palavras e frases, ler e compreender textos curtos (bilhete, receita, poema e narrativa).</div>''')

# ============ HERÓIS ============
page(f'''<div class="kicker">MISSÃO BLOCOS</div><h2 class="pt">Conheça os heróis</h2>
<div class="hero" style="--c:#E58A1F">{img(H['theoF'], 'hero-img')}<div><h3>THEO</h3><p>Um minerador corajoso que adora construir. Ele ainda está aprendendo a ler e às vezes troca as letras. Ele precisa da sua ajuda!</p><p class="sp">Superpoder: construir qualquer coisa com blocos</p></div></div>
<div class="hero" style="--c:#8E6BD8">{img(H['liaF'], 'hero-img')}<div><h3>LIA</h3><p>Uma aventureira muito esperta que ama livros. Sempre que aparecer a caixa "A Lia explica", ela vai te dar uma dica secreta.</p><p class="sp">Superpoder: achar o atalho mais esperto</p></div></div>
<p class="center lead">Juntos, vocês vão atravessar 4 mundos e devolver todas as letras ao Grande Livro. Preparado(a)?</p>''')

# ============ MAPA ============
mk = [(0.15, 0.547, '1', '#3FA34D'), (0.33, 0.435, '2', '#5B7083'), (0.60, 0.519, '3', '#B9772F'), (0.76, 0.407, '4', '#E0571B'), (0.92, 0.285, '★', '#1d4e89')]
marks = ''.join(f'<span class="mk" style="left:{x*100}%;top:{y*100}%;background:{c}">{t}</span>' for x, y, t, c in mk)
leg = ''.join(f'<div class="leg"><span style="background:{w["cor"]}">{w["n"]}</span>Mundo {w["n"]} · {w["nome"]}</div>' for w in WORLDS)
page(f'''<div class="kicker">MISSÃO BLOCOS</div><h2 class="pt">Mapa da aventura</h2>
<p class="lead">Cada mundo tem {NM} missões. Comece na floresta (1) e siga o caminho até o Portal das Histórias!</p>
<div class="mapa">{img(S['mapa'], 'mapa-img')}{marks}</div>
<div class="legs">{leg}<div class="leg"><span style="background:#1d4e89">★</span>Final · O Portal das Histórias</div></div>''')

# ============ RECOMPENSAS ============
rows = ''
for w in WORLDS:
    rows += f'<tr><td class="tw" style="color:{w["cor"]}">{w["nome"]}</td>' + ''.join(f'<td>{img(I[w["bloco"]], "rb")}</td>' for _ in range(NM)) + '</tr>'
rows += '<tr><td class="tw" style="color:#1d4e89">Portal das Histórias</td><td>' + img(I['bau'], 'rb') + '</td><td colspan="' + str(NM - 1) + '"></td></tr>'
page(f'''<div class="kicker">BLOCOS DE OURO</div><h2 class="pt">Tabela de recompensas</h2>
<p class="lead">A cada missão concluída, pinte um bloco com a sua cor favorita. Complete todos e vire Mestre da Leitura!</p>
<table class="rec"><tr><th></th>{''.join(f'<th>M{i}</th>' for i in range(1, NM + 1))}</tr>{rows}</table>
<div class="premio">{img(I['bau'], 'pr-img')}<div><h3>Prêmios combinados com a família</h3>
<p>Ao completar 1 mundo, eu ganho: ______________________</p><p>Ao completar o Portal, eu ganho: ______________________</p>
<p class="small">(Pode ser um passeio, escolher o jantar, uma história antes de dormir... combine com seus pais!)</p></div></div>''')

# ============ helpers de missão ============
def missao(w, k, titulo, nivel, instr, corpo, quem='theo'):
    if DOWN:
        if k not in KEEP[w['n']]:
            _ST['skip'] = True; return
        k = KEEP[w['n']].index(k) + 1
    _ST['skip'] = False; _ST['n'] = k
    who = H['theo2'] if quem == 'theo' else H['lia2'] if quem == 'lia' else C[quem]
    page(f'''<div class="band" style="--c:{w["cor"]}"><span class="bw">MUNDO {w["n"]}</span><span class="bt">Missão {k}: {titulo}</span><span class="stars">{"★" * nivel}</span></div>
<div class="ibal{" boss" if quem in C else ""}" style="--bg:{w["bg"]};--c:{w["cor"]}">{img(who, "ib-img")}<p>{instr}</p></div>
<div class="corpo">{corpo}</div>
<div class="foot">{img(I[w["bloco"]], "fi")} Missão concluída! Pinte o bloco na Tabela de Recompensas</div>''')

def abertura(w):
    page(f'''<div class="ab" style="--c:{w["cor"]}"><div class="kicker" style="color:{w["cor"]}">MUNDO {w["n"]}</div><h2 class="ab-t">{w["nome"]}</h2>
{img(S[w["cena"]], 'ab-img')}
<div class="ab-hist"><h3>A história</h3><p>{w["hist"]}</p></div>
<div class="ab-dica" style="--bg:{w["bg"]}">{img(H['lia'], 'ab-li')}<div><h3>A Lia explica</h3><p>{w["dica"]}</p></div></div>
<div class="ab-boss">{img(C[w["guard"]], 'ab-bi')}<span>No fim deste mundo, {w["art"]} {w["gnome"]} vai fazer o Desafio do Guardião!</span></div></div>''', 'p-ab', True, f'background:{w["bg"]}')

def vitoria(w, frase):
    page(f'''<div class="kicker" style="color:{w["cor"]}">MUNDO {w["n"]}</div><h2 class="pt" style="color:{w["cor"]};border-color:{w["cor"]}">MUNDO CONCLUÍDO!</h2>
<p class="lead">{frase}</p>
<div class="vit">{img(H['festa'], 'vit-h')}{img(C[w["guard"]], 'vit-b')}</div>
<div class="selo" style="--c:{w["cor"]}"><div class="selo-t">SELO DE MESTRE</div><div class="selo-i">{img(LA[w["bloco"]], 'selo-img')}</div><div class="selo-n">{w["nome"].upper()}</div></div>
<p class="center">Pinte o selo com as suas cores favoritas!</p>''', 'p-vit', True, f'background:{w["bg"]}')

def grid(items, cols=2, cls='ex'):
    return f'<div class="exg" style="grid-template-columns:repeat({cols},1fr)">' + ''.join(
        f'<div class="{cls}"><span class="exn">{i}</span>{it}</div>' for i, it in enumerate(items, 1)) + '</div>'

def silabas(p):
    return p.split('-')

# ================= MUNDO 1 =================
w = WORLDS[0]; abertura(w)
alf = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
falta = set('CFHKNQTW')
tiles = ''.join(f'<span class="tile{" vazio" if c in falta else ""}">{"" if c in falta else c}</span>' for c in alf)
missao(w, 1, 'O alfabeto dos blocos', 1, 'O vento levou algumas letras do alfabeto! Escreva nos blocos vazios as letras que estão faltando.',
       f'<div class="alfa">{tiles}</div><div class="tip">Dica: cante a música do alfabeto bem devagar e pare em cada bloco vazio.</div>'
       '<h3 class="h3">Agora escreva o seu nome, uma letra em cada bloco (use a 2ª fileira se precisar):</h3><div class="nome">' + ''.join('<span class="tile vazio"></span>' for _ in range(20)) + '</div>')
GAB.append(('Mundo 1 · Missão 1', ['Letras que faltam: C, F, H, K, N, Q, T, W']))

vog = [('🐱', 'GATO', 'G_T_'), ('⚽', 'BOLA', 'B_L_'), ('🐸', 'SAPO', 'S_P_'), ('🎲', 'DADO', 'D_D_'), ('🌙', 'LUA', 'L_A'),
       ('🍇', 'UVA', '_V_'), ('🎂', 'BOLO', 'B_L_'), ('🔔', 'SINO', 'S_N_')]
def lac(m): return m.replace('_', '<span class="lac"></span>')
missao(w, 2, 'As vogais', 1, 'As vogais são A, E, I, O, U. Todas as palavras desta missão têm vogais. Complete cada palavra com as vogais que faltam.',
       '<div class="vogais">' + ''.join(f'<span>{v}</span>' for v in 'AEIOU') + '</div>' +
       grid([f'{emo(e)}<span class="pal">{lac(m)}</span>' for e, p, m in vog]), 'lia')
GAB.append(('Mundo 1 · Missão 2', [p for e, p, m in vog]))

ini = [('🐝', 'ABELHA'), ('⭐', 'ESTRELA'), ('⛪', 'IGREJA'), ('🥚', 'OVO'), ('🦄', 'UNICÓRNIO'), ('🏠', 'CASA'), ('🦁', 'LEÃO'),
       ('🐒', 'MACACO'), ('🍅', 'TOMATE'), ('🐄', 'VACA')]
missao(w, 3, 'A primeira letra', 1, 'Olhe cada figura, fale o nome dela em voz alta e escreva no bloco a PRIMEIRA letra.',
       grid([f'{emo(e)}<span class="lb big"></span>' for e, p in ini], 5, 'ex ex-c'))
GAB.append(('Mundo 1 · Missão 3', [f'{p[0]} ({p})' for e, p in ini]))

tr = ''.join(f'<div class="trl"><span class="trg">{a}</span><span class="trg">{a.lower()}</span><span class="trg">{a}</span><span class="trg">{a.lower()}</span><span class="trc"></span></div>' for a in 'AEIOU')
missao(w, 4, 'Cobrindo as vogais', 2, 'Cubra as letras cinzas com o lápis, devagar, seguindo o modelo. Depois escreva sozinho entre as linhas-guia.',
       f'<div class="tracing">{tr}</div>', 'lia')
GAB.append(('Mundo 1 · Missão 4', ['Atividade de traçado (sem resposta única)']))

pares = list('BDFGLMPRST')
rnd = random.Random(7)
dir_ = pares[:]; rnd.shuffle(dir_)
col1 = ''.join(f'<div class="lig"><span class="tile">{c}</span><span class="dot"></span></div>' for c in pares[:8])
col2 = ''.join(f'<div class="lig"><span class="dot"></span><span class="tile low">{c.lower()}</span></div>' for c in [x for x in dir_ if x in pares[:8]])
missao(w, 5, 'Grande e pequena', 2, 'Toda letra tem duas formas: MAIÚSCULA (grande) e minúscula (pequena). Ligue cada maiúscula à sua minúscula.',
       f'<div class="ligar"><div class="lc">{col1}</div><div class="lc">{col2}</div></div>')
GAB.append(('Mundo 1 · Missão 5', [f'{c} – {c.lower()}' for c in pares[:8]]))

som = [(('⚽', 'BOLA'), [('🍌', 'BANANA'), ('🐱', 'GATO'), ('🌙', 'LUA')], 0), (('🐸', 'SAPO'), [('🦆', 'PATO'), ('☀️', 'SOL'), ('🐄', 'VACA')], 1),
       (('🐒', 'MACACO'), [('🍎', 'MAÇÃ'), ('🎲', 'DADO'), ('🐢', 'TARTARUGA')], 0), (('🦆', 'PATO'), [('🐟', 'PEIXE'), ('🔑', 'CHAVE'), ('🐭', 'RATO')], 0),
       (('🍅', 'TOMATE'), [('🐻', 'URSO'), ('🔔', 'SINO'), ('🐢', 'TARTARUGA')], 2), (('🎲', 'DADO'), [('🦓', 'ZEBRA'), ('🐬', 'GOLFINHO'), ('💍', 'ANEL')], -1)]
som[5] = (('🎲', 'DADO'), [('🦓', 'ZEBRA'), ('🦒', 'GIRAFA'), ('🦷', 'DENTE')], 2)
rows = ''.join(f'<div class="som"><span class="exn">{i}</span>{emo(a[0])}<span class="seta">→</span>' + ''.join(emo(e, "em op") for e, p in ops) + '</div>' for i, (a, ops, r) in enumerate(som, 1))
missao(w, 6, 'Mesmo som', 2, 'Fale o nome da primeira figura. Depois circule, entre as outras três, a que COMEÇA com o mesmo som.', f'<div class="soms">{rows}</div>', 'lia')
GAB.append(('Mundo 1 · Missão 6', [f'{a[1]} → {ops[r][1]}' for a, ops, r in som]))

cnt = [('🐱', 'GATO'), ('🌙', 'LUA'), ('🐒', 'MACACO'), ('🥚', 'OVO'), ('🍌', 'BANANA'), ('🐸', 'SAPO'), ('☀️', 'SOL'), ('🍅', 'TOMATE')]
missao(w, 7, 'Contando letras', 3, 'Leia a palavra, conte quantas letras ela tem e escreva o número no bloco. Depois pinte as palavras que têm mais letras.',
       grid([f'{emo(e)}<span class="pal">{p}</span><span class="lb"></span>' for e, p in cnt]))
GAB.append(('Mundo 1 · Missão 7', [f'{p}: {len(p)}' for e, p in cnt] + ['Com mais letras: MACACO, BANANA e TOMATE (6 letras)']))

g1 = [f'{emo("🦁")}<span>Escreva a primeira letra:</span><span class="lb"></span>', f'{emo("🐻")}<span>Escreva a primeira letra:</span><span class="lb"></span>',
      f'{emo("🎲")}<span>Complete:</span><span class="pal">{lac("D_D_")}</span>', f'{emo("🦆")}<span>Complete:</span><span class="pal">{lac("P_T_")}</span>',
      f'{emo("🍇")}<div class="stk"><span class="pal">UVA</span><span class="qq">Quantas letras? <span class="lb"></span></span></div>', f'{emo("🦒")}<div class="stk"><span class="pal">GIRAFA</span><span class="qq">Quantas letras? <span class="lb"></span></span></div>',
      '<span>Escreva a letra que vem depois:</span><span class="tile">M</span><span class="lb"></span>', '<span>Escreva a letra que vem antes:</span><span class="lb"></span><span class="tile">S</span>']
if DOWN:
    g1[4] = '<span>Complete o alfabeto:</span><span class="tile">A</span><span class="tile">B</span><span class="lb"></span><span class="tile">D</span>'
    g1[5] = '<span>Complete o alfabeto:</span><span class="tile">M</span><span class="tile">N</span><span class="lb"></span><span class="tile">P</span>'
missao(w, 8, 'Desafio do Guardião', 3, '<b>Golem:</b> "Eu guardei 8 letras do Grande Livro. Acerte os desafios para recuperar todas!"', grid(g1), 'golem')
GAB.append(('Mundo 1 · Missão 8', ['L (LEÃO)', 'U (URSO)', 'DADO', 'PATO'] + (['C', 'O'] if DOWN else ['UVA: 3', 'GIRAFA: 6']) + ['N', 'R']))
vitoria(w, 'Você ajudou o Golem e recuperou todas as letras da Floresta!')

# ================= MUNDO 2 =================
w = WORLDS[1]; abertura(w)
fam = ['B', 'D', 'F', 'L', 'M', 'N', 'P', 'T', 'V']
rnd = random.Random(11)
rowsf = ''
gf = []
for c in fam:
    hide = set(rnd.sample(range(5), 2))
    cells = ''
    for j, v in enumerate('AEIOU'):
        s_ = c + v
        cells += f'<span class="sil{" vazio" if j in hide else ""}">{"" if j in hide else s_}</span>'
        if j in hide: gf.append(s_)
    rowsf += f'<div class="famr"><span class="tile">{c}</span>{cells}</div>'
missao(w, 1, 'Famílias de sílabas', 1, 'Podemos juntar consoantes e vogais para formar sílabas: B + A = BA, depois BE, BI, BO, BU. Complete as sílabas que faltam.',
       f'<div class="fam">{rowsf}</div>', 'lia')
GAB.append(('Mundo 2 · Missão 1', [', '.join(gf)]))

sep = [('⚽', 'BO-LA'), ('🐸', 'SA-PO'), ('🐒', 'MA-CA-CO'), ('🍿', 'PI-PO-CA'), ('🐴', 'CA-VA-LO'), ('🌙', 'LU-A'), ('🍌', 'BA-NA-NA'), ('🍅', 'TO-MA-TE')]
missao(w, 2, 'Bata palmas', 1, 'Leia a palavra batendo uma palma em cada pedacinho. Escreva cada sílaba num bloco e conte as palmas.',
       grid([f'{emo(e)}<span class="pal">{p.replace("-", "")}</span>{boxes(len(silabas(p)), "sb")}<span class="pl">palmas:</span><span class="lb"></span>' for e, p in sep], 1, 'ex ex-l'))
GAB.append(('Mundo 2 · Missão 2', [f'{p} ({len(silabas(p))})' for e, p in sep]))

jun = [('🦆', 'PA-TO'), ('🎂', 'BO-LO'), ('🐄', 'VA-CA'), ('🧳', 'MA-LA'), ('🪁', 'PI-PA'), ('👢', 'BO-TA'), ('🐊', 'JA-CA-RÉ'), ('🦒', 'GI-RA-FA')]
missao(w, 3, 'Juntando pedaços', 1, 'Junte as sílabas e escreva a palavra que se forma. A figura ajuda!',
       grid([f'{emo(e)}<span class="pal">{" + ".join(silabas(p))} =</span><span class="linha pauta"></span>' for e, p in jun], 1, 'ex'))
GAB.append(('Mundo 2 · Missão 3', [p.replace('-', '') for e, p in jun]))

falt = [('🐄', 'VA-CA', 0), ('🎲', 'DA-DO', 1), ('🔔', 'SI-NO', 0), ('🕯️', 'VE-LA', 1), ('🐒', 'MA-CA-CO', 1), ('🍿', 'PI-PO-CA', 2), ('🐴', 'CA-VA-LO', 0), ('🍌', 'BA-NA-NA', 2)]
def comfalta(p, k):
    ss = silabas(p); return ' '.join('<span class="sb"></span>' if i == k else f'<span class="sbf">{s}</span>' for i, s in enumerate(ss))
missao(w, 4, 'A sílaba sumiu', 2, 'Uma sílaba de cada palavra caiu no buraco da caverna! Escreva a sílaba que está faltando.',
       grid([f'{emo(e)}<span class="sbs">{comfalta(p, k)}</span>' for e, p, k in falt]), 'lia')
GAB.append(('Mundo 2 · Missão 4', [f'{silabas(p)[k]} ({p.replace("-", "")})' for e, p, k in falt]))

emb = [('⚽', 'BO-LA', 'LA · BO'), ('🏠', 'CA-SA', 'SA · CA'), ('🐱', 'GA-TO', 'TO · GA'), ('🦆', 'PA-TO', 'TO · PA'),
       ('🍅', 'TO-MA-TE', 'MA · TE · TO'), ('🐒', 'MA-CA-CO', 'CO · MA · CA'), ('🦒', 'GI-RA-FA', 'FA · GI · RA'), ('🍌', 'BA-NA-NA', 'NA · NA · BA')]
missao(w, 5, 'Sílabas embaralhadas', 2, 'As sílabas estão bagunçadas! Coloque na ordem certa e escreva a palavra.',
       grid([f'{emo(e)}<span class="emb">{m}</span><span class="seta">→</span><span class="linha pauta"></span>' for e, p, m in emb], 1))
GAB.append(('Mundo 2 · Missão 5', [p.replace('-', '') for e, p, m in emb]))

rim = [('GATO', 'RATO'), ('BOLA', 'COLA'), ('PÃO', 'MÃO'), ('JANELA', 'PANELA'), ('CASTELO', 'MARTELO'), ('FOCA', 'PIPOCA')]
r2 = [b for a, b in rim]; random.Random(5).shuffle(r2)
c1 = ''.join(f'<div class="lig"><span class="pw">{a}</span><span class="dot"></span></div>' for a, b in rim)
c2 = ''.join(f'<div class="lig"><span class="dot"></span><span class="pw">{b}</span></div>' for b in r2)
missao(w, 6, 'Palavras que rimam', 2, 'Rimar é quando o FINAL das palavras tem o mesmo som: GATO e RATO. Leia em voz alta e ligue as palavras que rimam. Adulto: se precisar, leia as palavras junto com a criança.',
       f'<div class="ligar">{"".join([f"<div class=lc>{c1}</div>", f"<div class=lc>{c2}</div>"])}</div>'
       '<h3 class="h3">Agora invente: escreva uma palavra que rima com LUA:</h3><span class="linha wide"></span>', 'lia')
GAB.append(('Mundo 2 · Missão 6', [f'{a} – {b}' for a, b in rim] + ['Rima com LUA: RUA, TUA, SUA (aceite outras rimas)']))

ch = [('🔑', '__AVE', 'CH', 'CHAVE'), ('🌧️', '__UVA', 'CH', 'CHUVA'), ('🐝', 'ABE__A', 'LH', 'ABELHA'), ('🐰', 'COE__O', 'LH', 'COELHO'),
      ('👂', 'ORE__A', 'LH', 'ORELHA'), ('🐔', 'GALI__A', 'NH', 'GALINHA'), ('🕷️', 'ARA__A', 'NH', 'ARANHA'), ('🐤', 'PINTI__O', 'NH', 'PINTINHO')]
def chm(m): return m.replace('__', '<span class="sb sm"></span>')
missao(w, 7, 'CH, LH e NH', 3, 'Algumas letras andam em dupla e fazem um som só: CH, LH e NH. Complete cada palavra com a dupla certa.',
       '<div class="duplas"><span>CH</span><span>LH</span><span>NH</span></div>' + grid([f'{emo(e)}<span class="pal">{chm(m)}</span>' for e, m, d, p in ch]))
GAB.append(('Mundo 2 · Missão 7', [f'{d} ({p})' for e, m, d, p in ch]))

g2 = [f'{emo("🐸")}<span>Quantas sílabas tem SAPO?</span><span class="lb"></span>', f'{emo("🐴")}<span>Quantas sílabas tem CAVALO?</span><span class="lb"></span>',
      f'{emo("🎂")}<span>Junte:</span><span class="pal">BO + LO =</span><span class="linha"></span>', f'{emo("🪁")}<span>Complete:</span><span class="sbs">{comfalta("PI-PA", 1)}</span>',
      f'{emo("🧳")}<span>Arrume:</span><span class="emb">LA · MA</span><span class="seta">→</span><span class="linha"></span>', f'{emo("🔑")}<span>CH, LH ou NH?</span><span class="pal">{chm("__AVE")}</span>',
      '<span>Circule a que rima com PATO:</span><span class="pw">GATO</span><span class="pw">BOLA</span>', f'{emo("🐔")}<span>CH, LH ou NH?</span><span class="pal">{chm("GALI__A")}</span>']
if DOWN:
    g2[3] = f'{emo("👟")}<span>Arrume:</span><span class="emb">TO · PA · SA</span><span class="seta">→</span><span class="linha"></span>'
    g2[6] = f'{emo("🍃")}<span>CH, LH ou NH?</span><span class="pal">{chm("FO__A")}</span>'
missao(w, 8, 'Desafio do Guardião', 3, '<b>Aranha:</b> "Só sai da caverna quem vencer os meus 8 desafios de sílabas. Vamos lá!"', grid(g2, 1), 'aranha')
GAB.append(('Mundo 2 · Missão 8', ['2 sílabas', '3 sílabas', 'BOLO', 'SAPATO' if DOWN else 'PA', 'MALA', 'CH', 'LH (FOLHA)' if DOWN else 'GATO', 'NH']))
vitoria(w, 'Você montou todas as sílabas e a Aranha abriu o caminho da Caverna!')

# ================= MUNDO 3 =================
w = WORLDS[2]; abertura(w)
nom = [('🐱', 'GATO'), ('⚽', 'BOLA'), ('🐸', 'SAPO'), ('🪁', 'PIPA'), ('🌙', 'LUA'), ('🎲', 'DADO'), ('🐄', 'VACA'), ('👑', 'COROA')]
missao(w, 1, 'O nome das coisas', 1, 'Escreva o nome de cada figura, uma letra em cada bloco. O número de blocos ajuda!',
       grid([f'{emo(e)}{boxes(len(p))}' for e, p in nom]))
GAB.append(('Mundo 3 · Missão 1', [p for e, p in nom]))

cw = ['BLOCO', 'PEDRA', 'OURO', 'LAVA', 'TOCHA', 'MAPA', 'CHAVE', 'CRISTAL']
N = 10
rr = random.Random(3)
while True:
    g = [[''] * N for _ in range(N)]; pos = {}; ok = True
    for word in cw:
        placed = False
        for _ in range(200):
            d = rr.choice('HV'); r = rr.randrange(N); c = rr.randrange(N)
            cells = [(r, c + i) if d == 'H' else (r + i, c) for i in range(len(word))]
            if any(x >= N or y >= N for x, y in cells): continue
            if all(g[x][y] in ('', word[i]) for i, (x, y) in enumerate(cells)):
                for i, (x, y) in enumerate(cells): g[x][y] = word[i]
                pos[word] = cells; placed = True; break
        if not placed: ok = False; break
    if ok: break
fill = 'ABCDEFGHIJLMNOPRSTUV'
for r in range(N):
    for c in range(N):
        if not g[r][c]: g[r][c] = rr.choice(fill)
def cpgrid(hl=False):
    on = set(x for v in pos.values() for x in v) if hl else set()
    return '<div class="cp">' + ''.join(f'<span class="{"on" if (r, c) in on else ""}">{g[r][c]}</span>' for r in range(N) for c in range(N)) + '</div>'
missao(w, 2, 'Caça-palavras do castelo', 1, 'Encontre as 8 palavras escondidas. Elas estão na horizontal (→) ou na vertical (↓). Pinte cada uma que achar.',
       f'<div class="cpw">{cpgrid()}<div class="cpl">' + ''.join(f'<span>{img(I["ouro"], "ci")} {x}</span>' for x in cw) + '</div></div>', 'lia')
GAB.append(('Mundo 3 · Missão 2', ['__CPGRID__']))

frs = [(['dorme', 'O', 'gato'], 'O gato dorme.'), (['pula', 'sapo', 'O'], 'O sapo pula.'), (['bola', 'Theo', 'a', 'chuta'], 'Theo chuta a bola.'),
       (['livro', 'um', 'lê', 'Lia'], 'Lia lê um livro.'), (['alto', 'voa', 'dragão', 'O'], 'O dragão voa alto.'), (['é', 'A', 'lua', 'bonita'], 'A lua é bonita.')]
missao(w, 3, 'Arrumando frases', 2, 'O vento bagunçou as palavras! Escreva a frase na ordem certa. Lembre: começa com letra maiúscula e termina com ponto.',
       grid([f'<span class="chips">{"".join(f"<span>{x}</span>" for x in ws)}</span><span class="linha wide"></span>' for ws, r in frs], 1, 'ex ex-l'))
GAB.append(('Mundo 3 · Missão 3', [r for ws, r in frs] + ['Aceite outras ordens corretas, como "Bonita é a lua."']))

cmp_ = [('A ____ está no céu.', 'lua'), ('O ____ late para o carteiro.', 'cachorro'), ('Lia come uma ____ vermelha.', 'maçã'),
        ('Theo calçou a ____ no pé.', 'bota'), ('A ____ voa de flor em flor.', 'abelha'), ('O ____ mora na água.', 'peixe')]
banco = [r for f, r in cmp_]; random.Random(9).shuffle(banco)
missao(w, 4, 'Complete a frase', 2, 'Escolha no banco de palavras a palavra certa para cada frase e escreva no espaço.',
       '<div class="banco">' + ''.join(f'<span>{b}</span>' for b in banco) + '</div>' +
       grid([f'<span class="fr">{f.replace("____", "<span class=lin2></span>")}</span>' for f, r in cmp_], 1, 'ex ex-l'))
GAB.append(('Mundo 3 · Missão 4', [f.replace('____', r.upper()) for f, r in cmp_]))

corr = [('theo gosta de blocos', 'Theo gosta de blocos.'), ('a lia tem um mapa', 'A Lia tem um mapa.'), ('o golem é gigante', 'O Golem é gigante.'),
        ('a aranha mora na caverna', 'A Aranha mora na caverna.'), ('o castelo é de pedra', 'O castelo é de pedra.')]
missao(w, 5, 'Detetive das frases', 2, 'O Theo escreveu estas frases com pressa e esqueceu a letra MAIÚSCULA e o ponto final. Reescreva do jeito certo.',
       grid([f'<span class="fr err">{a}</span><span class="linha wide"></span>' for a, b in corr], 1, 'ex ex-l') +
       '<div class="tip">Nomes de pessoas e personagens, como Theo e Lia, também começam com letra maiúscula!</div>')
GAB.append(('Mundo 3 · Missão 5', [b for a, b in corr]))

plu = [('🐱', 'um gato', 'dois gatos'), ('⚽', 'uma bola', 'duas bolas'), ('🏠', 'uma casa', 'duas casas'), ('🦆', 'um pato', 'dois patos'),
       ('🌸', 'uma flor', 'duas flores'), ('🍌', 'uma banana', 'duas bananas')]
missao(w, 6, 'Um ou muitos?', 2, 'Quando tem mais de um, a palavra muda! Olhe o exemplo e complete.',
       '<div class="exemplo">' + emo('🐱') + ' um gato  →  ' + emo('🐱') + emo('🐱') + ' dois <b>gatos</b></div>' +
       grid([f'{emo(e)}<span class="fr">{a}</span><span class="seta">→</span>{emo(e)}{emo(e)}<span class="fr">{b.split()[0]}</span><span class="linha"></span>' for e, a, b in plu[1:]], 1, 'ex ex-l'), 'lia')
GAB.append(('Mundo 3 · Missão 6', [b for e, a, b in plu[1:]]))

troc = [('GATO', '🦆', 'PATO', 'a primeira'), ('PATO', '🐭', 'RATO', 'a primeira'), ('MALA', '🍬', 'BALA', 'a primeira'),
        ('BALA', '⚽', 'BOLA', 'a segunda'), ('BOLA', '🎂', 'BOLO', 'a última'), ('DEDO', '🎲', 'DADO', 'a segunda')]
missao(w, 7, 'Troque uma letra', 3, 'Mágica das palavras: trocando UMA letra, nasce outra palavra! Leia a dica e escreva a palavra nova.',
       grid([f'<span class="pw">{a}</span><span class="cmd">troque {q} letra</span><span class="seta">→</span>{emo(e)}{boxes(len(b))}' for a, e, b, q in troc], 1, 'ex ex-l'))
GAB.append(('Mundo 3 · Missão 7', [f'{a} → {b}' for a, e, b, q in troc]))

g3 = [f'<span class="cmd">Escreva o nome:</span>{emo("🦆")}{boxes(4)}', f'<span class="cmd">Escreva o nome:</span>{emo("🍇")}{boxes(3)}', '<span class="cmd">Arrume a frase:</span><span class="chips"><span>come</span><span>Theo</span><span>bolo</span></span><span class="linha wide"></span>',
      '<span class="cmd">Corrija (maiúscula e ponto):</span><span class="fr err">o dragão voa</span><span class="linha wide"></span>', '<span class="cmd">Escolha a palavra certa:</span><span class="fr">O <span class=lin2></span> brilha no céu. (sol / bota)</span>',
      f'<span class="cmd">Complete:</span>{emo("🐸")}<span class="fr">um sapo → dois</span><span class="linha"></span>']
if DOWN:
    g3[4] = f'<span class="cmd">Escreva o nome:</span>{emo("🐻")}{boxes(4)}'
    g3[5] = '<span class="cmd">Corrija (maiúscula e ponto):</span><span class="fr err">a lia lê um livro</span><span class="linha wide"></span>'
missao(w, 8, 'Desafio do Guardião', 3, '<b>Dragão:</b> "Eu guardei o último livro do castelo. Vença os 6 desafios para abrir a biblioteca!"', grid(g3, 1, 'ex ex-l'), 'dragao')
GAB.append(('Mundo 3 · Missão 8', ['PATO', 'UVA', 'Theo come bolo.', 'O dragão voa.'] + (['URSO', 'A Lia lê um livro.'] if DOWN else ['sol', 'sapos'])))
vitoria(w, 'Você arrumou todas as palavras e frases do Castelo. O Dragão está orgulhoso!')

# ================= MUNDO 4 =================
w = WORLDS[3]; abertura(w)
def texto(t, titulo, figs=''):
    return f'<div class="texto"><h3>{titulo}</h3>{figs}{"".join(f"<p>{x}</p>" for x in t)}</div>'
def mc(q, ops):
    return f'<div class="q"><p>{q}</p><div class="ops{" col" if max(map(len, ops)) > 16 else ""}">' + ''.join(f'<span><span class="ck"></span>{o}</span>' for o in ops) + '</div></div>'
def qa(q, n=1):
    return f'<div class="q"><p>{q}</p>' + '<span class="linha wide"></span>' * n + '</div>'

missao(w, 1, 'O baú da floresta', 1, 'Leia a história com calma. Depois marque um X na resposta certa.',
       texto(['Theo achou um baú na floresta.', 'O baú era grande e dourado.', 'Dentro dele havia três cristais azuis.', 'Theo chamou a Lia para ver.', 'Os dois ficaram muito felizes.'], 'O baú da floresta', img(I['bau'], 'tx-img')) +
       mc('1. O que Theo achou?', ['uma bola', 'um baú', 'um gato']) + mc('2. Como era o baú?', ['pequeno e preto', 'grande e dourado', 'velho e quebrado']) +
       mc('3. Quantos cristais havia dentro?', ['dois', 'três', 'cinco']) + mc('4. Quem Theo chamou?', ['a Lia', 'o Golem', 'a Aranha']))
GAB.append(('Mundo 4 · Missão 1', ['1. um baú', '2. grande e dourado', '3. três', '4. a Lia']))

missao(w, 2, 'Chuva na caverna', 1, 'Leia a história. Depois pinte V se a frase for verdadeira e F se for falsa.',
       texto(['Choveu muito na Vila dos Blocos.', 'Lia e Theo correram para a caverna.', 'Lá dentro estava escuro, mas Lia tinha uma tocha.', 'Eles viram uma aranha roxa dormindo.', 'Bem devagar, saíram sem fazer barulho.'], 'Chuva na caverna', img(I['tocha'], 'tx-img')) +
       '<div class="vf">' + ''.join(f'<div class="vfr"><span>{s}</span><span class="vfb">V</span><span class="vfb">F</span></div>' for s in
       ['Choveu muito na Vila dos Blocos.', 'Theo tinha uma tocha.', 'A aranha estava dormindo.', 'A aranha era verde.', 'Eles saíram fazendo muito barulho.']) + '</div>'
       + qa('Por que Lia e Theo correram para a caverna?'), 'lia')
GAB.append(('Mundo 4 · Missão 2', ['V', 'F (era a Lia)', 'V', 'F (era roxa)', 'F (saíram sem barulho)', 'Porque estava chovendo muito.']))

seq = ['Na primeira vez, o dragão caiu na grama.', 'Na terceira vez, o dragão voou por cima do castelo.', 'Na segunda vez, bateu as asas mais forte e subiu um pouco.', 'Theo e Lia gritaram: "Você consegue!"']
missao(w, 3, 'O dragão que queria voar', 2, 'Leia a história. Depois numere as frases de 1 a 4, na ordem em que aconteceram.',
       texto(['O Dragão queria voar bem alto.', 'Na primeira vez, ele caiu na grama.', 'Na segunda vez, bateu as asas mais forte e subiu um pouco.', 'Theo e Lia gritaram: "Você consegue!"', 'Na terceira vez, o dragão voou por cima do castelo.'], 'O dragão que queria voar', img(C['dragao'], 'tx-img')) +
       '<div class="seq">' + ''.join(f'<div class="sqr"><span class="lb"></span><span>{s}</span></div>' for s in seq) + '</div>' +
       qa('O que você aprendeu com o dragão?'))
GAB.append(('Mundo 4 · Missão 3', ['Números, de cima para baixo: 1, 4, 2, 3', 'Resposta pessoal (ex.: não desistir, tentar de novo).']))

missao(w, 4, 'Um bilhete da Lia', 2, 'Bilhete é um recado curto. Leia o bilhete que a Lia deixou e responda.',
       '<div class="bilhete"><p>Theo,</p><p>Fui à aldeia comprar pão. Volto às 4 horas.</p><p>Não esqueça de dar água para as plantas!</p><p class="ass">Beijos,<br>Lia</p></div>' +
       qa('1. Quem escreveu o bilhete?') + qa('2. Para quem é o bilhete?') + qa('3. Aonde a Lia foi?') + qa('4. A que horas ela volta?') + qa('5. O que o Theo não pode esquecer?'), 'lia')
GAB.append(('Mundo 4 · Missão 4', ['1. A Lia.', '2. Para o Theo.', '3. À aldeia (comprar pão).', '4. Às 4 horas.', '5. De dar água para as plantas.']))

missao(w, 5, 'A receita do suco', 2, 'Uma receita ensina a preparar um alimento ou uma bebida. Leia a receita do suco de uva da Lia e responda.',
       '<div class="receita"><h3>🍇 Suco de uva da Lia</h3><div class="rc2"><div><b>Ingredientes</b><ul><li>2 copos de uva</li><li>1 copo de água</li><li>1 colher de açúcar</li></ul></div>'
       '<div><b>Modo de fazer</b><ol><li>Lave bem as uvas.</li><li>Coloque tudo no liquidificador.</li><li>Peça ajuda a um adulto para bater.</li><li>Coe e sirva gelado.</li></ol></div></div></div>' +
       qa('1. Quantos copos de uva vão no suco?') + qa('2. O que você faz primeiro?') + qa('3. Por que é preciso pedir ajuda a um adulto?') + qa('4. Como o suco deve ser servido?'))
GAB.append(('Mundo 4 · Missão 5', ['1. 2 copos.', '2. Lavar bem as uvas.', '3. Porque o liquidificador é perigoso para crianças.', '4. Gelado.']))

missao(w, 6, 'Poema da torre', 2, 'Poema é um texto com versos, e muitos têm rimas. Leia o poema em voz alta e responda.',
       '<div class="poema"><p>Um bloco aqui,<br>outro bloco ali,<br>a torre vai subindo<br>e eu vou sorrindo.</p><p>Bloco de grama,<br>bloco de pedra,<br>quem constrói junto<br>nunca se perde.</p></div>' +
       qa('1. O que vai subindo?') + qa('2. Copie duas palavras do poema que rimam:') + qa('3. Quais blocos aparecem no poema?') +
       '<div class="q"><p>4. Desenhe a sua torre de blocos:</p><div class="desenho"></div></div>', 'lia')
GAB.append(('Mundo 4 · Missão 6', ['1. A torre.', '2. subindo / sorrindo (também vale: aqui / ali).', '3. Bloco de grama e bloco de pedra.', '4. Desenho livre.']))

missao(w, 7, 'Eu também escrevo!', 3, 'Olhe a cena da Floresta. Escreva 3 frases sobre o que você vê. Use letra maiúscula no começo e ponto no final.',
       img(S['m1'], 'esc-img') + '<div class="escrita">' + '<span class="linha full"></span>' * 6 + '</div>' +
       '<div class="tip">Ideias: Quem está na cena? O que eles estão fazendo? O que tem na floresta?</div>')
GAB.append(('Mundo 4 · Missão 7', ['Resposta pessoal. Confira maiúscula no começo e ponto no final. Ex.: Theo empilha blocos. Lia está sentada no tronco. O Golem espia atrás da árvore.']))

missao(w, 8, 'Desafio do Guardião', 3, '<b>Rei Magma:</b> "Vou contar a última história. Leia e responda para devolver todas as histórias ao Grande Livro!"',
       texto(['O Rei Magma fez uma festa no vulcão.', 'Ele convidou o Golem, a Aranha, o Dragão e todos os amigos da aldeia.', 'Theo levou bolo de chocolate e Lia levou suco de uva.', 'No fim da festa, o Rei abriu o Grande Livro.', 'Todas as letras tinham voltado! O Rei agradeceu a Theo e a Lia com um abraço bem quentinho.'], 'A festa no vulcão') +
       mc('1. Onde foi a festa?', ['no castelo', 'no vulcão', 'na caverna']) + qa('2. O que Theo levou para a festa?') + qa('3. E a Lia, o que levou?') +
       mc('4. O que o Rei descobriu ao abrir o Grande Livro?', ['que as letras tinham voltado', 'que o livro estava rasgado', 'que faltava uma página']) +
       qa('5. Por que você acha que o abraço do Rei era "quentinho"?'), 'rei')
GAB.append(('Mundo 4 · Missão 8', ['1. no vulcão', '2. Bolo de chocolate.', '3. Suco de uva.', '4. que as letras tinham voltado', '5. Resposta pessoal. Ex.: porque o Rei Magma é feito de lava e é quentinho.']))
vitoria(w, 'Você entendeu todas as histórias e o Rei Magma devolveu o Grande Livro!')

# ============ FINAL ============
page(f'''<div class="band" style="--c:#1d4e89"><span class="bw">MISSÃO FINAL</span><span class="bt">O Portal das Histórias</span><span class="stars">★★★</span></div>
{img(S['fim'], 'fim-img')}
<div class="ibal" style="--bg:#EEF3FA;--c:#1d4e89">{img(H['lia2'], 'ib-img')}<p>O Grande Livro está completo! Para abrir o Portal, escreva a <b>sua própria história</b> com Theo e Lia. Pode ser uma aventura nova!</p></div>
<div class="q"><p>Título da minha história:</p><span class="linha wide"></span></div>
<div class="escrita">{'<span class="linha full"></span>' * 8}</div>
<div class="tip">Lembre: começo (onde e com quem), meio (o que aconteceu) e fim (como terminou).</div>''')
GAB.append(('Missão Final', ['Produção livre. Valorize a ideia, a ordem começo-meio-fim, maiúsculas e pontos.']))

# ============ CERTIFICADO ============
cs = ''.join(img(I[k], 'si') for k in ['grama', 'pedra', 'madeira', 'ouro', 'cristal'] * 4)
page(f'''<div class="cert"><div class="strip cs">{cs}</div>
<h1 class="cert-t">CERTIFICADO</h1><div class="cert-s">DE MESTRE DA LEITURA E DA ESCRITA</div>
<p>Certificamos que</p><div class="cert-nome"></div><div class="cert-nl">nome do(a) aventureiro(a)</div>
<p>atravessou os 4 mundos da Missão Blocos, recuperou as letras, as sílabas, as palavras e as histórias, e agora é oficialmente</p>
<div class="cert-big">★ HERÓI DO GRANDE LIVRO ★</div>
{img(H['trofeu'], 'cert-img')}
<div class="cert-sig"><div><div class="cert-line s"></div>Data</div><div><div class="cert-line s"></div>Assinatura de quem acompanhou</div></div>
<div class="strip cs">{cs}</div></div>''', 'p-cert', False)

# ============ GABARITO ============
def gabhtml(items):
    out = ''
    for t, rs in items:
        if rs == ['__CPGRID__']:
            g_ = cpgrid(True).replace('class="cp"', 'class="cp small"'); out += f'<div class="gb"><h4>{t}</h4>{g_}</div>'
            continue
        short = all(len(r) <= 22 for r in rs) and not any(re.match(r'\d+[.)]', r) for r in rs)
        if short and len(rs) > 1:
            out += f'<div class="gb"><h4>{t}</h4><div class="gi">' + ''.join(f'<span><b>{i}</b> {r}</span>' for i, r in enumerate(rs, 1)) + '</div></div>'
        else:
            out += f'<div class="gb"><h4>{t}</h4><ul>' + ''.join(f'<li>{r}</li>' for r in rs) + '</ul></div>'
    return out
_parts = [(0, 8), (8, len(GAB))] if DOWN else [(0, 8), (8, 16), (16, 24), (24, len(GAB))]
for k, (a, b) in enumerate(_parts, 1):
    page(f'<div class="kicker">PARA OS PAIS</div><h2 class="pt">Gabarito (parte {k} de {len(_parts)})</h2><div class="gbs">{gabhtml(GAB[a:b])}</div>')

# ============ CONTRACAPA ============
page(f'''{strip()}<div class="contra"><h1 class="capa-t small">PARABÉNS,<br>AVENTUREIRO(A)!</h1>
<div class="contra-img">{img(H['theoF'], '')}{img(H['liaF'], '')}</div>
<p class="lead center">Theo e Lia vão voltar com novas missões.<br>Até a próxima aventura!</p>
<p class="small center">Missão Blocos © 2026 · Uso pessoal e familiar · Proibida a revenda ou distribuição.</p></div>{strip()}''', 'p-capa', False)

CSS = open(SP + 'up/leitura.css').read()
if BW: CSS += open(SP + 'up/bw.css').read()
body = ''
for i, (b, cls, num_, st) in enumerate(pages, 1):
    pn = f'<div class="pnum">MISSÃO BLOCOS · LEITURA E ESCRITA{' ESSENCIAL' if DOWN else ''} · {i}</div>' if num_ else ''
    body += f'<section class="page {cls}" style="{st}">{b}{pn}</section>\n'
open(OUT, 'w').write(f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Silkscreen:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{body}</body></html>''')
if BW:
    def _g(m):
        h = m.group(1); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4)); y = .299 * r + .587 * g + .114 * b
        y = min(y, 140) if y < 200 else y
        return '#%02x%02x%02x' % ((int(y),) * 3)
    html = open(OUT).read(); html = re.sub(r'#([0-9A-Fa-f]{6})\b', _g, html); open(OUT, 'w').write(html)
json.dump(GAB, open(SP + 'up/gabarito.json', 'w'), ensure_ascii=False, indent=1)
print('paginas', len(pages))

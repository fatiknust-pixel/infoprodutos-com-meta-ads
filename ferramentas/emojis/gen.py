import html, re, unicodedata
LEIT=set("⭐ 🦆 ⚽ 🐱 🍌 🐸 🎲 🐒 🌙 🏠 🍅 🐄 🎂 🍇 🦒 🔔 🔑 🐴 🪁 🌸 🐝 🥚 🦁 ☀️ 🐢 🐭 🐻 🍿 🧳 🐔 ⛪ 🦄 🍎 🐟 🦓 🦷 👢 🐊 🕯️ 👂 🕷️ 🌧️ 🐰 🐤 👑 🍬".split())
DOWN=set("🐸 ⚽ 🎲 🦆 🐱 🌙 🍌 🐒 🔑 🍅 🐻 🎂 🍇 🔔 🐄 🐢 🦒 🐴 🐔 ☀️ 🍎 🐟 🐭 🦓 🦷 🦁 🍿 🏠 🐝 👂 🕷️ 🌧️ 🐰 🐤 👟 🧳 🍃 🪁 👑".split())
F=[
('🐱','GATO','gatinho laranja sentado, de frente, sorrindo'),
('⚽','BOLA','bola de futebol clássica branca e preta'),
('🐸','SAPO','sapinho verde sentado, olhos grandes'),
('🎲','DADO','dado branco de pontos pretos, em 3/4'),
('🦆','PATO','patinho amarelo-branco de corpo inteiro, de lado'),
('🐒','MACACO','macaquinho marrom sentado, segurando o rabo'),
('🍌','BANANA','banana amarela madura, inteira'),
('🌙','LUA','lua crescente amarela e brilhante'),
('🏠','CASA','casinha simples com telhado vermelho e porta'),
('🍅','TOMATE','tomate vermelho com cabinho verde'),
('🐄','VACA','vaquinha malhada branca e preta, de corpo inteiro'),
('🎂','BOLO','bolo de aniversário com cobertura e velinhas'),
('🍇','UVA','cacho de uvas roxas com folha'),
('🦒','GIRAFA','girafa de corpo inteiro, pescoço longo'),
('🔔','SINO','sino dourado com laço vermelho'),
('🔑','CHAVE','chave antiga dourada'),
('🐴','CAVALO','cavalo marrom de corpo inteiro, de lado'),
('🪁','PIPA','pipa colorida em losango com rabiola'),
('🐝','ABELHA','abelhinha amarela e preta com asas'),
('🥚','OVO','ovo branco-creme inteiro'),
('🦁','LEÃO','leão com juba, de frente, simpático'),
('☀️','SOL','sol amarelo com raios (sem rosto)'),
('🐢','TARTARUGA','tartaruga verde de lado, casco desenhado'),
('🐭','RATO','ratinho cinza sentado, orelhas redondas'),
('🐻','URSO','ursinho marrom de corpo inteiro, sentado'),
('🍿','PIPOCA','balde listrado vermelho e branco cheio de pipoca'),
('🧳','MALA','mala de viagem com alça'),
('🐔','GALINHA','galinha branca com crista vermelha'),
('⭐','ESTRELA','estrela amarela de 5 pontas'),
('⛪','IGREJA','capelinha branca com torre e sino'),
('🦄','UNICÓRNIO','unicórnio branco com chifre e crina colorida'),
('🍎','MAÇÃ','maçã vermelha com folhinha'),
('🐟','PEIXE','peixinho laranja de lado'),
('🦓','ZEBRA','zebra de corpo inteiro, de lado'),
('🦷','DENTE','dente branco brilhante, simpático'),
('👢','BOTA','bota de cano alto marrom'),
('🐊','JACARÉ','jacaré verde de corpo inteiro, de lado'),
('🕯️','VELA','vela acesa num pires'),
('👂','ORELHA','orelha humana simples, cor de pele'),
('🕷️','ARANHA','aranhinha preta simples e fofa (diferente da chefona Aranha!)'),
('🌧️','CHUVA','nuvem cinza com gotas de chuva caindo'),
('🐰','COELHO','coelhinho branco sentado, orelhas em pé'),
('🐤','PINTINHO','pintinho amarelo fofinho'),
('👑','COROA','coroa dourada com pedras coloridas'),
('🌸','FLOR','flor cor-de-rosa com miolo amarelo'),
('🍬','BALA','bala embrulhada em papel colorido torcido'),
('👟','SAPATO','tênis infantil colorido'),
('🍃','FOLHA','folha verde com nervuras'),
]
def slug(w):
    s=unicodedata.normalize('NFD',w.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub('[^a-z0-9]+','-',s).strip('-')
SITE=[
('🟩','Somar (página de vendas)','pilha de 3 blocos de grama empilhados'),
('⛏️','Subtrair (página de vendas)','picareta de madeira e pedra quebrando um bloco'),
('🏰','Multiplicar / Mundo 3','castelo de blocos de pedra com bandeirinhas'),
('🌋','Dividir / Mundo 4','vulcãozinho de blocos com lava laranja'),
('🌲','Mundo 1','árvore de blocos da floresta'),
('🏆','Missão Final','troféu dourado com um bloco de grama no topo'),
('🎁','Bônus','baú do tesouro de madeira aberto, com brilho dourado'),
('🧱','Logo / títulos','3 blocos (grama, pedra e ouro) juntos'),
('🔒','Spoiler do quiz','cadeado dourado em formato de bloco'),
('🛡️','Garantia de 7 dias','escudo dourado com um sinal de certo'),
]
cards=[]
for i,(e,w,d) in enumerate(F,1):
    onde=' · '.join(x for x,s in [('Leitura',LEIT),('Essencial',DOWN)] if e in s) or 'Leitura'
    cards.append((f'{i:02d}',e,w,d,onde,f'fig-{i:02d}-{slug(w)}.png'))
scards=[(f'S{i}',e,w,d,'Site',f'site-{i:02d}-{slug(w.split(" (")[0].split(" / ")[0])}.png') for i,(e,w,d) in enumerate(SITE,1)]
BASE='''Vou te pedir uma coleção de figuras para uma apostila infantil de leitura (crianças de 6 a 9 anos). Guarde este padrão e aplique em cada pedido desta conversa:

Cada figura é um objeto ou animal em 3D estilizado, fofo e simpático, no mesmo estilo de massinha (clay) dos personagens Theo e Lia: formas arredondadas, texturas suaves, cores vivas e alegres. A figura precisa ser reconhecida NA HORA por uma criança pequena: forma clássica, de frente ou de 3/4, sem cenário.

Um único elemento por imagem, centralizado, ocupando cerca de 80% do quadro. Luz de estúdio suave, sombra de contato leve logo abaixo.

Formato: quadrado 1024×1024, fundo transparente (PNG). Precisa continuar legível impresso pequeno, com 1,5 cm, e também em preto e branco.

Arte 100% original: sem texto, sem letras, sem números, sem logotipos e sem imitar personagens ou jogos existentes.

Responda só "Pronto" e espere a primeira figura.'''
def card(c):
    n,e,w,d,onde,fn=c
    return f'<div class="c"><div class="n">{n}</div><div class="e">{e}</div><div class="w">{html.escape(w)}</div><div class="d">{html.escape(d)}</div><div class="o">{onde}</div><div class="f">{fn}</div></div>'
pages=[]
pages.append(f'''<section class="pg"><div class="kick">MISSÃO BLOCOS · LISTA DE FIGURAS</div><h1>Emojis para trocar por imagens</h1>
<p class="lead">São <b>{len(cards)} figuras</b> das apostilas de Leitura e Escrita (upsell e Essencial) e <b>{len(scards)} ícones</b> da página de vendas e do quiz. A apostila de Matemática e o bump não usam emojis.</p>
<h2>Como pedir no ChatGPT</h2>
<ol><li>Cole a <b>mensagem base</b> abaixo, uma vez só.</li><li>Depois mande uma figura por mensagem, assim: <i>"Figura 01: GATO — gatinho laranja sentado, de frente, sorrindo"</i>.</li><li>Se o fundo vier branco, peça: <i>"remova o fundo e entregue em PNG transparente"</i>.</li><li>Salve cada imagem com o <b>nome do arquivo</b> que está no cartão (ex.: <code>fig-01-gato.png</code>). Assim eu troco tudo de uma vez.</li></ol>
<h2>Mensagem base (cole primeiro)</h2><pre>{html.escape(BASE)}</pre>
<p class="note">Para os ícones do site (cartões S1 a S10), use a mesma mensagem, trocando "objeto ou animal" por "ícone".</p></section>''')
for k in range(0,len(cards),16):
    pages.append(f'<section class="pg"><div class="kick">FIGURAS DA LEITURA · {k+1} a {min(k+16,len(cards))}</div><div class="grid">{"".join(card(c) for c in cards[k:k+16])}</div></section>')
pages.append(f'<section class="pg"><div class="kick">ÍCONES DA PÁGINA DE VENDAS E DO QUIZ (opcional)</div><div class="grid">{"".join(card(c) for c in scards)}</div><p class="note" style="margin-top:8mm">Os outros emojis do site (✅, ❌, carinhas do quiz, setas) são de interface e ficam melhor como emoji.</p></section>')
css='''@page{size:A4;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Fredoka,"Noto Color Emoji",sans-serif;color:#1f2d3a}
.pg{width:210mm;height:297mm;padding:14mm 13mm;page-break-after:always;background:linear-gradient(180deg,#e3f4ff,#fff8ea);overflow:hidden}
.kick{font-family:Silkscreen,monospace;font-size:3.4mm;color:#b9772f;letter-spacing:.4mm;margin-bottom:5mm}
h1{font-size:10mm;color:#1d4e89;line-height:1.1;margin-bottom:4mm}h2{font-size:5.4mm;color:#1d4e89;margin:6mm 0 2.5mm}
.lead{font-size:4.3mm;line-height:1.45}ol{margin-left:6mm;font-size:4mm;line-height:1.6}code{background:#fff;border:1px solid #dde5ec;border-radius:1mm;padding:0 1mm}
pre{white-space:pre-wrap;font-family:Fredoka,sans-serif;font-size:3.45mm;line-height:1.45;background:#fff;border:.5mm dashed #f2b632;border-radius:3mm;padding:4mm}
.note{font-size:3.6mm;color:#5d6b78;margin-top:3mm}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:3.5mm}
.c{background:#fff;border:.5mm solid #e3e9ef;border-radius:3mm;padding:2.5mm;text-align:center;height:62mm;display:flex;flex-direction:column;align-items:center;position:relative}
.n{position:absolute;top:2mm;left:2.5mm;font-size:3.2mm;font-weight:700;color:#fff;background:#1d4e89;border-radius:1.2mm;padding:.3mm 1.5mm}
.e{font-family:"Noto Color Emoji";font-size:17mm;line-height:1;margin:4mm 0 2mm}
.w{font-size:4.6mm;font-weight:700;color:#1d4e89}
.d{font-size:3.1mm;line-height:1.3;color:#1f2d3a;margin-top:1mm;flex:1}
.o{font-size:2.6mm;color:#2c7a37;font-weight:600}
.f{font-size:2.6mm;color:#8795a3;margin-top:.8mm;font-family:monospace}'''
open('lista.html','w').write(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;600;700&family=Silkscreen:wght@700&display=swap" rel="stylesheet"><style>{css}</style></head><body>{"".join(pages)}</body></html>')
print(len(cards), len(scards), len(pages))

import html
G=[
('QUIZ · PERGUNTA 1: IDADE', 'q', [
 ('🧒','5 anos ou menos','torre de 1 bloco de grama, pequenininha','Quiz · P1'),
 ('🎒','6 ou 7 anos','torre de 2 blocos de grama','Quiz · P1'),
 ('📚','8 ou 9 anos','torre de 3 blocos (grama, pedra e madeira)','Quiz · P1'),
 ('🏅','10 anos','torre de 4 blocos com bandeirinha no topo','Quiz · P1'),
]),
('QUIZ · PERGUNTA 2: ONDE A MATEMÁTICA PEGA', 'q', [
 ('✋','Conta nos dedos','mãozinha de massinha mostrando 3 dedos','Quiz · P2'),
 ('➖','Subtração trava','bloco de pedra rachando ao meio, com pedacinhos soltos','Quiz · P2'),
 ('✖️','Tabuada não entra','grade de 3×3 blocos de grama iguais (fileiras)','Quiz · P2'),
 ('➗','Divisão é mistério','6 blocos de ouro separados em 2 montinhos iguais','Quiz · P2'),
 ('🤔','Não sei dizer','bloco misterioso roxo com um ponto de interrogação brilhante','Quiz · P2'),
]),
('QUIZ · PERGUNTA 3: HORA DA LIÇÃO', 'q', [
 ('😤','Vira briga','nuvenzinha de tempestade com um raio','Quiz · P3'),
 ('🐢','Enrola e adia','tartaruguinha carregando um bloco nas costas','Quiz · P3'),
 ('💨','Faz rápido sem entender','bloco voando com rastro de velocidade','Quiz · P3'),
 ('😐','Tranquila, sem vontade','bloco de grama com carinha entediada','Quiz · P3'),
]),
('QUIZ · PERGUNTA 4: O QUE PRENDE A ATENÇÃO', 'q', [
 ('🧱','Jogos de blocos','3 blocos empilhados: grama, pedra e ouro','Quiz · P4 e tela "montando o plano"; Página · logo'),
 ('🎮','Videogame','controle de videogame genérico e arredondado, cores vivas (sem marca)','Quiz · P4'),
 ('📖','Histórias e desenhos','livro aberto com blocos e estrelinhas saindo das páginas','Quiz · P4; Página · "uma história curta"'),
 ('✂️','Montar com as mãos','mãozinha encaixando um bloco de brinquedo em outro','Quiz · P4'),
]),
('QUIZ · PERGUNTA 5: TEMPO DE TELA', 'q', [
 ('🌱','Menos de 1 hora','brotinho verde nascendo num bloco de terra','Quiz · P5'),
 ('📱','1 a 2 horas','celular simples e arredondado (sem marca)','Quiz · P5'),
 ('📺','2 a 4 horas','televisão antiga e fofa com anteninhas','Quiz · P5'),
 ('🔋','Mais de 4 horas','bateria vermelha quase vazia','Quiz · P5'),
]),
('QUIZ · PERGUNTA 6: TEMPO DOS PAIS', 'q', [
 ('⏱️','5 a 10 minutos / ritmo','cronômetro dourado de botão','Quiz · P6, tela "montando o plano" e "Ritmo ideal"'),
 ('🕒','Uns 15 minutos','relógio redondo com um quarto do mostrador pintado de verde','Quiz · P6'),
 ('⌛','30 minutos ou mais','ampulheta de madeira com areia dourada','Quiz · P6'),
 ('😓','Quase nada','relógio despertador correndo, com perninhas','Quiz · P6'),
]),
('QUIZ · PERGUNTA 7: QUANDO CONSEGUE ALGO DIFÍCIL', 'q', [
 ('😁','Fica orgulhoso','bloco de ouro sorrindo, com brilhinhos em volta','Quiz · P7'),
 ('🙄','Perde o interesse','bloco de pedra bocejando','Quiz · P7'),
 ('😢','Desiste antes','torre de blocos desmoronando de leve','Quiz · P7'),
]),
('QUIZ · PERGUNTA 8: LEITURA', 'q', [
 ('📗','Lê bem','livro verde aberto com um sinal de certo dourado','Quiz · P8'),
 ('🐌','Lê devagar','caracol fofo com um livrinho','Quiz · P8'),
 ('🔤','Aprendendo as letras','3 blocos de brinquedo com as letras A, B e C (exceção: aqui pode letra)','Quiz · P8'),
 ('🙈','Ainda não lê','livrinho fechado com um laço','Quiz · P8'),
]),
('QUIZ · RESULTADO', 'q', [
 ('🎯','Por que vai funcionar','alvo redondo com um bloco no centro','Quiz · resultado'),
]),
('PÁGINA DE VENDAS · DOR DOS PAIS', 'v', [
 ('📄','Folha de exercícios','folha de papel amassada com um lápis','Página · seção 2'),
 ('😩','"Não sei, é chato"','balão de fala cinza com reticências','Página · seção 2'),
 ('🧠','Tabuada esquecida','cérebro fofo de massinha com uma pequena nuvem','Página · seção 2'),
 ('🤷','Sem saber explicar','ponto de interrogação 3D dourado','Página · seção 2'),
 ('😴','Folha comum','folha cinza sem graça com "Zzz" flutuando (exceção: pode Z)','Página · comparação'),
 ('🤩','Missão Blocos','bloco de grama com estrelinhas brilhando em volta','Página · comparação'),
]),
('PÁGINA DE VENDAS · AS 4 OPERAÇÕES E OS MUNDOS', 'v', [
 ('🟩','Somar','pilha de 3 blocos de grama empilhados','Página · seção 3'),
 ('⛏️','Subtrair','picareta de madeira e pedra','Página · seção 3'),
 ('🏰','Multiplicar','castelo de blocos de pedra com bandeirinhas','Página · seção 3'),
 ('🌋','Dividir','vulcãozinho de blocos com lava laranja','Página · seção 3'),
 ('👾','Chefão','NÃO PRECISA GERAR: uso a imagem do Golem que já existe','Página · "em cada mundo"'),
 ('💡','A Lia explica / dica','lâmpada amarela acesa','Página · "em cada mundo" e dica'),
]),
('PÁGINA DE VENDAS · EXTRAS E PREÇO', 'v', [
 ('🟨','Tabela de Recompensas','bloco de ouro brilhante','Página · "E mais"'),
 ('🏅','Certificado','medalha dourada com fita azul','Página · "E mais"'),
 ('👩‍🏫','Aula particular','quadro-negro pequeno com giz','Página · preço'),
 ('📕','Livro da livraria','livro de atividades vermelho fechado','Página · preço'),
 ('🖨️','Imprima quantas vezes','impressora fofa soltando uma folha','Página · preço'),
 ('❌','Não é para você','bloco vermelho com um X','Página · "Não é para você se"'),
]),
('USADOS NO QUIZ E NA PÁGINA', 'c', [
 ('✅','Item de lista (check)','bloco verde com um sinal de certo branco','Quiz e Página · todas as listas'),
 ('⭐','Estrela dos níveis','estrela dourada de 5 pontas, gordinha','Quiz e Página · níveis ⭐ ⭐⭐ ⭐⭐⭐'),
 ('🎁','Prêmio / Bônus / Spoiler','baú do tesouro de madeira aberto, com brilho dourado','Quiz · P7 e Spoiler; Página · Bônus'),
 ('🏆','Troféu','troféu dourado com um bloco de grama no topo','Quiz · "montando o plano"; Página · Missão Final'),
 ('🔒','Cadeado','cadeado dourado em formato de bloco','Quiz · Spoiler; Página · "Compra segura"'),
 ('🛡️','Garantia','escudo dourado com um sinal de certo','Quiz e Página · "Garantia de 7 dias"'),
 ('📩','Acesso no e-mail','envelope com um bloco de ouro saindo','Quiz e Página · "Acesso imediato"'),
]),
]
import re, unicodedata
def slug(w):
    s=unicodedata.normalize('NFD',w.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub('[^a-z0-9]+','-',s).strip('-')[:24].strip('-')
cnt={'q':0,'v':0,'c':0}; pref={'q':'quiz','v':'pagina','c':'comum'}
blocks=[]; total=0; gen=0
for title,k,items in G:
    cs=[]
    for e,w,d,o in items:
        cnt[k]+=1; total+=1
        n=f"{k.upper()}{cnt[k]:02d}"; fn=f"{pref[k]}-{cnt[k]:02d}-{slug(w)}.png"
        if 'NÃO PRECISA' in d: fn='—'
        else: gen+=1
        cs.append(f'<div class="c"><div class="n">{n}</div><div class="e">{e}</div><div class="w">{html.escape(w)}</div><div class="d">{html.escape(d)}</div><div class="o">{html.escape(o)}</div><div class="f">{fn}</div></div>')
    blocks.append((title,cs))
BASE='''Vou te pedir uma coleção de ícones para o site de uma apostila infantil (um quiz e uma página de vendas). O mundo da apostila é feito de blocos (grama, pedra, madeira, ouro), com os heróis Theo e Lia. Guarde este padrão e aplique em cada pedido desta conversa:

Cada ícone é um objeto em 3D estilizado, fofo, no estilo massinha (clay): formas arredondadas, bordas suaves, cores vivas e alegres, levemente brilhante. Sempre que fizer sentido, use blocos cúbicos no desenho.

Um único elemento por imagem, centralizado, ocupando cerca de 80% do quadro, de frente ou em 3/4. Luz suave de estúdio, sombra de contato bem leve. Sem cenário.

Formato: quadrado 1024×1024, fundo transparente (PNG). Precisa ficar legível pequeno, com 32 pixels, como um emoji.

Arte 100% original: sem texto, sem letras, sem números, sem logotipos, sem marcas e sem imitar jogos existentes (exceto quando eu pedir letras no ícone).

Responda só "Pronto" e espere o primeiro ícone.'''
pages=[f'''<section class="pg"><div class="kick">MISSÃO BLOCOS · ÍCONES DO SITE</div><h1>Emojis do quiz e da página de vendas</h1>
<p class="lead">São <b>{total} ícones</b>: {cnt["q"]} só do quiz, {cnt["v"]} só da página de vendas e {cnt["c"]} que aparecem nos dois. Quando o mesmo emoji tem o mesmo sentido em vários lugares (✅, ⭐, cadeado...), ele vira <b>uma imagem só</b>. Você precisa gerar <b>{gen}</b> (o chefão já existe).</p>
<h2>Como pedir no ChatGPT</h2>
<ol><li>Cole a <b>mensagem base</b> abaixo, uma vez só.</li><li>Depois mande um ícone por mensagem, assim: <i>"Ícone Q01: torre de 1 bloco de grama, pequenininha"</i>.</li><li>Se o fundo vier branco, peça: <i>"remova o fundo e entregue em PNG transparente"</i>.</li><li>Salve cada imagem com o <b>nome do arquivo</b> do cartão (ex.: <code>quiz-01-5-anos-ou-menos.png</code>) e me mande. Eu troco tudo no site.</li></ol>
<h2>Mensagem base (cole primeiro)</h2><pre>{html.escape(BASE)}</pre>
<p class="note">Dica: comece pelos 7 ícones da última seção (✅ ⭐ 🎁 🏆 🔒 🛡️ 📩). Eles aparecem em mais lugares e definem o estilo do resto.</p></section>''']
# pack blocks into pages (16 cards per page, with section titles taking ~half row)
cur=[]; used=0
def flush():
    global cur, used
    if cur: pages.append('<section class="pg">'+''.join(cur)+'</section>'); cur=[]; used=0
for title,cs in blocks:
    rows=(len(cs)+3)//4
    if used+rows+0.25>4.75: flush()
    cur.append(f'<div class="sec">{title}</div><div class="grid">{"".join(cs)}</div>'); used+=rows+0.25
flush()
css=open('lista.html').read().split('<style>')[1].split('</style>')[0]
css+='.sec{font-family:Silkscreen,monospace;font-size:3.2mm;color:#b9772f;letter-spacing:.3mm;margin:4mm 0 2.5mm}.sec:first-child{margin-top:0}.c{height:52mm}.e{font-size:15mm;margin:3.5mm 0 1.5mm}'
open('lista2.html','w').write(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;600;700&family=Silkscreen:wght@700&display=swap" rel="stylesheet"><style>{css}</style></head><body>{"".join(pages)}</body></html>')
print(total, gen, len(pages))

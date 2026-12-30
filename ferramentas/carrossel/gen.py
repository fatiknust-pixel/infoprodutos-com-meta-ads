import sys
I='/home/user/missao-blocos/site/oferta/img/'
A='/tmp/claude-0/-home-user/f08fe6c9-d05d-5ef7-abf7-cbc222274b0a/scratchpad/ads/a/ceu-hd.jpg'
def tiles(w,c=''): return f'<div class="row {c}">'+''.join(f'<div class="t"><span>{x}</span></div>' if x!=' ' else '<div class="sp"></div>' for x in w)+'</div>'
CSS=open('/tmp/claude-0/-home-user/f08fe6c9-d05d-5ef7-abf7-cbc222274b0a/scratchpad/ads/ad1.html').read().split('<style>')[1].split('</style>')[0]
extra='''body{--H:1350px;--ts:78px}
.bg{background:url(%s) center 640px/1500px auto no-repeat,#81c6ff;filter:none}
.ov{background:linear-gradient(180deg,#e6f6ffee 0%%,#e6f6ff88 22%%,#fff0 45%%)}
.title{top:70px}.sp{width:30px}
.n{position:absolute;top:40px;right:44px;background:#fff;border-radius:999px;padding:6px 18px;font:700 28px Fredoka;color:#1d4e89}
.hd{position:absolute;top:80px;left:60px;right:60px;text-align:center}
.hd .k{display:inline-flex;align-items:center;gap:12px;background:#f2b632;border:4px solid #7a5208;border-radius:16px;padding:8px 22px;font-weight:700;font-size:40px;color:#3b2a05;box-shadow:0 6px 0 #7a5208}
.hd h2{margin-top:22px;font-size:66px;line-height:1.05;color:#1d4e89;-webkit-text-stroke:0}
.hd p{margin-top:12px;font-size:34px;color:#1f2d3a;font-weight:500}
.pg{position:absolute;left:50%%;top:430px;width:640px;transform:translateX(-50%%) rotate(-2deg);border-radius:12px;border:5px solid #fff;box-shadow:0 26px 50px #0005}
.hero{position:absolute;bottom:40px;height:430px;filter:drop-shadow(0 14px 12px #0005);z-index:4}
.arr{position:absolute;bottom:46px;right:44px;background:#1d4e89;color:#fff;border-radius:999px;padding:12px 26px;font:700 32px Fredoka;z-index:6}
'''%A
def page(inner): return f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Silkscreen:wght@700&display=swap" rel="stylesheet"><style>{CSS}{extra}</style></head><body><div class="bg"></div><div class="ov"></div>{inner}</body></html>'
S=[]
S.append(f'''<div class="title">{tiles('MATEMÁTICA','g')}{tiles('VIROU JOGO')}<div class="sub">apostila para imprimir · 6 a 10 anos</div></div>
<img class="pg" style="top:470px;width:560px" src="{I}pag01.webp"><img class="hero" style="left:0" src="{I}theo.webp"><img class="hero" style="right:0" src="{I}lia.webp"><div class="arr">Arraste →</div>''')
for k,h,p,img,hero,side in [
 ('➕ SOMAR','Somar é empilhar blocos','A criança vê a conta antes de fazer de cabeça.','pag07','theo','left'),
 ('➖ SUBTRAIR','Subtrair é quebrar blocos','Ela risca o que quebrou e conta o que sobrou.','pag17','lia','right'),
 ('✖️ MULTIPLICAR','Multiplicar é contar fileiras','A tabuada vira fileiras iguais de blocos.','pag27','theo','left'),
 ('➗ DIVIDIR','Dividir é repartir igualzinho','Cada amigo recebe a mesma quantidade.','pag37','lia','right'),
 ('⚔️ CHEFÃO','Cada mundo termina com um chefão','Para vencer, é só acertar as contas!','pag14','golem','right')]:
  st='left:-20px;height:380px' if side=='left' else 'right:-20px;height:380px'
  S.append(f'<div class="hd"><div class="k">{k}</div><h2>{h}</h2><p>{p}</p></div><img class="pg" style="top:470px" src="{I}{img}.webp"><img class="hero" style="{st}" src="{I}{hero}.webp">')
S.append(f'''<div class="hd"><div class="k">🏆 RECOMPENSAS</div><h2>Tabela de recompensas e certificado no final</h2></div>
<img class="pg" style="top:430px;width:470px;left:33%;transform:translateX(-50%) rotate(-6deg)" src="{I}pag05.webp"><img class="pg" style="top:470px;width:470px;left:67%;transform:translateX(-50%) rotate(5deg)" src="{I}pag47.webp">
<div class="cta" style="bottom:70px">FAÇA O QUIZ GRÁTIS · LINK NA BIO</div>''')
for i,s in enumerate(S): open(f's{i+1}.html','w').write(page(s+f'<div class="n">{i+1}/{len(S)}</div>'))

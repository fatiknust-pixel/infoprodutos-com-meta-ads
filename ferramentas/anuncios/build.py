import sys
t=open('ad1.html').read()
def tiles(w): return ''.join(f'<div class="t"><span>{c}</span></div>' for c in w)
t=t.replace('__R1__',tiles('APRENDA')).replace('__R2__',tiles('MATEMÁTICA')).replace('__R3__',tiles('BRINCANDO'))
theo=sys.argv[1] if len(sys.argv)>1 else 'a/theo.png'; lia=sys.argv[2] if len(sys.argv)>2 else 'a/lia.png'
t=t.replace('__THEO__',theo).replace('__LIA__',lia)
F={'feed':'--H:1350px;--by:330px;--lt:28px;--tt:82px;--ts:84px;--st:540px;--sh:520px;--pw:320px;--hb:250px;--hh:470px;--bb:168px;--cb:40px',
   'story':'--H:1920px;--by:560px;--lt:200px;--tt:262px;--ts:90px;--st:760px;--sh:620px;--pw:420px;--hb:500px;--hh:560px;--bb:440px;--cb:300px'}
for k,v in F.items():
    open(f'ad1_{k}.html','w').write(t.replace('<body>',f'<body style="{v}">'))

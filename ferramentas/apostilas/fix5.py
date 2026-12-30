p='gerar_leitura.py'; s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt, (s.count(a),a); s=s.replace(a,b)
# boss speaks in M8 + uniform title
R("    who = H['theo2'] if quem == 'theo' else H['lia2']","    who = H['theo2'] if quem == 'theo' else H['lia2'] if quem == 'lia' else C[quem]")
R('<div class="ibal" style="--bg:{w["bg"]};--c:{w["cor"]}">{img(who, "ib-img")}','<div class="ibal{" boss" if quem in C else ""}" style="--bg:{w["bg"]};--c:{w["cor"]}">{img(who, "ib-img")}')
R("missao(w, 8, 'DESAFIO DO GUARDIÃO: o Golem', 3, 'O Golem guardou 8 letras do Grande Livro. Acerte os desafios para recuperar todas!', grid(g1))",
  "missao(w, 8, 'Desafio do Guardião', 3, '<b>Golem:</b> \"Eu guardei 8 letras do Grande Livro. Acerte os desafios para recuperar todas!\"', grid(g1), 'golem')")
R("missao(w, 8, 'DESAFIO DO GUARDIÃO: a Aranha', 3, 'A Aranha só deixa sair da caverna quem vencer os 8 desafios de sílabas. Vamos lá!', grid(g2, 1), 'lia')",
  "missao(w, 8, 'Desafio do Guardião', 3, '<b>Aranha:</b> \"Só sai da caverna quem vencer os meus 8 desafios de sílabas. Vamos lá!\"', grid(g2, 1), 'aranha')")
R("missao(w, 8, 'DESAFIO DO GUARDIÃO: o Dragão', 3, 'O Dragão guardou o último livro do castelo. Vença os 6 desafios para abrir a biblioteca!', grid(g3, 1, 'ex ex-l'))",
  "missao(w, 8, 'Desafio do Guardião', 3, '<b>Dragão:</b> \"Eu guardei o último livro do castelo. Vença os 6 desafios para abrir a biblioteca!\"', grid(g3, 1, 'ex ex-l'), 'dragao')")
R("missao(w, 8, 'DESAFIO DO GUARDIÃO: o Rei Magma', 3, 'O Rei Magma conta a última história. Leia e responda para devolver todas as histórias ao Grande Livro!',",
  "missao(w, 8, 'Desafio do Guardião', 3, '<b>Rei Magma:</b> \"Vou contar a última história. Leia e responda para devolver todas as histórias ao Grande Livro!\"',")
# find the end of Rei Magma missao call to add 'rei'
i=s.index("qa('5. Por que você acha que o abraço do Rei era \"quentinho\"?'))")
s=s[:i]+"qa('5. Por que você acha que o abraço do Rei era \"quentinho\"?'), 'rei')"+s[i+len("qa('5. Por que você acha que o abraço do Rei era \"quentinho\"?'))"):]
# troque label bigger
R('<span class="small">troque {q} letra</span>','<span class="cmd">troque {q} letra</span>')
# mc long options -> column
R("""<div class="ops">' + ''.join""","""<div class="ops{" col" if max(map(len, ops)) > 16 else ""}">' + ''.join""")
# gabarito inline numbered, 1 page per world
R("""        out += f'<div class="gb"><h4>{t}</h4><ul>' + ''.join(f'<li>{r}</li>' for r in rs) + '</ul></div>'""",
  """        short = all(len(r) <= 22 for r in rs)
        if short and len(rs) > 1:
            out += f'<div class="gb"><h4>{t}</h4><div class="gi">' + ''.join(f'<span><b>{i}</b> {r}</span>' for i, r in enumerate(rs, 1)) + '</div></div>'
        else:
            out += f'<div class="gb"><h4>{t}</h4><ul>' + ''.join(f'<li>{r}</li>' for r in rs) + '</ul></div>'""")
open(p,'w').write(s); print('ok')

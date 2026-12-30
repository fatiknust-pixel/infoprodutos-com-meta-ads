# 🧩 Quiz de entrada: Missão Blocos: Matemática

**Caminho do comprador:** Anúncio → **Quiz (1 minuto)** → Resultado personalizado → Página de vendas (arquivo 04) → Checkout.

**Por que funciona:** cada pergunta faz o pai ou a mãe **reconhecer o problema** ("vira briga", "a tabuada não entra"), e a Lia responde na hora mostrando **como a Missão Blocos resolve aquilo**. No fim, o resultado junta as respostas num "plano" com o nome da criança e o mundo por onde começar. A pessoa chega à página de vendas já convencida de que o produto é para ela.

**Arquivo pronto:** `quiz/quiz-missao-blocos.html`. É um arquivo só, com imagens embutidas, feito para celular.

---

## Roteiro

**Tela inicial**
- Título: **Descubra em 1 minuto como fazer seu filho gostar de matemática**
- Texto: Responda 8 perguntas rápidas e receba um plano de início feito para a sua criança.
- Botão: **Começar o quiz →** · "Leva menos de 1 minuto · Grátis"

**Antes de começar:** "Qual é o nome do seu pequeno aventureiro?" (pode pular). O nome aparece em todas as perguntas e no resultado.

| # | Pergunta | O que provoca no comprador |
|---|---|---|
| 1 | Quantos anos {nome} tem? | "É para a idade dele." (honesto se tiver menos de 6) |
| 2 | Onde a matemática mais pega hoje? | Nomeia a dor e define o **mundo de início** |
| 3 | Como é a hora da lição aí em casa? | Admite o conflito → "missão com chefão" |
| 4 | O que mais prende a atenção de {nome}? | Liga o gosto da criança ao formato do produto |
| 5 | Quanto tempo de tela por dia? | Culpa leve → "troque só 15 minutos" |
| 6 | Quanto tempo você consegue sentar junto? | Tira a objeção de falta de tempo |
| 7 | Quando {nome} consegue algo difícil... | Mostra as recompensas, os níveis e o certificado |
| 8 | E a leitura? {nome} já lê sozinho(a)? | **Prepara o upsell** de Leitura e Escrita |

Cada resposta tem uma fala própria da Lia. Todas estão no arquivo HTML, na lista `Q`, e dá para editar ali.

**Mundo sugerido (pergunta 2):**
- Conta nos dedos → Mundo 1
- Subtração → Mundo 2
- Tabuada → Mundo 3
- Divisão → Mundo 4
- "Não sei" → pela idade (até 7 anos, Mundo 1; 8 ou mais, Mundo 3)

**Tela de carregamento (2,5 s):** "Montando o plano de {nome}..." com 3 itens marcados um a um.

**Resultado:**
1. "O plano de {nome} está pronto!"
2. **Comece por aqui:** o mundo sugerido, com o chefão.
3. **Por que vai funcionar para {nome}:** 3 motivos, tirados das respostas 3, 4 e 7.
4. **Ritmo ideal:** tirado da resposta 6.
5. O produto: capa, 4 mundos, 200 exercícios, recompensas, certificado e gabarito.
6. Botão **QUERO COMEÇAR A AVENTURA →**, que leva à página de vendas.
7. Compra segura · Acesso imediato · Garantia de 7 dias.

---

## Como colocar no ar

1. Abra o HTML num editor de texto e troque `SALES_URL` pelo link da sua página de vendas.
2. Cole o código do **Pixel do Meta** no lugar marcado `[COLE AQUI O CÓDIGO DO PIXEL DO META]`.
3. Hospede o arquivo:
   - **Mais fácil:** Netlify Drop (arraste a pasta `quiz`) ou GitHub Pages. É grátis e você recebe um link.
   - **No seu construtor de páginas:** use um bloco "HTML personalizado" e cole o arquivo inteiro.
4. Nos anúncios, aponte o link para o **quiz**, não para a página de vendas.
5. O botão final leva os parâmetros do anúncio (utm, fbclid) para a página de vendas e acrescenta `?mundo=1` a `?mundo=4`.

**Eventos do Pixel que o quiz dispara:**
- `QuizStart`: clicou em "Começar o quiz".
- `QuizComplete`: viu o resultado (traz o mundo sugerido).
- `QuizCTA`: clicou para ir à página de vendas.

Com eles você vê no Gerenciador de Eventos onde as pessoas desistem. Se muita gente sai no meio do quiz, corte uma pergunta.

---

## Regras para não virar propaganda enganosa
- O quiz **não diagnostica** nada. Ele só sugere por onde começar. Não use frases como "seu filho tem dificuldade de aprendizagem".
- A tela de carregamento é curta e não mostra números ou percentuais inventados.
- Nada de "vagas", "só hoje" ou contador falso.
- As respostas ficam só no aparelho da pessoa. O quiz não guarda nem envia dados, e o rodapé diz isso. Se um dia quiser capturar o e-mail, avise na tela e coloque um link para a Política de Privacidade (LGPD).
- Teste no celular antes de ligar os anúncios.

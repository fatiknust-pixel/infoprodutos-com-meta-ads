# 🎬 Criativos para Meta Ads: Missão Blocos Matemática

**Destino de todos os anúncios:** o quiz → https://missao-blocos-quiz.vercel.app
**Formatos:** Feed 1080×1350 (4:5) e Stories/Reels 1080×1920 (9:16).
**Teste:** os 4 criativos no mesmo conjunto de anúncios, com o mesmo texto. Assim a diferença vem só do criativo.

| # | Tipo | Ideia |
|---|---|---|
| 1 | Imagem | Theo e Lia pulando (picareta e tocha), a apostila no meio, título em blocos |
| 2 | Vídeo animado | Os dois pulam, caem no chão e a Lia apresenta a apostila |
| 3 | Imagem | Mãe e filho fazendo a apostila juntos, com título |
| 4 | Vídeo | A mãe fala sobre a apostila, olhando para a câmera |

---

## CRIATIVO 1: Imagem com Theo e Lia

**Layout pronto** (prévia em `criativos/criativo1-feed-previa.png` e `criativo1-story-previa.png`):
- título em blocos "APRENDA / MATEMÁTICA / BRINCANDO" (pedra, ouro e grama);
- faixa "com missões, chefões e blocos!";
- a capa real no meio, com 2 páginas de missão atrás;
- Theo à esquerda e Lia à direita;
- selos "6 a 10 anos · 200 exercícios · Para imprimir";
- botão "FAÇA O QUIZ GRÁTIS →".

A prévia usa as poses atuais, acenando. Quando você me mandar as poses novas, eu troco e gero as versões finais.

### Prompts para o ChatGPT (gere UMA imagem para cada personagem)

Anexe a **ficha do personagem** (`herois-novos/theo-ficha.png` ou `lia-ficha.png`) na mesma mensagem.

**Theo:**
```
Use o personagem da imagem anexa (Theo), mantendo exatamente o rosto, o cabelo, as roupas, as cores e o estilo 3D de massinha.

Pose: Theo dando um PULO de alegria, no ar, corpo inteiro, de frente e levemente virado para a direita. Um braço esticado para CIMA segurando uma picareta de madeira e pedra (estilo blocos, fofa, sem marca); o outro braço aberto para BAIXO e para o lado. Pernas dobradas no pulo, tênis visíveis. Expressão muito animada, boca aberta sorrindo.

Fundo 100% transparente (PNG), sem sombra no chão, sem cenário. Corpo inteiro dentro do quadro, com margem. Formato vertical 1024×1536.
```

**Lia:**
```
Use a personagem da imagem anexa (Lia), mantendo exatamente o rosto, o cabelo ruivo com tranças, os óculos de aviador, as roupas, as cores e o estilo 3D de massinha.

Pose: Lia dando um PULO de alegria, no ar, corpo inteiro, de frente e levemente virada para a esquerda. Um braço esticado para CIMA segurando uma tocha de madeira com chama laranja (fofa, estilo blocos); o outro braço aberto para BAIXO e para o lado. Pernas dobradas no pulo, botas visíveis. Expressão muito animada, sorrindo.

Fundo 100% transparente (PNG), sem sombra no chão, sem cenário. Corpo inteiro dentro do quadro, com margem. Formato vertical 1024×1536.
```

Salve como `theo-pulando.png` e `lia-pulando.png`. Essas mesmas imagens servem para a animação do criativo 2.

---

## CRIATIVO 2: Animação com Theo e Lia (15 a 20 s, 9:16)

### Roteiro

| Tempo | Imagem | Fala (Lia) / legenda |
|---|---|---|
| 0–1,5 s | Céu com a ilha flutuante. Theo e Lia entram pulando pelas laterais e caem no chão, com poeirinha de blocos. | (som de "boing" e "tum") |
| 1,5–4 s | Close na Lia, que balança de leve enquanto fala. | "Seu filho trava na matemática?" |
| 4–8 s | A apostila cai do céu entre os dois e as páginas abrem em leque. | "A gente transformou as 4 operações numa aventura de blocos!" |
| 8–12 s | Páginas reais passando: somar empilhando, dividir repartindo, chefão. | "Somar é empilhar, dividir é repartir… e no fim de cada mundo tem um chefão!" |
| 12–15 s | Theo comemora, selos "6 a 10 anos · 15 min por dia". | "É só imprimir e brincar, 15 minutos por dia." |
| 15–18 s | Título em blocos e o botão. | "Faz o quiz e descobre por onde seu filho começa!" |

**Legendas grandes na tela o tempo todo**, porque a maioria assiste sem som.

### Como produzir (2 caminhos)

**A) Eu monto a animação (recomendado para começar)**
- Com `theo-pulando.png` e `lia-pulando.png` eu animo o pulo, a queda, a poeira, a apostila caindo, as páginas, as legendas e os títulos.
- A boca da Lia não mexe. Ela "fala" balançando, com balão e legenda, como em desenho de livro.
- **Voz:** você grava a fala no celular, ou eu gero uma voz infantil por IA se você tiver uma conta na ElevenLabs. É só criar um token, que eu peço pelo formulário seguro, como fiz com a Vercel.

**B) Vídeo com IA, boca mexendo de verdade**
- Pulo e queda: Kling ou Veo (imagem para vídeo), usando a imagem do criativo 1.
- Prompt: "Os dois personagens de massinha pulam de alegria, caem no gramado levantando poeira de blocos e olham para a câmera sorrindo. Câmera fixa, estilo animação 3D de massinha, 5 segundos."
- Fala com boca mexendo: HeyGen (Photo Avatar) ou Hedra, com a imagem da Lia e o áudio da fala.
- Depois eu junto tudo com legendas e títulos.

---

## CRIATIVO 3: Foto da mãe e do filho

### Prompt para o ChatGPT
Anexe **uma página real da apostila**, por exemplo `site/oferta/img/pag07.webp`, para a IA desenhar a página parecida.

```
Foto realista, estilo fotografia de celular de boa qualidade, luz natural de fim de tarde entrando pela janela.

Uma mãe brasileira de uns 35 anos e o filho de uns 7 anos, sentados lado a lado numa mesa de madeira da sala, fazendo juntos uma apostila impressa colorida (como a página anexa: missões com blocos coloridos, quadradinhos para escrever). O menino escreve com lápis, concentrado e sorrindo. A mãe aponta para a página, sorrindo, olhando para o filho. Na mesa: lápis de cor, um copo de suco e mais folhas impressas.

Clima acolhedor, casa simples e arrumada, cores quentes. Enquadramento vertical 4:5, os dois do peito para cima, com a apostila bem visível na parte de baixo. Sem texto, sem logotipos, sem marcas.
```

### Layout
Eu coloco por cima:
- título "MATEMÁTICA VIROU BRINCADEIRA AQUI EM CASA";
- a capa da apostila num canto, como mockup;
- selos e o botão "FAÇA O QUIZ GRÁTIS →".

⚠️ **Cuidados:**
- A foto é feita por IA. Ela não pode parecer depoimento de cliente real.
- Nada de nome, "minha filha melhorou na escola" ou nota.
- O título fala do produto, não de um resultado.
- Na Meta, marque a opção de conteúdo gerado por IA, se ela aparecer.

---

## CRIATIVO 4: Vídeo da mãe falando (20 a 30 s, 9:16)

### Roteiro (a mãe fala como apresentadora, NÃO como cliente)

> **[0–3 s] Gancho:** "Se a lição de matemática virou briga aí na sua casa, presta atenção."
> **[3–8 s]** "Criança que ama jogo de blocos aprende muito melhor quando VÊ a conta."
> **[8–15 s]** (mostra a apostila) "Nessa apostila, somar é empilhar blocos, dividir é repartir… e cada mundo termina com um chefão para vencer."
> **[15–22 s]** "São 15 minutos por dia, com recompensas e certificado no final. Você imprime quantas vezes quiser."
> **[22–28 s]** "Faz o quiz no link: ele mostra por onde seu filho deve começar."

### Como produzir (do melhor para o mais rápido)
1. **Pessoa real (melhor resultado e mais confiança):** uma mãe, ou você mesmo, grava no celular segurando a apostila impressa, com luz da janela. Pode ser alguém da família ou uma criadora de UGC paga, falando como apresentadora.
2. **Avatar de IA (HeyGen ou Synthesia):** gera a "mãe" falando o roteiro. Precisa da etiqueta de IA na Meta e não pode fingir ser cliente.

Eu coloco por cima:
- legendas grandes;
- as páginas reais aparecendo quando ela fala do produto;
- o botão final.

---

## Textos do anúncio (os mesmos para os 4)

**Texto principal (versão A: dor):**
A lição de matemática virou briga aí em casa? 😩
Na Missão Blocos, seu filho aprende as 4 operações como num jogo: somar é empilhar blocos, dividir é repartir, e cada mundo termina com um chefão.
✅ 200 exercícios em 3 níveis
✅ 15 minutos por dia
✅ Para imprimir quantas vezes quiser
👉 Faça o quiz grátis e descubra por onde seu filho deve começar.

**Texto principal (versão B: curta):**
Seu filho ama jogos de blocos? Então ele vai amar aprender matemática assim. 🧱 Faça o quiz de 1 minuto e receba o plano dele.

**Título:** Matemática virou jogo de blocos
**Descrição:** Apostila para imprimir · 6 a 10 anos
**Botão:** Saiba mais

---

## Plano de teste
1. **1 campanha de Vendas** (objetivo: compra), com o Pixel e a CAPI configurados.
2. **1 conjunto** com público aberto: Brasil, 25 a 50 anos, sem interesses (o algoritmo acha). Comece com R$ 30 a R$ 50 por dia.
3. **4 anúncios:** criativos 1, 2, 3 e 4, cada um em 4:5 e 9:16.
4. Deixe rodar **3 a 4 dias sem mexer**.
5. Olhe nesta ordem:
   - **CTR (link)** acima de 1%;
   - **custo por início de quiz** (evento `QuizStart`);
   - **custo por clique no checkout** (`InitiateCheckout`);
   - **CPA** (compra).
6. Desligue o pior e crie variações do melhor: outro gancho, outro título, outra cor.

**Nunca use:** a palavra "Minecraft", imagens do jogo, depoimento inventado, promessa de nota ou "resultado garantido".

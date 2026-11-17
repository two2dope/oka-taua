# Mascote da Quatiá: prompts para Nano Banana (Gemini ou Flow)

Versão 0.1, 16/11/2026. Mascote **quati** da linha Quatiá (educação e infância). Decisão do Thomáz em 16/11/2026: o mascote **pode** ser gerado com IA, com revisão humana e declarado ("feito com IA"). O **logo** continua só em arquivo.

## 1. O que o mascote precisa ser
- **Pequeno e simples.** Vai aparecer em estados vazios, mensagens de sucesso, capa de apostila e avatar. Precisa ler bem a 64 px.
- **Acolhedor, não infantil demais.** O comprador é a escola. Nada de olhos gigantes brilhantes, estrelinhas ou cara de desenho comercial.
- **Paleta da marca**, com **uma cor terrosa dominante**: corpo em **Barro** `#A66151`, barriga e focinho em **Palha** `#D9BD8B` e **Argila Clara** `#F2F2F2`, anéis do rabo em **Aroeira** `#734959`, olho e nariz em Aroeira.
- **Anatomia do quati** (*Nasua nasua*): focinho comprido e móvel, orelhas pequenas e redondas, corpo alongado, **rabo comprido e erguido, com anéis**. Sem o rabo anelado ele vira gambá ou guaxinim.
- **Traço:** forma chapada, bordas suaves, textura leve de papel ou guache, sem contorno preto duro, sem brilho plástico, sem gradiente 3D.
- **Sem texto, sem logo, sem marca d'água** dentro da imagem.
- **Ideia de marca:** o quati planta sementes. Um **brotinho ou semente** pode aparecer em uma das poses, sempre em Mata `#838973`.

## 2. Fluxo (nesta ordem)
1. **Folha do personagem** (prompt A) no Gemini com Nano Banana. Gere 4 a 8 variações e **escolha uma**. Essa é a referência de tudo.
2. **Poses** (prompts B1 a B5): anexe a folha escolhida como imagem de referência e peça a mesma personagem. No **Flow**, use a folha como "ingrediente" (imagem de referência) em cada geração.
3. **Pontuar** com a régua da seção 4. Descarte o que passar de duas falhas.
4. **Tratar:** recortar do fundo, ajustar cores aos hex da marca, limpar o rabo e o focinho à mão (ideal: redesenhar por cima em um editor vetorial para virar SVG).
5. **Legenda:** "mascote feito com IA e finalizado à mão".

## 3. Prompts

### A. Folha do personagem (gere primeiro)
```
Folha de personagem de um quati (Nasua nasua) mascote de uma linha educacional brasileira, para crianças de 6 a 11 anos e para escolas. Mostre o mesmo quati em três vistas: de frente, de três quartos e de perfil, em fundo liso Argila Clara #F2F2F2, com bastante espaço ao redor.

Corpo alongado e arredondado, focinho comprido e simpático, orelhas pequenas e redondas, olhos pequenos e calmos, expressão acolhedora com um leve sorriso. Rabo comprido, erguido, com anéis. Proporção de mascote: cabeça um pouco maior que o normal, mas realista, sem olhos gigantes.

Cores só desta paleta: corpo em barro #A66151, barriga e focinho em palha #D9BD8B, detalhes claros em #F2F2F2, anéis do rabo e olhos e nariz em aroeira #734959. Uma única cor terrosa dominante, o barro.

Estilo: ilustração feita à mão em guache ou papel recortado, formas chapadas, bordas suaves, textura leve de papel, sem contorno preto, sem gradiente, sem brilho, sem sombra pesada. Calmo, elegante, terroso. Sem texto, sem letras, sem logotipo, sem marca d'água.
```

### B1. Pose "olá" (boas-vindas)
Anexe a folha escolhida.
```
O mesmo quati da imagem de referência, mantendo exatamente o desenho, as proporções e as cores. Pose: em pé, acenando com uma pata, olhando para o espectador, sorriso leve. Corpo de frente ou três quartos. Fundo liso #F2F2F2 com muito espaço livre. Mesmo estilo: guache chapado, bordas suaves, paleta barro, palha, aroeira. Sem texto, sem logotipo.
```

### B2. Pose "plantando" (a ideia da marca)
```
O mesmo quati da imagem de referência, mesmo desenho e cores. Pose: de lado, agachado, usando as patas e o focinho para plantar uma semente pequena na terra, com um brotinho verde-musgo #838973 saindo do chão. Expressão concentrada e doce. Fundo liso #F2F2F2. Mesmo estilo chapado de guache. Sem texto, sem logotipo.
```

### B3. Pose "lendo" (educação)
```
O mesmo quati da imagem de referência, mesmo desenho e cores. Pose: sentado, segurando um caderno aberto de capa em rio #7BA1A6, olhando para a página com curiosidade. O caderno não tem nenhuma letra ou desenho nas páginas, apenas cor. Fundo liso #F2F2F2. Mesmo estilo chapado. Sem texto, sem logotipo.
```

### B4. Pose "feito" (mensagem de sucesso)
```
O mesmo quati da imagem de referência, mesmo desenho e cores. Pose: de frente, com as duas patas levantadas, rabo bem erguido, olhos fechados de contentamento. Alguns pontinhos pequenos em mata #838973, barro e rio #7BA1A6 ao redor, como confete discreto, sem estrelas. Fundo liso #F2F2F2. Mesmo estilo chapado. Sem texto, sem logotipo.
```

### B5. Pose "vazio" (estado sem dados)
```
O mesmo quati da imagem de referência, mesmo desenho e cores. Pose: sentado de lado, olhando para um espaço vazio à frente, cabeça levemente inclinada, expressão calma e curiosa. Muito espaço livre ao redor. Fundo liso #F2F2F2. Mesmo estilo chapado. Sem texto, sem logotipo.
```

### C. Ícone pequeno (avatar e favicon)
```
Apenas a cabeça do mesmo quati da imagem de referência, de frente, centralizada num círculo de fundo palha claro #F0E5D1. Silhueta simples e legível em 64 pixels: focinho comprido, orelhas redondas, dois olhos pequenos, nariz em aroeira #734959. Formas chapadas, sem detalhe fino. Sem texto, sem logotipo.
```

## 4. Régua de avaliação (0 a 2 por critério, máximo 12)
| Critério | 2 pontos |
|---|---|
| **Paleta** | Só as cores da marca; uma terrosa dominante (Barro) |
| **É um quati** | Focinho comprido, orelhas pequenas, **rabo anelado** erguido |
| **Consistência** | Mesma personagem da folha: cabeça, focinho, anéis, proporção |
| **Tom** | Acolhedor e calmo; nada de olho gigante, brilho ou 3D |
| **Leitura pequena** | Reconhecível a 64 px; silhueta clara |
| **Sem texto e sem erro** | Sem letras, logo ou marca d'água; patas e dedos corretos |

Notas: 10 a 12 usar, 7 a 9 retocar à mão, abaixo de 7 regerar. O **ponto mais provável de falha** é a consistência entre poses: gere sempre com a folha anexada e peça "o mesmo quati".

## 5. Problemas esperados e correção
- **Vira guaxinim, raposa ou gambá:** acrescente "focinho longo e pontudo, tipo quati brasileiro, rabo anelado erguido" e cite "Nasua nasua".
- **Cor fora da paleta:** peça "apenas estas cores hex" e corrija depois no editor (substituir cores).
- **Fica 3D, fofo demais ou com brilho:** acrescente "ilustração plana de guache, sem 3D, sem brilho, sem olhos grandes".
- **Texto ou rabisco legível no caderno:** peça "páginas sem nenhuma marca" e apague à mão.
- **Fundo não é liso:** peça "fundo totalmente liso #F2F2F2" e recorte depois. O Nano Banana não entrega fundo transparente.
- **Mãos e patas erradas:** regerar ou redesenhar a pata.

## 6. Cuidados
- **Autoria e registro [não verificado]:** imagem gerada só por IA pode ter proteção autoral e registro de marca mais frágeis. Para o mascote virar ativo da marca, **retoque ou redesenhe à mão por cima** e guarde os arquivos de trabalho. Antes de registrar no INPI como figura, consulte um advogado de PI. Isto não é parecer jurídico.
- **Semelhança com personagens existentes:** pesquise "quati mascote" e "personagem quati" no INPI e no Google Imagens antes de fixar o desenho.
- **Declarar o uso de IA** na legenda e no material de venda, como a marca já faz.
- **Um mascote só.** Quando um desenho passar da nota 10, congele a folha em `kit/` e use sempre a mesma como referência.
- O mascote **não substitui o logo**. O logo Quatiá (`logo/quatia-*.svg`) continua em arquivo; o quati aparece ao lado, nunca dentro do logo, até haver aprovação.

## 7. Resultado da primeira rodada (16/11/2026)
Imagens do Thomáz em `quatia/mascote/` (10 arquivos, 1376 × 768, Nano Banana). Notas minhas pela régua da seção 4; **corrija as que discordar**.

| Imagem | Nota | Observação |
|---|---|---|
| Folha do personagem (3 vistas) | 11 | É um quati de verdade: focinho longo, rabo anelado, paleta certa. Vista do meio mais magra |
| Olá (acenando) | 11 | Consistente com a folha. Pequeno no quadro |
| Lendo (caderno em Rio) | 11 | Boa. Caderno sem letras, como pedido |
| Feito (patas para cima, pontinhos) | 11 | Confete discreto nas cores da marca, sem estrelas |
| Vazio (sentado) | 10 | Rabo mais curto e corpo diferente da folha |
| Plantando (brotinho) | 9 | **Sobrancelha franzida** (parece bravo) e corpo mais pesado. A ideia da marca está certa |
| Cabeça 1 (barro, círculo palha) | 9 | Mais fiel à folha. Manchinhas sobre os olhos parecem sobrancelhas |
| Cabeça 2 (aroeira, máscara clara) | 8 | Melhor como ícone gráfico, mas parece **urso ou texugo**: o focinho some de frente |
| Cabeça 3 (aroeira, "transparente") | 5 | O **xadrez de transparência veio dentro da imagem**; urso. Descartar |
| Cabeça 4 (ocre) | 7 | Fora do Barro (Ocre dominante); parece raposa |

**Lições**
- O corpo inteiro funciona. A **cabeça de frente não**: sem o focinho longo e sem o rabo, o quati vira urso. Para ícone, usar **cabeça de três quartos ou de perfil**, com o focinho longo, ou a cabeça com um pedaço do rabo anelado.
- Pedir "fundo transparente" faz o modelo **desenhar o xadrez**. Peça fundo liso #F2F2F2 e recorte depois.
- A folha escolhida serve de referência: `Coati_character_sheet_views_a18e3d23.jpg`.
- Para a pose "plantando", pedir "expressão serena, sobrancelhas relaxadas, olhos abertos".

## 8. Ícone: cabeça com um pedaço do rabo anelado (escolha do Thomáz, 16/11/2026)
Resolve o problema da cabeça de frente (vira urso): o **rabo anelado** e o **focinho longo** identificam o quati. Use no avatar, no favicon do carômetro e nos estados vazios.

**Como gerar:** abra o Gemini (Nano Banana) ou o Flow, **anexe a folha do personagem** (`Coati_character_sheet_views_a18e3d23.jpg`) como referência e use o prompt abaixo. Gere 4 a 8 e escolha uma.

### Prompt C2 (ícone principal)
```
O mesmo quati da imagem de referência, mantendo exatamente o desenho, as proporções e as cores. Faça um ícone quadrado: a cabeça do quati de perfil, virada para a direita, com o focinho longo e pontudo bem visível, uma orelha pequena e redonda, um olho pequeno e calmo, nariz escuro, leve sorriso. Atrás da cabeça, o rabo comprido do quati sobe curvando-se em arco por cima e ao lado da cabeça, mostrando só um pedaço do rabo, com 3 anéis largos bem visíveis, que se alternam entre aroeira #734959 e barro #A66151. O rabo não cobre o rosto.

Corpo da cabeça em barro #A66151, focinho e bochecha em palha #D9BD8B, olho e nariz em aroeira #734959. Uma cor terrosa dominante, o barro.

Estilo: ilustração plana de guache ou papel recortado, formas chapadas e grandes, bordas suaves, sem contorno preto, sem gradiente, sem 3D, sem brilho, sem sombra. Silhueta simples e legível em 64 pixels: poucos detalhes, sem pelos desenhados. Composição centralizada com margem generosa. Fundo totalmente liso em argila clara #F2F2F2, sem textura, sem xadrez, sem transparência desenhada. Sem texto, sem letras, sem logotipo, sem marca d'água.
```

### Variações (se a principal não servir)
- **C2-b, três quartos:** troque "de perfil, virada para a direita" por "em três quartos, olhando levemente para a direita, as duas orelhas visíveis". Mantém o focinho longo.
- **C2-c, rabo em "C":** acrescente "o rabo forma um C aberto envolvendo a cabeça por trás, como um abraço". Fica mais gráfico e simétrico.
- **C2-d, em círculo:** acrescente "dentro de um círculo de fundo palha claro #F0E5D1, com o rabo saindo um pouco para fora do círculo". Bom para avatar redondo.

### Régua (0 a 2, máx. 12)
| Critério | 2 pontos |
|---|---|
| **É um quati** | Focinho longo e pontudo, orelha pequena, **rabo com anéis** visível |
| **Leitura a 64 px** | Reduza a 64 px: ainda se vê cabeça, focinho e anéis |
| **Rabo** | Só um pedaço, com 3 anéis, sem cobrir o rosto |
| **Paleta** | Barro dominante; palha, aroeira; nada fora da marca |
| **Consistência** | Parece o mesmo da folha (cabeça, focinho, tom) |
| **Limpo** | Fundo liso, sem xadrez, texto ou marca d'água |

### Depois de escolher
1. **Reduza a 64 e a 32 px** e veja se ainda é um quati. Se os anéis virarem mancha, reduza a 2 anéis.
2. **Recorte do fundo** e refaça em vetor por cima, à mão (ou vetorize e limpe), para ter um SVG de poucas formas e cores exatas da marca.
3. **Guarde** o ícone em `kit/mascote-icone.svg` e a folha em `kit/mascote-folha.jpg`. Os arquivos de trabalho (as 4 a 8 tentativas) ficam fora do git.
4. **Declare:** "mascote feito com IA e finalizado à mão".
5. **Sem ele dentro do logo.** O mascote fica ao lado do logo Quatiá, nunca dentro.

## 9. Resultado do ícone (16/11/2026)
Quatro imagens novas em `quatia/mascote/` (`Coati_head_icon_design_*.jpg`, 1024 × 1024), todas com o **rabo em "C"** envolvendo a cabeça de perfil. Thomáz testou as variações e considerou a **C2-b** a mais aceitável; as demais não melhoraram. Notas minhas pela régua da seção 8 (corrija se discordar):

| Arquivo (final) | Nota | Observação |
|---|---|---|
| `...48d0aad0` | **10** | Menos anéis (4 escuros), forma mais limpa, focinho longo, sorriso suave. **Escolhida como base** |
| `...0613c739` | 9 | Boa, mas 7 anéis e o pescoço fica largo |
| `...7e19f4bc` | 9 | Cabeça mais bem desenhada, mas o rabo domina o quadro e tem anéis demais |
| `...991bc983` | 9 | Parecida com a anterior, rabo grande |

**O que acertou:** é um quati (focinho longo e pontudo, orelha pequena, rabo anelado); paleta da marca (barro dominante, palha, aroeira); fundo liso sem xadrez; sem texto. A cabeça de perfil resolveu o problema do urso.

**O que ficou fora do pedido:**
- **Anéis demais.** Pedi 3; vieram de 4 a 7. A 32 px viram faixas e o ícone lembra uma letra **"C" ou "G"** com uma cabeça dentro.
- **O rabo é maior que a cabeça**, então o ícone lê como um "C" gráfico antes de ler como quati.
- **Mancha clara sobre o olho** (parece sobrancelha) e **orelha de trás mais escura**: aceitável, mas pode virar ruído em tamanho pequeno.

**Teste de fundo (recorte automático da escolhida):**
- **Argila Clara e Palha clara:** funciona bem, a 128, 64 e 32 px.
- **Aroeira:** os anéis escuros **somem**, porque têm a mesma cor do fundo. Em fundo Aroeira (cabeçalho do carômetro, post escuro) usar o ícone dentro de um círculo Palha claro `#F0E5D1` (variação C2-d), ou uma versão com anéis em Mata `#838973`.
- Recorte salvo como `kit/mascote-icone-rascunho.png` (fundo transparente, 682 × 682). **Rascunho:** a borda é suave, mas não é vetor.

**Próximos passos**
1. Gerar uma versão com **2 a 3 anéis largos** e o rabo **menor** (prompt C2-e abaixo).
2. Escolher a final e refazer em **vetor** por cima, à mão, em poucas formas.
3. Criar a versão para fundo escuro (círculo Palha ou anéis em Mata).

### Prompt C2-e (menos anéis, rabo menor)
Anexe a folha do personagem **e** a imagem `...48d0aad0` como referências.
```
O mesmo quati e o mesmo estilo da imagem de referência (cabeça de perfil virada para a direita, focinho longo, sorriso suave), mas simplifique: o rabo é bem menor, uma curva curta que sobe atrás da cabeça e para na altura das orelhas, com apenas 3 anéis largos, sem passar da altura da cabeça. A cabeça ocupa dois terços do quadro. Sem mancha clara sobre o olho. Mesma paleta (barro #A66151, palha #D9BD8B, aroeira #734959), formas chapadas, fundo liso #F2F2F2, sem texto, sem xadrez.
```

## 10. Rodada do prompt C2-e (16/11/2026)
Doze imagens novas em `quatia/mascote/` (`Coati_...` e `Simplified_coati_...`, 1376 × 768). Todas seguiram o pedido: **rabo menor, atrás da cabeça, cabeça de perfil virada para a direita**. Notas minhas pela régua da seção 8.

| Imagem | Nota | Observação |
|---|---|---|
| `Simplified_coati_head_design_0d5a840a` | **11** | **Forma fechada**: cabeça e rabo formam uma peça só, base curva, 4 anéis escuros, formas chapadas. Única que já funciona como ícone sem recorte |
| `Simplified_coati_profile_design_768dc40f` | 8 | Boa cabeça, mas o corpo sai do quadro e o rabo fica solto |
| `Coati_head_illustration_description_80983c5b` | 8 | Rabo em gancho bonito, mas o corpo sai do quadro e tem riscos nas costas |
| `Simplified_coati_head_design_b1fce0d8`, `..._profile_il…_f90e3e63`, `Coati_graphic_design_description_5c478079`, `Coati_illustration_design_prompt_4c418a20`, `Simplified_coati_illustration_de…_bbc1139a`, `..._b2b20071` | 7 a 8 | Cabeça de perfil correta, mas o corpo continua até a borda e o rabo é separado: precisariam de recorte e redesenho |
| `Coati_illustration_design_specif…_11450c5b`, `..._39248475`, `Simplified_coati_head_in_profile_0e88d73c` | 6 | Textura de pincel e rabo com manchas claras: fogem do estilo chapado |

**Escolhida: `Simplified_coati_head_design_0d5a840a` (11).**
- **A favor:** reconhecível como quati, focinho longo, rabo com anéis legíveis a 64 e a 32 px, sorriso suave, paleta certa, sem texto, fundo liso.
- **Contra:** o rabo continua soltando do corpo na base (só se une embaixo); o sorriso encosta na borda do focinho; o olho é um círculo duro. Tudo corrigível no desenho vetorial.
- **Fundo escuro:** em Aroeira os anéis escuros somem (confirmado de novo). Para o cabeçalho do carômetro e posts escuros, usar o ícone sobre círculo Palha claro `#F0E5D1`.
- **Recorte rascunho** atualizado em `kit/mascote-icone-rascunho.png` (fundo transparente, 839 × 839). A borda é suave, não é vetor.

**Próximo passo:** refazer em vetor, por cima, em 6 formas (corpo, focinho Palha, orelha e miolo, olho e nariz, rabo, anéis), com as cores exatas da marca. Depois, as poses do corpo inteiro com este mesmo quati como referência.

## 11. Monograma "Q": o rabo vira o círculo da letra (ideia do Thomáz, 16/11/2026)
**Ideia:** o rabo anelado do quati curva-se em volta da cabeça e forma o **círculo do Q**; a ponta do rabo cruza para fora, embaixo à direita, e vira a **cauda do Q**. A cabeça entra em **perspectiva de três quartos** dentro do círculo.

**Por que tende a funcionar melhor que o ícone de perfil**
- Na primeira rodada de ícones o rabo em "C" envolvendo a cabeça já saiu, mas lia como "C" ou "G". Com a **cauda cruzando**, esse defeito vira a característica: é um **Q**, a inicial de Quatiá.
- O círculo dá **silhueta fixa** (cabe em avatar redondo, favicon e selo) e o rabo faz o trabalho do contorno, sem precisar de círculo extra.
- Liga o mascote ao nome, como o "oka" com a gota liga o avatar do Oka Tauá.

**Riscos**
- **Ler como "C" ou "O"** se a cauda do Q não cruzar com clareza. A cauda precisa sair do círculo.
- **Anéis do rabo viram o contorno**: em fundo Aroeira os anéis escuros somem. Na versão escura, anéis em **Palha e Mata**.
- **Competir com o logo**: o logo é o wordmark "quatiá" em itálico. O monograma é só para avatar, favicon e selo; **não entra dentro do logo**.
- **Registro:** figura nova. Antes de usar como marca, buscar "quati" e "Q com animal" no INPI e consultar advogado de PI **[não verificado]**.

**Papéis**
- **Monograma Q:** avatar, favicon, selo, canto de cartão, carômetro (cabeçalho e estado vazio pequeno).
- **Quati de corpo inteiro (folha):** poses, capa, estados vazios grandes. As duas coisas **coexistem**; o monograma não substitui o personagem.

### Prompt C3 (monograma Q principal)
Anexe a folha do personagem **e** a imagem `Simplified_coati_head_design_0d5a840a` como referências.
```
O mesmo quati e o mesmo estilo chapado das imagens de referência, agora como um monograma da letra Q maiúscula. O rabo comprido e anelado do quati curva-se em volta e forma o círculo da letra Q, quase completo, com 4 anéis largos que se alternam entre aroeira #734959 e barro #A66151. A ponta do rabo cruza o círculo na parte de baixo à direita e sai para fora em um traço curto e grosso, formando a cauda do Q, bem visível. Dentro do círculo, a cabeça do quati em perspectiva de três quartos, olhando levemente para a direita, focinho longo e pontudo, uma orelha pequena e redonda, olho pequeno e calmo, nariz escuro, sorriso suave. A cabeça não toca o rabo.

Cores: cabeça em barro #A66151, focinho e bochecha em palha #D9BD8B, olho e nariz em aroeira #734959. Estilo: formas planas de guache ou papel recortado, sem contorno preto, sem gradiente, sem 3D, sem brilho. Poucos detalhes, legível em 32 pixels. Composição centralizada, simétrica em peso, com margem. Fundo totalmente liso #F2F2F2, sem textura, sem xadrez. Sem texto, sem letras além da forma do Q, sem logotipo, sem marca d'água.
```

### Variações
- **C3-b, para fundo escuro:** troque "alternam entre aroeira e barro" por "alternam entre palha #D9BD8B e mata #838973", e peça "fundo liso aroeira #734959".
- **C3-c, só a letra:** "a cabeça do quati aparece só da altura dos olhos para cima, espiando por cima de uma borda do círculo".
- **C3-d, perspectiva:** acrescente "cabeça em perspectiva de três quartos, com as duas orelhas visíveis, como se o quati olhasse para o espectador".
- **C3-e, semente:** acrescente "uma pequena semente em mata #838973 flutua perto da cauda do Q", ecoando a semente do logo.

### Régua (0 a 2, máx. 12)
| Critério | 2 pontos |
|---|---|
| **Lê como Q** | Círculo + cauda que cruza e sai; não parece C, G ou O |
| **É um quati** | Focinho longo, orelha pequena, anéis no rabo |
| **Perspectiva** | Cabeça em três quartos, sem virar urso |
| **Leitura a 32 px** | O Q e a cabeça ainda aparecem |
| **Paleta** | Só a da marca; barro dominante |
| **Limpo** | Fundo liso, sem texto ou xadrez, formas chapadas |

## 12. Flow: instruções do agente (nota do Thomáz, 16/11/2026)
No Google Flow, o Thomáz usa o campo **"Instruções para o agente"** do projeto "Quatiá": um agente chamado **Mascote**, com o texto da seção 1 deste arquivo e a **folha do personagem** como imagem. Ele liga, desliga e adapta conforme o que gera. Relato dele: as versões geradas com o agente desligado **não foram muito melhores nem diferentes**. Leitura: quem segura a consistência é a **imagem de referência**, mais que o texto do agente.

**Cuidado com conflito.** O texto da seção 1 diz "pequeno e simples", "sem texto, sem logo" e "rabo comprido erguido". Para o **monograma Q** (seção 11) isso briga com o pedido: a letra Q é uma forma, e o rabo precisa **curvar e cruzar o círculo**. Por isso, para o Q, trocar o agente por um segundo, mais curto:

### Agente "Monograma Q" (colar em Instruções para o agente)
```
Monograma da letra Q formado pelo rabo anelado de um quati. O rabo curva-se e forma o círculo do Q, quase completo, e a ponta cruza o círculo embaixo à direita como a cauda da letra. A cabeça do quati fica dentro do círculo, em perspectiva de três quartos, sem tocar o rabo. Manter o mesmo quati da imagem de referência: focinho longo e pontudo, orelha pequena e redonda, olho pequeno e calmo, sorriso suave. Anéis do rabo alternando aroeira #734959 e barro #A66151. Cabeça em barro #A66151 com focinho em palha #D9BD8B. Estilo chapado de guache ou papel recortado, sem contorno preto, sem gradiente, sem 3D, sem brilho, poucos detalhes, legível em 32 pixels. Fundo liso #F2F2F2, sem textura e sem xadrez. A única letra permitida é a forma do Q feita pelo rabo: nenhum outro texto, logotipo ou marca d'água.
```
Imagem do agente: `Simplified_coati_head_design_0d5a840a` (e, se o Flow aceitar mais de uma, a folha).

### Teste A/B sugerido (4 imagens cada)
| Grupo | Agente | Mede |
|---|---|---|
| 1 | **Mascote** ligado (o atual) | Se a consistência ajuda ou atrapalha o Q |
| 2 | **Monograma Q** ligado | Se o texto específico faz a cauda cruzar |
| 3 | Desligado, só o prompt C3 | A linha de base |

Use o **mesmo prompt C3** nos três, anote as notas pela régua da seção 11 e fique com o grupo de maior média.

## 13. Monograma Q: rodada de IA e a solução tipográfica (16/11/2026)
Seis imagens novas em `quatia/mascote/` (`Coati_forming_letter_Q_monogram_*` e `Coati_tail_forming_letter_Q_*`). O Thomáz curou e **não aprovou 100%** a maioria. Notas minhas pela régua da seção 11:

| Aspecto | Resultado |
|---|---|
| Lê como Q | Sim, nas seis. O círculo com a cauda cruzando funciona |
| É um quati | Sim: focinho longo, orelha pequena, cabeça de três quartos |
| **Anéis** | **Demais**: o círculo inteiro vira uma coroa de 20 a 30 faixas, não um rabo. Fica ruidoso e perde o sentido de "rabo" |
| **Cauda do Q** | Um **nó confuso**: a ponta do rabo se enrola sobre o anel em vez de sair limpa |
| Leitura a 32 px | Boa a silhueta, mas as faixas viram textura |
| Nota geral | 8 de 12 (as seis parecidas) |

### A solução proposta pelo Thomáz
Usar **só o recorte do rabo** do quati como a **cauda do Q** e **renderizar a letra em tipografia sólida**. Concordo, por quatro razões:
1. **Resolve os dois defeitos de uma vez:** o círculo deixa de ser um rabo gigante (some o excesso de anéis) e a cauda sai limpa.
2. **A letra fica nítida e da marca:** Fraunces, a mesma fonte do logo, em Aroeira (ou Palha em fundo escuro). A IA entra só onde ela é boa: o personagem.
3. **Controle total:** cor, espessura, posição e proporção ficam em arquivo, não na sorte da geração. Regra da marca: o que é letra e logo vai em arquivo.
4. **Anéis só no rabo**, onde contam a história, e legíveis a 64 px.

### Protótipo (scratchpad, não versionado como arte final)
Feito com a letra **O** da Fraunces (500, SOFT 100) + a **cabeça** e o **rabo** recortados de `Simplified_coati_head_design_0d5a840a`, o rabo **atrás** da letra para a base cortada ficar escondida sob o traço. Imagem em `gemini/teste/q_prototipo_tipografico.png` (local, fora do git).
- **Funciona:** lê como Q de imediato, a cabeça cabe no vazio, o rabo sai do canto inferior direito.
- **A corrigir na versão final:**
  - **Nariz cortado** pelo traço direito do "O": reduzir e deslocar a cabeça.
  - **O oval estreito** da Fraunces: preferível um círculo mais aberto, desenhado à mão ou com a largura da letra aumentada.
  - **Rabo e cabeça são raster** recortados do JPEG: refazer em **vetor** (formas planas, anéis em 3 ou 4 faixas largas).
  - **Fundo Aroeira:** a letra em Palha lê bem, mas os anéis escuros do rabo se perdem. Na versão escura, anéis em Palha e Mata.
- **Tamanho pequeno:** a 64 px o Q e o quati ainda lêem; a 32 px a cabeça vira uma mancha. Para favicon, só a cabeça ou só o Q.

### Próximos passos
1. Vetorizar **cabeça** e **rabo** (poucas formas, cores exatas da marca) a partir de `0d5a840a`.
2. Montar o Q em SVG: letra Fraunces em curvas (script, como o logo) + cabeça + rabo, com a cabeça ajustada ao vazio.
3. Versão positiva (letra Aroeira) e negativa (letra Palha).
4. Testar a 64 e 32 px.

## 14. Q sem a cabeça: letra sólida + rabo em primeiro plano (decisão do Thomáz, 16/11/2026)
**Decisão:** **não usar a cabeça do quati** no monograma. Fica só a **letra Q** em tipografia sólida e o **rabo do quati em primeiro plano**, fazendo a cauda do Q. A cabeça e o corpo continuam no personagem (poses), não no monograma.

**Protótipo 1 (raster):** rabo recortado de `0d5a840a` e colado na frente. Lê como Q, mas o recorte tem a base reta e os anéis escuros (Aroeira) se misturam com a letra (Aroeira).

**Protótipo 2 (vetor, em `gemini/teste/q_vetorial_*.svg`, local):**
- **Letra:** O da Fraunces (500, SOFT 100) em curvas, em Aroeira (Palha no fundo escuro).
- **Rabo:** um traço grosso de pontas arredondadas, **desenhado em vetor**, que nasce dentro do vazio da letra, cruza o traço e termina fora com a ponta enrolada para cima, como o rabo do quati. Corpo em Barro, anéis em Aroeira (Argila no escuro).
- **Folga:** um contorno na cor do fundo separa o rabo da letra, para ele ficar **em primeiro plano** sem se misturar.
- **Resultado:** lê como Q de imediato. A 64 px o Q e o rabo anelado ainda aparecem; a 32 px o rabo vira um pontinho colorido e o Q segue legível.

**A ajustar (pedir ao Thomáz):**
- **Letra:** O oval da Fraunces, "Q" romano. Alternativas: o **q minúsculo itálico do logo** (descendente trocada pelo rabo) ou um círculo mais aberto.
- **Rabo:** mais grosso e mais longo? Menos anéis, 3 largos? Ponta mais ou menos enrolada?
- **Cor dos anéis no fundo escuro:** hoje Argila (muito claro). Opção: Palha e Barro.
- **Onde o rabo nasce:** hoje dentro do vazio, à direita da base. Pode nascer na parte de baixo do traço.

## 15. Q do logo com o rabo no lugar da descendente (16/11/2026)
**Feedback do Thomáz:** o protótipo anterior (letra O + rabo em traço com listras regulares) parecia **doce de Natal**; ele preferiu a linha do Q do logo e do mascote. **Escolheu:** usar o **q minúsculo itálico do logo** (Fraunces itálico 500, SOFT 100) e **trocar a descendente por um rabo de quati**.

**Por que o protótipo anterior parecia doce de Natal:** listras regulares, mesma largura e contraste alto, e rabo de largura constante (fita). Em Argila sobre Aroeira, ainda pior.

**Protótipo (em `gemini/teste/q_logo_rabo_*.svg`, local):**
- A letra é a do logo, em Barro (positivo) ou Argila (negativo). A descendente é cortada na linha de base e o rabo **continua a haste** na mesma largura, curva para baixo e enrola para a direita com a ponta subindo, como o rabo do quati.
- **Anéis irregulares:** 4 faixas de larguras e intervalos diferentes, só em Aroeira (positivo) ou Barro (negativo), sem branco. O rabo e a letra são **uma peça só**.
- A 64 px o q e o rabo ainda lêem; a 32 px o rabo vira um traço.

**A ajustar:**
- Pequeno degrau na junção entre a haste e o rabo (suavizar).
- Rabo comprido: se o monograma precisar caber em quadrado, encurtar.
- Número de anéis (hoje 4) e largura de cada um.
- O rabo é um polígono gerado por script: se aprovar, vira `tools/build_logo.py` com saída em SVG oficial.

---
version: alpha
name: Quatiá · Carômetro
description: Sistema de interface do carômetro escolar, linha Quatiá do Oka Tauá. Ferramenta séria de gestão para coordenação e secretaria, com camada lúdica leve. Base terrosa, serifa suave, muito ar, cantos arredondados, contraste legível.
colors:
  primary: "#734959"
  on-primary: "#F2F2F2"
  secondary: "#7BA1A6"
  tertiary: "#D9BD8B"
  accent-ocre: "#BF8E63"
  accent-barro: "#A66151"
  accent-mata: "#838973"
  neutral: "#A1978E"
  surface: "#F2F2F2"
  surface-raised: "#FFFFFF"
  on-surface: "#734959"
  surface-dark: "#734959"
  on-surface-dark: "#F2F2F2"
  border: "#A1978E"
  text-support: "#886472"
  text-barro: "#7C493D"
  tint-palha: "#F0E5D1"
  tint-rio: "#D7E3E4"
  tint-barro: "#EFE3E0"
  tint-mata: "#E0E2DC"
  tint-ocre: "#ECDDD0"
typography:
  display:
    fontFamily: Fraunces
    fontSize: 40px
    fontWeight: 500
    lineHeight: 1.1
    letterSpacing: -0.01em
    note: SOFT 100, opsz 144, WONK 0. Itálico só no nome Quatiá e em frases de acolhimento.
  headline:
    fontFamily: Fraunces
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.2
  body:
    fontFamily: DM Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  body-small:
    fontFamily: DM Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.45
  label-caps:
    fontFamily: DM Sans
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1
    letterSpacing: 0.12em
    note: Caixa alta só em rótulos curtos. Espaçamento menor que o do logo para ler bem na tela.
rounded:
  control: 12px
  card: 16px
  chip: 999px
  avatar: 999px
spacing:
  base: 8px
  card-padding: 24px
  row-height: 56px
---

# Quatiá · Carômetro

## Visão geral
Produto da linha **Quatiá** (educação e infância) do **Oka Tauá**, vendido a escolas. Quem compra e usa é **coordenação, secretaria e direção**, não a criança. A tela precisa parecer **ferramenta séria de gestão**, calma e rápida de usar. A camada lúdica entra como tempero: cantos mais macios, rabisco à mão nos respiros e texto acolhedor.

É a mesma família do Oka Tauá, com o tom mais macio da Quatiá. **Não usa** o sistema da Artesania (preto e branco duro, Archivo Black, sombra rígida).

Nome do produto: **[a definir]**. Assinatura fixa no cabeçalho e no rodapé: logo Quatiá com "por oka tauá". Enquanto o logo v1.1 não existir, usar um espaço reservado com o texto "Quatiá", sem desenhar logo.

## Cores
Fundo claro como padrão. Fundo em Aroeira só para cabeçalho, rodapé e telas de entrada.

| Nome | Hex | Uso na interface |
|---|---|---|
| Aroeira | #734959 | Texto, títulos, botão principal, cabeçalho escuro |
| Argila Clara | #F2F2F2 | Fundo das telas, texto sobre aroeira |
| Branco | #FFFFFF | Cartões e tabelas elevados sobre argila |
| Rio | #7BA1A6 | Apoio frio: filtro ativo, barra de progresso, fundo de destaque |
| Palha | #D9BD8B | Faixa de aviso leve, realce de linha selecionada |
| Ocre | #BF8E63 | A gota e um único acento por tela |
| Barro | #A66151 | Alertas e ações de risco (excluir, pendência) |
| Mata | #838973 | Confirmação e estado concluído |
| Pedra Seca | #A1978E | Bordas, divisórias, ícones inativos |

**Contraste medido (WCAG, texto pequeno exige 4,5:1):**
- Aroeira sobre Argila Clara 6,6:1 e sobre branco 7,4:1: **única cor de texto corrido**.
- Argila Clara sobre Aroeira 6,6:1: botão principal e cabeçalho.
- Barro sobre Argila 4,2:1: só para texto grande ou negrito, ou ícone acompanhado de texto em Aroeira.
- Mata sobre Argila 3,2:1, Rio 2,5:1, Ocre 2,6:1, Pedra Seca 2,6:1: **nunca** como cor de texto. Servem para fundo, borda, barra e ícone.
- Aroeira sobre Palha 4,1:1: só para texto grande. Texto pequeno sobre Palha ou Rio não passa.

**Cores de texto de apoio** (criadas após o teste de 16/11/2026, em que a tela usou Pedra Seca e Barro como texto e reprovou o contraste):
- **Texto de apoio** `#886472` (Aroeira a 85%): 5,1:1 sobre branco e 4,6:1 sobre Argila Clara. **Só sobre branco e Argila**. Sobre tintas, usar Aroeira cheia.
- **Texto de aviso** `#7C493D` (Barro escurecido): 5,5:1 a 7,3:1 sobre branco, Argila e todas as tintas. É a cor do texto "Pendente" e de rótulos de alerta. O Barro `#A66151` continua para borda, ícone e fundo.
- Pedra Seca **nunca** como texto: 2,2:1 a 2,9:1.
- **Texto sobre tinta:** sempre Aroeira cheia `#734959` (5,6 a 6,0:1), exceto o aviso em `#7C493D` sobre Barro claro. `#886472` **não** passa sobre Rio claro (3,9:1). Mata `#838973` como texto sobre Mata clara dá 2,8:1: proibido. Rótulos e subtítulos dos cartões de resumo são Aroeira cheia.
- **Botão e filtro ativo:** Aroeira cheia com texto Argila. Branco sobre Rio dá 2,8:1: o filtro ativo **não** usa fundo Rio.
- **Tamanho mínimo de texto: 14 px.** Nada de `text-xs` (12 px), salvo o rótulo em caixa alta da tabela de cores.

**Tintas** (a cor da paleta misturada com branco, para fundos de cartão e de resumo). Aroeira sobre elas passa em todas, de 5,6:1 a 6,0:1:

| Tinta | Hex | Origem |
|---|---|---|
| Palha clara | #F0E5D1 | Palha 40% |
| Rio claro | #D7E3E4 | Rio 30% |
| Barro claro | #EFE3E0 | Barro 18% |
| Mata clara | #E0E2DC | Mata 25% |
| Ocre claro | #ECDDD0 | Ocre 30% |

Regras:
- **Paleta travada:** só as cores das tabelas acima. **Não gerar** vermelho, verde ou azul de sistema, nem tokens do Material Design. Erro e pendência usam Barro, sucesso usa Mata.
- **No máximo uma cor terrosa de acento forte por tela** (Ocre ou Barro), fora os estados. As **tintas** podem aparecer à vontade, porque são suaves.
- **Estados nunca dependem só da cor**: sempre ícone mais texto. Sucesso em Mata, atenção em Palha, erro em Barro, cada um com o rótulo escrito.
- Sem azul, vermelho vivo ou verde saturado de sistema. Sem gradiente chamativo, sombra dura ou brilho plástico.

## Tipografia
- **Fraunces** 500 (SOFT 100) em títulos de tela e números grandes. **DM Sans** 400 e 500 em todo o resto: tabelas, formulários, botões.
- Texto corrido mínimo de **16 px** (14 px só em tabela densa e legenda). Linhas de tabela de **56 px** para toque.
- Frases curtas, voz ativa, em português simples. Sem jargão, sem gíria infantil. Exemplos: "Nenhum aluno nesta turma ainda." / "Foto pendente."

## Forma e componentes
- Alinhamento à **esquerda**, muito ar, poucos elementos por tela.
- **Botões** com cantos de 12 px. O principal é Aroeira cheio com texto Argila. O secundário tem contorno Aroeira. A ação de risco usa contorno Barro com ícone e texto.
- **Cartões** brancos, cantos de 16 px, borda fina em Pedra Seca, sem sombra pesada. Folga interna de 24 px.
- **Cartão de aluno:** foto redonda, nome em Fraunces, turma em DM Sans, estado da autorização (ícone mais texto). Sem foto: iniciais sobre Palha, nunca silhueta cinza. **Só esses dados no cartão.** Data de nascimento, responsável e telefone ficam na ficha, não na grade (minimização de dados de crianças).
- **Tabelas** com cabeçalho em rótulo caixa alta pequena, linhas separadas por fio fino, linha selecionada em Palha com texto Aroeira.
- **Barras de apoio:** três barras finas e curtas, de pontas arredondadas, em Mata, Barro e Rio, só no cabeçalho e nos estados vazios. Não competem com o conteúdo.
- **Foco por teclado visível** (anel de 2 px em Aroeira) e alvos de toque de pelo menos 44 px.

## Camada lúdica (o que a Quatiá acrescenta)
Sem esta camada a tela fica de painel administrativo genérico. **Toda tela precisa ter pelo menos quatro itens da lista abaixo**, sem perder a leitura rápida.

1. **Nome em itálico:** "Quatiá" no cabeçalho em Fraunces itálico, com "por oka tauá" em DM Sans pequeno ao lado.
2. **Três barras de pontas arredondadas** (Mata `#838973`, Barro `#A66151`, Rio `#7BA1A6`, exatamente estes hex; 4 px de altura, 48, 32 e 20 px de largura) abaixo do título da página. Nunca encostam no texto.
3. **Título da tela em Fraunces 40 px** com um **sublinhado rabiscado**: traço ondulado único, à mão, em Palha, de 6 px, que passa por baixo de parte do título. É um SVG simples, desenhado por uma pessoa, com leve irregularidade.
4. **Cartões de resumo coloridos por tinta**: cada número (alunos, autorizadas, pendentes) em um cartão de tinta diferente (Rio claro, Mata clara, Barro clara), com ícone grande em Aroeira e número em Fraunces 40 px.
5. **Avatares de iniciais coloridos em rodízio**: círculos nas cinco tintas, iniciais em Fraunces Aroeira, aro de 2 px na cor cheia da mesma família. Sem silhueta cinza.
6. **Cartões de aluno com forma própria**: cantos de 16 px e um **canto superior direito cortado em arco maior (32 px)**, como uma folha ou etiqueta. O selo de autorização fica nessa dobra.
7. **Selo de estado em pílula** com ícone e texto, na tinta do estado (Mata clara para autorizado, Barro clara para pendente).
8. **Respiros desenhados:** rodapé com uma linha rabiscada e a frase de acolhimento em itálico ("Uma turma de cada vez."). Estados vazios com o **quati** pequeno e três pontos (Mata, Barro, Rio) em volta, só quando existir o desenho oficial. Até lá, usar só os pontos.
9. **Cantos macios** em tudo: 12 px nos controles, 16 px nos cartões, pílula nos filtros.
10. **Fundo em dois níveis:** a tela em Argila Clara e uma faixa de cabeçalho em Aroeira com as barras do item 2 no pé.

Limites: o **rabisco e o logo** são desenho humano, nunca IA. O **mascote quati** pode ser gerado com IA (Nano Banana no Gemini ou no Flow, decisão do Thomáz em 16/11/2026), com revisão humana e declarado como feito com IA. Microtexto acolhedor só em tela comum, nunca em erro ou dado sensível. O lúdico nunca reduz o contraste nem o tamanho do texto.

## Privacidade e imagem
- O produto lida com **fotos e dados de crianças**. A interface mostra o estado da autorização dos responsáveis em cada cartão e nunca exibe foto sem ela.
- Em **demonstração, material de venda e capturas de tela**, usar alunos fictícios com iniciais ou ilustração. Nunca fotos de crianças reais ou identificáveis.
- Marcar na interface quando uma imagem for gerada por IA.

## O que evitar
- Cores primárias de brinquedo, balões, estrelinhas e fonte de desenho animado. O comprador é a escola.
- Tela "limpa demais": só cartão branco, fio cinza e ícone de sistema. É o que o Stitch entregou no primeiro teste (16/11/2026).
- Cores fora da paleta e tokens do Material Design. No código gerado, **não** redefinir `on-surface`, `secondary`, `primary` nem criar `error`: usar só os nomes deste arquivo.
- **Qualquer foto de criança, inclusive gerada por IA.** O Stitch gerou retratos sintéticos de alunos no teste v0.3. Nada de `<img>` de pessoa na grade: só iniciais (demonstração) ou a foto real autorizada (produção).
- Texto de 12 px em selo ou legenda. O selo de estado usa 14 px.
- Letras em blocos coloridos e os quatro quadrados coloridos.
- Texto de apoio em Pedra Seca, Rio ou Mata sobre fundo claro.
- Estado indicado só por cor.
- Misturar com a Artesania.
- Qualquer texto, logotipo ou marca d'água gerados por IA dentro de imagem. Logo e nome entram depois, em arquivo.

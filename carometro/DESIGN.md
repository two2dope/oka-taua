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

Regras:
- **No máximo uma cor terrosa de acento por tela** (Ocre ou Barro), fora os estados.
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
- **Cartão de aluno:** foto redonda, nome em Fraunces, turma em DM Sans, estado da autorização (ícone mais texto). Sem foto: iniciais sobre Palha, nunca silhueta cinza.
- **Tabelas** com cabeçalho em rótulo caixa alta pequena, linhas separadas por fio fino, linha selecionada em Palha com texto Aroeira.
- **Barras de apoio:** três barras finas e curtas, de pontas arredondadas, em Mata, Barro e Rio, só no cabeçalho e nos estados vazios. Não competem com o conteúdo.
- **Foco por teclado visível** (anel de 2 px em Aroeira) e alvos de toque de pelo menos 44 px.

## Camada lúdica (o que a Quatiá acrescenta)
- **Rabisco à mão** em Aroeira ou Palha, uma linha só, nos estados vazios, nas telas de boas-vindas e no rodapé. Desenho humano, sem gerar com IA.
- **Mascote quati**: pequeno, nos estados vazios e nas mensagens de sucesso. Só quando existir o desenho oficial.
- **Cantos mais macios** que o Oka Tauá (12 e 16 px, contra 4 px), mantendo a paleta.
- Microtexto acolhedor, uma frase por tela, nunca em tela de erro ou de dado sensível.

## Privacidade e imagem
- O produto lida com **fotos e dados de crianças**. A interface mostra o estado da autorização dos responsáveis em cada cartão e nunca exibe foto sem ela.
- Em **demonstração, material de venda e capturas de tela**, usar alunos fictícios com iniciais ou ilustração. Nunca fotos de crianças reais ou identificáveis.
- Marcar na interface quando uma imagem for gerada por IA.

## O que evitar
- Cores primárias de brinquedo, balões, estrelinhas e fonte de desenho animado. O comprador é a escola.
- Letras em blocos coloridos e os quatro quadrados coloridos.
- Texto de apoio em Pedra Seca, Rio ou Mata sobre fundo claro.
- Estado indicado só por cor.
- Misturar com a Artesania.
- Qualquer texto, logotipo ou marca d'água gerados por IA dentro de imagem. Logo e nome entram depois, em arquivo.

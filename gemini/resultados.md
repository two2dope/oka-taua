# Resultado do teste: Estilo personalizado e Stitch

Versão 0.1, 15/11/2026. Avaliação feita por mim, olhando **uma imagem por prompt** (a cota do Gemini acabou, então não houve 3 gerações). Notas são minhas, de 0 a 2 nos 6 critérios de `roteiro-de-prompts.md` seção 4. **Corrija as que discordar**: gosto é seu. Como só há uma imagem por prompt, a pergunta central do teste (as versões parecem da mesma família?) **não foi medida**.

## Rodadas
| Rodada | Ferramenta | O que recebeu | Imagens |
|---|---|---|---|
| **a** | Gemini, Estilo personalizado salvo | Diretrizes, cores, fontes e referências | P1 a P7, de 1792 a 2752 px de lado |
| **b** | Stitch | `DESIGN.md` e diretrizes, **sem** referências | P1 a P6, de 896 a 1376 px |
| **c** | Stitch | `DESIGN.md`, diretrizes **e** referências | P1 a P6, de 896 a 1376 px |

P7 pedia um cartaz com logo e texto. No Gemini saiu imagem. No Stitch saiu **página HTML**.

## Notas (paleta, uma terrosa, sem texto, espaço livre, tom, evita; máx. 12)
| Prompt | a (Gemini) | b (Stitch) | c (Stitch + ref.) | MCP (Stitch, 1 geração) |
|---|---|---|---|---|
| P1 Fundo de post | 12 | 11 | 11 | 11 |
| P2 Mutirão | 10 | 9 | 6 | 9 |
| P3 Oka | 11 | 9 | 8 | 7 |
| P4 Garatuja | 9 | 8 | 9 | 9 |
| P5 Capa de apostila | 11 | 9 | 7 | 10 |
| P6 Quadro de vídeo | 9 | 9 | 7 | 11 |
| **Média P1 a P6** | **10,3** | **9,2** | **8,0** | **9,5** |

Pela régua do roteiro (9 a 12: usar; 6 a 8: ajustar; abaixo de 6: não pegou), a rodada **a** serve, a **b** fica no limite e a **c** precisa de ajuste.

## O que aprendi

### 1. Gemini (rodada a) foi o melhor e o mais próximo da marca
- **P1** é a imagem mais forte: aroeira e palha sobre papel, a metade esquerda livre para texto. Pode virar fundo de post sem retoque.
- **P2, P3 e P5** servem. P2 não mostra rostos, como pedido. P5 tem o terço superior livre para o título.
- **Cor:** em P2, P4 e P6 entram barro, palha e cinza ao mesmo tempo. A regra de **uma cor terrosa por peça** (`05`) não foi seguida em foto de tecido ou papel kraft. Em foto isso é aceitável, em peça gráfica não.
- **Resolução:** 1792 a 2752 px. Dá para post, vídeo e capa de tela. Para A4 a 300 dpi são necessários 2480 × 3508 px, então P5 **não serve direto para impressão** de apostila.

### 2. Referências pioraram o Stitch (c abaixo de b), com ressalva
- Em **c**, P2 virou foto de oficina cheia, P3 ficou toda bege e P6 ficou escura e desfocada. Pesaram mais que as diretrizes de "muito ar" e "calmo".
- **Hipótese, não confirmada:** as referências incluíam peças com logo e texto, e o modelo tentou imitar o conjunto em vez do estilo. Para testar: repetir c só com as fotos aprovadas da marca (as duas imagens Gemini já usadas), sem logo.
- Uma amostra por prompt não prova isso. Pode ser variação normal.

### 3. Texto dentro da imagem
- **c · P5** escreveu um rabisco legível que forma "Garatuja". Quebra a regra "sem texto", mas é um achado bonito. Não aprovar para uso: a palavra sai deformada.
- **a · P7** (pedido de cartaz com logo) refez o logo do zero. Ficou **próximo, não igual**: centralizado (o layout aprovado é à esquerda, `05` lote 2), três barras em palha, ocre e cinza em degradê (as aprovadas são Mata, Barro 70% e Rio 55%) e descritor mais largo. Confirma a regra do roteiro: **o logo entra depois, em arquivo**, nunca gerado pelo modelo.

### 4. Stitch com HTML (P7 b e c)
- Usou **Fraunces e DM Sans de verdade** e os hex exatos da marca. Foi o ponto mais fiel do teste.
- **c** acertou mais as regras: logo à esquerda, descritor em palha, gota ocre, linhas finas de borda a borda no rodapé, muito ar. **b** também, com um layout mais carregado.
- Os dois **inventaram texto de marca**: "Edição limitada MMXXVII" e "Mais de 70% da área preservada" (c); "Tiragem limitada", "Interior Paulista" e "Criação & Ofício" (b). Nada disso é afirmação da marca. Conferir sempre antes de publicar.
- O logo foi **reconstruído em HTML**, com 4 barras em c. Não é o arquivo oficial. Para peça final, trocar pelo SVG de `logo/`.

### 5. Automação via MCP
- Esta sessão tem as ferramentas do Stitch (criar projeto, criar sistema de design a partir de `DESIGN.md`, gerar tela a partir de texto, baixar HTML e imagem). O formato do `gemini/DESIGN.md` funcionou lá, o que sugere que o fluxo é viável por script.
- Limite: as imagens do Stitch saíram em **896 a 1376 px**, menores que as do Gemini. Para foto e fundo, Stitch serve rascunho. Para peça impressa, vale gerar no Gemini ou ampliar com ferramenta própria, e conferir.
- **Teste P1 por MCP (15/11/2026): funcionou de ponta a ponta.** Seis chamadas, sem abrir o navegador: criar projeto, enviar o `gemini/DESIGN.md` em base64, criar o sistema de design a partir dele, gerar a tela com o prompt P1 e baixar o arquivo.
  - Resultado: JPEG de **1024 × 1024 px**, aroeira e palha sobre papel, metade esquerda livre. Nota **11 de 12**, igual ao P1 das rodadas b e c. Fica abaixo do P1 do Gemini (2048 px, nota 12).
  - O Stitch **reescreveu o prompt** antes de gerar: acrescentou "high-end craft studio aesthetic" e citou os hex. Isso vem da conversão do `DESIGN.md` em sistema de design (o Stitch também reescreveu o texto de estilo).
  - O papel aparece como **folha com borda e margem**, não como fundo de borda a borda. Para post, precisa de corte.
  - A imagem baixada é grande em base64 (cerca de 1,2 milhão de caracteres) e estoura a leitura direta. Para automatizar, é preciso decodificar o arquivo salvo por script, como fiz.
  - Salvo em `gemini/teste/mcp_P1.jpg`, só local.
  - **Consistência (3 gerações do mesmo P1, mesmo sistema de design):** as três parecem da **mesma família**. Todas têm folha de papel artesanal com borda irregular, pigmentos em montes à direita, metade esquerda limpa, luz suave e nenhum texto. Notas: **11, 10 e 11** (a segunda mostra mesa de madeira ao redor e mais cinza). Diferenças: o fundo ao redor da folha (neutro, madeira, neutro), a quantidade de montes e a terceira traz bolas de argila.
  - O Stitch gerou **um prompt expandido diferente a cada vez** (ele reescreve o seu texto). A família se manteve porque o estilo vem do sistema de design, não do texto exato.
  - Comparativo lado a lado em `gemini/teste/mcp_P1_comparativo.jpg`, só local.
  - **P2 a P6 por MCP (uma geração cada, mesmo sistema de design).** Notas: P2 9, P3 7, P4 9, P5 10, P6 11. Média P1 a P6: **9,5**, entre o Gemini (10,3) e as rodadas b e c do Stitch (9,2 e 8,0). Tamanhos: 1376 × 768 (P2, P6) e 896 × 1200 (P3, P4, P5), os mesmos das rodadas b e c.
    - **Melhor:** P6 (quadro de colcha, centro desfocado e livre para título, 11) e P5 (capa, terço superior limpo, 10).
    - **Pior:** P3 (mesa de professor): cheia de objetos (tesouras, folhas, plantas) e bege dominante, sem a aroeira. Contraria "composição calma, muito ar" (7).
    - **P5, atenção:** os recortes formam uma figura que lembra uma **cruz** sobre um arco. Não foi pedido. Conferir antes de usar em capa de apostila escolar.
    - **P2:** mãos e mesa de madeira, sem rostos (cortados na altura dos ombros). Cumpre o pedido.
    - Entre prompts diferentes, as 6 imagens têm o mesmo ar (luz natural suave, paleta terrosa em tons baixos, papel e tecido). A consistência **dentro do mesmo prompt** só foi medida no P1.
  - **Conclusão:** para fundo de post, o Stitch por MCP segura a consistência. A limitação é o tamanho (1024 px) e a folha com margem, que exige corte.

## Decisões propostas
1. **Gemini para fundo e foto** (P1, P2, P3, P5). **Stitch para layout em HTML** (cartaz, capa de proposta, página de links).
2. **Logo, título e contatos sempre por cima, em arquivo.** Nunca aceitar logo gerado.
3. **Não usar referências com logo e texto** no estilo. Só fotos da marca.
4. **Texto de marca** em HTML do Stitch: revisar tudo, apagar "edição limitada" e números inventados.
5. Para impressão: checar tamanho em pixels contra o tamanho em mm do `11_cores-impressas.md` antes de aprovar.

## Primeira peça final (logo sobre imagem de IA)
`tools/compose_ia.py` aplicou o **logo oficial** e o título (Fraunces e DM Sans em curvas) sobre duas imagens:
- `kit/ia-post-pigmentos.png`, 1080 × 1080: P1 do Gemini (2048 px, reduzida) com logo, título "Imagem e marca, sob medida." e as três linhas de borda a borda.
- `kit/ia-quadro-video-colcha.png`, 1920 × 1080: P6 do Stitch por MCP, ampliada de 1376 para 1920 px (o fundo é desfocado, então a ampliação passa).
- Os textos são **exemplos**, não texto aprovado. Trocar no script antes de publicar.
- **Declarar IA** na legenda ("imagem feita com IA"), como manda a marca.
- Ajustes na composição: título menor para não tocar nos pigmentos, linhas mais para baixo, texto do vídeo subido para não cair sobre a dobra do tecido.

## Próximos passos
| Passo | Quem |
|---|---|
| Corrigir as notas com o seu olho | [Você] |
| Escolher quais imagens viram peça (sugiro a1, a2, a3, a5) | [Você] |
| Aplicar o logo e o título sobre a1 e a5 com os scripts de `tools/` | [Eu] |
| ~~Rodar P1 por MCP no Stitch e medir tamanho~~ Feito: 1024 px, nota 11 | [Eu] |
| ~~Rodar P1 três vezes por MCP e comparar a família~~ Feito: mesma família, notas 11, 10, 11 | [Eu] |
| ~~Testar P2 a P6 por MCP~~ Feito: média 9,5 | [Eu] |
| Repetir P3 e P5 por MCP (os extremos) para ver se o resultado varia | [Eu], se você quiser |
| Repetir c sem logo nas referências, quando houver cota | [Você] |

## Arquivos
As imagens ficam **só na sua máquina** (`gemini/teste/`, 46 MB, fora do git por tamanho). Este arquivo e o roteiro ficam versionados.

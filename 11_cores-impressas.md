# Cores impressas e aplicações

Versão 1, 14/11/2026. Complementa `08_sistema-de-marca.html`.

## Cores: RGB, hex e CMYK de partida

Os valores CMYK abaixo são **conversão matemática simples** a partir do hex. Servem de ponto de partida, **não de especificação final**. A conversão real depende do papel e do perfil da gráfica, e muda a cor (sobretudo Rio, Palha e Aroeira).

| Cor | Hex | CMYK (%) | RGB |
|---|---|---|---|
| Aroeira | `#734959` | 0 / 37 / 23 / 55 | 115, 73, 89 |
| Rio | `#7BA1A6` | 26 / 3 / 0 / 35 | 123, 161, 166 |
| Palha | `#D9BD8B` | 0 / 13 / 36 / 15 | 217, 189, 139 |
| Ocre | `#BF8E63` | 0 / 26 / 48 / 25 | 191, 142, 99 |
| Barro | `#A66151` | 0 / 42 / 51 / 35 | 166, 97, 81 |
| Argila Clara | `#F2F2F2` | 0 / 0 / 0 / 5 | 242, 242, 242 |
| Pedra Seca | `#A1978E` | 0 / 6 / 12 / 37 | 161, 151, 142 |
| Mata | `#838973` | 4 / 0 / 16 / 46 | 131, 137, 115 |

**Pantone:** não listei códigos. Escolher no leque físico (Solid Coated ou Uncoated, conforme o papel) a opção mais próxima de cada hex, de preferência com a gráfica. Pantone só compensa se a tiragem justificar tinta especial. Para cartão e papel timbrado em tiragem pequena, CMYK basta.

## Como pedir na gráfica
1. Enviar o PDF de `aplicacoes/` com sangria de 3 mm (já embutida). Os PDFs estão em RGB: pedir que a gráfica converta, ou converter no Acrobat/Affinity com o perfil que ela indicar (comum: FOGRA39 para papel couchê).
2. **Pedir prova impressa** (ou um cartão de teste) antes da tiragem. Conferir a Aroeira, que é a cor dominante: no CMYK tende a ficar mais fria ou mais escura que na tela.
3. Fundo chapado em Aroeira cobre grande área: pedir laminação fosca ou verniz, e conferir se não marca dedo.
4. Papel sugerido: couchê fosco 300 g (cartão), offset 90 g (timbrado), ou papel off-white sem brilho para reforçar o tom artesanal. Papel texturizado muda a cor: provar.

## Peças em `aplicacoes/`
| Peça | Tamanho final | Observação |
|---|---|---|
| `cartao-frente` | 90 x 50 mm | Aroeira chapada, logo negativo com barras |
| `cartao-verso` | 90 x 50 mm | Argila Clara, texto em Aroeira, 3 linhas de borda a borda |
| `papel-timbrado` | A4 | Logo positivo no topo, contato e linhas no rodapé |
| `capa-proposta` | A4 | Aroeira chapada, campos de título, cliente e data |
| `capa-garatuja` | A4 | Garatuja positivo sobre Argila Clara, faixas Mata, Barro e Rio |

Cada peça tem SVG (editável, texto em curvas), PDF (RGB) e PNG (200 dpi, só conferência).

## Pendente antes de imprimir
- Contatos definidos em 14/11/2026: WhatsApp (19) 99607-0150 e e-mail okatauaestudio@gmail.com (o pedido veio com `.com.br`; Gmail é `.com`, usei `.com`, confirmar). O **site `okataua.com.br` segue como placeholder** até o domínio ser registrado. Para mudar, editar `CONTATO` em `tools/build_apps.py` e gerar de novo.
- Cargo no cartão ("Direção criativa") é sugestão. Confirmar.
- Texto da capa de proposta e da apostila é de exemplo. Para uso real, editar no Affinity/Inkscape/Illustrator a partir do SVG, ou parametrizar o script.
- Tamanho de texto do cartão: contato em 2,9 mm de corpo (cerca de 8 pt). Não reduzir.
- Prova impressa e escolha de papel.

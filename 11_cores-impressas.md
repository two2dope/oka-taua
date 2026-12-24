# Cores impressas e aplicações

Versão 1, 14/11/2026. Complementa `08_sistema-de-marca.html`.

## Cores: RGB, hex e CMYK de partida

Os valores CMYK abaixo são **conversão matemática simples** a partir do hex. Servem de ponto de partida, **não de especificação final**. A conversão real depende do papel e do perfil da gráfica, e muda a cor (sobretudo Rio, Palha e Aroeira).

| Cor | Hex | CMYK (%) | RGB |
|---|---|---|---|
| Preto | `#1E1F22` | 60 / 50 / 45 / 90 (fundo chapado, ver abaixo) | 30, 31, 34 |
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
2. **Pedir prova impressa** (ou um cartão de teste) antes da tiragem. Conferir o Preto do fundo e as quatro cores do símbolo, sobretudo o Rio, que tende a mudar no CMYK.
3. Fundo preto chapado cobre grande área: pedir **preto calçado** (as quatro tintas; a receita da tabela é só partida, vale a da gráfica), laminação fosca, e conferir se não marca dedo nem descasca no corte. **Texto pequeno preto** do verso e do timbrado: só tinta preta, K 100, sem as outras.
4. Papel sugerido: couchê fosco 300 g (cartão), offset 90 g (timbrado), ou papel off-white sem brilho para reforçar o tom artesanal. Papel texturizado muda a cor: provar.

## Peças em `aplicacoes/`
| Peça | Tamanho final | Observação |
|---|---|---|
| `cartao-frente` | 90 x 50 mm | Preto chapado, símbolo com 30 mm e logo escrito |
| `cartao-verso` | 90 x 50 mm | Papel sem tinta de fundo, texto preto, rasgos do símbolo saindo pela borda direita |
| `papel-timbrado` | A4 | Símbolo e logo no topo, contato e 3 linhas no rodapé |
| `capa-proposta` | A4 | Preto chapado, símbolo grande, título, cliente e data. Uso normal é em PDF, preenchida pelo script (ver `16`) |

Cada peça tem SVG (editável, texto em curvas), PDF (RGB) e PNG (200 dpi, só conferência).

## Pendente antes de imprimir
- Contatos definidos em 14/11/2026: WhatsApp (19) 99607-0150 e e-mail okatauaestudio@gmail.com (confirmado em 14/11/2026, Gmail é `.com`). O **site ficou fora das peças** até `okataua.com.br` ser registrado. Para incluir, preencher `site` em `CONTATO`, no `tools/build_apps.py`, e gerar de novo.
- Cargo no cartão: "Direção criativa", aprovado em 24/12/2026.
- Texto da capa em `aplicacoes/` é de exemplo. Para uso real, gerar pelo script, como explica `16`.
- Tamanho de texto do cartão: contato em 2,9 mm de corpo (cerca de 8 pt). Não reduzir.
- Prova impressa e escolha de papel.

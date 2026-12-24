> **Histórico.** A Artesania foi absorvida pelo Oka Tauá em 23/12/2026. Não usar como referência vigente. Ver `../docs/adr/0001-marca-unica-absorve-artesania.md`.

# Artesania: linha de marcenaria de Thomáz Firmo

Versão 0.3, 14/11/2026. Tagline e vetorização aprovadas. A Artesania usa o sistema **independente** `..\monograma\design.md` (brutalismo orgânico). Não mistura com o sistema do Oka Tauá (ver `05_memory-card-marca.md`).

## 1. O que é
Linha pessoal de marcenaria, assinada por Thomáz Firmo. Hoje é **hobby e portfólio**, sem venda regular.

Oferta definida em 14/11/2026:
- brinquedos infantis didático-pedagógicos em madeira
- decoração
- objetos e peças autorais

Fora do escopo: consultoria, que é do Oka Tauá. O `design.md` misturava as duas coisas na tagline e no resumo; corrigido em 14/11/2026 (seção 5).

## 2. Relação com Oka Tauá e Quatiá
Há sobreposição natural: brinquedo pedagógico é infância e educação, território da Quatiá. Regra proposta:

| Tipo de entrega | Marca |
|---|---|
| Objeto físico de madeira feito por Thomáz | **Artesania**, sistema do `design.md` |
| Material pedagógico impresso ou digital (apostila, jogo, sistema) | **Quatiá**, sistema Oka Tauá |
| Kit que une os dois | Cada parte leva a sua marca. Texto de ponte: "brinquedo feito na Artesania" na Quatiá, "material pedagógico da Quatiá" na Artesania. Nunca um visual híbrido |

Decisão em aberto: se os brinquedos forem vendidos a escolas, qual nome sai na nota fiscal e na proposta (Oka Tauá, com a Artesania como linha de produto, ou venda direta). Resolver com o contador quando houver a primeira venda.

## 3. Assinatura: monograma TF
Decidido: **o monograma TF é a marca**. "Artesania" entra como nome da linha, em texto.

- Arquivo: `..\monograma\tf-monograma-3000.png` (3000 x 3000, caligrafia branca com sombra teal sobre preto). Regra do `design.md`: nunca redesenhar, recolorir ou girar. Mínimo 152 px de largura e 100 px de respiro.
- **Limite prático:** o desenho tem traços finos. Em peça pequena (brinquedo, etiqueta, gravação a fogo ou a laser) 152 px, cerca de 40 mm, é grande demais. Precisa de uma versão **vetorial em uma cor** para laser, ferro de marcar e carimbo. Vetorizar por traçado fiel ao original não é redesenhar, mas exige sua aprovação. Pendente.
- Lockup textual proposto, tudo no sistema do `design.md`:
  - `ARTESANIA` em Space Grotesk 600, caixa alta, tracking 0,24 em, preto.
  - `por Thomáz Firmo` em Space Grotesk 400.
  - Tagline em Archivo Black quando for grande, ou Space Grotesk 600 caixa alta quando for pequena.
  - Ano em algarismos romanos (MMXXVI), metadado em JetBrains Mono, como pede o sistema.

## 4. Aplicações para o estágio atual (hobby e portfólio)
Mínimo necessário, por ordem de uso:
1. **Gravação na peça:** monograma vetorial em uma cor (a fogo, laser ou carimbo).
2. **Etiqueta de peça** (papel, cerca de 40 x 60 mm): monograma, `ARTESANIA`, nome da peça, madeira usada, número da peça e ano em romano, em mono.
3. **Selo para fotos e Instagram:** monograma em branco sobre foto, com moldura preta de 3 px e legenda mono, como no sistema.
4. **Cartão ou tag de embalagem:** preto e branco duro, uma cor de acento (teal ou umber, nunca as duas).
5. **Ficha de segurança do brinquedo** (ver seção 6).

Cartão, etiqueta e avatar geradas na v0.2 (seção 5b). Selo para fotos e Instagram na v0.4 (doc 13). Falta testar a gravação em madeira.

## 5. Tagline
A atual do `design.md`: "Artesania densa. Execução cabulosa. Consultoria intelectual criativa." Inclui consultoria, que não é da Artesania. Opções só de marcenaria, no tom do sistema (curto, declarativo, ponto final, sem exclamação):

| # | Tagline | Leitura |
|---|---|---|
| A | **Madeira densa. Feito à mão.** | Mantém "densa" do original e corta a consultoria. Mais fiel |
| B | **Cortado, lixado, montado. À mão.** | Mostra o processo, como o texto do Oka Tauá ("processo à mostra"). Funciona para brinquedo e para móvel |
| C | **Brinquedo é coisa séria. Madeira também.** | Puxa o lado infantil, mas é frase conhecida e prende a marca a brinquedo |

Retorno de 14/11/2026: gostou da B, mas "falta personalidade". Versões da B com mais voz, no tom do sistema ("Artesania densa. Execução cabulosa."):

| # | Tagline | Leitura |
|---|---|---|
| B1 | **Corta. Lixa. Monta. Aguenta.** | A B vira comando e ganha um fecho que promete durabilidade. Em Archivo Black, em quatro linhas, é bruta e direta. Descartada |
| B2 | **Serra, lixa, cola. Aguenta criança.** | Mais humor e liga ao brinquedo. Prende a marca ao universo infantil |
| B3 | **Cortado, lixado, montado. Sem atalho.** | Mantém a B original e acrescenta atitude |

**Aprovada em 14/11/2026: B3, "Cortado, lixado, montado. Sem atalho."** (B1 e B2 descartadas). Para trocar, editar `TAGLINE` em `tools/build_artesania.py`. Aplicada no `..\monograma\design.md` em 14/11/2026 (fora deste repositório, sem git).

## 5b. Peças geradas (v0.2) em `artesania/`
Sistema do `design.md`: preto e branco duro, cantos retos, teal como único acento por peça, Archivo Black e Space Grotesk.

| Peça | Tamanho | Observação |
|---|---|---|
| `art-cartao-frente` | 90 x 50 mm | Preto, monograma TF sem redesenho, `ARTESANIA`, `por Thomáz Firmo`, filete teal |
| `art-cartao-verso` | 90 x 50 mm | Branco, regra grossa, tagline B3 em Archivo Black, "SEM ATALHO." em teal, contato |
| `art-etiqueta` | 40 x 60 mm | Papel Paper `#EFE7DA`, furo, moldura preta, monograma vetorial em preto direto no papel (sem quadrado preto), campos PEÇA, MADEIRA e Nº para preencher à mão, ano MMXXVI impresso. Refeita e **aprovada em 14/11/2026**: campos com 5 mm de folga da moldura |
| `art-avatar.png` | 1080 px | Círculo com o monograma, para Instagram ou Google da Artesania |
| `monograma-tf-1200.png` | 1200 px | Cópia reduzida do original, usada nas peças |

SVG, PDF (RGB, com sangria de 3 mm) e PNG (300 dpi, conferência). O monograma entra como imagem embutida, não como vetor.

Limites:
- O PNG original tem uma faixa de preto puro na base e grão cinza no resto. Cortei a faixa e a borda lateral para o quadrado do monograma não aparecer no cartão. Em impressão com tinta preta chapada, uma leve diferença entre o quadrado e o fundo ainda pode aparecer. Prova impressa resolve.
- JetBrains Mono (metadado do sistema) não foi baixada. Os campos da etiqueta usam Space Grotesk.
- Contato do cartão usa o WhatsApp e o e-mail do estúdio. Confirmar se a Artesania usa os mesmos.
- Vetorização aprovada em 14/11/2026 (ver 5c).


## 5c. Monograma vetorial em uma cor
Aprovado em 14/11/2026. Arquivos em `artesania/`: `monograma-tf-1cor-preto.svg` e `monograma-tf-1cor-branco.svg` (20 curvas fechadas, 1800 x 1800).
- Traçado fiel, gerado por `tools/vectorize_monograma.py` (potrace sobre a caligrafia branca). Não redesenhei nada.
- Só a caligrafia branca virou forma. **A sombra teal fica de fora**, porque uma cor só não carrega os dois tons. Para gravação a laser, ferro de marcar ou carimbo, a ausência da sombra é o esperado.
- Preservou o aspecto de pincel seco (bordas irregulares). Se a gravação for em tamanho pequeno, testar em sobra de madeira: filetes muito finos podem não aguentar o ferro. Para laser, aguentam melhor.
- Para ferro de marcar, o fabricante pede o desenho em SVG ou DXF, em geral invertido (espelhado). Confirmar com ele.
- Tamanho mínimo sugerido para gravação: 25 mm de largura, a testar. O mínimo de 152 px do `design.md` vale para tela.

## 6. Cuidados com brinquedo (verificar antes de vender)
Brinquedo para criança tem exigência de segurança no Brasil. Não sou fonte oficial; conferir no Inmetro e com o contador:
- certificação do Inmetro e normas de segurança de brinquedos (família ABNT NBR NM 300);
- tintas e vernizes atóxicos, peças pequenas e faixa etária indicada;
- identificação do fabricante (CNPJ, nome) e aviso de faixa etária na peça ou embalagem.

Enquanto for hobby, sem venda, o risco é menor. Vender ou dar em escola muda isso.

CNAE a confirmar com o contador: classe 32.40-0 (brinquedos e jogos recreativos) e artefatos de madeira (grupo 16.2). Subclasses exatas não conferi.

## 7. Pendências
- Testar a gravação do vetor em sobra de madeira.
- Baixar JetBrains Mono (metadados), se quiser seguir o sistema à risca.
- Decidir a nota fiscal dos brinquedos (seção 2).
- Checar certificação de brinquedos antes da primeira venda.

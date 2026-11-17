# Handoff: Oka Tauá, sessão de 16 e 17/11/2026

Continua o `handoff_oka-taua_2026-11-15.md`. Aquele documento ainda fala em **Garatuja** e no estado de 15/11. Onde houver conflito, vale este. Dados estáveis do projeto (meta, linhas, pacotes, regras de marca) estão na memória do projeto e não se repetem aqui.

## 1. Snapshot
Objetivo desta sessão: trocar o nome da linha de educação e infância (Garatuja barrada no INPI), fechar o logo novo, preparar o design do carômetro e produzir o mascote. Restrição ativa: lançamento em **04/01/2027**, pedido da gráfica fechado até **07/12**, meta de R$ 3.500 líquidos contada a partir do lançamento. Estado agora: linha renomeada para **Quatiá**, logo v1.1 aprovado e com artes refeitas, `DESIGN.md` do carômetro na v0.4 (não retestada), mascote com ícone escolhido e monograma Q **parado** (o Thomáz monta à mão).

## 2. Trabalho Concluído
- **Busca no INPI:** Garatuja tem registro vigente na classe 16 (nº 935514805, Pingue-Pongue Edições e Brinquedos Pedagógicos LTDA). Quatiá sem registro em nenhuma classe e Oka Tauá livre, **por relato do Thomáz**. Os prints não foram vistos por mim (exceto o da classe 16).
- **Renomeação:** "Garatuja" virou "Quatiá" em `09`, `12`, `13`, `15`, `16`, `18`, `README`, `gemini/DESIGN.md`, `gemini/roteiro-de-prompts.md`, `01`, `02`, `05`, `14`. Revisão 2 registrada em `01` e `02`. Arquivos históricos (AR Board, `CHANGELOG` antigo, `gemini/resultados.md`, `logo/garatuja-*.svg`) ficam com o nome antigo de propósito.
- **Logo Quatiá v1.1 aprovado pelo Thomáz em 16/11:** q itálico em Fraunces, **semente no lugar do acento** (22% do corpo da letra, girada 9° à direita, posição 0,68 da largura do "a"). Arquivos: `logo/quatia-positivo.svg`, `quatia-negativo.svg`, `quatia-mono-aroeira.svg`, `quatia-mono-branco.svg`, gerados por `tools/build_logo.py`.
- **Teste de tamanho (17/11):** com descritor e barras, mínimo de 120 px (cerca de 32 mm); só a palavra e a semente, 60 px (16 mm). Regras em `05`.
- **Artes refeitas com o logo novo:** `kit/ig-post-03` (post da Quatiá), `kit/ig-destaque-quatia`, `aplicacoes/capa-quatia` (SVG, PDF, PNG). `tools/build_kit.py` e `tools/build_apps.py` usam a semente aprovada. Removidos `kit/ig-destaque-garatuja.*` e `aplicacoes/capa-garatuja.*`.
- **Calendário corrigido (`18`):** o post da Quatiá usa `ig-post-03` e o post "IA com direção humana" usa `ig-post-04` (estavam trocados).
- **`carometro/DESIGN.md` v0.4:** sistema de interface com camada lúdica em 10 itens, tintas, cores de texto com contraste medido, paleta travada, regras de privacidade de imagem. Testado três vezes no Stitch (v0.1, v0.2, v0.3).
- **Mascote:** `gemini/mascote-quati.md` (seções 1 a 15) com prompts, régua e avaliação de cinco rodadas. Ícone escolhido: `Simplified_coati_head_design_0d5a840a` (nota 11 de 12). Recorte rascunho em `kit/mascote-icone-rascunho.png`.

## 3. Decisões Tomadas
- Decisão: linha de educação e infância chama **Quatiá** (grafia com Q e acento). Motivo: Garatuja conflita na classe 16 com a de material pedagógico impresso; Quatiá é tupi (riscar, desenhar), casa com o mascote quati, que dispersa sementes.
- Decisão: **logo nunca gerado por IA; mascote quati pode ser gerado com IA** (Nano Banana no Gemini ou no Flow), com revisão humana e legenda "feito com IA". Motivo: escolha do Thomáz em 16/11. Registrado em `05`, `01`, `14`, `carometro/DESIGN.md` e na memória.
- Decisão: acento do "á" vira **semente** (não broto). Motivo: mais simples, ritmo da gota do logo Oka Tauá, mais firme em tamanho pequeno.
- Decisão: o carômetro usa o sistema Oka Tauá com camada lúdica da Quatiá, **sem fotos de crianças** em demonstração e sem dados pessoais no cartão. Motivo: o comprador é a escola e o produto lida com dados de crianças.
- Decisão: **monograma Q sem a cabeça do quati**; só a letra e um rabo anelado. Motivo: o Thomáz achou o protótipo com letra O e rabo listrado parecido com "doce de Natal" e preferiu o q do logo com o rabo no lugar da descendente.
- Decisão: o ícone de cabeça de frente não serve (vira urso); usar perfil ou três quartos. Motivo: avaliação das imagens.

## 4. Armadilhas
- Tentativa: gerar a tela do carômetro no Stitch por MCP e esperar o retorno. Resultado: `generate_screen_from_text` dá **timeout** e a tela aparece só 5 a 10 minutos depois (às vezes após um segundo pedido). Não repetir em seguida; consultar `list_screens` com intervalos.
- Tentativa: pedir ao Stitch regras só em prosa (camada lúdica). Resultado: ele entregou tela "limpa demais". Só obedeceu quando as regras viraram itens concretos e numerados, e mesmo assim redefiniu tokens do Material, usou cinza como texto e **gerou retratos sintéticos de crianças** apesar do aviso. Não confiar no HTML do Stitch como código final.
- Tentativa: pedir fundo "transparente" ao modelo de imagem. Resultado: o xadrez de transparência veio desenhado. Pedir fundo liso `#F2F2F2` e recortar depois.
- Tentativa: ícone de cabeça de frente. Resultado: lê como urso, texugo ou raposa. Usar perfil ou três quartos, com o focinho longo e o rabo anelado.
- Tentativa: monograma Q gerado por IA com o círculo inteiro anelado. Resultado: 20 a 30 faixas, cauda emaranhada, nota 8. Tentativa: O + rabo em traço com listras regulares. Resultado: "doce de Natal". Não repetir.
- Restrição conhecida: **MuPDF (PyMuPDF) ignora `clip-path` aplicado direto em `<path>`** e nem sempre aplica `clipPath` com `rect`. Para cortar a descendente de uma letra, cobrir com um retângulo na cor do fundo. Também ignora `stroke-dasharray`: gerar os anéis como segmentos.
- Restrição conhecida: o PNG do Stitch (`download_file`) vem em base64 e estoura a leitura. Ler o arquivo salvo em `tool-results` com Python.
- Restrição conhecida: Python do sistema não tem `fontTools`, `pymupdf` nem `scipy`. Há um venv com fontTools, pymupdf e Pillow no scratchpad de uma sessão anterior (`C:\Users\THOMZ~1\AppData\Local\Temp\claude\445a020751789282\97d60651-d16a-44d6-a21d-43772c9c3255\scratchpad`, pastas `venv` e `fonts_dl`). **Pode ser apagado**; recriar com `pip install fonttools pymupdf pillow` e baixar Fraunces e DM Sans (OFL).
- Restrição conhecida: heredocs longos com acento e caminhos com "Thomáz" quebraram em alguns comandos. Usar arquivo de script e caminhos relativos ao repositório.
- Restrição conhecida: botões de resposta do app cortam rótulos acima de 3 ou 4 palavras.
- Restrição conhecida: Pedra Seca, Rio, Mata e Ocre não passam como cor de texto sobre fundo claro (contraste abaixo de 4,5:1). Texto de apoio `#886472`, aviso `#7C493D`.

## 5. Acordos de Trabalho
- O Thomáz aprova cada entrega antes de seguir ("Aprovo", "Antes, ajustes") e **corrige as notas** que eu dou às imagens: o gosto é dele.
- Prefere respostas curtas em português; documentos e código em português normal; commits com `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`.
- Quer **ver a imagem** em cada rodada (envio com `SendUserFile`) e prefere comparar versões lado a lado.
- Quando uma ideia dele pede mudar a abordagem (Q sem cabeça, q do logo), faz o protótipo antes de discutir.
- Para tarefas de mascote e monograma, ele itera no Flow com um agente chamado **Mascote** (texto da seção 1 de `gemini/mascote-quati.md` e a folha do personagem como imagem). Relatou que ligar ou desligar o agente mudou pouco: a imagem de referência pesa mais.
- Hoje ele monta o monograma Q à mão e traz de volta.

## 6. Arquivos Alterados
- `tools/build_logo.py`: ~221 linhas, alterado do bloco "Quatiá v1.1" (~linhas 165 a 215) [Não verificado o intervalo exato]. Função `semente` (rotação 9°), `quatia(variant, negative)`, `quatia_mono(c)`; gera `logo/quatia-*.svg` (4 arquivos).
- `tools/build_kit.py`: ~177 linhas, alterado em `semente_on_last` (~linhas 56 a 65) e `cover()` (~linhas 102 a 115) [Não verificado]. Semente aprovada no kit, e rótulo e linhas descidos 70 px na capa de destaque com semente.
- `tools/build_apps.py`: alterado para usar `logo/quatia-positivo.svg` na capa (~linhas 76 a 130) [Não verificado]; saída `capa-quatia`.
- `logo/quatia-positivo.svg`, `quatia-negativo.svg`, `quatia-mono-aroeira.svg`, `quatia-mono-branco.svg`: arquivos novos, 360 × 170, textos em curvas.
- `kit/ig-post-03.{svg,png}`, `kit/ig-destaque-quatia.{svg,png}`, `aplicacoes/capa-quatia.{svg,png,pdf}`: arquivos novos (substituem os da Garatuja).
- `kit/mascote-icone-rascunho.png`: arquivo novo, 839 × 839, recorte do ícone `0d5a840a` com fundo transparente. Rascunho, não é vetor.
- `carometro/DESIGN.md`: arquivo inteiro, 168 linhas, v0.4.
- `gemini/mascote-quati.md`: arquivo novo, ~330 linhas, 15 seções (prompts, avaliações, agente do Flow, Q do logo com rabo).
- `quatia/mascote/*.jpg`: 32 imagens do Thomáz (1376 × 768 ou 1024 × 1024), versionadas.
- `01_estrategia-de-marca.md`, `02_naming.md`, `05_memory-card-marca.md`: seções novas de revisão 2 e de logo v1.1 e tamanho mínimo, ao final de `02` e `05` e no início de `01` [Não verificado o intervalo].
- `09`, `11`, `12`, `13`, `14`, `15`, `16`, `18`, `README.md`, `gemini/DESIGN.md`, `gemini/roteiro-de-prompts.md`: troca de nome e ajustes pontuais (poucas linhas cada). `18` linhas ~15 a 17: arte de cada post.
- `CHANGELOG.md`: entradas v1.13 a v1.31 (~145 linhas no total).
- **Não são meus, estão no repositório:** `carometro/stitch_quati_teste_car_metro_v0.2.zip` (versionado, 7 KB, vindo do Stitch), `quatia/mascote/download.zip` (não versionado, 2,4 MB, **não aberto**), `.gitignore` com `propostas/` acrescentado por outra sessão (modificado, não commitado).
- **Só locais, fora do git:** `gemini/teste/` (protótipos: `q_prototipo_tipografico.png`, `q_vetorial_*.svg`, `q_logo_rabo_*.svg`, `quatia-*.png`, comparativos).
- Memória (fora do repositório): `C:\Users\Thomáz\.claude\projects\C--Users-Thom-z-Projetos-02-design-marcas-virtual\memory\` com `project-oka-taua.md` e `feedback-marca-regras-de-producao.md` (atualizados nesta sessão).

## 7. Trabalho em Aberto
- Contato com o contador (CNAEs, enquadramento, nome fantasia): não feito, é do Thomáz. Roteiro em `17`. Bloqueia piso de preço e peças.
- Aplicar as respostas do contador ao catálogo (`15` seção 1b) e regerar as peças se o nome fantasia mudar: não iniciado, depende do item acima.
- Análise dos materiais do Thomáz (apostila, vídeo, piloto, tour 360°) e portfólio de uma página: não iniciado, depende de ele trazer os materiais.
- Registro de `okataua.com.br`, checagem de `@okataua`, `@artesania.tf`, `@quatia` e `quatia.com.br` (e variações Coatiá, Koatiá, Quatiara): não feito.
- Etimologia de *kûatiá* em dicionário tupi (Navarro): não verificada.
- Prints da busca no INPI (Quatiá, Oka Tauá, Garatuja) guardados com data: pendente, é do Thomáz.
- Pedido de orçamento e prova na gráfica, fechamento até 07/12: não iniciado, é do Thomáz. A `capa-quatia` já está refeita com o logo novo.
- **Monograma Q do mascote:** parado. Ideias registradas em `gemini/mascote-quati.md` seções 11 a 15 (q itálico do logo com o rabo no lugar da descendente, anéis irregulares). O Thomáz está montando à mão e trará a versão dele.
- **Avatar quadrado da Quatiá** (como o "oka" com a gota do Oka Tauá): não iniciado, depende do monograma Q.
- **Mascote em vetor:** ícone `0d5a840a` escolhido (nota 11) mas ainda raster; refazer em poucas formas, versão para fundo escuro (anéis somem em Aroeira, usar círculo Palha). Poses de corpo inteiro com a folha como referência: não finalizadas.
- **Carômetro:** `DESIGN.md` v0.4 não retestado no Stitch. Nome do produto: "a definir". A produção do carômetro está em outra sessão (VS Code), que deve ler `carometro/DESIGN.md` do repositório. Escopo do carômetro (pilot D ou produto separado): em aberto desde 15/11.
- Posts 7 (carrossel de 4 telas, 13/01) e 9 (18/01): sem arte.
- Post 5 (08/01): falta autorização escrita e foto de caso local.
- Revisar `gemini/resultados.md`: as notas das imagens de teste de 15/11 seguem como minhas, sem revisão do Thomáz.
- Busca de "quati" e "Q com animal" no INPI e consulta a advogado de PI antes de registrar o mascote ou monograma como figura: não feita.
- Skills `pedagogico:quatia-material` e `negocio:oka-comercial` aparecem na lista de skills disponíveis: [Não verificado] se foram criadas nesta sessão ou em outra; não foram usadas aqui.

## 8. Solicitação para Novo Chat
Cole como primeira mensagem:

> Contexto: continuo o projeto Oka Tauá (repositório `02_design-marcas\virtual`, branch main, último commit `6ce9230`). Leia `handoff/handoff_oka-taua_2026-11-17.md` e `14_checklist-lancamento.md`; a memória do projeto já está carregada. A linha de educação e infância agora se chama **Quatiá** (antes Garatuja, barrada no INPI). O logo Quatiá v1.1 está aprovado, com semente no lugar do acento, e as artes foram refeitas. O `carometro/DESIGN.md` está na v0.4, sem reteste. O mascote quati pode ser gerado com IA; o logo nunca. O monograma Q está parado porque eu estou montando à mão e vou trazer. As respostas do contador e a análise dos meus materiais ainda não aconteceram. Aguarde instruções.

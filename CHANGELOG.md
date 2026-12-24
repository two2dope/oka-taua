# Changelog

Formato livre, mais recente em cima. Datas em 2026.

## [v2.0-rascunho] 2026-12-23: marca única do maker criativo
- Novo escopo decidido com o Thomáz: marcenaria, 3D, design, artes, foto, vídeo e marketing em uma marca só. Educação fora, Artesania absorvida. Frase: "Uma ideia, várias linguagens, um projeto só seu."
- Novos: `CONTEXT.md` (glossário) e `docs/adr/0001-marca-unica-absorve-artesania.md`. Revisão 3 em `01`.
- Reescritos: `09`, `14`, `15`, `16`, `17`, `18`, `19`. Atualizados: `05` e `README`.
- `12` e `13` foram para `historico/`.
- Anúncio passa de 04/01 para 01/02/2027. Meta cheia em março.
- Corrigido: as notas diziam que o CNPJ não é MEI. O contador trata como MEI.
- Artes refeitas: posts 1 e 2, destaques, extras e quadro de vídeo. Novas: destaque "Projetos", carrossel `ig-post-07-1` a `4` e `ig-post-09`. Logo escrito não mudou.
- **24/12:** símbolo construído (O, K e A no círculo) e palavra "oka" aprovados, em `logo/oka-simbolo-*` e `logo/oka-palavra-*`. Kit refeito em preto, com avatar, capa do Google, destaques, posts 1, 2, 7 e 9 e extras. O logo escrito v1 não mudou. O kit em aroeira ficou em `historico/kit-aroeira/`. Papelaria refeita: cartão, timbrado e capa de proposta. `tools/build_apps.py` passa a preencher a capa por cliente. Site saiu das peças até o domínio ser registrado.
- Reservas de bancada e laboratório com foto e G-code reais (`kit/fonte/`, sem dados de local): `ig-post-extra-oka`, `-bancada`, `-laboratorio` e `quadro-video-bancada`.
- Nome inteiro construído (N2) em `logo/oka-taua-construido-*`. O anúncio `ig-post-01` troca "oka" por "oka tauá". Estudo em `kit/estudo-objeto/_nome-inteiro.png`.
- Busca inicial no INPI em `docs/busca-inpi-2026-12-24.md`: "Oka Tauá" sem processo; "Oka" e "Tauá" sozinhos têm registros de terceiros.
- Artes da Quatiá foram para `quatia/artes/`. O antigo `ig-post-04` virou `ig-post-extra-ia`.
- `tools/build_previa.py` gera a prévia `10`. `gemini/DESIGN.md` e `diretrizes.txt` no novo escopo.

## [v1.31] 2026-11-17: logo Quatiá em uma cor e tamanho mínimo
- `tools/build_logo.py` gera `logo/quatia-mono-aroeira.svg` e `logo/quatia-mono-branco.svg`. Teste em 360, 180, 120, 90 e 60 px de largura: legível com descritor até 120 px (32 mm), só a palavra até 60 px (16 mm). Regras em `05`.

## [v1.30] 2026-11-16: q do logo com rabo no lugar da descendente
- O protótipo com O + traço listrado parecia doce de Natal. Thomáz escolheu o q itálico do logo com o rabo de quati no lugar da descendente (anéis irregulares, mesma cor da letra). Protótipo em `gemini/teste/q_logo_rabo_*.svg`. Seção 15 de `gemini/mascote-quati.md`.

## [v1.29] 2026-11-16: Q sem cabeça, rabo em primeiro plano
- Decisão do Thomáz: sem a cabeça do quati no monograma; só a letra em tipografia sólida e o rabo em primeiro plano como cauda. Protótipo vetorial (letra Fraunces + rabo em traço com anéis e folga) em `gemini/teste/q_vetorial_*.svg`. Ajustes pendentes em `gemini/mascote-quati.md` seção 14.

## [v1.28] 2026-11-16: monograma Q em tipografia sólida
- 6 imagens do Q em `quatia/mascote/` (nota 8: lêem como Q, mas anéis demais e cauda emaranhada). Proposta do Thomáz (rabo recortado como cauda + letra em tipografia): protótipo com a letra O da Fraunces, cabeça e rabo recortados, funciona. Detalhes e correções em `gemini/mascote-quati.md` seção 13.

## [v1.27] 2026-11-16: agente do Flow para o monograma Q
- `gemini/mascote-quati.md` seção 12: registro de como o Thomáz usa o agente "Mascote" no Flow, conflito do texto atual com o Q e agente "Monograma Q" com teste A/B.

## [v1.26] 2026-11-16: monograma Q com o rabo do quati
- `gemini/mascote-quati.md` seção 11: ideia do Thomáz (rabo anelado forma o círculo do Q, a ponta vira a cauda da letra, cabeça em perspectiva dentro). Prompt C3, quatro variações, régua e riscos (ler como C, anéis somem em fundo escuro, registro de figura). Coexiste com o quati de corpo inteiro.

## [v1.25] 2026-11-16: rodada C2-e do mascote
- 12 imagens novas em `quatia/mascote/`. Escolhida `Simplified_coati_head_design_0d5a840a` (11 de 12): forma fechada, rabo menor, legível a 32 px. Recorte rascunho atualizado em `kit/mascote-icone-rascunho.png`. Avaliação em `gemini/mascote-quati.md` seção 10.

## [v1.24] 2026-11-16: avaliação do ícone do mascote
- 4 imagens novas em `quatia/mascote/`. Melhor: `...48d0aad0` (10). Problemas: 4 a 7 anéis (pedi 3), rabo maior que a cabeça, anéis escuros somem em fundo Aroeira. Recorte rascunho em `kit/mascote-icone-rascunho.png`. Prompt C2-e em `gemini/mascote-quati.md` seção 9. `download.zip` da pasta não foi aberto nem versionado.

## [v1.23] 2026-11-16: prompt do ícone do mascote
- `gemini/mascote-quati.md` seção 8: prompt C2 (cabeça de perfil com um pedaço do rabo anelado, escolha do Thomáz), 3 variações, régua com teste a 64 px e passos de tratamento.

## [v1.22] 2026-11-16: logo Quatiá v1.1 aprovado e artes refeitas
- Thomáz aprovou o logo (semente a 22%, 9° à direita, 0,68 da largura do "a"). `tools/build_kit.py` usa os mesmos valores. Refeitos: `kit/ig-post-03` (post da Quatiá), `kit/ig-destaque-quatia` (rótulo e linhas descidos para não cruzar o rabo do "q") e `aplicacoes/capa-quatia`. Removidos `kit/ig-destaque-garatuja.*` e `aplicacoes/capa-garatuja.*`.
- Corrigido o `18_calendario-posts.md`: o post da Quatiá usa `ig-post-03` e o post "IA com direção humana" usa `ig-post-04` (estavam trocados).

## [v1.21] 2026-11-16: semente deslocada para a direita
- Logo Quatiá: semente movida um pouco para a direita do "a" (posição 0,68 da largura da letra, antes 0,60). Tamanho e inclinação mantidos. **Aguardando aprovação final.**

## [v1.20] 2026-11-16: logo Quatiá v1.1 com semente
- Thomáz escolheu a semente no lugar do acento, menor (0,22 do corpo, antes 0,28) e girada 9 graus à direita. `logo/quatia-positivo.svg` e `logo/quatia-negativo.svg` são a versão oficial. **Aguardando aprovação final.**

## [v1.19] 2026-11-16: acento do logo vira broto ou semente; primeira rodada do mascote
- Thomáz aprovou o logo Quatiá com ressalva: acento mais próximo de broto ou semente. `tools/build_logo.py` gera `logo/quatia-broto-*.svg` e `logo/quatia-semente-*.svg` (positivo e negativo; Mata no positivo, Palha no negativo). Os `quatia-positivo/negativo.svg` com acento ficam até a escolha.
- Mascote: 10 imagens em `quatia/mascote/`; avaliação em `gemini/mascote-quati.md` seção 7. Corpo inteiro serve; cabeça de frente vira urso.

## [v1.18] 2026-11-16: logo Quatiá v1.1 e prompts do mascote
- `logo/quatia-positivo.svg` e `logo/quatia-negativo.svg`: gerados por `tools/build_logo.py` (Fraunces itálico em curvas, mesmo layout aprovado da Garatuja, descritor "material pedagógico", "por oka tauá"). Logo v1.1, motivo: troca de nome por anterioridade no INPI. **Aguardando aprovação.** Os `garatuja-*.svg` ficam como histórico.
- `gemini/mascote-quati.md`: folha do personagem, 5 poses e ícone, régua de nota, problemas esperados e cuidados de autoria.

## [v1.17] 2026-11-16: teste v0.3 do carômetro, regras v0.4 e mascote
- Stitch v0.3 (projeto "Quatiá · teste carômetro v0.3"): barras com os hex certos, cartão sem nascimento nem responsável, texto de apoio e aviso aplicados. **Falhas:** retratos sintéticos de crianças em 7 de 12 cartões (HTML guardado), selo em 12 px, texto Mata sobre Mata clara (2,8:1), filtro ativo branco sobre Rio (2,8:1), tokens do Material redefinidos. O retry pediu 8 cartões só com iniciais; o HTML guardado ainda mostra 12 com fotos.
- `carometro/DESIGN.md` v0.4: regras de texto sobre tinta, filtro ativo em Aroeira, proibição de foto de criança (inclusive IA), mínimo de 14 px no selo.
- Decisão do Thomáz: o **mascote quati** pode ser gerado com IA (Nano Banana no Gemini ou Flow), com revisão e legenda. Logo continua só em arquivo. Registrado em `05`, `01`, `14`, `carometro/DESIGN.md` e na memória.

## [v1.16] 2026-11-16: reteste do carômetro (v0.2) e v0.3
- Stitch com a v0.2 (projeto "Quatiá · teste carômetro v0.2"): a tela passou a ter nome em itálico, três barras, sublinhado rabiscado, cartões de resumo em tintas, avatares em rodízio, cartão com canto em arco, pílulas e frase em itálico. A geração leva mais de 5 minutos e o MCP dá timeout; a tela aparece depois.
- Falhas do teste: texto em Pedra Seca (2,2 a 2,9:1) e em Barro sobre tinta (3,6:1), texto de 12 px, terceira barra em teal escuro no lugar de Rio, e dados pessoais (nascimento, responsável) no cartão.
- `carometro/DESIGN.md` v0.3: cores `text-support` (#886472) e `text-barro` (#7C493D) com contraste medido, mínimo de 14 px, hex exatos das barras, cartão só com nome, turma e estado. Não retestado.

## [v1.15] 2026-11-16: carômetro v0.2 após teste no Stitch
- Teste da tela "5º ano B" no Stitch: leitura boa, mas **sóbria demais**. A saída não tinha SVG, itálico, barras nem rabisco, e o Stitch inventou cores fora da paleta (vermelho #ba1a1a, verdes) e usou tokens do Material.
- `carometro/DESIGN.md`: camada lúdica reescrita em 10 itens concretos (mínimo de quatro por tela), cinco tintas com contraste medido (5,6 a 6,0:1), paleta travada e proibição de tela "limpa demais". Não retestado.

## [v1.14] 2026-11-16: DESIGN.md do carômetro
- `carometro/DESIGN.md`: sistema de interface do carômetro (linha Quatiá), derivado de `gemini/DESIGN.md`. Contrastes medidos (WCAG), estados com ícone e texto, camada lúdica, regras de privacidade de imagem. Nome do produto e logo Quatiá v1.1 ainda por definir.

## [v1.13] 2026-11-16: Garatuja vira Quatiá
- INPI: Garatuja tem registro vigente na classe 16. Linha renomeada para **Quatiá**. Texto trocado em `09`, `12`, `13`, `15`, `16`, `18`, `gemini/DESIGN.md`, `gemini/roteiro-de-prompts.md`, `README` e `05`. Revisões 2 em `01` e `02`. Logos, artes e scripts de build seguem com o nome antigo até o logo v1.1.

## [v1.12] 2026-11-15: logo sobre imagem de IA
- `tools/compose_ia.py` e duas peças em `kit/` (`ia-post-pigmentos.png`, `ia-quadro-video-colcha.png`). Textos de exemplo.

## [v1.11-teste] 2026-11-15: resultado do teste
- `gemini/resultados.md`: notas das rodadas a (Gemini), b e c (Stitch). Gemini melhor (10,3 contra 9,2 e 8,0). Imagens de teste fora do git. Lições no `05`.

## [v1.10-teste] 2026-11-15: Gemini
- `gemini/`: `DESIGN.md` Oka Tauá, `diretrizes.txt` e `roteiro-de-prompts.md` (7 prompts, nota 0 a 2 por critério) para testar o Estilo personalizado com Nano Banana. Sem resultado ainda.

## [v1.9-rascunho] 2026-11-15: abordagem
- `19_roteiro-abordagem.md`: mensagens por segmento, 3 toques de acompanhamento, objeções, registro e plano dos 5 primeiros dias.

## [v1.8-rascunho] 2026-11-15: calendário
- `18_calendario-posts.md`: 9 posts de 28/12/2026 a 18/01/2027, legendas finais, 4 reservas. Post 8 troca 360° por vídeo personalizado.

## [v1.7-rascunho] 2026-11-15: contador
- `17_roteiro-contador.md`: perguntas sobre nome fantasia, CNAEs, Anexo III ou V, Fator R, nota fiscal, Artesania, infoproduto e efeito do CNPJ em benefício.

## [v1.6-rascunho] 2026-11-15: proposta
- `16_modelo-de-proposta.md`: modelo de proposta comercial com blocos A, B, C, D e foto/360°, usando `aplicacoes/capa-proposta`. Cláusulas a revisar com quem entenda de contrato.

## [v1.5-rascunho] 2026-11-14: catálogo
- `15_catalogo-de-pacotes.md`: 4 pacotes e entrada fotográfica, piso por hora (hipótese de R$ 70), cenários de venda, funil e regras comerciais. Preços a validar. v0.2: piso fixado em R$ 83 por hora (5 horas produtivas por dia, 50 horas por mês). v0.3: portfólio pronto em A, B, D e tour 360°; venda inicial A, B e D; carômetro como infoproduto em aberto.

## [v1.4] 2026-11-14: checklist de lançamento
- `14_checklist-lancamento.md`: plano até 04/01/2027 reordenado a partir da seção 8 do doc 01, com caminho crítico (contador), prazos de gráfica e riscos.

## [v1.2-rascunho] 2026-11-14: Artesania
- v0.4 (aprovada): selo para fotos (branco e preto), post 1 com a tagline, 5 capas de destaque e textos do Instagram (`13_kit-instagram-artesania.md`).
- v0.3.1: etiqueta refeita com o monograma vetorial em preto sobre o papel (sem fundo preto) e mais folga entre os campos e a moldura.
- v0.3: tagline B3 aprovada ("Cortado, lixado, montado. Sem atalho.") e monograma TF vetorizado em uma cor (`monograma-tf-1cor-preto.svg` e `-branco.svg`, `tools/vectorize_monograma.py`). Cartão regerado.
- v0.2: cartão (frente e verso), etiqueta de peça 40x60 e avatar em `artesania/`, com tagline provisória "Corta. Lixa. Monta. Aguenta.". `tools/build_artesania.py`. Fontes Archivo Black e Space Grotesk (OFL) baixadas de `google/fonts`, fora do repositório.
- `12_identidade-artesania.md`: escopo (brinquedos pedagógicos, decoração, peças autorais; hobby), regra de fronteira com Garatuja, monograma TF como marca, 3 opções de tagline só de marcenaria, cuidados com brinquedo. Sem peças geradas ainda.

## [v1.1.1] 2026-11-14: contatos reais
- Cartão, timbrado e capas com WhatsApp (19) 99607-0150 e e-mail okatauaestudio@gmail.com. Site segue placeholder. Docs 09 e 11 atualizados.

## [v1.1] 2026-11-14: aplicações impressas
### Adicionado
- `aplicacoes/`: cartão (frente e verso), papel timbrado A4, capa de proposta A4, capa de apostila Garatuja A4. SVG, PDF em RGB com sangria de 3 mm, PNG de conferência.
- `11_cores-impressas.md`: CMYK de partida (conversão simples, a validar com a gráfica), orientação de impressão, pendências.
- `tools/build_apps.py`.
### Corrigido durante a geração
- Última linha do verso do cartão encostava nas faixas: texto subiu.
- Logos começavam recuados em relação ao texto: alinhados pela margem esquerda do conteúdo.
### Pendente
- Contatos provisórios (WhatsApp e e-mail), prova impressa, papel.

## [v1.0] 2026-11-13: logo v1 e kit
### Adicionado
- Logo v1 em 9 SVGs com texto em curvas (`logo/`): positivo, negativo com linhas e com barras, mono aroeira, mono branco, avatar, Garatuja positivo e negativo.
- Folha do sistema de marca (`08_sistema-de-marca.html`).
- Kit Google/Instagram: avatar, logo e capa Google, 5 destaques, 4 posts de lançamento, 2 posts extras com foto (`kit/`).
- Textos do kit, calendário de 9 posts, ficha Google (`09_kit-textos-google-instagram.md`).
- Scripts reproduzíveis (`tools/`).
- Imagens Gemini de blocos e de taipa nos destaques Mutirão e Tauá e nos posts extras, com faixa sólida de aroeira atrás do texto.
### Decidido
- Linha Artesania (só marcenaria), sistema independente.
- "Mutirão" mantido como nome do 3º pilar, com origem tupi citada nos textos.
- Fotos de IA assumidas e sinalizadas nas legendas.
### Corrigido
- Descritor da Garatuja colidia com as hastes de "g" e "j": descritor e barras movidos para baixo.
- Rótulos em palha ilegíveis sobre a foto: troca da tinta geral por faixa sólida.
- Botão de exportar do AR Board falhava em iframe (`confirm`/`alert` bloqueados): diálogo próprio com fallback de cópia.

## [v0.4] 2026-11-13: lotes 2 a 4 do AR Board
- Convergência do lockup: wordmark Fraunces 500 alinhado à esquerda, "estúdio criativo", gota ocre, barras Mata/Barro/Rio, versão negativa em aroeira com 3 linhas de borda a borda. Critérios em `05_memory-card-marca.md`.

## [v0.3] 2026-11-13: direção visual
- Moodboards A/B/C. Escolhida B (Mutirão) com conceito de logo 1. Conceitos 2 e 3 descartados. Lote 1 do AR Board.

## [v0.2] 2026-11-13: naming
- Rodadas de nome. Hierarquia: Oka Tauá (marca-mãe), Garatuja, Artesania, Rá. Domínios okataua.com.br e okataua.com livres em 13/11.

## [v0.1] 2026-11-13: estratégia
- Diagnóstico da Virtual Panorâmicas, nova proposta de valor, pilares, plano de 8 semanas até 04/01/2027, riscos.

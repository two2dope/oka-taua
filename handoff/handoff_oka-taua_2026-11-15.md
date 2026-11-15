# Handoff: Oka Tauá, sessão de 13 a 15/11/2026

## 1. Snapshot
Objetivo: lançar o estúdio Oka Tauá (ex-Virtual Panorâmicas) e chegar a R$ 3.500 líquidos por mês a partir de 04/01/2027. Restrições: Thomáz atua 3 a 4 dias por semana, sozinho, sem emprego; dezembro tem fila de gráfica e contador (pedido de impressão até 07/12). Estado: identidade, aplicações, catálogo, proposta, roteiros e primeiras peças de IA prontos e commitados (último commit `b96e922`, branch `main`). Falta o retorno do contador, a análise dos materiais do Thomáz e a validação de preço com orçamentos locais.

## 2. Trabalho Concluído
- Catálogo de pacotes v0.3 (`15`): piso de R$ 83 por hora, base de 5 horas produtivas por dia (50 horas por mês). Pisos: A R$ 2.500, B R$ 1.000, C Essencial R$ 3.300, C Completa R$ 5.000, D R$ 3.300, foto/360° R$ 650.
- Modelo de proposta de 2 páginas (`16`), usando a capa de `aplicacoes/capa-proposta`.
- Roteiro de 19 perguntas para o contador (`17`), em cinco grupos por urgência.
- Calendário dos 9 primeiros posts do Oka Tauá (`18`), de 28/12/2026 a 18/01/2027, com legendas finais e 4 reservas.
- Roteiro de abordagem por canal (`19`): WhatsApp, e-mail, visita, 3 toques, objeções, registro e plano dos 5 primeiros dias.
- Kit de teste do Estilo personalizado do Gemini em `gemini/`: `DESIGN.md`, `diretrizes.txt`, roteiro de 7 prompts.
- Teste de imagem em 4 rodadas: Gemini (a), Stitch sem referências (b), Stitch com referências (c) e Stitch por MCP. Resultados e notas em `gemini/resultados.md`.
- Fluxo do Stitch por MCP funcionando de ponta a ponta: criar projeto, enviar `DESIGN.md` em base64, criar sistema de design, gerar tela, baixar e decodificar a imagem.
- Duas peças com o logo oficial sobre imagem de IA: `kit/ia-post-pigmentos.png` (1080 × 1080) e `kit/ia-quadro-video-colcha.png` (1920 × 1080), geradas por `tools/compose_ia.py`.
- Memória do projeto salva em `C:\Users\Thomáz\.claude\projects\C--Users-Thom-z-Projetos-02-design-marcas-virtual\memory\`.

## 3. Decisões Tomadas
- Decisão: meta de R$ 3.500 é **líquida**. Motivo: confirmado pelo Thomáz; o faturamento necessário é de R$ 3.720 (Anexo III) a R$ 4.150 (Anexo V).
- Decisão: piso de R$ 83 por hora. Motivo: o Thomáz tem de 4 a 6 horas produtivas por dia; R$ 83 fecha a meta com 5 horas, mesmo no Anexo V.
- Decisão: vender primeiro os pacotes A, B e D. Motivo: têm portfólio pronto (junto com o tour 360°) e atendem o público principal de `01`. Pacote C fica de apoio, sem portfólio.
- Decisão: o post 8 do calendário é sobre vídeo personalizado (B), não 360°. Motivo: o 360° não está entre os pacotes de venda inicial.
- Decisão: aquecimento de 2 posts em 28/12 e 30/12, anúncio fixado em 04/01. Motivo: o checklist da semana 7 pede aquecimento antes do anúncio.
- Decisão: logo, título e contatos entram sempre em arquivo sobre a imagem de IA. Motivo: o Gemini refez o logo centralizado e com barras erradas.
- Decisão: imagens de teste ficam fora do git (`gemini/teste/*`, 46 MB), e só `resultados.md` e os scripts são versionados. Motivo: tamanho do repositório (`.git` com 31 MB).
- Decisão: o Gemini serve para fundo e foto; o Stitch serve para layout em HTML. Motivo: média de notas 10,3 (Gemini) contra 9,5 (Stitch por MCP), com resolução maior no Gemini.

## 4. Armadilhas
- Tentativa: pedir ao modelo de imagem um cartaz com logo e texto. Resultado: falhou porque o logo saiu centralizado, com barras em degradê e cores erradas. Não repetir.
- Tentativa: enviar referências com logo e texto ao Stitch (rodada c). Resultado: média 8,0, abaixo da rodada sem referências (9,2). Causa provável não confirmada. Não repetir sem refazer o teste só com fotos da marca.
- Restrição conhecida: o Stitch gera imagens de 896 a 1376 px. Por quê importa: um A4 a 300 dpi exige 2480 × 3508 px, então P5 não serve direto para impressão.
- Restrição conhecida: `download_file` do Stitch devolve a imagem em base64 de cerca de 1,2 milhão de caracteres e estoura a leitura. Por quê importa: é preciso ler o arquivo salvo em `tool-results` e decodificar por script.
- Restrição conhecida: o Stitch reescreve o prompt a cada geração. Por quê importa: o texto exato enviado não chega ao modelo; a consistência vem do sistema de design.
- Restrição conhecida: o Stitch inventa texto de marca em HTML ("Edição limitada MMXXVII", "Tiragem limitada"). Por quê importa: revisar tudo antes de publicar.
- Tentativa: heredocs grandes no Bash. Resultado: truncam ou quebram. Usar a ferramenta Write ou script em arquivo.
- Restrição conhecida: `mattpocock-skills:handoff` não existe nesta instalação. Por quê importa: o handoff foi feito por `anthropic-skills:session-handoff`.
- Restrição conhecida: `memory_list()` não existe como ferramenta nesta sessão. Por quê importa: a memória é de arquivos em `.claude\projects\...\memory\`, que estava vazia.
- Restrição conhecida: CNAEs, alíquotas e regras de Inmetro nos documentos vêm de fontes secundárias. Por quê importa: o contador decide; nada disso é fonte oficial.

## 5. Acordos de Trabalho
- O Thomáz aprova cada entrega antes de seguir ("Aprovo", "aceito").
- Respostas de chat em português curto, sem enfeite; documentos e commits em português normal.
- Cada commit termina com `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`.
- A cada pedido, o Thomáz escolhe o próximo item do checklist; nada além do pedido é iniciado sem o go-ahead.
- Textos de exemplo (títulos de post, linha do vídeo) são sempre marcados como exemplos, não aprovados.

## 6. Arquivos Alterados
Repositório: `C:\Users\Thomáz\Projetos\02_design-marcas\virtual\`. Contagens de linha medidas ao final da sessão.
- `15_catalogo-de-pacotes.md`: arquivo inteiro, 108 linhas. v0.2 com piso de R$ 83 por hora; v0.3 com portfólio pronto em A, B, D e 360°, venda inicial A, B e D, carômetro em aberto na seção 5.
- `16_modelo-de-proposta.md`: arquivo novo, 102 linhas. Modelo de proposta com blocos por pacote, prazo, investimento, regras e aceite.
- `17_roteiro-contador.md`: arquivo novo, 64 linhas. 19 perguntas ao contador e tabela de decisões.
- `18_calendario-posts.md`: arquivo novo, 153 linhas. 9 posts com datas, legendas, reservas e lista do que falta produzir.
- `19_roteiro-abordagem.md`: arquivo novo, 146 linhas. Mensagens por segmento, acompanhamento, objeções, registro.
- `gemini/DESIGN.md`: arquivo novo, 97 linhas. Design system da marca para o Estilo personalizado e o Stitch.
- `gemini/diretrizes.txt`: arquivo novo, 11 linhas. Texto das diretrizes.
- `gemini/roteiro-de-prompts.md`: arquivo novo, 112 linhas. 7 prompts, critérios de nota e como preencher a tela.
- `gemini/resultados.md`: arquivo novo, 98 linhas. Notas das 4 rodadas, aprendizados, decisões e primeira peça final.
- `tools/compose_ia.py`: arquivo novo, 99 linhas. Aplica logo oficial e texto em curvas sobre imagens de IA.
- `tools/README.md`: seção nova "Imagens de IA com logo" antes de "Artesania" (cerca de 6 linhas) [Não verificado: intervalo exato].
- `05_memory-card-marca.md`: seção nova "Geração de imagem com IA" antes de "Histórico" (cerca de 6 linhas); arquivo com 111 linhas.
- `README.md`: linhas novas na tabela para `16`, `17`, `18`, `19` e `gemini/` (cerca de 5 linhas) [Não verificado: intervalo exato].
- `CHANGELOG.md`: entradas v1.6 a v1.12 acrescentadas (cerca de 21 linhas) [Não verificado: intervalo exato].
- `14_checklist-lancamento.md`: 4 itens marcados como feitos (proposta, roteiro do contador, calendário, abordagem) e a linha do catálogo com nota de rascunho.
- `.gitignore`: 3 linhas novas no fim, ignorando `gemini/teste/*` e mantendo `.gitkeep`.
- `kit/ia-post-pigmentos.png` e `kit/ia-quadro-video-colcha.png`: arquivos novos (cerca de 2 MB e 3 MB), geradas por `compose_ia.py`.
- `handoff/handoff_oka-taua_2026-11-15.md`: este arquivo.
- Fora do repositório: memória em `.claude\projects\...\memory\` (`MEMORY.md`, `project-oka-taua.md`, `feedback-marca-regras-de-producao.md`).
- Local, fora do git: `gemini/teste/` com as imagens das rodadas a, b, c, as do MCP e `composicao/`.

## 7. Trabalho em Aberto
- Respostas do contador (perguntas de `17`): nome fantasia, CNAEs, Anexo III ou V, Fator R, nota fiscal de serviço e de produto, Artesania e infoproduto no mesmo CNPJ, efeito do CNPJ ativo em benefício, custo mensal. Status: perguntas prontas, resposta não recebida. Depende de contato do Thomáz.
- Análise detalhada dos materiais do Thomáz (apostila A, vídeo B, piloto D, tour 360°): arquivos ainda não enviados.
- Orçamentos locais (3 a 5), semana de 23/11: não iniciados. A faixa de preço para a objeção "qual o preço" (`19`) depende deles e do contador.
- Notas das imagens em `gemini/resultados.md`: dadas por mim, uma imagem por prompt; o Thomáz não as revisou.
- P5 por MCP: os recortes lembram uma cruz sobre um arco; não revisado pelo Thomáz.
- Consistência dentro do mesmo prompt: medida só no P1 (três gerações). P2 a P6 com uma geração cada.
- Artes dos posts 7 (carrossel de 4 telas) e 9 (arte de texto): não iniciadas; prazo no calendário 04/01 e 11/01.
- Autorização escrita e foto do cliente do post 5: não obtidas.
- Textos de exemplo das duas peças com logo (`POST_TITULO`, `VIDEO_LINHA`): não aprovados.
- Carômetro como infoproduto: preço, canal e escopo indefinidos; não se sabe se é o próprio piloto D ou produto separado.
- Pacote C (marca): sem portfólio; estudos de caso próprios (Oka Tauá e Artesania) propostos, não iniciados.
- Verificação de `@okataua` e `@artesania.tf` no Instagram: não feita.
- Registro de `okataua.com.br`: não feito.
- Pedido de orçamento e prova a 2 gráficas: não feito; pedido fechado até 07/12.
- Busca de anterioridade no INPI: não feita.
- Certificação do Inmetro para brinquedos: não verificada.
- Decisão de qual link vai em cada perfil do Instagram: em aberto.
- Escola e cliente de referência para o piloto D: não definidos.

## 8. Solicitação para Novo Chat
Contexto do projeto Oka Tauá (estúdio criativo de Thomáz Firmo, Mogi Guaçu-SP, rebrand da Virtual Panorâmicas, meta de R$ 3.500 líquidos por mês a partir de 04/01/2027). O repositório está em `C:\Users\Thomáz\Projetos\02_design-marcas\virtual`, branch `main`, tudo commitado até `b96e922`. O detalhe completo está em `handoff/handoff_oka-taua_2026-11-15.md`, e a memória do projeto está salva em `.claude\projects\...\memory\`.

Concluídos: identidade v1 e aplicações impressas, kit Instagram e Google, identidade Artesania, checklist de lançamento (`14`), catálogo v0.3 (`15`), modelo de proposta (`16`), roteiro do contador (`17`), calendário de 9 posts (`18`), roteiro de abordagem (`19`), kit e resultado do teste de imagem com Gemini e Stitch (`gemini/`) e duas peças com logo oficial sobre imagem de IA (`kit/ia-*.png`).

Não concluídos: as respostas do contador não chegaram; os materiais do Thomáz (apostila, vídeo, piloto, tour 360°) ainda não foram analisados; os orçamentos locais da semana de 23/11 não foram feitos; as artes dos posts 7 e 9 não foram iniciadas. O Thomáz volta com as respostas do contador e os materiais para análise.

Regras vigentes: logo e texto entram sempre em arquivo, nunca gerados por modelo de imagem; preços são hipóteses até orçamentos e contador; CNAEs e alíquotas são de fonte secundária; cada entrega é aprovada pelo Thomáz antes de seguir. Prazos: 23/11 orçamentos, 30/11 orçamento e prova de gráfica, 07/12 pedido fechado, 04/01/2027 lançamento.

Aguarde instruções.

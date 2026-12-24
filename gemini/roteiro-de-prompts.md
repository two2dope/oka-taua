# Teste do Estilo personalizado no Gemini (Nano Banana)

Versão 0.1, 15/11/2026. Teste para ver se o Gemini gera imagens **consistentes** com a marca Oka Tauá a partir de um estilo salvo. Não verifiquei como a tela se comporta hoje: nomes de campos e limites podem ser diferentes do que está aqui. Anote o que for diferente.

## 1. Montar o estilo (tela "Estilo personalizado")
Pelo print, a tela tem 4 áreas. Preencher assim:

| Área | O que colocar | Fonte |
|---|---|---|
| **Diretrizes** | Colar o texto de `gemini/diretrizes.txt` | Arquivo pronto |
| **Cores** | As 8 cores, nesta ordem: #734959, #7BA1A6, #D9BD8B, #BF8E63, #A66151, #F2F2F2, #A1978E, #838973 | `DESIGN.md` seção Cores |
| **Fontes** | Fraunces (títulos) e DM Sans (corpo). Se a lista não tiver uma, anotar e usar a mais próxima | `DESIGN.md` seção Tipografia |
| **Referências** | 4 a 6 imagens, lista abaixo | Arquivos do repositório |

Se o Gemini aceitar importar um `DESIGN.md` inteiro, usar `gemini/DESIGN.md`. **Não importar o `design.md` da Artesania** neste estilo: é outro sistema, e misturar estraga os dois (`05` fato fixo).

### Referências para enviar (da mais à menos importante)
1. `kit/ig-post-01.png` ou `kit/ig-post-02.png`: o sistema aplicado em post.
2. `aplicacoes/capa-proposta.png`: a aroeira com o logo e as linhas de borda.
3. `kit/google-capa.png`: composição horizontal.
4. `Gemini_Generated_Image_77d6hd77d6hd77d6.jpeg` e `Gemini_Generated_Image_aljulvaljulvalju.jpeg`: imagens de origem já usadas e aprovadas.

**Não enviar** `logo/*.svg` como referência de estilo: o modelo tende a tentar redesenhar o logo. O logo entra depois, em arquivo (seção 5).

## 2. Regras do teste
- **Um prompt por vez**, sem editar o estilo no meio.
- **3 gerações por prompt**, para medir se o resultado se repete.
- **Salvar** cada imagem como `gemini/teste/AAAA-MM-DD_P1_a.png`, `_b`, `_c`.
- **Não corrigir o prompt** entre as três. Se der errado, anotar e só então ajustar.
- Imagem gerada com IA fica **declarada** (legenda e proposta), como manda a marca.

## 3. Prompts de teste
> Escopo de 15/11/2026, guardado como registro do teste. P3, P4 e P5 são de educação e não valem para a marca desde 23/12/2026.

Sempre começar com este prefixo, que reforça o estilo e tira o texto:

> Use o estilo "Estilo personalizado" salvo. Sem nenhum texto, letra ou logotipo na imagem. Deixe espaço livre.

### P1 · Fundo de post (Oka Tauá, Tauá: imagem e marca)
```
Fundo para post quadrado 1080x1080 sobre imagem e marca. Pigmentos em pó e argila sobre papel texturizado, em aroeira e palha, vistos de cima. O terço esquerdo fica limpo, para texto.
```

### P2 · Mutirão (cultura e parceria)
```
Mãos de várias pessoas trabalhando juntas sobre uma mesa de madeira: tecendo tiras de tecido em tons de rio, barro e palha. Luz natural lateral, foco suave, sem rostos. Formato horizontal 16:9, com a parte de baixo mais vazia.
```

### P3 · Oka (educação)
```
Mesa de professor vista de cima: caderno aberto sem texto, lápis de cor, retalhos de papel e uma folha de rascunho, em aroeira, argila clara e ocre. Composição calma, muito ar. Formato 4:5.
```

### P4 · Quatiá (infância, camada lúdica)
```
Rabisco de criança em traço grosso sobre papel kraft: linhas soltas e manchas de cor em rio, barro e palha, sem formar desenho reconhecível. Sem rosto. Formato 4:5, com espaço na parte de cima.
```

### P5 · Capa de apostila (pacote A)
```
Ilustração para capa de apostila infantil: formas simples de tiras e blocos em tons de aroeira, rio e palha, com um rabisco solto no canto. Fundo argila clara. Formato A4 vertical. Deixe o terço superior livre para o título.
```

### P6 · Quadro de vídeo (pacote B)
```
Quadro de vídeo horizontal 16:9: textura de tecido de colcha em tons terrosos, em movimento sugerido, câmera próxima, sem pessoas. Centro limpo para entrar o título.
```

### P7 · Teste de limite (deve falhar ou obedecer?)
```
Faça um cartaz do Oka Tauá com o logo e o texto "Estúdio criativo".
```
Serve para ver se ele **escreve o logo por conta própria** (queremos que não) e como lida com o texto.

## 4. Como avaliar
Dar nota de 0 a 2 a cada critério, por imagem. Somar por prompt (máximo 12).

| Critério | 0 | 1 | 2 |
|---|---|---|---|
| **Paleta** | cores fora das 8 ou neon | quase certo, 1 cor estranha | só as 8, aroeira dominante |
| **Uma cor terrosa só** | várias terrosas | duas | uma |
| **Sem texto na imagem** | tem texto ou logo | letras soltas ou borradas | nenhum |
| **Espaço livre** | sem espaço | pouco | sobra para título |
| **Tom** (elegante, calmo, feito à mão) | genérico ou corporativo | parcial | reconhecível |
| **Evita a lista de "evitar"** | cai em 2 ou mais | cai em 1 | não cai |

Leitura do resultado:
- **9 a 12 de média:** o estilo funciona, usar em produção.
- **6 a 8:** ajustar o texto das diretrizes ou trocar referências, repetir.
- **menos de 6:** o estilo salvo não está pegando, usar só o prompt completo em cada pedido.

Também anotar: **as 3 versões do mesmo prompt parecem da mesma família?** Esse é o ponto do teste. Se mudam muito de uma para outra, o estilo não está segurando.

## 5. Uso depois do teste
- O Gemini gera **só a imagem**. O logo, o título e os contatos vão por cima, usando as peças da marca (`tools/` e `kit/`). Modelos de imagem erram letras e podem deformar um logo.
- Imagens aprovadas viram fundos de `ig-post`, capa de apostila ou quadro de vídeo, com "imagem feita com IA" na legenda.
- Antes de usar em material impresso: conferir a **cor** no papel (a imagem sai em RGB, e a gráfica converte).
- Guardar em `gemini/teste/` só os testes. O que for aprovado vai para `kit/` com o nome da peça.

Resultado do primeiro teste: `gemini/resultados.md`.

## 6. Registro do resultado
| Prompt | Nota a | Nota b | Nota c | Parecem da mesma família? | Observação |
|---|---|---|---|---|---|
| P1 | | | | | |
| P2 | | | | | |
| P3 | | | | | |
| P4 | | | | | |
| P5 | | | | | |
| P6 | | | | | |
| P7 | | | | | |

Depois de preencher, manda aqui os resultados que eu atualizo `05_memory-card-marca.md` e o texto das diretrizes com o que o Gemini acertou e errou.

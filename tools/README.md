# tools: scripts que geram `logo/` e `kit/`

Fonte reproduzível dos arquivos de marca. Texto sempre convertido em curvas (fontTools), sem depender de fonte instalada.

## Requisitos
- Python 3.11+, `fonttools`, `pymupdf`, `pillow` (de preferência num venv).
- Fontes **Fraunces** e **DM Sans** (licença OFL), arquivos variáveis `Fraunces-roman.ttf` e `DMSans-roman.ttf`. Baixar do repositório `google/fonts` (pastas `ofl/fraunces` e `ofl/dmsans`) para uma pasta própria, ex.: `fonts_dl/` (ignorada pelo git).

## Ordem
```bash
python tools/build_logo.py  fonts_dl  logo        # 9 SVGs do logo
python tools/build_kit.py   fonts_dl  kit         # peças do kit sem foto (SVG e PNG)
python tools/simbolo/svgs.py logo                 # símbolo, palavra e nome construído, 20 SVGs
python tools/build_kit2.py  fonts_dl  ov          # painéis dos dois posts extras com foto
python tools/compose.py     ov        .           # compõe as fotos Gemini + overlays em kit/
python tools/build_apps.py  fonts_dl  aplicacoes  # cartão, timbrado, capa de proposta (editar CONTATO no script; preencher por cliente: ver 16)
python tools/build_previa.py                      # 10_kit-previa.html, com as miniaturas do kit
```
Os argumentos podem variar por script; ler o cabeçalho de cada um. Para PNG dos SVGs, `build_kit.py` usa PyMuPDF.

## Símbolo construído
As formas aprovadas estão em `tools/simbolo/formas_mono.json`, `formas_palavra.json` e `formas_nome.json`; `build_kit.py` e `build_kit2.py` leem dali. Só para **redesenhar** a geometria: dentro de `tools/simbolo/`, rodar `glifos.py` e depois `vetor.py mono`, `vetor.py palavra` e `vetor.py nome`, nesta ordem (pedem `build123d`).

## Imagens de IA com logo
```bash
python tools/compose_ia.py  fonts_dl  <foto_1x1>  <foto_16x9>  kit
```
Põe o logo oficial (`logo/oka-taua-positivo.svg`) e o texto em curvas sobre fotos geradas por IA. O modelo gera só a imagem. Edite `POST_TITULO` e `VIDEO_LINHA`. Gera `kit/ia-post-pigmentos.png` e `kit/ia-quadro-video-colcha.png`.

## Artesania
```bash
python tools/build_artesania.py  fonts_art  artesania
```
`fonts_art/` com `ArchivoBlack-Regular.ttf` e `SpaceGrotesk[wght].ttf` (renomeada para `SpaceGrotesk-wght.ttf`), ambas OFL, do `google/fonts`. Edite `TAGLINE` e `CONTATO` no script.

```bash
python tools/vectorize_monograma.py  ../monograma/tf-monograma-3000.png  artesania
```
Requer `potracer` e `numpy`. Gera o monograma em uma cor (preto e branco).

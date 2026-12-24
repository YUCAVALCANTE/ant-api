# Ant.api

**Small requests. Powerful systems.**

A colônia Atlas recebe pedidos de abastecimento o dia inteiro, e cada um precisa chegar a uma resposta confiável. Com a formiga Ada, você desenha contratos, valida dados, guarda o que importa e mantém os serviços de pé quando algo falha.

Jogo: https://yucavalcante.com/ant-api/ · ementa: https://yucavalcante.com/ant-api/ementa/

Este repositório guarda o jogo (12 mundos, 36 missões, 12 delas oficinas em que você escreve o código em JavaScript, e um projeto final, em português e inglês), as aulas para ler e o site da ementa, montados a partir do [GDD do Ant.api](https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/ant-api.md) no repositório da [Code Fauna](https://yucavalcante.com/code-fauna/).

## Como mexer no site

- Textos da ementa (PT e EN): `conteudo/site.json`; mundos, missões e projeto final vêm de `conteudo/jogo.json`, os mesmos do jogo.
- A ementa usa a arte do jogo (`img/*.webp`, de `ferramentas/arte/renderizar.py`), os ícones de `js/jogo/icones.js` e as fontes locais de `fontes/`. Estilo: `css/ementa.css`; interação: `js/site.js`.
- Depois de mudar o conteúdo: `python3 scripts/gerar.py` (escreve `ementa/index.html`; não edite o HTML à mão).
- Acessibilidade: `python3 -m http.server 8000` e `node testes/acessibilidade.mjs` (precisa de `playwright` e `axe-core`). O CI roda as duas conferências em todo PR.

## Licenças

Código sob AGPL-3.0 (`LICENSE`); conteúdo educacional e arte sob CC BY-NC-SA 4.0 (`LICENSE-CONTEUDO`). Nome e logo seguem a política de marca da Code Fauna.

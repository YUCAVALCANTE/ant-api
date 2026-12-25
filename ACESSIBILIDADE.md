# Acessibilidade · site da ementa do Ant.api

Meta: WCAG 2.2 nível AA.

- Teste automático (`testes/acessibilidade.mjs`, roda no CI): axe-core com as regras WCAG 2.0, 2.1 e 2.2 A/AA e boas práticas, em português e inglês, no computador (1280 px), no celular (390 px) e em 320 px, com e sem animação, e com todos os mundos da ementa abertos. Também confere rolagem lateral e alvos de toque de pelo menos 24 px.
- Todo o conteúdo está no HTML antes do JavaScript; o script só troca o idioma, anima o painel, abre um mundo por vez, cava os túneis do mapa (decorativos) e roda a missão de amostra. A página não tem script nem estilo inline (CSP).
- Botão de pausar animações no topo (fica guardado no navegador) e respeito a "reduzir movimento" do sistema.
- Mapa dos mundos com botões (`aria-pressed`) e a placa do mundo aberto anunciada (`aria-live`); sem script, todos os mundos ficam à vista.
- O mascote tem descrição em texto; a arte decorativa fica escondida dos leitores de tela.
- Nenhuma informação depende só de cor: status e alertas têm texto.
- Testes com pessoas e tecnologias assistivas ainda são necessários antes de declarar conformidade total.

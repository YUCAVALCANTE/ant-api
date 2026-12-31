"""Gera o index.html do jogo: a casca que o JavaScript preenche, com texto estático para busca (a lista dos 12 mundos
e das 36 missões), JSON-LD de curso e CSP sem script inline. Uso: python3 ferramentas/gerar_pagina.py [--conferir]"""
import html, json, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))
from hifen import sem_quebra_hifen  # noqa: E402
C = json.loads((RAIZ / "conteudo" / "jogo.json").read_text(encoding="utf-8"))
e = lambda s: html.escape(str(s), quote=False)
URL = "https://yucavalcante.com/ant-api/"
DESC = ("Jogue o Ant.api: aprenda back-end e APIs de graça, cuidando dos túneis da Colônia Atlas: HTTP, contratos OpenAPI, validação, "
        "idempotência, autenticação, cache, filas, webhooks, GraphQL, resiliência e versionamento, escrevendo rotas de verdade no navegador. Sem instalar nada e com a primeira missão sem conta.")
ld = {"@context": "https://schema.org", "@type": "Course", "name": "Ant.api · Curso de back-end e APIs grátis",
      "description": "Back-end e APIs, jogando: pedidos e respostas HTTP, contratos OpenAPI, validação e erros, persistência e idempotência, autenticação e autorização, arquitetura em camadas, cache e limites, filas e trabalhos assíncronos, eventos e webhooks, GraphQL e gRPC, resiliência e observabilidade, versionamento e entrega. Gratuito, em português e inglês.",
      "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "url": URL, "image": URL + "img/og.jpg",
      "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
      "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "courseWorkload": "PT14H"},
      "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL", "category": "Free"},
      "syllabusSections": [{"@type": "Syllabus", "name": f"Mundo {m['numero']} · {m['nome']['pt']}", "description": m["tema"]["pt"]} for m in C["mundos"]]}
lista = "\n".join(
    f'      <li><a href="aulas/{m["numero"]:02d}/">Mundo {m["numero"]} · {e(m["nome"]["pt"])} · {e(m["tema"]["pt"])}</a>: '
    + "; ".join(e(C["missoes"][i]["titulo"]["pt"]) for i in m["missoes"]) + "</li>" for m in C["mundos"])
CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; "
       "connect-src 'self' https://mssudkzjvzbbdnlwnxso.supabase.co https://*.goatcounter.com; object-src 'none'; base-uri 'self'; form-action 'none'")
pagina = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>Curso de back-end e APIs grátis, jogando · Ant.api</title>
<meta name="description" content="{e(DESC)}">
<meta name="theme-color" content="#4b3221">
<link rel="canonical" href="{URL}">
<link rel="alternate" hreflang="pt-BR" href="{URL}">
<link rel="alternate" hreflang="en" href="{URL}?lang=en">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
<meta property="og:type" content="website">
<meta property="og:title" content="Ant.api · back-end e APIs, jogando">
<meta property="og:description" content="Back-end e APIs do zero, grátis: cuide dos túneis da Colônia Atlas e escreva rotas de verdade no navegador, com a Ada.">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preload" href="fontes/bricolage-grotesque-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fontes/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/jogo.css?v=14">
<link rel="modulepreload" href="js/jogo/app.js">
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
<body>
<a class="pular" href="#app">Pular para o conteúdo / Skip to content</a>
<div class="filete" aria-hidden="true"></div>
<header id="topo" class="topo"></header>
<main id="app" tabindex="-1">
  <div class="carregando">
    <h1>Ant.api: curso de back-end e APIs grátis, jogando</h1>
    <p>Aprenda back-end e APIs cuidando dos túneis da Colônia Atlas com a saúva Ada, a joaninha Tico e o tatuzinho Dona Ruth. Doze mundos, 36 missões, bancadas que simulam o servidor, oficinas em que você escreve a rota e o jogo confere pelo comportamento, e um projeto final. Abrindo os túneis…</p>
    <ol>
{lista}
    </ol>
    <noscript><p>O jogo precisa de JavaScript ligado. / The game needs JavaScript enabled. <a href="ementa/">Ver a ementa / See the syllabus</a> · <a href="aulas/">Ler as aulas / Read the lessons</a></p></noscript>
  </div>
</main>
<div id="anuncio" class="visualmente-oculto" aria-live="polite"></div>
<script type="module" src="js/jogo/app.js"></script>
</body>
</html>
'''
pagina = sem_quebra_hifen(pagina)
arq = RAIZ / "index.html"
if "--conferir" in sys.argv:
    if not arq.exists() or arq.read_text(encoding="utf-8") != pagina:
        sys.exit("index.html desatualizado: rode python3 ferramentas/gerar_pagina.py")
    print("index.html em dia.")
else:
    arq.write_text(pagina, encoding="utf-8")
    print("index.html gerado.")

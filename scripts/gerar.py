#!/usr/bin/env python3
"""Gera ementa/index.html a partir de conteudo/site.json (textos) e conteudo/jogo.json (mundos, missões e projeto final),
com a mesma identidade do jogo: o formicário de AREIA COLORIDA ENTRE VIDROS, com as faixas de areia creme, ocre, terra e
húmus, as câmaras cavadas, a Ada (saúva), o Tico (joaninha) e a Dona Ruth (tatuzinho). As imagens vêm de img/, geradas por
ferramentas/arte/renderizar.py; os ícones dos mundos são os do jogo (js/jogo/icones.js). Estilo em css/ementa.css;
interação (idioma, pausa, mundo aberto, túneis do mapa, missão de amostra) em js/site.js.

Todo texto vai para o HTML nas duas línguas (atributos data-pt e data-en), com o português já escrito: a página se lê
sem JavaScript, e js/site.js só troca o idioma, abre um mundo por vez e cava os túneis entre as câmaras.
A página não tem script nem estilo inline (CSP): o que muda por mundo fica em classes.

Uso: python3 scripts/gerar.py            (escreve ementa/index.html)
     python3 scripts/gerar.py --conferir (falha se o arquivo estiver desatualizado)
"""
import html, json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))
from hifen import sem_quebra_hifen  # noqa: E402  (termos com hífen não quebram no hífen)
S = json.loads((RAIZ / "conteudo" / "site.json").read_text(encoding="utf-8"))
J = json.loads((RAIZ / "conteudo" / "jogo.json").read_text(encoding="utf-8"))
ICONES = dict(re.findall(r"^  ([a-z-]+): '([^']+)'", (RAIZ / "js" / "jogo" / "icones.js").read_text(encoding="utf-8"), re.M))
junto = lambda s: re.sub(r"R\$ (?=\d)", "R$\u00a0", str(s))
e = lambda s: html.escape(junto(s), quote=False)
a = lambda s: html.escape(junto(s), quote=True)
URL = f"https://yucavalcante.com/{S['slug']}/ementa/"
JOGO = "../"
V = S["versao_css"]


def T(txt, tag="span", cls="", attrs=""):
    """Texto bilíngue: txt = {"pt": ..., "en": ...}."""
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{attrs} data-pt="{a(txt["pt"])}" data-en="{a(txt["en"])}">{e(txt["pt"])}</{tag}>'


def L(pt, en):
    return {"pt": pt, "en": en}


def B(x):
    return x if isinstance(x, dict) else L(x, x)


def icone(nome, cls="ico"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="{ICONES.get(nome, ICONES["estrela"])}" '
            'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def aria(txt):
    return f'aria-label="{a(txt["pt"])}" data-aria-pt="{a(txt["pt"])}" data-aria-en="{a(txt["en"])}"'


nome, base, suf = S["nome"], S["base"], S["sufixo"]
MUNDOS = J["mundos"]
n_mundos, n_atos = len(MUNDOS), len(J["atos"])
n_missoes = sum(len(m["missoes"]) for m in MUNDOS)
n_oficinas = sum(1 for m in MUNDOS for i in m["missoes"] if J["missoes"][i].get("oficina"))
SITE_M = {m["n"]: m for m in S["mundos"]}
nome_ato = lambda k: S["atos"][k - 1]["nome"]


def nome_mundo(m):
    s = SITE_M[m["numero"]]
    en = m["nome"]["en"] if isinstance(m["nome"], dict) else m["nome"]
    return T(L(s["nome_pt"], en)) if "nome_pt" in s else f'<span lang="en">{e(en)}</span>'


# ---------- topo ----------
nav = [("jornada", L("Jornada", "Journey")), ("missao", L("Missão", "Mission")), ("personagens", L("Personagens", "Characters")), ("projeto", L("Projeto", "Project"))]
nav_html = "".join(f'<a href="#{i}">{T(t)}</a>' for i, t in nav)

# ---------- abertura: o painel de pedidos, numa câmara escura ----------
w = S["widget"]
widget_linhas = "".join(
    f'<li class="w-{x.get("nivel", "info")}">{T(B(x["t"]), "time")}{T(B(x["rotulo"]), "b")}{T(L(x["pt"], x["en"]))}</li>'
    for x in w["linhas"])
widget_html = f'''<figure class="painel camara-escura" {aria(w["titulo"])}>
          <figcaption>{T(w["titulo"])}</figcaption>
          <ol class="w-linhas">{widget_linhas}</ol>
        </figure>'''
stats = [(str(n_mundos), L("mundos", "worlds")), (str(n_missoes), L("missões", "missions")), (str(n_oficinas), L("oficinas de código", "code workshops")),
         ("1", L("projeto final", "final project"))]
stats_html = "".join(f'<li><b>{v}</b>{T(t)}</li>' for v, t in stats)
alt_cena = L("O formigueiro da Colônia Atlas em corte, entre dois vidros, feito de camadas de areia colorida: túneis ligam o portão, o jardim de fungo, a fila, as tarefas, o estoque e a fila morta; o Tico, uma joaninha, explora o gramado; a Dona Ruth, um tatuzinho, descansa no estoque; e a Ada, uma saúva, segura um pedaço de folha no seu ninho.",
             "The Atlas Colony anthill in cross-section, between two panes of glass, made of layers of coloured sand: tunnels link the gate, the fungus garden, the queue, the jobs, the store and the dead-letter chamber; Tico, a ladybird, explores the lawn; Dona Ruth, a woodlouse, rests in the store; and Ada, a leafcutter ant, holds a piece of leaf in her nest.")

# ---------- o mapa: o formigueiro em corte, uma camada de areia por ato, uma câmara por mundo ----------
def camara(m, k):
    folhas = "".join(f'<i class="{"oficina" if J["missoes"][i].get("oficina") else ""}"></i>' for i in m["missoes"])
    return f'''
            <li class="camara" data-n="{m["numero"]}">
              <button type="button" class="no" data-mundo="{m["numero"]}" aria-controls="placa" aria-pressed="{"true" if k == 0 else "false"}">
                <span class="cm-boca" aria-hidden="true"><img src="../img/camara-aberta.webp" alt="" width="150" height="104" loading="lazy">{icone(m["icone"])}<span class="cm-num">{m["numero"]:02d}</span></span>
                <span class="cm-tx"><span class="sr">{T(L(f"Mundo {m['numero']}: ", f"World {m['numero']}: "))}</span><span class="cm-nome">{nome_mundo(m)}</span>{T(m["tema"], "span", "cm-tema")}<span class="cm-folhas" aria-hidden="true">{folhas}</span></span>
              </button>
            </li>'''


P = J["projeto"]
final_html = f'''
            <li class="camara final">
              <a class="no-final" href="#projeto">
                <span class="cm-boca" aria-hidden="true"><img src="../img/camara-cheia.webp" alt="" width="150" height="104" loading="lazy">{icone("balanca")}<span class="cm-num">{n_mundos + 1:02d}</span></span>
                <span class="cm-tx">{T(L("Projeto final", "Final project"), "span", "cm-nome")}{T(P["titulo"], "span", "cm-tema")}</span>
              </a>
            </li>'''
estratos = ""
k_global = 0
for k in range(1, n_atos + 1):
    ms = [m for m in MUNDOS if m["ato"] == k]
    cams = ""
    for m in ms:
        cams += camara(m, k_global); k_global += 1
    if k == n_atos:
        cams += final_html
    estratos += f'''
        <section class="estrato ato-{k}{" volta" if k % 2 == 0 else ""}" aria-labelledby="ato-{k}">
          <h3 class="placa-ato" id="ato-{k}">{T(L(f"Ato {k}", f"Act {k}"), "span")} {T(nome_ato(k))}</h3>
          <ul class="camaras">{cams}
          </ul>
        </section>'''


def missoes_de(m):
    out = ""
    for j, i in enumerate(m["missoes"], 1):
        x = J["missoes"][i]
        tit = {l: re.sub(r"^(Oficina|Workshop): ", "", x["titulo"][l]) for l in ("pt", "en")}
        tit = {l: v[:1].upper() + v[1:] for l, v in tit.items()}
        tag = T(L("oficina", "workshop"), "span", "tag") if x.get("oficina") else ""
        out += f'<li><span class="mi-n" aria-hidden="true">{j}</span><span>{T(tit)}{tag}</span></li>'
    return out


det_html = "".join(
    f'''
          <article class="m-det" id="mundo-{m["numero"]:02d}" data-mundo="{m["numero"]}" aria-labelledby="mt-{m["numero"]}">
            <p class="m-ato">{T(L(f"Ato {m['ato']} · {nome_ato(m['ato'])['pt']}", f"Act {m['ato']} · {nome_ato(m['ato'])['en']}"))}</p>
            <h3 id="mt-{m["numero"]}"><span class="m-num">{T(L(f"Mundo {m['numero']:02d}", f"World {m['numero']:02d}"))}</span> {nome_mundo(m)}</h3>
            {T(m["tema"], "p", "m-comp")}
            <p class="m-bloco"><b>{T(L("Missão prática", "Hands-on mission"))}</b>{T(m["missao"])}</p>
            <p class="m-bloco"><b>{T(L("Você sai sabendo", "You leave able to"))}</b>{T(m["sabe"])}</p>
            <div class="m-bloco"><b>{T(L("As três missões", "The three missions"))}</b><ol class="m-missoes">{missoes_de(m)}</ol></div>
          </article>''' for m in MUNDOS)

mapa_html = f'''
      <div class="mapa" data-mapa>
        <div class="corte-mapa">
          <svg class="tuneis" aria-hidden="true" focusable="false"></svg>{estratos}
        </div>
        <div class="placa camara-escura" id="placa" aria-live="polite">
          <div class="placa-guia" aria-hidden="true"><img src="../img/ada.webp" alt="" width="580" height="520" loading="lazy"><p class="balao"><span data-balao>01</span> / {n_mundos:02d}</p></div>
          {det_html}
          <div class="placa-nav">
            <button type="button" class="btn couro" data-passo="-1">{T(L("← Anterior", "← Previous"))}</button>
            <button type="button" class="btn" data-passo="1">{T(L("Próximo →", "Next →"))}</button>
          </div>
        </div>
      </div>'''

# ---------- ciclo de uma missão: bocas de câmara numa galeria ----------
ciclo_html = "".join(
    f'<li class="revela"><span class="c-boca" aria-hidden="true"><b>{k}</b></span>{T(c["nome"], "b", "c-nome")}{T(c["desc"], "span", "c-desc")}</li>'
    for k, c in enumerate(S["ciclo"], 1))

# ---------- a oficina: editor e testes, numa câmara escura ----------
OF = S["oficina"]
cod = "".join(f'<span class="ln">{e(l) if l else " "}</span>' for l in OF["codigo"].split("\n"))
of_testes = "".join(f'<li class="{"ok" if t["ok"] else "falha"}"><span class="t-marca">{T(L("passou", "passed") if t["ok"] else L("falhou", "failed"))}</span>{T(t["t"])}</li>' for t in OF["testes"])
oficina_html = f'''
      <div class="oficina revela">
        <div class="of-txt placa-areia">
          {T(L("Missão 3 de cada mundo", "Mission 3 of every world"), "p", "kicker")}
          {T(OF["titulo"], "h3")}
          {T(OF["texto"], "p")}
        </div>
        <figure class="of-editor camara-escura" {aria(L("Exemplo de oficina: o código e o resultado dos testes", "Workshop example: the code and the test results"))}>
          <figcaption><span class="of-arq">{e(OF["arquivo"])}</span>{T(L("exemplo", "example"), "span", "of-ex")}</figcaption>
          <pre class="of-codigo" tabindex="0" role="region" {aria(L("Código de portao.js", "Code of portao.js"))}><code>{cod}</code></pre>
          {T(L("arraste o código para o lado →", "drag the code sideways →"), "p", "of-rola-dica", ' aria-hidden="true"')}
          <ul class="of-testes">{of_testes}</ul>
          <div class="of-fala"><img src="../img/retrato-ruth.webp" alt="" width="144" height="144" loading="lazy"><p class="balao">{T(L("Dona Ruth", "Dona Ruth"), "b", "balao-tit")} {T(OF["fala"])}</p></div>
        </figure>
      </div>'''

# ---------- a missão para jogar na página: o balcão do Tico, em rodadas ----------
md = S["missao_demo"]
PG = S["pergunta"]


def sem_convite(x):
    """O balão já convida a tentar de novo; no cartão, que continua à vista depois do acerto, fica só o motivo."""
    return {i: re.sub(r"(?<=[.!?]) (Tente outr[ao][^.]*|Tente de novo|Olhe de novo|Try (again|another)[^.]*|Look again)\.$", "", v) for i, v in x.items()}


def pg_opcao(x, j):
    porque = x["porque"] if x["certa"] else sem_convite(x["porque"])
    return f'''
              <li><button type="button" class="pg-op" data-certa="{1 if x["certa"] else 0}" data-diz-pt="{a(x["porque"]["pt"])}" data-diz-en="{a(x["porque"]["en"])}"><span class="l" aria-hidden="true">{"ABC"[j]}</span><span class="pg-op-tx">{T(x["texto"])}<span class="pg-marca" hidden>{T(L("Resposta certa", "Right answer"))}</span><span class="pg-porque" aria-hidden="true" hidden>{T(porque)}</span></span></button></li>'''


certo = PG.get("certo", L("É essa. Leia o porquê na resposta.", "That is the one. Read why on the answer."))
acabou = PG.get("acabou", L("Missão cumprida!", "Mission done!"))
errado = PG.get("errado", L("Ainda não. Leia o motivo na resposta e tente outra.", "Not yet. Read why on the answer and try another."))
n_rod = len(PG["rodadas"])
rodadas = "".join(
    f'''
        <div class="pg-rodada" data-rodada="{k}"{"" if k == 1 else " hidden"}>
          <div class="pg-folha camara-escura">
            <p class="pg-aviso">{T(PG["aviso"])}</p>
            {f'<div class="pg-situacao">{T(x["situacao"], "p", "pg-antes")}{T(x["situacao_fim"], "p", "pg-depois")}</div>' if "situacao_fim" in x else T(x["situacao"], "p", "pg-situacao")}
          </div>
          <div class="pg-escolha">
            <h4 tabindex="-1"><span class="pg-conta">{T(L(f"{PG['nome_rodada']['pt']} {k} de {n_rod}", f"{PG['nome_rodada']['en']} {k} of {n_rod}"))}</span> {T(x["pergunta"])}</h4>
            <ul class="pg-ops">{"".join(pg_opcao(o, j) for j, o in enumerate(x["opcoes"]))}
            </ul>
            <button type="button" class="btn" data-segue hidden>{T(L("Continuar", "Continue"))}</button>
          </div>
        </div>''' for k, x in enumerate(PG["rodadas"], 1))
criterios = f'''<ol class="demo-linha">
            <li>{T(L("A situação", "The situation"), "h4")}{T(md["cena"], "p")}</li>
            <li>{T(L("O que você faz", "What you do"), "h4")}{T(md["acao"], "p")}</li>
            <li class="ok">{T(L("Como sabe que acertou", "How you know you got it"), "h4")}{T(md["criterio"], "p")}</li>
            <li>{T(L("E se mudar?", "What if it changes?"), "h4")}{T(md["transferencia"], "p")}</li>
          </ol>'''
missao_html = f'''
      <div class="pg" id="jogar" data-pergunta="rodadas">
        <div class="pg-topo placa-areia">
          {T(L("Experimente uma missão", "Try a mission"), "p", "kicker")}
          {T(md["titulo"], "h3")}
          {T(PG["convite"], "p", "pg-convite")}
        </div>
        <div class="pg-corpo">
          <div class="pg-jogo">{rodadas}
            <div class="pg-fim placa-areia" data-fim hidden>
              <img src="../img/retrato-tico.webp" alt="" width="144" height="144" loading="lazy">
              <div>
                {T(PG["fim"]["titulo"], "h4")}
                {T(PG["fim"]["texto"], "p")}
                {T(PG["onde"], "p", "pg-onde")}
                <div class="pg-fim-acoes"><a class="btn" href="{JOGO}">{T(L("Jogar o jogo completo", "Play the full game"))}</a><button type="button" class="btn couro" data-denovo>{T(L("Jogar de novo", "Play again"))}</button></div>
              </div>
            </div>
            <noscript><p class="pg-sem-js">{T(L("Para jogar aqui, ligue o JavaScript do navegador.", "To play here, turn on JavaScript in your browser."))}</p></noscript>
          </div>
          <div class="pg-lado camara-escura">
            <div class="pg-balao balao"><div role="status" data-certo-pt="{a(certo["pt"])}" data-certo-en="{a(certo["en"])}" data-errado-pt="{a(errado["pt"])}" data-errado-en="{a(errado["en"])}" data-acabou-pt="{a(acabou["pt"])}" data-acabou-en="{a(acabou["en"])}">{T(L("Tico, aprendiz", "Tico, apprentice"), "p", "balao-tit")}<p data-fala>{T(PG["comeco"])}</p><p class="sr" data-fala-motivo><span data-pt="" data-en=""></span></p></div></div>
            <img class="pg-tico" src="../img/tico.webp" alt="" width="380" height="220" loading="lazy">
          </div>
        </div>
      </div>
      <details class="pg-mais placa-areia"><summary>{T(L("Como essa missão funciona no jogo", "How this mission works in the game"))}<span class="pg-mais-abre" aria-hidden="true"></span></summary>
          {criterios}
      </details>'''

# ---------- personagens: cada um no chão da sua câmara ----------
DIM = {"ada": (580, 520), "tico": (380, 220), "ruth": (410, 200)}
pers_html = "".join(
    f'''
        <li class="revela p-{p["img"]}">
          <div class="p-camara" aria-hidden="true"><img src="../img/{p["img"]}.webp" alt="" width="{DIM[p["img"]][0]}" height="{DIM[p["img"]][1]}" loading="lazy"></div>
          <div class="p-placa placa-areia"><h3>{e(p["nome"])}</h3><p class="p-papel">{T({i: v.split(" · ")[0] for i, v in p["papel"].items()})} · {T({i: v.split(" · ")[1].replace("‑", "-") for i, v in p["papel"].items()}, "span", "sem-quebra")}</p>{T(p["desc"], "p", "p-desc")}</div>
        </li>''' for p in S["personagens"])

# ---------- projeto final, rubrica e o que tem no jogo ----------
rub_html = "".join(
    f'<li class="revela rb-{r["peso"]}">{T(r["nome"], "b")}<span class="r-pote" aria-hidden="true"><i></i></span><span class="r-peso">{r["peso"]}%</span>{T(r["ev"], "span", "r-ev")}</li>'
    for r in S["rubrica"])
NJ = S["no_jogo"]
nj_html = "".join(f'<li class="revela"><b class="nj-n">{e(x["n"])}</b>{T(x["t"], "span", "nj-t")}{T(x["d"], "span", "nj-d")}</li>' for x in NJ["itens"])
princ_html = "".join(f'<li class="revela"><span class="c-boca" aria-hidden="true"><b>{k}</b></span><span class="pr-tx">{T(p["t"], "b")}{T(p["d"])}</span></li>' for k, p in enumerate(S["principios"], 1))

# a largura das barras da rubrica vai num CSS fixo (classes rb-NN em css/ementa.css), por causa da CSP
pesos = sorted({r["peso"] for r in S["rubrica"]})
css_ok = (RAIZ / "css" / "ementa.css").read_text(encoding="utf-8")
faltam = [p for p in pesos if f".rb-{p} " not in css_ok]
if faltam:
    sys.exit(f"css/ementa.css não tem a largura da rubrica para os pesos {faltam} (classes .rb-NN)")

course = {
    "@context": "https://schema.org", "@type": "Course", "name": S["seo"]["titulo"]["pt"],
    "description": S["seo"]["desc"]["pt"], "url": URL, "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True,
    "educationalLevel": S["nivel"], "teaches": S["seo"]["ensina"], "image": f"https://yucavalcante.com/{S['slug']}/img/og.jpg",
    "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
    "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
    "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
    "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "url": f"https://yucavalcante.com/{S['slug']}/"},
    "syllabusSections": [{"@type": "Syllabus", "name": f"Mundo {m['numero']}: {SITE_M[m['numero']].get('nome_pt', m['nome'])}", "description": m["tema"]["pt"]} for m in MUNDOS],
}

pagina = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; font-src 'self'; img-src 'self' data: https://*.goatcounter.com; connect-src 'self' https://*.goatcounter.com; object-src 'none'; base-uri 'self'; form-action 'none'">
<!-- Gerado por scripts/gerar.py a partir de conteudo/site.json e conteudo/jogo.json. Não edite à mão. -->
<title>{e(S["seo"]["titulo"]["pt"])}</title>
<meta name="description" content="{a(S["seo"]["desc"]["pt"])}">
<meta name="theme-color" content="{S["cores"]["fundo"]}">
<meta name="color-scheme" content="{S["esquema"]}">
<link rel="canonical" href="{URL}">
<link rel="alternate" hreflang="pt-BR" href="{URL}">
<link rel="alternate" hreflang="en" href="{URL}?lang=en">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="{a(S["seo"]["titulo"]["pt"])}">
<meta property="og:description" content="{a(S["seo"]["desc"]["pt"])}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="https://yucavalcante.com/{S["slug"]}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="../img/apple-touch-icon.png">
<link rel="manifest" href="../manifest.webmanifest">
<link rel="preload" href="../fontes/bricolage-grotesque-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fontes/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../css/ementa.css?v={V}">
<script type="application/ld+json">
{json.dumps(course, ensure_ascii=False, indent=1)}
</script>
</head>
<body data-titulo-pt="{a(S["seo"]["titulo"]["pt"])}" data-titulo-en="{a(S["seo"]["titulo"]["en"])}">
<a class="skip" href="#principal">{T(L("Pular para o conteúdo", "Skip to content"))}</a>

<header class="topo">
  <div class="topo-in">
    <a class="voltar-cf" href="/code-fauna/" {aria(L("Voltar para a Code Fauna", "Back to Code Fauna"))}><span aria-hidden="true">‹</span><span class="voltar-tx" aria-hidden="true">Code Fauna</span></a>
    <a class="marca" href="#inicio">{e(base)}<b>{e(suf)}</b></a>
    <nav aria-label="Seções" data-aria-pt="Seções" data-aria-en="Sections">{nav_html}</nav>
    <div class="ajustes">
      <button type="button" class="botao-icone" data-ajuste="movimento" aria-pressed="false" {aria(L("Pausar animações", "Pause animations"))}><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg></button>
      <div class="lang" role="group" aria-label="Idioma / Language"><button type="button" data-set-lang="pt" aria-pressed="true">PT</button><button type="button" data-set-lang="en" aria-pressed="false">EN</button></div>
      <a class="btn mini jogar-topo" href="{JOGO}">{T(L("Jogar", "Play"))}</a>
    </div>
  </div>
</header>

<main id="principal">
  <section class="abertura" id="inicio" aria-labelledby="titulo">
    <figure class="cena">
      <div class="cena-in">
        <picture class="cena-quadro"><source media="(max-width: 760px)" srcset="../img/cena-fundo-cel.webp" width="860" height="1000"><img class="cena-fundo" src="../img/cena-fundo.webp" width="1440" height="860" alt="{a(alt_cena["pt"])}" data-aria-pt="{a(alt_cena["pt"])}" data-aria-en="{a(alt_cena["en"])}" fetchpriority="high"></picture>
        <img class="cena-ada" src="../img/ada.webp" width="580" height="520" alt="">
      </div>
    </figure>
    <div class="casa-faixa">
      <div class="entrada placa-areia">
        {T(S["hero"]["kicker"], "p", "kicker")}
        <h1 id="titulo">{e(base)}<span>{e(suf)}</span></h1>
        {T(S["slogan_par"], "p", "slogan")}
        {T(S["hero"]["lead"], "p", "lead")}
        <div class="acoes">
          <a class="btn grande" href="{JOGO}">{T(L("Jogar agora", "Play now"))}</a>
          <a class="btn couro grande" href="#jornada">{T(L("Ver a ementa", "See the syllabus"))}</a>
        </div>
        <p class="status">{T(L("Grátis, sem instalar nada e com a primeira missão sem conta. Roda no navegador.", "Free, nothing to install, and the first mission needs no account. Runs in the browser."))}</p>
      </div>
      {widget_html}
    </div>
    <ul class="stats">{stats_html}</ul>
  </section>

  <section id="sobre" class="faixa">
    <div class="wrap sobre placa-areia">
      <div class="revela">{T(L("Sobre o curso", "About the course"), "p", "kicker")}{T(S["sobre"]["texto"], "p", "sobre-txt")}</div>
      <dl class="revela">
        <div>{T(L("Para quem é", "Who it is for"), "dt")}{T(S["sobre"]["publico"], "dd")}</div>
        <div>{T(L("Lugar na coleção", "Place in the collection"), "dt")}{T(S["sobre"]["lugar"], "dd")}</div>
        <div>{T(L("No jogo", "In the game"), "dt")}{T(L(f"{n_mundos} mundos, {n_missoes} missões ({n_oficinas} delas oficinas de código), um projeto final e certificado. Nº {S['num']:02d} da coleção, {S['linha']}.", f"{n_mundos} worlds, {n_missoes} missions ({n_oficinas} of them code workshops), a final project and a certificate. No. {S['num']:02d} in the collection, {S['linha']}."), "dd")}</div>
      </dl>
    </div>
  </section>

  <section id="jornada" class="faixa">
    <div class="wrap">
      <div class="cabeca placa-areia">
        <h2><small>{T(L("A jornada · ementa", "The journey · syllabus"))}</small>{T(S["jornada"]["titulo"])}</h2>
        {T(S["jornada"]["texto"], "p", "intro")}
        {T(L(f"São {n_mundos} câmaras em {n_atos} camadas de areia. {S['jornada']['toque']['pt']} para ver a missão, as três missões e o que você sai sabendo.", f"{n_mundos} chambers in {n_atos} layers of sand. {S['jornada']['toque']['en']} to see its mission, its three missions and what you leave able to do."), "p", "intro dica")}
      </div>
{mapa_html}
    </div>
  </section>

  <section id="missao" class="faixa">
    <div class="wrap">
      <div class="cabeca placa-areia">
        <h2><small>{T(L("Ciclo de jogo", "Game loop"))}</small>{T(L("Como funciona uma missão", "How a mission works"))}</h2>
      </div>
      <ol class="ciclo">{ciclo_html}</ol>
{oficina_html}
{missao_html}
    </div>
  </section>

  <section id="personagens" class="faixa">
    <div class="wrap">
      <div class="cabeca placa-areia">
        <h2><small>{T(L("Personagens", "Characters"))}</small>{T(S["personagens_titulo"])}</h2>
      </div>
      <ul class="pers">{pers_html}
      </ul>
    </div>
  </section>

  <section id="projeto" class="faixa">
    <div class="wrap projeto-final">
      <div class="final-txt placa-areia revela">
        <span class="final-boca" aria-hidden="true"><img src="../img/camara-cheia.webp" alt="" width="150" height="104" loading="lazy">{icone("balanca")}</span>
        <h2><small>{T(L("Projeto final", "Final project"))}</small>{T(S["projeto"]["titulo"])}</h2>
        {T(S["projeto"]["texto"], "p")}
      </div>
      <div class="rubrica-caixa camara-escura revela">
        {T(L("Como o domínio é medido", "How mastery is measured"), "p", "kicker")}
        <ul class="rubrica">{rub_html}</ul>
        {T(S["rubrica_nota"], "p", "nota")}
      </div>
    </div>
    <div class="wrap no-jogo">
      <h2 class="nj-tit">{T(NJ["titulo"])}</h2>
      <ul class="nj">{nj_html}</ul>
      <p class="nj-acao"><a class="btn grande" href="{JOGO}">{T(L("Jogar agora", "Play now"))}</a></p>
    </div>
  </section>

  <section id="principios" class="faixa">
    <div class="wrap principios">
      <h2><small>{T(L("Princípios", "Principles"))}</small>{T(S["principios_titulo"])}</h2>
      <ul class="princ">{princ_html}</ul>
    </div>
  </section>
</main>

<footer class="rodape">
  <div class="wrap rodape-in">
    <img class="rodape-ruth" src="../img/ruth.webp" alt="" width="410" height="200" loading="lazy">
    <div>
    <p><a class="marca" href="{JOGO}">{e(base)}<b>{e(suf)}</b></a></p>
    {T(L(f"{nome} faz parte da Code Fauna, uma coleção gratuita e open source de jogos para aprender tecnologia. O jogo é gratuito, roda no navegador e tem a primeira missão sem conta.", f"{nome} is part of Code Fauna, a free and open source collection of games to learn technology. The game is free, runs in the browser and the first mission needs no account."), "p")}
    <p class="links"><a href="{JOGO}">{T(L("Jogar", "Play"))}</a><a href="./" aria-current="page">{T(L("Ementa", "Syllabus"))}</a><a href="../aulas/">{T(L("Aulas para ler", "Lessons to read"))}</a><a href="/code-fauna/">{T(L("Todos os jogos da Code Fauna", "All Code Fauna games"))}</a><a href="/code-fauna/privacidade/">{T(L("Privacidade", "Privacy"))}</a><a href="/code-fauna/termos/">{T(L("Termos de uso", "Terms of use"))}</a><a href="https://github.com/YUCAVALCANTE/{S["slug"]}">{T(L("Código no GitHub", "Code on GitHub"))}</a><a href="https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/{S["slug"]}.md">{T(L("Documento de design (GDD)", "Design document (GDD)"))}</a></p>
    <p class="licenca">{T(L("Código sob", "Code under"))} <span class="sem-quebra">AGPL-3.0</span>{T(L(", conteúdo e arte sob", ", content and art under"))} <span class="sem-quebra">CC BY-NC-SA 4.0</span>.</p>
    </div>
  </div>
</footer>
<script src="../js/site.js?v={V}"></script>
</body>
</html>
'''
pagina = sem_quebra_hifen(pagina)

arq = RAIZ / "ementa" / "index.html"
arq.parent.mkdir(exist_ok=True)
if "--conferir" in sys.argv:
    if not arq.exists() or arq.read_text(encoding="utf-8") != pagina:
        sys.exit("ementa/index.html desatualizado: rode python3 scripts/gerar.py")
    print("ementa/index.html em dia com conteudo/.")
else:
    arq.write_text(pagina, encoding="utf-8")
    print(f"ementa/index.html gerado: {n_mundos} mundos, {n_missoes} missões, {n_atos} atos.")

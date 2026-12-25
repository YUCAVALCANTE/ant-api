#!/usr/bin/env python3
"""Gera todas as imagens do jogo Ant.api em img/, a partir dos desenhos em SVG (areia.py, bichos.py, cena.py, texturas.py).
Cada desenho vira um HTML, o Chromium do Playwright renderiza em PNG (render-lote.cjs, um navegador só para tudo)
e o Pillow converte para webp, jpg ou png no tamanho certo. Pode rodar de novo quando a arte mudar:

    python3 ferramentas/arte/renderizar.py            # tudo
    python3 ferramentas/arte/renderizar.py ada tico   # só as imagens cujo nome começa assim
"""
import json
import math
import random
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
IMG = RAIZ / "img"
FONTES = RAIZ / "fontes"
sys.path.insert(0, str(AQUI))

from PIL import Image  # noqa: E402

from areia import (defs, areia, linha, suave, mistura, graos, CREME, OCRE, TERRA, HUMUS, FOLHA, TUNEL, TINTA)  # noqa: E402
from bichos import ada, tico, ruth  # noqa: E402
from cena import cena, cena_cel, fungo  # noqa: E402
import texturas  # noqa: E402

FONTES_CSS = "".join(
    f"@font-face{{font-family:'{fam}';font-weight:{p};src:url('file://{FONTES / arq}')}}"
    for fam, p, arq in (("JetBrains Mono", 400, "jetbrains-mono-latin-400-normal.woff2"), ("JetBrains Mono", 700, "jetbrains-mono-latin-600-normal.woff2"),
                        ("Bricolage", 800, "bricolage-grotesque-latin-800-normal.woff2"), ("Inter", 600, "inter-latin-600-normal.woff2"),
                        ("Inter", 400, "inter-latin-400-normal.woff2")))

TRABALHOS = {}   # nome → dados (o último pedido com o mesmo nome vale)


def sv(vb, w, h, c):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">{c}</svg>'


def foto(nome, conteudo, w, h, esc=1, transp=True, fmt="webp", q=86, sem_perda=None, saida=None, html=False):
    """registra uma imagem. conteudo é um <svg> (ou o corpo de um HTML, com html=True).
    w × h é o tamanho em CSS; o arquivo sai com w·esc × h·esc pixels (ou no tamanho de saida=(W, H))."""
    if sem_perda is None:
        sem_perda = nome.startswith(("grao", "borda"))
    TRABALHOS[nome] = dict(conteudo=conteudo, w=w, h=h, esc=esc, transp=transp, fmt=fmt, q=q, sem_perda=sem_perda, saida=saida, html=html)


# ---------------------------------------------------------------- bichos e cenas
def bichos():
    foto("ada", sv("-150 -200 290 260", 290, 260, defs("a", .6) + ada("a")), 290, 260, 2)
    foto("ada-corpo", sv("-150 -200 290 260", 290, 260, defs("ac", .6) + ada("ac", "normal", "corpo")), 290, 260, 2)
    for pose in ("normal", "feliz", "pensa", "murcha"):
        if pose != "normal":   # no acerto a cabeça sobe com a folha; no erro, baixa
            foto(f"ada-corpo-{pose}", sv("-150 -200 290 260", 290, 260, defs("ac", .6) + ada("ac", pose, "corpo")), 290, 260, 2)
        foto(f"ada-antenas-{pose}", sv("-150 -200 290 260", 290, 260, defs("an", .6) + ada("an", pose, "antenas")), 290, 260, 2)
    foto("tico", sv("-70 -75 190 110", 190, 110, defs("t", .6) + tico("t")), 190, 110, 2)
    foto("ruth", sv("-85 -75 205 100", 205, 100, defs("r", .6) + ruth("r")), 205, 100, 2)


def cenas():
    foto("cena-fundo", sv("0 0 1440 860", 1440, 860, cena("cn", com_ada=False)), 1440, 860, 1, False, q=84)
    foto("cena-fundo-cel", sv("0 0 860 1000", 860, 1000, cena_cel("cc")), 860, 1000, 1, False, q=84)


# ---------------------------------------------------------------- retratos: medalhões redondos de areia
def ondas(y, amp, seed, w=72):
    r = random.Random(seed)
    pts = [(x, y + amp * math.sin(x / 9 + seed) + r.uniform(-1, 1)) for x in range(-4, w + 8, 6)]
    return pts


def faixas_redondas(k, cores, ys, seed):
    s = ""
    for i, cor in enumerate(cores):
        cima = ondas(ys[i], 2.4, seed + i) if i else [(-4, -4), (80, -4)]
        d = suave(cima) + " L80,80 L-4,80Z" if i else "M-4,-4 H80 V80 H-4Z"
        s += areia(k, d, cor)
        if i:
            s += mistura(cima, cores[i - 1], seed + 30 + i, n=3, faixa=2)
    return s


def retratos():
    pos = {"ada": ("translate(34,40) scale(.36) translate(-50,48)", ada, (ANIL_C := "#a7c2d2", CREME, OCRE)),
           "tico": ("translate(35,44) scale(.4) translate(-8,18)", tico, (ANIL_C, OCRE, TERRA)),
           "ruth": ("translate(36,42) scale(.66) translate(-62,-4)", ruth, (CREME, OCRE, HUMUS))}
    for nome, (tf, fn, cores) in pos.items():
        k = "rt" + nome[:2]
        c = defs(k, .5)
        c += f'<clipPath id="{k}-m"><circle cx="36" cy="36" r="30.5"/></clipPath>'
        c += f'<circle cx="36" cy="37.5" r="35" fill="#1f140c" opacity=".35" filter="url(#{k}-som)"/>'
        c += f'<g clip-path="url(#{k}-m)">' + faixas_redondas(k, cores, (0, 30, 50), 7 + len(nome))
        c += f'<g transform="{tf}">{fn(k)}</g></g>'
        c += f'<circle cx="36" cy="36" r="32.5" fill="none" stroke="{HUMUS}" stroke-width="6" filter="url(#{k}-ar)"/>'
        c += f'<circle cx="36" cy="36" r="29.6" fill="none" stroke="#a57b4f" stroke-width="1.6" opacity=".9" filter="url(#{k}-fino)"/>'
        foto(f"retrato-{nome}", sv("0 0 72 72", 72, 72, c), 72, 72, 2)


# ---------------------------------------------------------------- câmaras do mapa (vistas em corte)
def camaras():
    W, H = 150, 104
    for estado in ("fechada", "aberta", "cheia"):
        k = "cm" + estado[:3]
        ext = texturas.blob(W / 2, H / 2, W / 2 - 6, H / 2 - 6, 31, .03, 2.5)
        inn = texturas.blob(W / 2, H / 2 + 2, W / 2 - 19, H / 2 - 18, 32, .035, 2.5)
        c = defs(k, .7)
        c += f'<path d="{ext}" fill="#1f140c" opacity=".28" transform="translate(0,3)" filter="url(#{k}-som)"/>'
        c += f'<path d="{ext}" fill="#6e4c33" filter="url(#{k}-ar)"/>'
        c += f'<path d="{ext}" fill="none" stroke="#8a6440" stroke-width="4" filter="url(#{k}-ar)"/>'
        c += f'<clipPath id="{k}-c"><path d="{inn}"/></clipPath>'
        if estado == "fechada":
            # entupida: areia socada dentro, com torrões de duas cores e só um risco escuro onde era o teto
            # (tons escuros e borda bem marcada: lê como "fechada" em cima de qualquer camada, inclusive a creme)
            c += f'<path d="{inn}" fill="#6e5236" stroke="{TINTA}" stroke-width="3.2" filter="url(#{k}-ar)"/>'
            c += f'<g clip-path="url(#{k}-c)">'
            r = random.Random(5)
            for _ in range(16):
                x, y = r.uniform(24, 126), r.uniform(26, 84)
                rx, ry = r.uniform(6, 13), r.uniform(4, 8)
                c += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{r.choice(("#8f7048", "#5a4029", "#7d5f3e", "#4e3824"))}" filter="url(#{k}-ar)"/>'
            c += graos(k, 20, 20, 110, 70, "#2f1f14", 46, 9, (.8, 1.6))
            c += f'<path d="M30,34 C55,26 95,26 120,34" fill="none" stroke="#3a2719" stroke-opacity=".45" stroke-width="3" stroke-linecap="round" filter="url(#{k}-fino)"/></g>'
        else:
            c += f'<path d="{inn}" fill="#9a744e" stroke="#9a744e" stroke-width="3" filter="url(#{k}-ar)"/>'
            c += f'<path d="{inn}" fill="{TUNEL}" filter="url(#{k}-ar)"/>'
            c += f'<g clip-path="url(#{k}-c)"><rect x="0" y="18" width="{W}" height="14" fill="#1f140c" opacity=".5" filter="url(#{k}-som)"/>'
            c += f'<rect x="0" y="{H - 30}" width="{W}" height="12" fill="#5a3d27" filter="url(#{k}-ar)"/>'
            if estado == "cheia":
                c += fungo(k, 75, 76, 42, 17, seed=4)
                for j, (x, y, rot) in enumerate(((34, 74, -20), (104, 72, 15), (118, 76, 40))):
                    c += f'<g transform="translate({x},{y}) rotate({rot})">' + areia(k, "M-8,4 C-6,-6 6,-8 10,0 C4,2 -2,4 -8,4Z", ("#7f9e48", FOLHA, "#93ae5a")[j]) + '</g>'
            c += '</g>'
        foto(f"camara-{estado}", sv(f"0 0 {W} {H}", W, H, c), W, H, 2)


# ---------------------------------------------------------------- folhas do sumário e selos de argila
FOLHA_D = ("M92,-30 C110,-70 106,-118 76,-146 L72,-142 L70,-150 L64,-150 L60,-158 C40,-170 12,-174 -10,-170 L-14,-164 L-22,-166 L-30,-160 "
           "C-8,-140 26,-112 54,-90 C72,-74 86,-54 92,-30Z")


def folhas():
    tf = "translate(36,37) scale(.37) translate(-40,102)"
    for estado in ("cheia", "vazia"):
        k = "fo" + estado[:2]
        c = defs(k, .5) + f'<g transform="{tf}">'
        if estado == "cheia":
            c += f'<path d="{FOLHA_D}" fill="#1f140c" opacity=".3" transform="translate(4,6)" filter="url(#{k}-som)"/>'
            c += areia(k, FOLHA_D, FOLHA) + areia(k, "M92,-30 C110,-70 106,-118 76,-146 C82,-112 84,-80 80,-56Z", "#7f9e48")
            c += linha(k, "M90,-36 C70,-90 40,-140 -18,-164", "#4b6424", 4)
            for a, b in (((-14, -152), (30, -156)), ((6, -136), (58, -146)), ((26, -120), (76, -126)), ((44, -104), (88, -102)), ((62, -88), (96, -78))):
                c += linha(k, f"M{a[0]},{a[1]} C{(a[0] + b[0]) / 2},{a[1] - 10} {b[0] - 6},{b[1] + 2} {b[0]},{b[1]}", "#566f2a", 3)
        else:
            # o lugar da folha ainda vazio: a marca dela cavada na areia, com a borda esfarelando
            c += f'<path d="{FOLHA_D}" fill="#8a6440" stroke="#8a6440" stroke-width="16" stroke-linejoin="round" filter="url(#{k}-ar)"/>'
            c += f'<path d="{FOLHA_D}" fill="{TUNEL}" filter="url(#{k}-ar)"/>'
            c += linha(k, "M90,-36 C70,-90 40,-140 -18,-164", "#5a3d27", 5)
        c += '</g>'
        foto(f"folha-{estado}", sv("0 0 72 72", 72, 72, c), 72, 72, 2)


def selos():
    for estado, (base, borda, fundo, luz) in (("aceso", (TERRA, "#d27a45", "#9c4426", "#e8a066")), ("apagado", ("#6e5a48", "#86705a", "#5e4c3c", "#7e6a56"))):
        k = "se" + estado[:2]
        ext = texturas.blob(40, 40, 33, 32, 41, .03, 2.1)
        inn = texturas.blob(40, 41, 24, 23, 42, .035, 2.1)
        c = defs(k, .6)
        c += f'<path d="{ext}" fill="#1f140c" opacity=".4" transform="translate(1.5,4)" filter="url(#{k}-som)"/>'
        c += f'<path d="{ext}" fill="{base}" filter="url(#{k}-ar)"/>'
        c += f'<path d="M14,30 C20,16 34,9 48,10" fill="none" stroke="{luz}" stroke-width="4" stroke-linecap="round" filter="url(#{k}-fino)"/>'
        c += f'<path d="{inn}" fill="{fundo}" stroke="{borda}" stroke-width="2.4" filter="url(#{k}-ar)"/>'
        c += f'<path d="M24,30 C30,24 40,21 50,22" fill="none" stroke="#1f140c" stroke-opacity=".35" stroke-width="3" stroke-linecap="round" filter="url(#{k}-fino)"/>'
        if estado == "apagado":
            c += f'<path d="M58,20 L52,30 L55,36 M20,56 L27,50" fill="none" stroke="#3e3024" stroke-width="1.4" stroke-linecap="round" filter="url(#{k}-fino)"/>'
        foto(f"selo-{estado}", sv("0 0 80 80", 80, 80, c), 80, 80, 2)
    # o selo de cera do diário: borda de cera escorrida e, no meio, o caderno com a folha GRAVADOS na cera
    # (sulco escuro com a luz batendo na borda de baixo, como um carimbo apertado), não um círculo liso
    k = "sd"
    ext = texturas.blob(40, 40, 34, 33, 51, .06, 2.0, 22)
    inn = texturas.blob(40, 41, 25, 24, 52, .04, 2.1)
    c = defs(k, .6)
    c += f'<path d="{ext}" fill="#1f140c" opacity=".45" transform="translate(1.5,4)" filter="url(#{k}-som)"/>'
    for x, y, r in ((9, 52, 5), (70, 22, 4.5), (64, 68, 4), (14, 18, 3.5)):   # pingos de cera escorridos na borda
        c += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{TERRA}" filter="url(#{k}-ar)"/>'
    c += f'<path d="{ext}" fill="{TERRA}" filter="url(#{k}-ar)"/>'
    c += f'<path d="M12,34 C16,20 30,9 46,9" fill="none" stroke="#e39a63" stroke-width="3.6" stroke-linecap="round" opacity=".8" filter="url(#{k}-fino)"/>'
    c += f'<path d="{inn}" fill="#a54a28" stroke="#8a3a1c" stroke-width="2.2" filter="url(#{k}-ar)"/>'
    c += f'<path d="{inn}" fill="none" stroke="#d27a45" stroke-width="1.6" transform="translate(.8,1.6)" opacity=".7" filter="url(#{k}-fino)"/>'
    # o desenho gravado: caderno aberto (duas páginas, lombada) com uma folha de saúva por cima
    cad = "M24,30 C30,27 36,27 40,30 C44,27 50,27 56,30 L56,53 C50,50 44,50 40,53 C36,50 30,50 24,53Z M40,30 L40,53"
    fol = "M33,46 C33,36 42,29 52,28 C52,38 45,46 33,46Z M34,45 L49,31"
    for d in (cad, fol):
        c += f'<path d="{d}" fill="none" stroke="#f0a26c" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round" transform="translate(.9,1.4)" opacity=".85" filter="url(#{k}-fino)"/>'
        c += f'<path d="{d}" fill="none" stroke="#5a1f0c" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" filter="url(#{k}-fino)"/>'
    c += f'<path d="M30,35 L36,34 M30,40 L36,39 M44,40 L50,39" fill="none" stroke="#5a1f0c" stroke-width="1.6" stroke-linecap="round" opacity=".8" filter="url(#{k}-fino)"/>'
    foto("selo-diario", sv("0 0 80 80", 80, 80, c), 80, 80, 2)


# ---------------------------------------------------------------- ícones, capa para redes e favicon
def estratos_quadrados(k, w, h, cores, seed):
    s = ""
    n = len(cores)
    for i, cor in enumerate(cores):
        y = h * i / n
        r = random.Random(seed + i)
        pts = [(x, y + 10 * math.sin(x / 70 + i) + r.uniform(-4, 4)) for x in range(-20, w + 40, 30)] if i else [(-20, -20), (w + 40, -20)]
        s += areia(k, suave(pts) + f" L{w + 40},{h + 20} L-20,{h + 20}Z", cor)
        if i:
            s += mistura(pts, cores[i - 1], seed + 50 + i, n=5, faixa=5)
    return s


def icones():
    k = "ic"
    c = defs(k) + estratos_quadrados(k, 512, 512, (OCRE, CREME, TERRA, HUMUS), 3)
    c += f'<ellipse cx="262" cy="440" rx="200" ry="22" fill="#1f140c" opacity=".35" filter="url(#{k}-som)"/>'
    c += f'<g transform="translate(278,374) scale(1.52)">{ada(k)}</g>'
    foto("icone-512", sv("0 0 512 512", 512, 512, c), 512, 512, 1, False, fmt="png")
    foto("apple-touch-icon", sv("0 0 512 512", 512, 512, c), 512, 512, 1, False, fmt="png", saida=(180, 180))


def og():
    corpo = f'''<style>{FONTES_CSS}
html,body{{margin:0;width:1200px;height:630px;overflow:hidden;background:{HUMUS}}}
.cena{{position:absolute;left:150px;top:-36px;width:1180px;height:705px}}
.lam{{position:absolute;left:0;top:0;width:620px;height:630px}}
.tx{{position:absolute;left:64px;top:96px;width:470px;color:{TINTA}}}
.k{{font:700 22px 'JetBrains Mono';letter-spacing:.06em;text-transform:uppercase;color:#5a2410;margin:0}}
h1{{font:800 132px/1 Bricolage;letter-spacing:-.03em;margin:18px 0 10px}} h1 b{{color:{TERRA}}}
.s{{font:600 33px/1.25 Inter;margin:0 0 22px}} .p{{font:400 24px/1.4 Inter;margin:0;color:#3a2719}}
</style>
{sv("0 0 1440 860", 1180, 705, cena("og", com_ada=True)).replace("<svg ", '<svg class="cena" ', 1)}
{sv("0 0 620 630", 620, 630, defs("ol") + lamina_og("ol")).replace("<svg ", '<svg class="lam" ', 1)}
<div class="tx"><p class="k">Code Fauna · back-end e APIs</p><h1>Ant<b>.api</b></h1>
<p class="s">Construa APIs.<br>Entenda o back-end.</p><p class="p">36 missões, de graça, no navegador, com a saúva Ada.</p></div>'''
    foto("og", corpo, 1200, 630, 1, False, fmt="jpg", q=86, html=True)


def lamina_og(k):
    """a faixa de areia creme da capa, com a borda direita ondulada e as pontas puxadas para dentro do formigueiro"""
    r = random.Random(12)
    pts = [(540 + 26 * math.sin(y / 80) + r.uniform(-6, 6), y) for y in range(-20, 680, 35)]
    d = "M-20,-20 " + " ".join(f"L{x:.1f},{y:.1f}" for x, y in pts) + " L-20,660Z"
    d = "M-20,-20 L" + suave(pts)[1:] + " L-20,660Z"
    s = f'<path d="{d}" fill="#1f140c" opacity=".45" transform="translate(10,0)" filter="url(#{k}-som)"/>'
    s += areia(k, d, CREME)
    pon = ""
    for i in range(2, len(pts) - 1, 2):
        x, y = pts[i]
        a = r.uniform(14, 42); w = r.uniform(6, 12)
        pon += f"M{x - 4:.1f},{y - w / 2:.1f} L{x + a:.1f},{y + r.uniform(-8, 8):.1f} L{x - 4:.1f},{y + w / 2:.1f}Z "
    s += areia(k, pon, CREME)
    s += mistura(pts, OCRE, 77, n=4, faixa=6)
    return s


FAVICON = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="15" fill="{HUMUS}"/>
<path d="M44 33c5-8 4-18-3-24-8-4-18-4-24 1 8 6 17 13 22 19z" fill="{FOLHA}"/>
<path d="M41 10c-6 4-14 7-21 6" fill="none" stroke="#4b6424" stroke-width="2" stroke-linecap="round"/>
<g fill="none" stroke="#e8a066" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">
<path d="M33 38l5 6 1 7M28 38l-1 7-4 6M23 38l-5 6-5 6"/><path d="M45 33l6-6M43 32l3-8"/></g>
<ellipse cx="14" cy="38" rx="8" ry="6" fill="{TERRA}"/><ellipse cx="29" cy="37" rx="8" ry="4.6" fill="#c0622f"/>
<circle cx="22" cy="38" r="2.6" fill="{TERRA}"/><ellipse cx="42" cy="35" rx="7" ry="6.4" fill="{TERRA}"/>
<circle cx="44" cy="33" r="1.6" fill="{TINTA}"/></svg>
'''


# ---------------------------------------------------------------- execução
def principal(filtro=()):
    bichos(); cenas(); retratos(); camaras(); folhas(); selos(); icones(); og()
    texturas.gerar(foto, sv)
    nomes = [n for n in TRABALHOS if not filtro or n.startswith(tuple(filtro))]
    tmp = Path(tempfile.mkdtemp(prefix="ant-arte-"))
    lista = []
    for n in nomes:
        t = TRABALHOS[n]
        corpo = t["conteudo"] if t["html"] else t["conteudo"]
        doc = (f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTES_CSS}html,body{{margin:0;background:transparent}}svg{{display:block}}</style>"
               f"</head><body>{corpo}</body></html>")
        (tmp / f"{n}.html").write_text(doc, encoding="utf-8")
        lista.append({"html": str(tmp / f"{n}.html"), "png": str(tmp / f"{n}.png"), "w": t["w"], "h": t["h"], "s": t["esc"], "omit": t["transp"]})
    (tmp / "lista.json").write_text(json.dumps(lista))
    print(f"renderizando {len(lista)} imagens em {tmp}")
    subprocess.run(["node", str(AQUI / "render-lote.cjs"), str(tmp / "lista.json")], check=True, cwd=str(RAIZ))
    IMG.mkdir(exist_ok=True)
    for n in nomes:
        t = TRABALHOS[n]
        im = Image.open(tmp / f"{n}.png")
        if t["saida"]:
            im = im.resize(t["saida"], Image.LANCZOS)
        if not t["transp"]:
            im = im.convert("RGB")
        if t["fmt"] == "webp":
            destino = IMG / f"{n}.webp"
            im.save(destino, "WEBP", quality=t["q"], lossless=t["sem_perda"], method=6)
        elif t["fmt"] == "jpg":
            destino = IMG / f"{n}.jpg"
            im.convert("RGB").save(destino, "JPEG", quality=t["q"], optimize=True, progressive=True)
        else:
            destino = IMG / f"{n}.png"
            im.save(destino, "PNG", optimize=True)
        print(f"  {destino.relative_to(RAIZ)}  {im.size[0]}×{im.size[1]}  {destino.stat().st_size // 1024} KB")
    (IMG / "favicon.svg").write_text(FAVICON, encoding="utf-8")


if __name__ == "__main__":
    principal(sys.argv[1:])

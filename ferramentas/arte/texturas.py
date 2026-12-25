"""Texturas de areia das telas do Ant.api: grão, fundo de camadas, bordas que esfarelam (máscaras), a câmara do caso,
as bocas de galeria das respostas, o poço e os ramos. Chamado por renderizar.py, que grava tudo em img/.
    python3 ferramentas/arte/renderizar.py      (gera todas as imagens do jogo)"""
import random, math
from areia import *
from cena import cena


def blob(cx, cy, rx, ry, seed, jit=.05, e=3.2, n=40):
    r = random.Random(seed); pts = []
    for i in range(n):
        a = 2*math.pi*i/n
        # forma de câmara: mais reta embaixo (chão), abaulada em cima
        x = cx + rx*math.copysign(abs(math.cos(a))**(2/e), math.cos(a))
        y = cy + ry*math.copysign(abs(math.sin(a))**(2/(e if math.sin(a)>0 else min(e, 2.4))), math.sin(a))
        k = 1 + r.uniform(-jit, jit)
        pts.append((cx + (x-cx)*k, cy + (y-cy)*k))
    pts.append(pts[0])
    return suave(pts) + "Z"


def estadio(x0, y0, x1, y1, seed, jit=1.6):
    # galeria cavada: corpo comprido com as duas pontas arredondadas, borda levemente irregular
    r = random.Random(seed); h = (y1 - y0) / 2; cy = y0 + h
    pts = []
    for i in range(24):                      # de cima, da esquerda para a direita
        x = x0 + h + (x1 - x0 - 2 * h) * i / 23
        pts.append((x, y0 + r.uniform(-jit, jit)))
    for i in range(1, 12):                   # ponta direita
        a = -math.pi / 2 + math.pi * i / 12
        pts.append((x1 - h + h * math.cos(a), cy + h * math.sin(a)))
    for i in range(24):
        x = x1 - h - (x1 - x0 - 2 * h) * i / 23
        pts.append((x, y1 + r.uniform(-jit, jit)))
    for i in range(1, 12):                   # ponta esquerda
        a = math.pi / 2 + math.pi * i / 12
        pts.append((x0 + h + h * math.cos(a), cy + h * math.sin(a)))
    pts.append(pts[0])
    return suave(pts) + "Z"


def gerar(foto, sv):
    g = '''<defs><filter id="g" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="1" seed="11" stitchTiles="stitch" result="g"/>
    <feColorMatrix in="g" type="matrix" values="0 0 0 0 .12  0 0 0 0 .07  0 0 0 0 .03  -3.2 0 0 0 1.55" result="e"/>
    <feColorMatrix in="g" type="matrix" values="0 0 0 0 1  0 0 0 0 .97  0 0 0 0 .9  3.4 0 0 0 -2.05" result="c"/>
    <feComponentTransfer in="e" result="e2"><feFuncA type="linear" slope=".45"/></feComponentTransfer>
    <feComponentTransfer in="c" result="c2"><feFuncA type="linear" slope=".5"/></feComponentTransfer>
    <feMerge><feMergeNode in="e2"/><feMergeNode in="c2"/></feMerge></filter></defs><rect width="256" height="256" filter="url(#g)"/>'''
    foto("grao", sv("0 0 256 256",256,256,g),256,256)
    # grão leve: os mesmos pontinhos, mais fracos (para as faixas de areia clara com texto em cima)
    foto("grao-leve", sv("0 0 256 256",256,256,g.replace('slope=".45"', 'slope=".22"').replace('slope=".5"', 'slope=".26"')),256,256)
    # borda de areia que esfarela (para a máscara da lâmina): de cima e de baixo, com pontas embaixo
    from areia import faixa, suave, pontas
    cima = faixa(0, 1200, 22, 7, 3, 40)
    d = suave(cima) + " L1200,60 L0,60Z"
    foto("borda-cima", sv("0 0 1200 60",1200,60,defs("bc")+f'<path d="{d}" fill="#000" filter="url(#bc-fino)"/>'),1200,60)
    baixo = faixa(0, 1200, 26, 7, 5, 40)
    d2 = "M0,0 L1200,0 L1200,26 " + suave(list(reversed(baixo)))[1:].replace("M","L",1) + "Z"
    foto("borda-baixo", sv("0 0 1200 90",1200,90,defs("bb")+f'<path d="{d2}" fill="#000" filter="url(#bb-fino)"/><path d="{pontas(baixo, 9, alt=(4,12), largura=(5,10), cada=5)}" fill="#000" filter="url(#bb-fino)"/>'),1200,90)
    # câmaras escavadas para as telas: contorno irregular, parede de espessura variável, vão escuro com sombra no teto e chão de areia
    import math, random
    def camara_img(nome, W, H, seed, parede=(14, 24), e=3.2, jit=(.025, .03)):
        k = "q" + nome.replace("-", "")[:6]
        m = parede[1] + 6
        ext = blob(W/2, H/2, W/2 - 6, H/2 - 6, seed, jit[0], e)
        inn = blob(W/2, H/2 + 2, W/2 - m, H/2 - m, seed + 1, jit[1], e)
        c = defs(k, .8)
        c += f'<path d="{ext}" fill="#8a6440" filter="url(#{k}-ar)"/>'
        c += f'<path d="{ext}" fill="none" stroke="#a57b4f" stroke-width="6" filter="url(#{k}-ar)"/>'
        c += f'<path d="{inn}" fill="#3a2719" filter="url(#{k}-ar)"/>'
        c += f'<clipPath id="{k}-c"><path d="{inn}"/></clipPath><g clip-path="url(#{k}-c)">'
        c += f'<rect x="0" y="{m - 6}" width="{W}" height="{min(26, H*.12)}" fill="#1f140c" opacity=".55" filter="url(#{k}-som)"/>'
        c += f'<rect x="0" y="{H - m - 10}" width="{W}" height="14" fill="#5a3d27" filter="url(#{k}-ar)"/></g>'
        foto(nome, sv(f"0 0 {W} {H}", W, H, c), W, H, 1)
    camara_img("camara-caso", 1090, 330, 3)
    camara_img("camara-caso-cel", 360, 600, 5, (10, 16))
    camara_img("boca", 900, 84, 7, (8, 13))
    camara_img("boca-cel", 330, 96, 9, (7, 11))
    def boca_img(nome, W, H, seed, parede="#4b3221", aceso=None, fundo="#3a2719"):
        k = "b" + nome.replace("-", "")[:6]
        m = 12
        ext = estadio(4, 4, W - 4, H - 4, seed)
        inn = estadio(m, m, W - m, H - m, seed + 1)
        c = defs(k, .8)
        c += f'<path d="{ext}" fill="{aceso or parede}" filter="url(#{k}-ar)"/>'
        c += f'<path d="{inn}" fill="#6e4f36" stroke="#6e4f36" stroke-width="4" filter="url(#{k}-ar)"/>'
        c += f'<path d="{inn}" fill="{fundo}" filter="url(#{k}-ar)"/>'
        c += f'<clipPath id="{k}-c"><path d="{inn}"/></clipPath><g clip-path="url(#{k}-c)"><rect x="0" y="{H - m - 9}" width="{W}" height="10" fill="#5a3d27" filter="url(#{k}-ar)"/></g>'
        foto(nome, sv(f"0 0 {W} {H}", W, H, c), W, H, 1)
    boca_img("boca", 1000, 80, 7)
    boca_img("boca-sel", 1000, 80, 7, aceso="#e3b955", fundo="#4d3524")
    boca_img("boca-cel", 340, 96, 9)
    boca_img("boca-cel-sel", 340, 96, 9, aceso="#e3b955", fundo="#4d3524")
    camara_img("camara-cel-a", 360, 210, 5, (10, 16))
    camara_img("camara-cel-b", 360, 300, 11, (10, 16), 2.3, (.04, .045))
    # poço: túnel vertical de areia que sai de uma boca no piso da câmara e acaba num fundo arredondado
    k = "pz"
    c = defs(k, .8) + tunel(k, "M45,-20 C34,90 58,180 44,250 C38,300 50,340 45,378", 28)
    foto("poco", sv("0 0 90 400", 90, 400, c), 90, 400, 1)

    # ramos: galerias curtas com a mesma borda irregular das respostas (horizontal e vertical)
    boca_img("ramo", 90, 40, 21)
    def boca_v(nome, W, H, seed):
        k = "v" + nome.replace("-", "")[:6]
        ext = blob(W/2, H/2, W/2 - 4, H/2 - 2, seed, .03)
        inn = blob(W/2, H/2, W/2 - 12, H/2 + 4, seed + 1, .03)
        c = defs(k, .8) + f'<path d="{ext}" fill="#4b3221" filter="url(#{k}-ar)"/><path d="{inn}" fill="#6e4f36" stroke="#6e4f36" stroke-width="4" filter="url(#{k}-ar)"/><path d="{inn}" fill="#3a2719" filter="url(#{k}-ar)"/>'
        foto(nome, sv(f"0 0 {W} {H}", W, H, c), W, H, 1)
    boca_v("ramo-v", 44, 60, 23)

    # fundo de camadas que emenda consigo mesmo (repete na vertical): a areia desce até o fim das páginas longas,
    # sem a reta onde a imagem acabava; a primeira e a última camada são da mesma areia vermelha
    from areia import camada, mistura, pontas, faixa, tunel as _tunel
    k = "ft"
    W, H = 1440, 1200
    EST = [(-60, TERRA), (110, CREME), (250, OCRE), (384, HUMUS), (520, TERRA), (660, CREME), (792, OCRE), (930, HUMUS), (1072, TERRA)]
    lin = [[(-60, -80), (1500, -80)]] + [faixa(-60, 1500, y, 20 + (i % 3) * 7, 130 + i) for i, (y, _) in enumerate(EST) if i] + [[(-60, H + 80), (1500, H + 80)]]
    c = defs(k)
    for i, (_, cor) in enumerate(EST):
        c += camada(k, -60, 1500, lin[i], lin[i + 1], cor, 170 + i, com_pontas=False)
    for i in range(1, len(EST)):
        cima, baixo = EST[i - 1][1], EST[i][1]
        c += mistura(lin[i], cima, 190 + i) + mistura(lin[i], baixo, 195 + i)
        c += areia(k, pontas(lin[i], 170 + i, cada=7, largura=(5, 12), alt=(6, 24)), cima)
        c += areia(k, pontas(lin[i], 370 + i, cada=14, largura=(4, 7), alt=(30, 56)), cima)
        c += areia(k, pontas(lin[i], 270 + i, cada=8, sentido=-1, alt=(5, 16), largura=(5, 11)), baixo)
    foto("fundo-tile", sv(f"0 0 {W} {H}", W, H, c), W, H, 1, False, q=74)

    # a toca da Ada no fim das páginas: uma câmara em corte, inteira, sem tocos de túnel cortados dos lados
    # (só uns grãos da parede esfarelando em volta, para ela assentar na areia)
    k = "tc"
    W, H = 420, 240
    c = defs(k, .8)
    c += graos(k, 40, 150, 40, 70, "#8a6440", 26, 81, (1.2, 2.8)) + graos(k, 340, 140, 40, 80, "#8a6440", 26, 82, (1.2, 2.8))
    ext = blob(W / 2, H / 2 + 6, 150, 100, 61, .03, 3.0)
    inn = blob(W / 2, H / 2 + 10, 128, 80, 62, .035, 3.0)
    c += f'<path d="{ext}" fill="#1f140c" opacity=".3" transform="translate(0,4)" filter="url(#{k}-som)"/>'
    c += f'<path d="{ext}" fill="#8a6440" filter="url(#{k}-ar)"/><path d="{ext}" fill="none" stroke="#a57b4f" stroke-width="6" filter="url(#{k}-ar)"/>'
    c += f'<path d="{inn}" fill="{TUNEL}" filter="url(#{k}-ar)"/>'
    c += f'<clipPath id="{k}-c"><path d="{inn}"/></clipPath><g clip-path="url(#{k}-c)">'
    c += f'<rect x="0" y="40" width="{W}" height="22" fill="#1f140c" opacity=".55" filter="url(#{k}-som)"/>'
    c += f'<path d="M60,{H - 52} C150,{H - 64} 270,{H - 64} 360,{H - 52} L360,{H} L60,{H}Z" fill="#5a3d27" filter="url(#{k}-ar)"/>'
    for j, (x, y, rot) in enumerate(((112, H - 60, -20), (300, H - 58, 25), (322, H - 62, 60))):
        c += f'<g transform="translate({x},{y}) rotate({rot})">' + areia(k, "M-8,4 C-6,-6 6,-8 10,0 C4,2 -2,4 -8,4Z", ("#7f9e48", FOLHA, "#93ae5a")[j]) + '</g>'
    c += '</g>'
    foto("toca", sv(f"0 0 {W} {H}", W, H, c), W, H, 2)

    # a trilha: o túnel que continua embaixo das perguntas curtas, com formigas carregando folhas (emenda na horizontal)
    from bichos import ada as _ada
    k = "tr"
    W, H = 1200, 170
    c = defs(k, .8)
    d = "M-80,96 " + " ".join(f"C{x + 50},{96 + 10 * (-1) ** (i)} {x + 100},{96 + 10 * (-1) ** (i)} {x + 150},96" for i, x in enumerate(range(-80, 1280, 150)))
    c += _tunel(k, d, 72, parede="#6e4c33")
    for j, x in enumerate((90, 380, 660, 960)):
        y = 116 + (j % 2) * 2
        c += defs(f"{k}{j}", .6) + f'<g transform="translate({x},{y}) scale(.36)">' + _ada(f"{k}{j}") + '</g>'
    c += graos(k, 0, 112, W, 10, "#5a3d27", 60, 91, (1, 2.2))
    foto("trilha", sv(f"0 0 {W} {H}", W, H, c), W, H, 1)
    # no fim da missão: a câmara do jardim se enchendo de folhas (fica por cima da trilha, no meio)
    k = "tf"
    W, H = 460, 200
    c = defs(k, .8)
    ext = blob(W / 2, H / 2 + 6, 190, 82, 91, .03, 3.0)
    inn = blob(W / 2, H / 2 + 10, 166, 64, 92, .035, 3.0)
    c += f'<path d="{ext}" fill="#1f140c" opacity=".3" transform="translate(0,4)" filter="url(#{k}-som)"/>'
    c += f'<path d="{ext}" fill="#8a6440" filter="url(#{k}-ar)"/><path d="{ext}" fill="none" stroke="#a57b4f" stroke-width="6" filter="url(#{k}-ar)"/>'
    c += f'<path d="{inn}" fill="{TUNEL}" filter="url(#{k}-ar)"/>'
    c += f'<clipPath id="{k}-c"><path d="{inn}"/></clipPath><g clip-path="url(#{k}-c)">'
    c += f'<rect x="0" y="36" width="{W}" height="20" fill="#1f140c" opacity=".55" filter="url(#{k}-som)"/>'
    r = random.Random(93)
    for j in range(24):   # o monte de pedaços de folha cortados, um por cima do outro, crescendo do meio do chão
        x = 120 + r.random() * 220; y = 170 - r.random() * 50 * (1 - abs(x - 230) / 150) - j * .6
        cor = (FOLHA, "#7f9e48", "#93ae5a", "#5d7a2f")[j % 4]
        c += (f'<g transform="translate({x:.0f},{y:.0f}) rotate({r.uniform(-80, 80):.0f}) scale({r.uniform(2.6, 3.4):.2f})">'
              + f'<path d="M-9,4 C-7,-7 7,-9 11,0 C4,3 -3,5 -9,4Z" fill="#2f4514" transform="translate(.6,.8)" filter="url(#{k}-fino)"/>'
              + areia(k, "M-9,4 C-7,-7 7,-9 11,0 C4,3 -3,5 -9,4Z", cor)
              + f'<path d="M-7,3 C-2,0 4,-2 10,0" fill="none" stroke="#3d5a1a" stroke-width=".8" opacity=".8"/></g>')
    # uma operária chegando com mais uma folha
    c += defs("tfa", .6) + f'<g transform="translate(118,150) scale(.36)">' + _ada("tfa") + '</g>'
    c += '</g>'
    foto("trilha-fim", sv(f"0 0 {W} {H}", W, H, c), W, H, 1)

    # o que a Ada sente, desenhado ao lado dela (aparece mesmo com "reduzir movimento"):
    # festa no acerto (pedacinhos de folha e brilhos de areia), dúvida quando pensa, gota quando erra
    k = "em"
    c = defs(k, .5)
    for j, (x, y, rot, cor) in enumerate(((22, 46, -30, FOLHA), (52, 22, 15, "#93ae5a"), (80, 44, 60, "#7f9e48"))):
        c += f'<g transform="translate({x},{y}) rotate({rot}) scale(1.5)">' + areia(k, "M-8,4 C-6,-6 6,-8 10,0 C4,2 -2,4 -8,4Z", cor) + '</g>'
    for x, y, r in ((36, 14, 5), (70, 8, 4), (94, 24, 4.5), (10, 26, 3.5), (64, 54, 3)):
        c += f'<path d="M{x},{y - r * 2} L{x + r * .5},{y - r * .5} L{x + r * 2},{y} L{x + r * .5},{y + r * .5} L{x},{y + r * 2} L{x - r * .5},{y + r * .5} L{x - r * 2},{y} L{x - r * .5},{y - r * .5}Z" fill="#f2c75c" filter="url(#{k}-fino)"/>'
    foto("ada-festa", sv("0 0 110 70", 110, 70, c), 110, 70, 2)
    c = defs(k, .5)
    c += f'<circle cx="16" cy="58" r="5" fill="{CREME}" filter="url(#{k}-ar)"/><circle cx="30" cy="44" r="7" fill="{CREME}" filter="url(#{k}-ar)"/>'
    c += f'<path d="M40,6 C66,-2 96,8 96,26 C96,44 72,50 58,48 C50,48 42,44 38,38 C30,30 28,12 40,6Z" fill="{CREME}" filter="url(#{k}-ar)"/>'
    c += f'<text x="66" y="40" text-anchor="middle" font-family="Bricolage" font-weight="800" font-size="36" fill="{TERRA}">?</text>'
    foto("ada-duvida", sv("0 0 110 70", 110, 70, c), 110, 70, 2)
    c = defs(k, .5)
    c += f'<path d="M30,8 C38,22 46,32 46,42 C46,52 38,58 30,58 C22,58 14,52 14,42 C14,32 22,22 30,8Z" fill="#a7c2d2" filter="url(#{k}-ar)"/>'
    c += f'<path d="M22,40 C22,34 25,30 28,26" fill="none" stroke="#e8f0f2" stroke-width="3" stroke-linecap="round" filter="url(#{k}-fino)"/>'
    c += f'<path d="M62,30 C68,40 72,46 72,52 C72,58 67,62 62,62 C57,62 52,58 52,52 C52,46 56,40 62,30Z" fill="#86a9c2" opacity=".85" filter="url(#{k}-ar)"/>'
    foto("ada-gota", sv("0 0 110 70", 110, 70, c), 110, 70, 2)




if __name__ == "__main__":
    import renderizar
    renderizar.principal()

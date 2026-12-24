"""A colônia Atlas em corte: um formicário de areia colorida entre dois vidros.
Em cima, o céu de areia azul e o chão com capim; embaixo, as camadas de areia com as pontas puxadas,
e os túneis que as saúvas cavaram ligando as câmaras (cada câmara é um serviço da colônia).
Os pedidos descem pelos túneis como pedaços de folha; o jardim de fungo guarda o que importa;
o lixão, no fundo, recebe o que não deu para processar."""
import random
from areia import (defs, areia, linha, faixa, suave, pontas, camada, graos, mistura, tunel, camara, vidro,
                   CREME, OCRE, TERRA, HUMUS, FOLHA, ANIL, TUNEL)
from bichos import ada, tico, ruth

ESTRATOS = [  # (y médio do topo, cor) de cima para baixo; o último vai até o fim
    (150, OCRE), (250, CREME), (350, TERRA), (452, CREME), (540, OCRE), (640, HUMUS), (744, TERRA)]


def formiguinha(k, x, y, esc=.32, rot=0, folha=True):
    """saúva pequena de longe, levando folha (é a mesma Ada, reduzida)"""
    corpo = ada(k, "normal", folha=folha)
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({esc})">{corpo}</g>'


def fungo(k, cx, cy, rx, ry, seed=3):
    """o jardim de fungo: esponja clara, cheia de bolinhas (as gongilídias), apoiada no chão da câmara"""
    r = random.Random(seed)
    s = areia(k, f"M{cx - rx},{cy + ry * .5} C{cx - rx},{cy - ry} {cx + rx},{cy - ry} {cx + rx},{cy + ry * .5} Z", "#e9dcc0")
    for _ in range(70):
        x = cx + r.uniform(-rx * .85, rx * .85); y = cy + r.uniform(-ry * .55, ry * .45)
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.uniform(2, 4.5):.1f}" fill="#f7efdc" opacity=".9"/>'
        if r.random() < .3:
            s += f'<circle cx="{x + 1:.1f}" cy="{y + 1.5:.1f}" r="1.6" fill="#b39a6e" opacity=".6"/>'
    return s


def galeria(k, cx, cy, rx, ry):
    """a galeria do primeiro plano, encostada no vidro: maior, com a parede mais clara e grossa (outro plano)"""
    d = (f"M{cx - rx},{cy + ry * .3} C{cx - rx * 1.02},{cy - ry * .9} {cx - rx * .3},{cy - ry * 1.08} {cx + rx * .1},{cy - ry * 1.02} "
         f"C{cx + rx * .7},{cy - ry * .98} {cx + rx * 1.04},{cy - ry * .5} {cx + rx},{cy + ry * .3} "
         f"C{cx + rx * .8},{cy + ry * 1.02} {cx - rx * .7},{cy + ry * 1.04} {cx - rx},{cy + ry * .3}Z")
    return (f'<path d="{d}" fill="#8a6440" stroke="#8a6440" stroke-width="30" stroke-linejoin="round" filter="url(#{k}-ar)"/>'
            f'<path d="{d}" fill="none" stroke="#a57b4f" stroke-width="8" stroke-linejoin="round" filter="url(#{k}-ar)"/>'
            f'<path d="{d}" fill="#46301f" filter="url(#{k}-ar)"/>'
            f'<path d="M{cx - rx * .8},{cy + ry * .62} C{cx - rx * .3},{cy + ry * .86} {cx + rx * .3},{cy + ry * .86} {cx + rx * .8},{cy + ry * .62}" fill="none" stroke="#6a4a30" stroke-width="10" stroke-linecap="round" filter="url(#{k}-ar)"/>')


def fungo(k, cx, cy, rx, ry, seed=3):
    """o jardim de fungo: esponja cinza-bege, cheia de alvéolos (favos), com pedacinhos de folha verdes e marrons"""
    r = random.Random(seed)
    contorno = f"M{cx - rx},{cy + ry * .5} C{cx - rx * .95},{cy - ry * .7} {cx - rx * .4},{cy - ry * 1.05} {cx},{cy - ry} C{cx + rx * .45},{cy - ry * 1.02} {cx + rx * .95},{cy - ry * .6} {cx + rx},{cy + ry * .5} Z"
    s = areia(k, contorno, "#e6dcc4")
    s += f'<clipPath id="{k}-fg"><path d="{contorno}"/></clipPath><g clip-path="url(#{k}-fg)">'
    s += areia(k, f"M{cx - rx},{cy - ry * .1} C{cx - rx * .4},{cy - ry * .9} {cx + rx * .4},{cy - ry * .9} {cx + rx},{cy - ry * .1} L{cx + rx},{cy - ry * 1.2} L{cx - rx},{cy - ry * 1.2}Z", "#f1e9d6")
    y = cy - ry
    while y < cy + ry * .5:                  # alvéolos em fileiras desencontradas, como favo
        x = cx - rx + (8 if int(y) % 2 else 0)
        while x < cx + rx:
            rr = r.uniform(4, 7); xx = x + r.uniform(-2, 2); yy = y + r.uniform(-1.5, 1.5)
            s += f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{rr:.1f}" fill="#f6f0e2"/><path d="M{xx - rr:.1f},{yy + 1:.1f} A{rr:.1f},{rr:.1f} 0 0 0 {xx + rr:.1f},{yy + 1:.1f}" fill="none" stroke="#b9ab8c" stroke-width="1.6"/>'
            if r.random() < .25:
                s += f'<circle cx="{xx + rr * .9:.1f}" cy="{yy + rr * .5:.1f}" r="1.8" fill="#8a7c62"/>'
            x += r.uniform(11, 15)
        y += r.uniform(8, 10)
    s += '</g>'
    for _ in range(30):
        x = cx + r.uniform(-rx * .7, rx * .7); yy = cy + r.uniform(-ry * .4, ry * .3)
        s += f'<path d="M{x:.1f},{yy:.1f} l{r.uniform(5, 10):.1f},{r.uniform(-3, 3):.1f} l{r.uniform(-3, 1):.1f},{r.uniform(3, 6):.1f}Z" fill="{r.choice(("#7f9e48", "#6e8c3a", "#8a6a3a", "#a07a44"))}"/>'
    return s


def cena(k="cn", w=1440, h=860, com_ada=True, dx=0, so_areia=False, ninho=True):
    """dx desloca o desenho (o celular recorta um pedaço quadrado). ninho=True cava a galeria da Ada no primeiro plano
    mesmo sem ela (com_ada=False): no jogo a Ada entra viva, em camadas animadas, por cima do ninho vazio."""
    s = defs(k) + f'<rect width="{w}" height="{h}" fill="{ANIL}"/>'
    s += f'<g transform="translate({-dx},0)">'
    W = 1440 + 120
    # céu de areia azul, vento em areia mais clara, sol com dois anéis de areia amarela
    s += areia(k, "M-60,0 H1560 V160 H-60Z", ANIL)
    s += areia(k, "M-60,58 C300,40 620,72 980,52 C1220,40 1400,58 1560,48 V74 C1300,86 1000,70 700,88 C400,98 100,80 -60,90Z", "#a7c2d2")
    s += f'<path d="M900,0 H1560 V150 C1400,120 1200,60 900,0Z" fill="#c7d8de" opacity=".45" filter="url(#{k}-fino)"/>'   # luz difusa entrando pelo alto do vidro
    # camadas de areia; nas divisas, os grãos se misturam e as pontas de agulha entram de uma camada na outra
    linhas = [faixa(-60, W, y, 8 if i == 0 else 20 + (i % 3) * 7, 30 + i) for i, (y, _) in enumerate(ESTRATOS)] + [[(-60, h + 40), (W, h + 40)]]
    for i, (y, cor) in enumerate(ESTRATOS):
        s += camada(k, -60, W, linhas[i], linhas[i + 1], cor, 70 + i, com_pontas=False)
    for i in range(1, len(ESTRATOS)):
        cima, baixo = ESTRATOS[i - 1][1], ESTRATOS[i][1]
        s += mistura(linhas[i], cima, 90 + i) + mistura(linhas[i], baixo, 95 + i)
        s += areia(k, pontas(linhas[i], 70 + i, cada=7, largura=(5, 12), alt=(6, 24)), cima)
        s += areia(k, pontas(linhas[i], 270 + i, cada=14, largura=(4, 7), alt=(34, 64)), cima)
        s += areia(k, pontas(linhas[i], 170 + i, cada=8, sentido=-1, alt=(5, 18), largura=(5, 11)), baixo)
    if so_areia:
        return s + '</g>'
    # capim de alturas, larguras e inclinações variadas, em dois verdes
    r = random.Random(9)
    for cor, xs in (("#5d7a2f", list(range(-40, 410, 17)) + list(range(640, 1560, 19))), (FOLHA, list(range(-30, 410, 23)) + list(range(650, 1560, 27)))):
        capim = ""
        for x in xs:
            x += r.uniform(-6, 6); a = r.uniform(18, 66); inc = r.uniform(-20, 20); lw = r.uniform(4, 11)
            capim += f"M{x:.0f},164 Q{x + inc * .3:.0f},{164 - a * .6:.0f} {x + inc:.0f},{164 - a:.0f} Q{x + lw * .6 + inc * .3:.0f},{164 - a * .5:.0f} {x + lw:.0f},164Z "
        s += areia(k, capim, cor)
    s += graos(k, -40, 146, 1600, 20, "#3e5420", 200, 77, (1, 2.2)) + graos(k, -40, 146, 1600, 20, "#a7bd6a", 140, 78, (1, 2))
    # túneis
    t = [  # (caminho, largura): larguras diferentes, nenhum túnel cruza outro
        ("M521,172 C520,226 500,244 470,264 C430,296 420,330 436,366", 34),       # entrada → portão
        ("M436,366 C540,396 680,410 820,428 C890,438 930,460 960,486", 40),       # portão → dados
        ("M380,384 C330,420 250,450 206,500 C180,540 178,590 190,624", 36),       # portão → fila
        ("M960,486 C1040,460 1140,420 1220,380 C1240,356 1262,320 1270,284", 38), # dados → estoque
        ("M180,692 C204,762 320,790 450,792 C560,796 650,794 720,788", 32),       # fila → tarefas (processamento demorado), por baixo do ninho
        ("M760,786 C860,812 960,816 1010,806 C1040,798 1070,790 1110,780", 30),   # tarefas → fila morta (o que falhou de vez)
    ]
    t.append(("M262,654 C320,660 390,664 446,666", 30))                         # da fila para o ninho da Ada
    for d, lw in t:
        s += tunel(k, d, lw, parede="#6e4c33")
    # a entrada: o túnel abre na linha do chão, entre dois montinhos de terra solta (o murundu da saúva)
    xb = 521
    # olheiro: o túnel termina dentro do monte; a cratera escura fica no cume, com a borda do monte por cima
    s += areia(k, f"M{xb - 84},168 C{xb - 60},150 {xb - 36},134 {xb - 16},132 C{xb - 6},131 {xb + 6},131 {xb + 16},132 C{xb + 36},134 {xb + 58},150 {xb + 80},168Z", "#b07432")
    s += areia(k, f"M{xb - 70},160 C{xb - 54},146 {xb - 38},132 {xb - 22},128 C{xb - 32},138 {xb - 48},150 {xb - 70},160Z", "#cf9a4a")
    s += areia(k, f"M{xb - 14},135 C{xb - 8},130 {xb + 8},130 {xb + 14},135 C{xb + 8},140 {xb - 8},140 {xb - 14},135Z", "#2a1c12")
    s += graos(k, xb - 56, 142, 112, 24, "#7a4c18", 50, 51, (1.4, 3)) + graos(k, xb - 56, 142, 112, 24, "#e8c06a", 20, 52, (1.2, 2.4))
    s += camara(k, 436, 372, 92, 48, parede="#6e4c33")          # portão
    s += camara(k, 960, 494, 140, 70, parede="#6e4c33")         # dados (jardim de fungo)
    s += camara(k, 190, 650, 90, 50, parede="#6e4c33")         # fila
    s += camara(k, 1120, 778, 110, 50, parede="#6e4c33")        # fila morta
    s += camara(k, 1270, 284, 86, 44, parede="#6e4c33")         # estoque
    s += camara(k, 760, 786, 92, 42, parede="#6e4c33")   # tarefas
    s += fungo(k, 960, 514, 118, 48)
    # o que cada câmara guarda
    for i, x in enumerate((132, 164, 198, 232)):
        s += areia(k, f"M{x},680 C{x + 4},652 {x + 24},648 {x + 28},672 C{x + 20},684 {x + 8},686 {x},680Z", FOLHA if i < 3 else "#8a9a52")
    for n, x in enumerate((1066, 1100, 1136, 1170)):     # folhas secas, murchas e enroladas: o que não deu para usar
        s += areia(k, f"M{x},812 C{x + 2},800 {x + 14},794 {x + 30},798 C{x + 26},804 {x + 22},808 {x + 26},813 C{x + 16},816 {x + 6},816 {x},812Z", ("#8a7656", "#7e6a4c")[n % 2])
        s += linha(k, f"M{x + 3},811 C{x + 10},806 {x + 18},802 {x + 28},799", "#5c4a33", 1.5)
    for j, (x, y) in enumerate(((1226, 306), (1256, 306), (1286, 306), (1240, 296), (1270, 296), (1256, 287))):   # pilhas de pedaços de folha no estoque
        s += areia(k, f"M{x},{y} C{x + 6},{y - 12} {x + 22},{y - 12} {x + 28},{y} C{x + 20},{y - 4} {x + 8},{y - 4} {x},{y}Z", ("#7f9e48", FOLHA, "#93ae5a")[j % 3])
    for x in (728, 756, 784):               # larvas: o trabalho que leva tempo
        s += areia(k, f"M{x},806 C{x - 10},796 {x - 6},778 {x + 6},780 C{x + 16},784 {x + 14},804 {x},806Z", "#f3ead6")
    # formigas pelo caminho, cada uma com o seu pedido
    s += formiguinha(k, 506, 236, .19, 62)
    s += formiguinha(k, 640, 424, .18, 8)
    s += formiguinha(k, 1160, 398, .19, -28)
    s += formiguinha(k, 560, 796, .17, 2)
    s += formiguinha(k, 150, 154, .26, 0)
    s += f'<g transform="translate(330,156) scale(-1,1)">' + formiguinha(k, 0, 0, .22, 0) + '</g>'
    s += formiguinha(k, 470, 388, .2, 0, folha=False)         # guarda do portão, sem folha
    # o nome de cada câmara, riscado na areia de dentro
    for x, y, t in ((436, 360, "portão"), (960, 462, "dados"), (190, 638, "fila"), (1120, 766, "fila morta"), (1270, 270, "estoque"), (760, 772, "tarefas")):
        s += f'<text x="{x}" y="{y}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="19" font-weight="700" fill="#f5e9cc" stroke="#1a110b" stroke-width="5" paint-order="stroke" letter-spacing=".05em">{t}</text>'
    # Tico no capim e Dona Ruth meio enrolada debaixo de uma pedra irregular, com a sombra no chão
    s += f'<g transform="translate(800,158) scale(.28)">{tico(k)}</g>'
    s += f'<g transform="translate(1312,302) scale(.4)">{ruth(k)}</g>'
    if com_ada or ninho:
        # a Ada no primeiro plano, numa galeria encostada no vidro
        s += galeria(k, 570, 640, 140, 84)
        if com_ada:
            s += f'<g transform="translate(574,690) scale(.55)">{ada(k)}</g>'
        s += f'<text x="570" y="588" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="19" font-weight="700" fill="#f5e9cc" stroke="#1a110b" stroke-width="5" paint-order="stroke" letter-spacing=".05em">ninho da Ada</text>'
    s += '</g>'
    s += vidro(k, w, h)
    s += f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="none" stroke="#6b4426" stroke-width="4"/>'
    return s


def cena_cel(k="cc", w=860, h=1000, com_ada=False):
    """A mesma colônia composta em pé, para o celular: o olheiro no alto, o portão logo abaixo, o jardim de fungo
    e o estoque à direita, e o ninho da Ada grande no meio (a Ada entra viva por cima). Embaixo, fila, tarefas e fila morta."""
    estr = [(150, OCRE), (262, CREME), (372, TERRA), (480, CREME), (585, OCRE), (712, HUMUS), (850, TERRA)]
    s = defs(k) + f'<rect width="{w}" height="{h}" fill="{ANIL}"/>'
    W = w + 60
    s += areia(k, f"M-60,0 H{W} V160 H-60Z", ANIL)
    s += areia(k, f"M-60,58 C200,40 420,72 620,52 C760,42 860,58 {W},48 V74 C700,86 520,70 380,88 C220,98 80,80 -60,90Z", "#a7c2d2")
    s += f'<path d="M520,0 H{W} V150 C800,120 700,60 520,0Z" fill="#c7d8de" opacity=".45" filter="url(#{k}-fino)"/>'
    linhas = [faixa(-60, W, y, 8 if i == 0 else 18 + (i % 3) * 6, 40 + i) for i, (y, _) in enumerate(estr)] + [[(-60, h + 40), (W, h + 40)]]
    for i, (y, cor) in enumerate(estr):
        s += camada(k, -60, W, linhas[i], linhas[i + 1], cor, 80 + i, com_pontas=False)
    for i in range(1, len(estr)):
        cima, baixo = estr[i - 1][1], estr[i][1]
        s += mistura(linhas[i], cima, 190 + i) + mistura(linhas[i], baixo, 195 + i)
        s += areia(k, pontas(linhas[i], 370 + i, cada=7, largura=(5, 12), alt=(6, 24)), cima)
        s += areia(k, pontas(linhas[i], 470 + i, cada=14, largura=(4, 7), alt=(34, 64)), cima)
        s += areia(k, pontas(linhas[i], 570 + i, cada=8, sentido=-1, alt=(5, 18), largura=(5, 11)), baixo)
    r = random.Random(19)
    for cor, xs in (("#5d7a2f", list(range(-40, 170, 17)) + list(range(330, W, 19))), (FOLHA, list(range(-30, 170, 23)) + list(range(340, W, 27)))):
        capim = ""
        for x in xs:
            x += r.uniform(-6, 6); a = r.uniform(18, 66); inc = r.uniform(-20, 20); lw = r.uniform(4, 11)
            capim += f"M{x:.0f},164 Q{x + inc * .3:.0f},{164 - a * .6:.0f} {x + inc:.0f},{164 - a:.0f} Q{x + lw * .6 + inc * .3:.0f},{164 - a * .5:.0f} {x + lw:.0f},164Z "
        s += areia(k, capim, cor)
    s += graos(k, -40, 146, W + 40, 20, "#3e5420", 130, 87, (1, 2.2)) + graos(k, -40, 146, W + 40, 20, "#a7bd6a", 90, 88, (1, 2))
    t = [("M250,172 C250,220 236,250 214,272 C192,294 188,312 200,330", 34),
         ("M232,346 C330,372 460,388 540,408 C580,418 600,428 612,440", 38),
         ("M660,420 C700,380 716,330 714,292 C713,276 712,262 712,250", 34),
         ("M160,362 C120,412 102,470 110,520 C114,540 122,552 132,566", 34),
         ("M206,596 C236,606 262,618 282,632", 28),
         ("M330,752 C300,792 272,830 246,868", 32),
         ("M300,894 C390,912 470,910 540,898", 28)]
    for d, lw in t:
        s += tunel(k, d, lw, parede="#6e4c33")
    xb = 250
    s += areia(k, f"M{xb - 84},168 C{xb - 60},150 {xb - 36},134 {xb - 16},132 C{xb - 6},131 {xb + 6},131 {xb + 16},132 C{xb + 36},134 {xb + 58},150 {xb + 80},168Z", "#b07432")
    s += areia(k, f"M{xb - 70},160 C{xb - 54},146 {xb - 38},132 {xb - 22},128 C{xb - 32},138 {xb - 48},150 {xb - 70},160Z", "#cf9a4a")
    s += areia(k, f"M{xb - 14},135 C{xb - 8},130 {xb + 8},130 {xb + 14},135 C{xb + 8},140 {xb - 8},140 {xb - 14},135Z", "#2a1c12")
    s += graos(k, xb - 56, 142, 112, 24, "#7a4c18", 50, 51, (1.4, 3)) + graos(k, xb - 56, 142, 112, 24, "#e8c06a", 20, 52, (1.2, 2.4))
    s += camara(k, 200, 340, 86, 46, parede="#6e4c33")       # portão
    s += camara(k, 640, 452, 132, 66, parede="#6e4c33")      # dados
    s += camara(k, 712, 240, 82, 42, parede="#6e4c33")       # estoque
    s += camara(k, 132, 590, 84, 46, parede="#6e4c33")       # fila
    s += camara(k, 236, 890, 86, 42, parede="#6e4c33")       # tarefas
    s += camara(k, 632, 892, 98, 46, parede="#6e4c33")       # fila morta
    s += fungo(k, 640, 472, 112, 44)
    for i, x in enumerate((78, 110, 144, 178)):
        s += areia(k, f"M{x},620 C{x + 4},592 {x + 24},588 {x + 28},612 C{x + 20},624 {x + 8},626 {x},620Z", FOLHA if i < 3 else "#8a9a52")
    for n, x in enumerate((580, 614, 650, 684)):
        s += areia(k, f"M{x},926 C{x + 2},914 {x + 14},908 {x + 30},912 C{x + 26},918 {x + 22},922 {x + 26},927 C{x + 16},930 {x + 6},930 {x},926Z", ("#8a7656", "#7e6a4c")[n % 2])
        s += linha(k, f"M{x + 3},925 C{x + 10},920 {x + 18},916 {x + 28},913", "#5c4a33", 1.5)
    for j, (x, y) in enumerate(((668, 262), (698, 262), (728, 262), (682, 252), (712, 252), (698, 243))):
        s += areia(k, f"M{x},{y} C{x + 6},{y - 12} {x + 22},{y - 12} {x + 28},{y} C{x + 20},{y - 4} {x + 8},{y - 4} {x},{y}Z", ("#7f9e48", FOLHA, "#93ae5a")[j % 3])
    for x in (204, 232, 260):
        s += areia(k, f"M{x},910 C{x - 10},900 {x - 6},882 {x + 6},884 C{x + 16},888 {x + 14},908 {x},910Z", "#f3ead6")
    s += formiguinha(k, 236, 236, .19, 62)
    s += formiguinha(k, 420, 384, .18, 10)
    s += formiguinha(k, 708, 330, .19, -80)
    s += formiguinha(k, 420, 906, .17, 2)
    s += formiguinha(k, 90, 154, .26, 0)
    s += f'<g transform="translate(470,156) scale(-1,1)">' + formiguinha(k, 0, 0, .22, 0) + '</g>'
    s += formiguinha(k, 232, 356, .2, 0, folha=False)
    for x, y, tx in ((200, 328, "portão"), (640, 420, "dados"), (712, 226, "estoque"), (132, 578, "fila"), (236, 878, "tarefas"), (632, 880, "fila morta")):
        s += f'<text x="{x}" y="{y}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="21" font-weight="700" fill="#f5e9cc" stroke="#1a110b" stroke-width="5" paint-order="stroke" letter-spacing=".05em">{tx}</text>'
    s += f'<g transform="translate(600,158) scale(.32)">{tico(k)}</g>'
    s += f'<g transform="translate(756,258) scale(.4)">{ruth(k)}</g>'
    # o ninho da Ada, grande, no meio do vidro
    s += galeria(k, 452, 664, 186, 104)
    if com_ada:
        s += f'<g transform="translate(456,726) scale(.74)">{ada(k)}</g>'
    s += f'<text x="452" y="598" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="21" font-weight="700" fill="#f5e9cc" stroke="#1a110b" stroke-width="5" paint-order="stroke" letter-spacing=".05em">ninho da Ada</text>'
    s += vidro(k, w, h)
    s += f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="none" stroke="#6b4426" stroke-width="4"/>'
    return s

"""Os bichos do Ant.api, em areia colorida.
- Ada: saúva (Atta sexdens), operária média, de perfil, com o pedaço de folha erguido nas mandíbulas.
  Cabeça grande em coração com espinhos na nuca, três pares de espinhos no tórax, pecíolo e pós-pecíolo,
  gáster pequeno, antenas cotoveladas (escapo longo + funículo), seis pernas compridas.
- Tico: joaninha-vermelha (Cycloneda sanguinea): domo vermelho com a sutura, pronoto preto com as manchas brancas, cabeça preta.
- Dona Ruth: tatuzinho-de-jardim (Armadillidium vulgare): placas marrom-acinzentadas em arco, com granulado e as bordas das placas mais quentes, fileiras de manchas claras,
  antenas curtas de dois segmentos, sete pares de patinhas.
Coordenadas: origem no meio do corpo, chão em y≈40 (Ada), y≈0 (Tico e Ruth)."""
from areia import areia, linha, graos, CREME, OCRE, TERRA, HUMUS, FOLHA, TUNEL

FORMIGA = "#a3431f"    # areia vermelha com terra escura: o marrom-avermelhado da saúva
FORMIGA_L = "#d27a45"  # lado da luz
BASALTO = "#8a6a4f"    # areia marrom-acinzentada (argila com um pouco de basalto moído): terrosa, casa com as camadas de areia


def _perna(k, pts, cor, w):
    """perna articulada: fêmur mais grosso, tíbia mais fina, tarso fino"""
    s = ""
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        s += linha(k, f"M{x0},{y0} L{x1},{y1}", cor, w * (1.15, .85, .55, .5)[min(i, 3)])
    return s


def _espinho(k, base, ponta, w, cor):
    """espinho curto e pontudo (triângulo fino), não um palito"""
    (x0, y0), (x1, y1) = base, ponta
    dx, dy = y1 - y0, -(x1 - x0)
    n = (dx * dx + dy * dy) ** .5 or 1
    ox, oy = dx / n * w / 2, dy / n * w / 2
    return areia(k, f"M{x0 - ox:.1f},{y0 - oy:.1f} L{x1:.1f},{y1:.1f} L{x0 + ox:.1f},{y0 + oy:.1f}Z", cor)


INCLINA = {"normal": 0, "pensa": -4, "feliz": -10, "murcha": 22}   # a cabeça (com a folha) gira no pescoço


def ada(k, pose="normal", parte="tudo", folha=True, cabeca=None):
    """pose: normal | feliz (antenas para cima) | pensa (antenas erguidas, curiosas) | murcha (antenas caídas)
    parte: tudo | corpo (sem antenas) | antenas
    cabeca: inclinação da cabeça em graus no pescoço (negativo ergue a cabeça e a folha; positivo baixa)
    Volume só por troca de tom de areia (zonas de luz e sombra), sem traço de brilho."""
    s = ""
    inc = INCLINA[pose] if cabeca is None else cabeca
    gira = f'<g transform="rotate({inc} 24 -20)">' if inc else "<g>"
    ESC = "#5e2412"; SOMB = "#7c3117"; LUZ = "#c0622f"
    if parte in ("tudo", "corpo"):
        # pernas do lado de lá: mais escuras, atrás do corpo, também saindo do tórax
        for p in ([(10, -12), (34, 0), (42, 33), (54, 38)], [(-8, -12), (2, 8), (-8, 33), (-18, 38)], [(-30, -11), (-42, 6), (-56, 33), (-68, 38)]):
            s += _perna(k, p, "#4a1d0e", 5.4)
        if folha:
            # o pedaço de folha (meia-lua cortada em arco liso), preso pelas mandíbulas e erguido sobre o corpo, inclinado para trás
            fol = ("M92,-30 C110,-70 106,-118 76,-146 L72,-142 L70,-150 L64,-150 L60,-158 C40,-170 12,-174 -10,-170 L-14,-164 L-22,-166 L-30,-160 "
                   "C-8,-140 26,-112 54,-90 C72,-74 86,-54 92,-30Z")
            s += gira + '<g transform="translate(7,8) rotate(-8 92 -30)">'
            s += areia(k, fol, FOLHA)
            s += areia(k, "M92,-30 C110,-70 106,-118 76,-146 C82,-112 84,-80 80,-56Z", "#7f9e48")   # lado da luz
            s += linha(k, "M90,-36 C70,-90 40,-140 -18,-164", "#4b6424", 2.8)                       # nervura central
            for a, b in (((-14, -152), (30, -156)), ((6, -136), (58, -146)), ((26, -120), (76, -126)), ((44, -104), (88, -102)), ((62, -88), (96, -78))):
                s += linha(k, f"M{a[0]},{a[1]} C{(a[0] + b[0]) / 2},{a[1] - 10} {b[0] - 6},{b[1] + 2} {b[0]},{b[1]}", "#566f2a", 2)
            s += '</g></g>'
        # gáster com zonas de luz e sombra
        s += areia(k, "M-76,-8 C-76,-26 -102,-30 -116,-20 C-128,-10 -124,10 -106,13 C-90,15 -76,6 -76,-8Z", FORMIGA)
        s += areia(k, "M-114,-18 C-104,-28 -88,-27 -80,-16 C-90,-19 -104,-17 -114,-11Z", LUZ)
        s += areia(k, "M-122,2 C-112,12 -92,12 -80,2 C-84,10 -96,14 -108,13 C-116,12 -120,8 -122,2Z", SOMB)
        # gargalos escuros: cabeça-tórax, tórax-pecíolo, pecíolo-pós-pecíolo, pós-pecíolo-gáster
        s += areia(k, "M19,-24 L27,-26 L27,-16 L19,-14Z M-44,-13 L-38,-14 L-38,-9 L-44,-8Z", ESC)
        # tórax (mesossoma)
        s += areia(k, "M-40,-12 C-41,-20 -34,-26 -27,-25 C-22,-35 -8,-43 6,-39 C15,-36 22,-31 23,-23 C24,-15 17,-9 10,-9 L-34,-8 C-38,-8 -40,-10 -40,-12Z", FORMIGA)
        s += areia(k, "M-26,-25 C-20,-35 -6,-41 6,-37 C14,-34 18,-30 19,-26 C8,-32 -10,-31 -26,-25Z", LUZ)
        # três pares de espinhos curtos e pontudos
        for b, p in (((8, -37), (14, -49)), ((-10, -41), (-14, -54)), ((-31, -24), (-43, -34))):
            s += _espinho(k, b, p, 5, ESC)
        # pernas do lado de cá: fêmur sobe até o joelho, tíbia desce, tarso fino até a ponta
        for p in ([(4, -10), (28, 4), (32, 34), (44, 40)], [(-8, -10), (-2, 10), (-20, 34), (-30, 40)], [(-33, -10), (-46, 8), (-62, 34), (-76, 40)]):
            s += _perna(k, p, "#b04a22", 6.4)
        # cintura de dois nós: pós-pecíolo (redondo) e pecíolo (com o nó alto), separados por um gargalo
        s += areia(k, "M-74,-9 C-74,-20 -61,-21 -60,-10 C-60,-3 -73,-2 -74,-9Z", FORMIGA)
        s += areia(k, "M-61,-11 L-52,-12 L-52,-8 L-61,-7Z", ESC)
        s += areia(k, "M-53,-10 C-54,-17 -50,-27 -45,-27 C-40,-27 -39,-17 -41,-10 C-44,-6 -51,-6 -53,-10Z", FORMIGA)
        s += areia(k, "M-51,-20 C-49,-25 -44,-26 -42,-22 C-45,-23 -48,-22 -51,-20Z", LUZ)
        s += areia(k, "M3,-13 C3,-7 11,-6 13,-11Z M-15,-11 C-15,-5 -7,-4 -5,-9Z M-33,-11 C-33,-5 -25,-4 -23,-9Z", ESC)
        # cabeça em coração vista de lado: alta e larga atrás, afinando para a frente (gira no pescoço conforme a pose)
        s += gira
        s += areia(k, "M24,-26 C20,-46 22,-62 32,-68 C40,-72 46,-66 47,-60 C50,-70 62,-70 68,-60 C70,-56 70,-52 69,-50 C78,-44 84,-36 84,-26 C84,-14 74,-6 60,-6 C44,-6 26,-12 24,-26Z", FORMIGA)
        s += areia(k, "M44,-62 C46,-58 48,-56 50,-56 C48,-60 47,-62 47,-60Z", SOMB)
        s += areia(k, "M28,-46 C28,-60 34,-66 40,-64 C44,-62 46,-58 50,-58 C56,-64 64,-60 66,-52 C56,-55 40,-55 28,-46Z", LUZ)
        s += areia(k, "M28,-18 C36,-10 50,-7 64,-8 C72,-9 78,-13 82,-18 C76,-10 66,-6 56,-6 C42,-6 32,-10 28,-18Z", SOMB)
        s += _espinho(k, (30, -64), (22, -76), 6, ESC)      # espinhos da nuca (occipitais)
        s += _espinho(k, (58, -66), (56, -79), 5, ESC)
        s += '<ellipse cx="58" cy="-42" rx="4.2" ry="5.2" fill="#1a110b"/><circle cx="57" cy="-43.6" r="1.2" fill="#efe0bd" opacity=".8"/>'
        if folha:
            # a base da folha passa NA FRENTE da cabeça, entrando entre as mandíbulas fechadas
            s += f'<clipPath id="{k}-base"><rect x="40" y="-62" width="80" height="50"/></clipPath>'
            s += f'<g clip-path="url(#{k}-base)"><g transform="translate(7,8) rotate(-8 92 -30)">'
            s += areia(k, "M92,-30 C100,-48 104,-62 104,-74 L84,-74 C86,-58 90,-44 92,-30Z", FOLHA)
            s += areia(k, "M92,-30 C100,-48 104,-62 104,-74 L98,-74 C98,-60 96,-46 92,-30Z", "#7f9e48")
            s += linha(k, "M91,-34 C88,-50 86,-62 84,-74", "#4b6424", 2.6)
            s += '</g></g>'
        if folha:
            s += areia(k, "M76,-28 C86,-27 96,-25 103,-23 C96,-21 86,-19 76,-16Z", "#5d7a2f")   # a borda da folha mordida entre as lâminas
        # mandíbulas: duas lâminas escuras e curvas fechadas sobre a borda da folha; a folha passa entre elas e sobe pela frente da cabeça
        s += f'<path d="M70,-31 C82,-35 96,-32 103,-25 C94,-27 84,-27 74,-25Z" fill="#3e170a" filter="url(#{k}-fino)"/>'
        if folha:
            s += areia(k, "M80,-26 C90,-27 100,-27 108,-24 C100,-20 90,-19 80,-20Z", "#5d7a2f")
        s += f'<path d="M66,-12 C80,-9 95,-13 103,-21 C94,-20 82,-19 70,-19Z" fill="#5e2412" filter="url(#{k}-fino)"/>'
        s += '</g>'
    if parte in ("tudo", "antenas"):
        # duas antenas cotoveladas, nascendo na frente da cabeça (acima das mandíbulas, à frente do olho):
        # escapo longo para trás e para cima, cotovelo, funículo para a frente, clava na ponta
        # cotovelo bem marcado (ângulo quase reto) e traço grosso, num tom mais claro que o fundo das câmaras:
        # a dobra precisa aparecer até na Ada pequenina do piso do celular
        # um cotovelo só, bem marcado: escapo (base → cotovelo) e funículo reto (cotovelo → ponta) com a clava grossa
        cot, ponta = {"normal": ((96, -70), (124, -54)), "feliz": ((82, -76), (112, -100)),
                      "pensa": ((96, -72), (126, -82)), "murcha": ((104, -68), (130, -42))}[pose]
        LA, CA = "#86361a", "#e0773a"     # a de lá (sombra) e a de cá (luz)
        s += gira
        # a de lá: um pouco atrás e mais curta
        lc, lp = (cot[0] - 9, cot[1] - 3), (ponta[0] - 9, ponta[1] - 1)
        s += linha(k, f"M72,-42 L{lc[0]},{lc[1]}", LA, 6)
        s += linha(k, f"M{lc[0]},{lc[1]} L{lp[0]},{lp[1]}", LA, 5.6)
        s += linha(k, f"M{lc[0] + (lp[0] - lc[0]) * .6:.1f},{lc[1] + (lp[1] - lc[1]) * .6:.1f} L{lp[0]},{lp[1]}", LA, 8.4)
        # a de cá: escapo grosso, o nó do cotovelo, o funículo e a clava
        s += linha(k, f"M78,-40 L{cot[0]},{cot[1]}", CA, 7)
        s += f'<circle cx="{cot[0]}" cy="{cot[1]}" r="5.4" fill="{CA}" filter="url(#{k}-fino)"/>'
        s += linha(k, f"M{cot[0]},{cot[1]} L{ponta[0]},{ponta[1]}", CA, 6)
        s += linha(k, f"M{cot[0] + (ponta[0] - cot[0]) * .6:.1f},{cot[1] + (ponta[1] - cot[1]) * .6:.1f} L{ponta[0]},{ponta[1]}", CA, 9.4)
        s += '</g>'
    return s


def tico(k, pose="normal", pintas=True):
    """joaninha-vermelha (Cycloneda sanguinea) de perfil, um pouco de cima, para a direita.
    Domo vermelho dividido pela linha de sutura (os dois élitros), brilho de areia clara no alto;
    pronoto preto com a margem e as duas manchas brancas marcantes da espécie; cabeça preta pequena com manchinhas
    brancas e antenas curtas em clava; seis patas pretas (três de cá, três de lá).
    A espécie não tem pintas; pintas=True põe pontinhos pretos discretos para a leitura "joaninha" em tamanho pequeno."""
    s = ""
    PRETO = "#16100b"; VERM = "#c9361f"; VERM_E = "#952414"; VERM_L = "#e0563a"
    # patas do lado de lá: mais curtas e mais apagadas, atrás do corpo
    for p in ([(30, 0), (40, 12), (46, 22), (52, 23)], [(2, 2), (2, 14), (8, 22), (14, 23)], [(-24, 0), (-28, 12), (-30, 22), (-24, 23)]):
        s += _perna(k, p, "#6a4e3c", 3.8)
    # domo dos élitros
    domo = "M-58,4 C-60,-38 -26,-60 6,-58 C36,-56 56,-36 54,4 C38,9 -42,9 -58,4Z"
    s += f'<path d="{domo}" fill="#1f140c" opacity=".35" transform="translate(2,4)" filter="url(#{k}-som)"/>'
    s += areia(k, domo, VERM)
    s += areia(k, "M-58,4 C-57,-6 -53,-12 -48,-15 C-38,-4 28,-4 52,-10 C55,-4 55,0 54,4 C38,9 -42,9 -58,4Z", VERM_E)   # sombra embaixo
    # brilho de areia clara no alto da frente do domo (grãos claros, não um traço)
    s += areia(k, "M-30,-44 C-18,-54 4,-56 20,-50 C10,-50 -8,-48 -22,-40 C-26,-38 -30,-40 -30,-44Z", "#f1c9a4", ' opacity=".8"')
    s += areia(k, "M24,-46 C30,-44 34,-40 36,-36 C32,-38 28,-40 24,-46Z", "#f1c9a4", ' opacity=".6"')
    s += graos(k, -26, -54, 50, 12, "#fbe6cf", 26, 15, (.8, 1.6))
    # linha de sutura: os dois élitros se encontram no alto e descem até a ponta de trás
    s += f'<path d="M44,-34 C26,-50 -8,-56 -30,-46 C-44,-38 -54,-22 -57,-2" fill="none" stroke="{VERM_E}" stroke-width="3.2" stroke-linecap="round" filter="url(#{k}-fino)"/>'
    s += f'<path d="M44,-37 C26,-53 -8,-59 -30,-49" fill="none" stroke="{VERM_L}" stroke-width="1.6" stroke-linecap="round" opacity=".8" filter="url(#{k}-fino)"/>'
    # borda do élitro de cá (a aba lateral)
    s += f'<path d="M-56,0 C-30,6 30,6 52,0" fill="none" stroke="{VERM_E}" stroke-width="2" opacity=".9" filter="url(#{k}-fino)"/>'
    if pintas:
        for x, y, r in ((-28, -24, 5.2), (6, -34, 5.6), (30, -20, 4.6), (-6, -12, 4.4), (-44, -10, 3.8)):
            s += f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .86:.1f}" fill="{PRETO}" filter="url(#{k}-fino)"/>'
    # pronoto preto, grande, na frente do domo, com a margem branca e as duas manchas brancas (o "rosto" da Cycloneda)
    pron = "M42,-36 C52,-42 66,-36 70,-24 C73,-12 70,-2 60,3 L50,4 C52,-10 50,-24 42,-36Z"
    s += areia(k, pron, PRETO)
    s += areia(k, "M50,-36 C58,-38 64,-34 66,-30 C60,-31 54,-31 50,-36Z", CREME)                   # margem da frente
    s += areia(k, "M60,-24 C66,-24 70,-18 70,-12 C70,-6 66,-2 62,-4 C58,-8 57,-20 60,-24Z", CREME)  # mancha lateral grande
    s += areia(k, "M51,-28 C54,-28 56,-24 55,-20 C54,-17 51,-18 50,-21 C49,-24 49,-27 51,-28Z", CREME)  # manchinha de dentro
    # cabeça preta pequena, embaixo e à frente, com duas manchinhas brancas e o olho
    s += areia(k, "M64,-4 C66,-10 74,-12 78,-8 C82,-4 80,4 74,6 C68,7 63,3 64,-4Z", PRETO)
    s += f'<ellipse cx="74" cy="-7" rx="2.2" ry="1.6" fill="{CREME}" filter="url(#{k}-fino)"/><ellipse cx="78" cy="-2" rx="1.4" ry="1.2" fill="{CREME}" filter="url(#{k}-fino)"/>'
    s += '<ellipse cx="70.5" cy="-2" rx="2" ry="2.4" fill="#3d2c22"/>'
    ants = ("M78,-9 L86,-16", "M76,-10 L82,-19") if pose != "pensa" else ("M79,-6 L88,-6", "M77,-8 L85,-12")
    for j, ant in enumerate(ants):
        cor = PRETO if j == 0 else "#3b2a1f"
        s += linha(k, ant, cor, 1.8)
        x, y = ant.split("L")[-1].split(",")
        s += f'<ellipse cx="{x}" cy="{y}" rx="2.4" ry="1.8" fill="{cor}"/>'
    # patas do lado de cá: três, pretas, saindo de baixo da aba do élitro
    for p in ([(40, 4), (50, 13), (52, 22), (60, 24)], [(12, 6), (10, 15), (14, 23), (22, 24)], [(-18, 6), (-24, 14), (-24, 23), (-16, 24)]):
        s += _perna(k, p, PRETO, 4.6)
    return s


def ruth(k, pose="normal"):
    """tatuzinho-de-jardim de perfil, para a direita. 7 placas do péreon como faixas curvas que irradiam com a cúpula
    (sombra entre uma placa e a outra, sem traço de brilho), depois o pléon afinando com os urópodes curtos;
    cabeça com a placa cefálica integrada e o olho de lado; duas antenas (haste + flagelo curto, uma dobra);
    7 patas finas articuladas, inclinadas para trás."""
    import math
    s = ""
    # as patinhas aparecem embaixo da carapaça: fêmur escuro e a ponta clara, para não sumirem no fundo da câmara
    for i in range(7):
        x = 50 - i * 12
        s += _perna(k, [(x, 2), (x - 1, 12), (x - 6, 18)], "#3a281b", 3.4)
        s += _perna(k, [(x - 1, 11), (x - 6, 18), (x - 10, 19)], "#b08458", 2.6)
    # corpo: cúpula do péreon e o pléon afinando atrás
    corpo = "M-62,7 C-70,-4 -66,-34 -40,-50 C-20,-60 22,-60 46,-48 C58,-40 64,-26 64,-10 C66,-2 66,2 64,6 C40,10 -30,10 -62,7Z"
    s += areia(k, corpo, BASALTO)
    # granulado: grãos escuros e claros espalhados na carapaça (areia de verdade, não cinza liso)
    s += f'<clipPath id="{k}-rc"><path d="{corpo}"/></clipPath><g clip-path="url(#{k}-rc)">'
    s += graos(k, -70, -62, 136, 72, "#5a4130", 120, 71, (.8, 1.7)) + graos(k, -70, -62, 136, 72, "#c9a77c", 90, 72, (.7, 1.5))
    s += graos(k, -70, -62, 136, 72, "#a8562f", 28, 73, (.7, 1.3)) + '</g>'
    def topo(x):
        return -58 * math.sqrt(max(0.0, 1 - ((x - 2) / 62) ** 2)) + 3
    # 7 placas largas do péreon, sobrepostas como telhas (borda de trás clara, sombra na frente),
    # depois 5 placas estreitas do pléon e o télson triangular
    xs = [56, 42, 28, 14, 0, -14, -28, -40]
    for x in xs[1:]:
        yt = topo(x)
        d = f"M{x - 3:.1f},7 C{x - 5:.1f},{yt * .4:.1f} {x - 3:.1f},{yt * .8:.1f} {x:.1f},{yt:.1f}"
        s += f'<path d="{d}" fill="none" stroke="#573c28" stroke-width="7" stroke-linecap="round" opacity=".5" transform="translate(4,0)" filter="url(#{k}-fino)"/>'
        s += f'<path d="{d}" fill="none" stroke="#c99a6a" stroke-width="3.6" stroke-linecap="round" opacity=".8" transform="translate(-2.5,0)" filter="url(#{k}-fino)"/>'
        s += f'<path d="{d}" fill="none" stroke="#45301f" stroke-width="1.8" stroke-linecap="round" filter="url(#{k}-fino)"/>'
    for x in (-45, -50, -54, -58, -61):
        s += f'<path d="M{x},7 C{x - 2},{-6 + (x + 45) * -.2:.1f} {x},{-14 - (x + 45) * .6:.1f} {x + 1},{-20 - (x + 45) * .9:.1f}" fill="none" stroke="#4d3424" stroke-width="1.3" stroke-linecap="round" filter="url(#{k}-fino)"/>'
    s += f'<path d="M-60,7 L-68,4 L-62,0Z" fill="#6e5038" filter="url(#{k}-fino)"/>'      # télson triangular
    # volume: a metade de baixo das placas mais escura (sombra), sem faixa de brilho
    s += f'<path d="M-56,4 C-40,-6 40,-6 62,2 C60,6 40,9 0,9 C-30,9 -50,8 -56,4Z" fill="#5c4130" opacity=".6" filter="url(#{k}-fino)"/>'
    # manchas claras em fileiras, uma por placa
    for a, c in zip(xs, xs[1:]):
        xm = (a + c) / 2
        s += f'<ellipse cx="{xm:.1f}" cy="{topo(xm) + 11:.1f}" rx="2.5" ry="1.8" fill="#e8c88a" opacity=".9"/>'

    # cabeça integrada: a placa cefálica continua a primeira placa, um tom mais quente, com o olho de lado bem marcado
    s += areia(k, "M57,-20 C67,-21 76,-15 79,-7 C81,1 76,7 67,8 L59,7 C60,-2 60,-11 57,-20Z", "#80603f")
    s += f'<path d="M57,-20 C60,-11 60,-2 59,7" fill="none" stroke="#3f2a1c" stroke-width="2.2" filter="url(#{k}-fino)"/>'
    s += '<ellipse cx="69" cy="-8" rx="3.6" ry="3.2" fill="#efe0bd" opacity=".85"/>'
    s += '<ellipse cx="69.6" cy="-7.6" rx="2.7" ry="2.5" fill="#140e0a"/><circle cx="68.6" cy="-8.8" r=".9" fill="#fff3d6"/>'
    # duas antenas curtas de dois segmentos (haste + flagelo, uma dobra), em areia clara para aparecerem no escuro
    ants = (("M77,-9 L87,-18 L97,-15", "M75,-12 L82,-23 L92,-24") if pose != "pensa" else ("M77,-7 L89,-9 L96,-1", "M75,-10 L86,-14 L94,-9"))
    for j, d in enumerate(ants):
        s += linha(k, d, "#c9a273" if j == 0 else "#9c7650", 2.8)
        px, py = d.split(" L")[-1].split(",")
        s += f'<circle cx="{px}" cy="{py}" r="1.9" fill="{"#c9a273" if j == 0 else "#9c7650"}"/>'
    return s

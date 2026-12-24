"""Os bichos do Ant.api, em areia colorida.
- Ada: saúva (Atta sexdens), operária média, de perfil, com o pedaço de folha erguido nas mandíbulas.
  Cabeça grande em coração com espinhos na nuca, três pares de espinhos no tórax, pecíolo e pós-pecíolo,
  gáster pequeno, antenas cotoveladas (escapo longo + funículo), seis pernas compridas.
- Tico: joaninha-vermelha (Cycloneda sanguinea): élitros vermelhos sem pintas, pronoto preto com marcas claras.
- Dona Ruth: tatuzinho-de-jardim (Armadillidium vulgare): placas cinzentas em arco, fileiras de manchas claras,
  antenas curtas de dois segmentos, sete pares de patinhas.
Coordenadas: origem no meio do corpo, chão em y≈40 (Ada), y≈0 (Tico e Ruth)."""
from areia import areia, linha, CREME, OCRE, TERRA, HUMUS, FOLHA, TUNEL

FORMIGA = "#a3431f"    # areia vermelha com terra escura: o marrom-avermelhado da saúva
FORMIGA_L = "#d27a45"  # lado da luz
BASALTO = "#7b7872"    # areia cinzenta (basalto moído)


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


def ada(k, pose="normal", parte="tudo", folha=True):
    """pose: normal | feliz (antenas para cima) | pensa (antenas erguidas, curiosas) | murcha (antenas caídas)
    parte: tudo | corpo (sem antenas) | antenas
    Volume só por troca de tom de areia (zonas de luz e sombra), sem traço de brilho."""
    s = ""
    ESC = "#5e2412"; SOMB = "#7c3117"; LUZ = "#c0622f"
    if parte in ("tudo", "corpo"):
        # pernas do lado de lá: mais escuras, atrás do corpo, também saindo do tórax
        for p in ([(10, -12), (34, 0), (42, 33), (54, 38)], [(-8, -12), (2, 8), (-8, 33), (-18, 38)], [(-30, -11), (-42, 6), (-56, 33), (-68, 38)]):
            s += _perna(k, p, "#4a1d0e", 5.4)
        if folha:
            # o pedaço de folha (meia-lua cortada em arco liso), preso pelas mandíbulas e erguido sobre o corpo, inclinado para trás
            fol = ("M92,-30 C110,-70 106,-118 76,-146 L72,-142 L70,-150 L64,-150 L60,-158 C40,-170 12,-174 -10,-170 L-14,-164 L-22,-166 L-30,-160 "
                   "C-8,-140 26,-112 54,-90 C72,-74 86,-54 92,-30Z")
            s += '<g transform="translate(7,8) rotate(-8 92 -30)">'
            s += areia(k, fol, FOLHA)
            s += areia(k, "M92,-30 C110,-70 106,-118 76,-146 C82,-112 84,-80 80,-56Z", "#7f9e48")   # lado da luz
            s += linha(k, "M90,-36 C70,-90 40,-140 -18,-164", "#4b6424", 2.8)                       # nervura central
            for a, b in (((-14, -152), (30, -156)), ((6, -136), (58, -146)), ((26, -120), (76, -126)), ((44, -104), (88, -102)), ((62, -88), (96, -78))):
                s += linha(k, f"M{a[0]},{a[1]} C{(a[0] + b[0]) / 2},{a[1] - 10} {b[0] - 6},{b[1] + 2} {b[0]},{b[1]}", "#566f2a", 2)
            s += '</g>'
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
        # cabeça em coração vista de lado: alta e larga atrás, afinando para a frente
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
    if parte in ("tudo", "antenas"):
        # duas antenas cotoveladas, nascendo na frente da cabeça (acima das mandíbulas, à frente do olho):
        # escapo longo para trás e para cima, cotovelo, funículo para a frente, clava na ponta
        fun = {"normal": ((112, -50), (122, -34)), "feliz": ((116, -66), (130, -64)), "pensa": ((110, -66), (108, -82)), "murcha": ((108, -38), (106, -18))}[pose]
        m, f = fun
        # a de lá: começa um pouco atrás, escapo mais curto, funículo apontando mais para baixo
        s += linha(k, "M72,-42 L84,-60", "#4a1d0e", 2.8)
        s += linha(k, f"M84,-60 Q{m[0] - 14},{m[1] - 8} {m[0] - 8},{m[1] - 4} L{f[0] - 8},{f[1] - 2}", "#4a1d0e", 2.2)
        s += linha(k, f"M{m[0] - 8},{m[1] - 4} L{f[0] - 8},{f[1] - 2}", "#4a1d0e", 3.8)
        # a de cá: escapo longo para trás e para cima, cotovelo, funículo para a frente, clava
        s += linha(k, "M78,-40 L94,-64", "#6e2a14", 3.6)
        s += linha(k, f"M94,-64 Q{m[0] - 8},{m[1] - 14} {m[0]},{m[1]} L{f[0]},{f[1]}", "#6e2a14", 2.6)
        s += linha(k, f"M{m[0] + (f[0] - m[0]) * .5:.1f},{m[1] + (f[1] - m[1]) * .5:.1f} L{f[0]},{f[1]}", "#6e2a14", 4.6)
    return s


def tico(k, pose="normal"):
    """joaninha-vermelha de perfil, para a direita: élitros sem pintas; pronoto preto com margem lateral branca fina
    e uma marquinha; cabeça menor embaixo e à frente; pernas curtas saindo de baixo da borda dos élitros"""
    s = ""
    PRETO = "#1c120c"
    for p in ([(36, 2), (46, 11), (47, 21), (54, 24)], [(6, 4), (1, 13), (3, 22), (-4, 24)], [(-26, 2), (-35, 10), (-38, 20), (-46, 23)]):
        s += _perna(k, p, PRETO, 5)
    s += areia(k, "M-56,2 C-58,-40 -24,-60 6,-58 C38,-56 58,-34 56,2 C40,7 -40,7 -56,2Z", "#c4402a")
    s += f'<path d="M-46,-22 C-38,-44 -14,-56 8,-54 C26,-52 38,-44 44,-34 C26,-44 0,-46 -20,-38 C-32,-32 -40,-26 -46,-22Z" fill="#cf5440" filter="url(#{k}-fino)"/>'
    s += areia(k, "M-56,2 C-54,-8 -50,-14 -46,-16 C-38,-4 30,-4 52,-10 C56,-4 56,0 56,2 C40,7 -40,7 -56,2Z", "#9c3020")
    s += f'<path d="M50,-31 C34,-52 -6,-60 -32,-46 C-44,-38 -52,-24 -55,-6" fill="none" stroke="#7a2116" stroke-width="1.4" stroke-opacity=".75" stroke-linecap="round" filter="url(#{k}-fino)"/>'   # sutura dos élitros, do escudo até a ponta   # sutura entre os élitros, vista de perfil no alto do domo
    s += f'<path d="M63,-4 C68,-6 73,-4 73,0 C72,4 68,5 63,3Z" fill="#1c120c" filter="url(#{k}-fino)"/>'   # cabeça recolhida sob o pronoto
    s += '<ellipse cx="69.5" cy="-0.5" rx="1.3" ry="1.5" fill="#4a3426"/>'
    # pronoto
    pron = "M50,-28 C60,-34 72,-28 74,-16 C75,-6 68,0 56,1 C54,-10 54,-20 50,-28Z"
    s += f'<path d="{pron}" fill="{PRETO}" filter="url(#{k}-fino)"/>'
    s += f'<path d="M52,-29 C62,-34 72,-28 74,-16 C75,-8 72,-3 66,0" fill="none" stroke="{CREME}" stroke-width="2.4" stroke-linecap="round" filter="url(#{k}-fino)"/>'
    # cabeça, olho e antenas curtas
    s += f'<path d="M62,-12 C58,-18 60,-24 64,-26" fill="none" stroke="{CREME}" stroke-width="3" stroke-linecap="round" filter="url(#{k}-fino)"/>'
    s += f'<ellipse cx="60" cy="-20" rx="2.6" ry="3.6" fill="{CREME}" filter="url(#{k}-fino)"/><ellipse cx="66" cy="-9" rx="2.2" ry="2.8" fill="{CREME}" filter="url(#{k}-fino)"/>'
    s += f'<path d="M62,1 C64,-2 66,-3 68,-3" fill="none" stroke="#c4402a" stroke-opacity=".0" stroke-width="1"/>'
    s += f'<path d="{pron}" fill="{PRETO}" opacity=".0"/>'
    for j, ant in enumerate(("M72,-1 L77,-4", "M71,-2 L75,-6") if pose != "pensa" else ("M72,1 L77,3", "M71,0 L76,0")):
        cor = PRETO if j == 0 else "#3a2a20"
        s += linha(k, ant, cor, 1.3)
        x, y = ant.split("L")[-1].split(",")
        s += f'<ellipse cx="{x}" cy="{y}" rx="1.8" ry="1.3" fill="{cor}"/>'
    return s


def ruth(k, pose="normal"):
    """tatuzinho-de-jardim de perfil, para a direita. 7 placas do péreon como faixas curvas que irradiam com a cúpula
    (sombra entre uma placa e a outra, sem traço de brilho), depois o pléon afinando com os urópodes curtos;
    cabeça com a placa cefálica integrada e o olho de lado; duas antenas (haste + flagelo curto, uma dobra);
    7 patas finas articuladas, inclinadas para trás."""
    import math
    s = ""
    for i in range(7):
        x = 48 - i * 12
        s += _perna(k, [(x, 4), (x - 2, 12), (x - 7, 16)], "#3d3a35", 2.8)
    # corpo: cúpula do péreon e o pléon afinando atrás
    corpo = "M-62,7 C-70,-4 -66,-34 -40,-50 C-20,-60 22,-60 46,-48 C58,-40 64,-26 64,-10 C66,-2 66,2 64,6 C40,10 -30,10 -62,7Z"
    s += areia(k, corpo, BASALTO)
    def topo(x):
        return -58 * math.sqrt(max(0.0, 1 - ((x - 2) / 62) ** 2)) + 3
    # 7 placas largas do péreon, sobrepostas como telhas (borda de trás clara, sombra na frente),
    # depois 5 placas estreitas do pléon e o télson triangular
    xs = [56, 42, 28, 14, 0, -14, -28, -40]
    for x in xs[1:]:
        yt = topo(x)
        d = f"M{x - 3:.1f},7 C{x - 5:.1f},{yt * .4:.1f} {x - 3:.1f},{yt * .8:.1f} {x:.1f},{yt:.1f}"
        s += f'<path d="{d}" fill="none" stroke="#56534d" stroke-width="7" stroke-linecap="round" opacity=".5" transform="translate(4,0)" filter="url(#{k}-fino)"/>'
        s += f'<path d="{d}" fill="none" stroke="#a8a49a" stroke-width="3.4" stroke-linecap="round" opacity=".7" transform="translate(-2.5,0)" filter="url(#{k}-fino)"/>'
        s += f'<path d="{d}" fill="none" stroke="#3f3c37" stroke-width="1.8" stroke-linecap="round" filter="url(#{k}-fino)"/>'
    for x in (-45, -50, -54, -58, -61):
        s += f'<path d="M{x},7 C{x - 2},{-6 + (x + 45) * -.2:.1f} {x},{-14 - (x + 45) * .6:.1f} {x + 1},{-20 - (x + 45) * .9:.1f}" fill="none" stroke="#45423d" stroke-width="1.3" stroke-linecap="round" filter="url(#{k}-fino)"/>'
    s += f'<path d="M-60,7 L-68,4 L-62,0Z" fill="#5a5751" filter="url(#{k}-fino)"/>'      # télson triangular
    # volume: a metade de baixo das placas mais escura (sombra), sem faixa de brilho
    s += f'<path d="M-56,4 C-40,-6 40,-6 62,2 C60,6 40,9 0,9 C-30,9 -50,8 -56,4Z" fill="#5f5c56" opacity=".6" filter="url(#{k}-fino)"/>'
    # manchas claras em fileiras, uma por placa
    for a, c in zip(xs, xs[1:]):
        xm = (a + c) / 2
        s += f'<ellipse cx="{xm:.1f}" cy="{topo(xm) + 11:.1f}" rx="2.5" ry="1.8" fill="#e3cf8f" opacity=".85"/>'

    # cabeça integrada: a placa cefálica continua a primeira placa, com o olho de lado
    s += areia(k, "M58,-18 C66,-18 74,-14 77,-7 C79,0 74,6 66,7 L60,6 C60,-2 60,-10 58,-18Z", "#55524c")
    s += f'<path d="M58,-18 C60,-10 60,-2 60,6" fill="none" stroke="#3a3833" stroke-width="2" filter="url(#{k}-fino)"/>'
    s += '<ellipse cx="68" cy="-8" rx="2.2" ry="1.8" fill="#1a1612"/>'
    ants = (("M76,-8 L85,-15 L93,-11", "M74,-10 L81,-19 L89,-18") if pose != "pensa" else ("M76,-6 L87,-7 L93,0", "M74,-8 L84,-11 L91,-6"))
    for j, d in enumerate(ants):
        s += linha(k, d, "#3d3a35" if j == 0 else "#2a2824", 2.1)
    return s

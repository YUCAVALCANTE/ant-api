"""Ant.api: arte de AREIA COLORIDA entre vidros (o formicário de observação e a garrafa de areia do litoral do Ceará).
Cada forma é areia: grão claro e grão escuro misturados, borda que esfarela, e nos limites entre camadas as "pontas"
puxadas com agulha, que é a marca do artesanato de areia. Nada de contorno preto: o desenho vem do contraste entre areias.
O defeito do material entra de propósito: grãos que vazam de uma camada para a outra, borda irregular, vidro com reflexo."""
import math, random

# 6 areias (tingidas como no artesanato) + o escuro do túnel
CREME = "#efe0bd"     # areia clara de duna
OCRE = "#d9a441"      # areia amarela
TERRA = "#b4532f"     # areia vermelha (falésia)
HUMUS = "#4b3221"     # terra escura
FOLHA = "#6e8c3a"     # areia tingida de verde
ANIL = "#86a9c2"      # areia tingida de azul (céu)
TUNEL = "#3a2719"     # vazio do túnel
TINTA = "#2a1c12"     # texto


def defs(k, grao=1.0):
    """Filtros de areia. k = prefixo único do desenho (várias figuras na mesma página não brigam).
    O grão tem três tons por cor: a base, grãos mais escuros, grãos mais claros e uns poucos de uma cor vizinha
    (areia vermelha perdida no meio das outras), com 2 a 3 px, e a borda da forma esfarela."""
    f = 1 / grao
    return f'''<defs>
<filter id="{k}-ar" filterUnits="userSpaceOnUse" x="-400" y="-400" width="3200" height="2400" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency=".5" numOctaves="2" seed="4" result="n"/>
 <feDisplacementMap in="SourceGraphic" in2="n" scale="{5*grao}" xChannelSelector="R" yChannelSelector="G" result="d"/>
 <feTurbulence type="fractalNoise" baseFrequency="{.42*f}" numOctaves="1" seed="11" result="g1"/>
 <feColorMatrix in="g1" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -6 0 0 0 2.45" result="e1"/>
 <feComposite in="e1" in2="d" operator="in" result="esc"/>
 <feTurbulence type="fractalNoise" baseFrequency="{.47*f}" numOctaves="1" seed="23" result="g2"/>
 <feColorMatrix in="g2" type="matrix" values="0 0 0 0 1  0 0 0 0 .98  0 0 0 0 .92  6 0 0 0 -3.6" result="c1"/>
 <feComposite in="c1" in2="d" operator="in" result="cla"/>
 <feTurbulence type="fractalNoise" baseFrequency="{.55*f}" numOctaves="1" seed="37" result="g3"/>
 <feColorMatrix in="g3" type="matrix" values="0 0 0 0 .62  0 0 0 0 .22  0 0 0 0 .12  9 0 0 0 -5.9" result="v1"/>
 <feComposite in="v1" in2="d" operator="in" result="viz"/>
 <feComponentTransfer in="esc" result="esc2"><feFuncA type="linear" slope=".3"/></feComponentTransfer>
 <feComponentTransfer in="cla" result="cla2"><feFuncA type="linear" slope=".34"/></feComponentTransfer>
 <feComponentTransfer in="viz" result="viz2"><feFuncA type="linear" slope=".5"/></feComponentTransfer>
 <feMerge><feMergeNode in="d"/><feMergeNode in="esc2"/><feMergeNode in="cla2"/><feMergeNode in="viz2"/></feMerge>
</filter>
<filter id="{k}-fino" filterUnits="userSpaceOnUse" x="-400" y="-400" width="3200" height="2400">
 <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="1" seed="8" result="n"/>
 <feDisplacementMap in="SourceGraphic" in2="n" scale="{2.2*grao}" xChannelSelector="R" yChannelSelector="G"/>
</filter>
<filter id="{k}-som" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>
<linearGradient id="{k}-vid" x1="0" y1="0" x2="1" y2=".55">
 <stop offset=".14" stop-color="#fff" stop-opacity="0"/><stop offset=".17" stop-color="#fff" stop-opacity=".14"/>
 <stop offset=".25" stop-color="#fff" stop-opacity=".1"/><stop offset=".27" stop-color="#fff" stop-opacity="0"/>
 <stop offset=".31" stop-color="#fff" stop-opacity="0"/><stop offset=".33" stop-color="#fff" stop-opacity=".06"/><stop offset=".36" stop-color="#fff" stop-opacity="0"/>
 <stop offset=".68" stop-color="#fff" stop-opacity="0"/><stop offset=".71" stop-color="#fff" stop-opacity=".07"/><stop offset=".78" stop-color="#fff" stop-opacity=".05"/><stop offset=".8" stop-color="#fff" stop-opacity="0"/>
</linearGradient>
</defs>'''


def areia(k, d, cor, extra=""):
    return f'<path d="{d}" fill="{cor}" filter="url(#{k}-ar)"{extra}/>'


def linha(k, d, cor, w=3, op=1):
    """traço de areia puxado com a agulha: fino, esfarelado"""
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}" filter="url(#{k}-fino)"/>'


def faixa(x0, x1, y, amp, seed, passo=34):
    """linha ondulada de x0 a x1 em torno de y (limite entre camadas de areia)"""
    r = random.Random(seed)
    pts = []
    x = x0
    fase = r.random() * 6
    while x <= x1 + passo:
        yy = y + amp * math.sin(x / 170 + fase) + amp * .4 * math.sin(x / 47 + fase * 2) + r.uniform(-6, 6)
        pts.append((min(x, x1), yy))
        x += passo
    return pts


def suave(pts):
    """curva suave passando pelos pontos (Catmull-Rom → Bézier)"""
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d


def pontas(pts, seed, alt=(20, 60), largura=(6, 14), cada=3, sentido=1):
    """as pontas puxadas com agulha na divisa: Vs estreitos de uma cor entrando na outra.
    sentido=1 desce (a camada de cima entra na de baixo); -1 sobe (a de baixo entra na de cima)"""
    r = random.Random(seed)
    s = ""
    i = 1
    while i < len(pts) - 1:
        x, y = pts[i]
        i += r.randint(max(1, cada - 3), cada + 4)
        if r.random() < .3:
            continue
        x += r.uniform(-24, 24)
        a = r.uniform(*alt) * r.choice((.45, .7, 1, 1, 1.25)) * sentido; w = r.uniform(*largura); inc = r.choice((-1, 1)) * r.uniform(.35, .8) * abs(a)
        y0 = y - 4 * sentido
        s += f"M{x - w / 2:.1f},{y0:.1f} L{x + inc:.1f},{y + a:.1f} L{x + w / 2:.1f},{y0:.1f}Z "
    return s


def camada(k, x0, x1, cima, baixo, cor, seed, com_pontas=True):
    """uma camada de areia entre duas linhas onduladas; as pontas descem da borda de baixo"""
    d = suave(cima) + " L" + " L".join(f"{x:.1f},{y:.1f}" for x, y in reversed(baixo)) + "Z"
    d = suave(cima) + f" L{baixo[-1][0]:.1f},{baixo[-1][1]:.1f} " + suave(list(reversed(baixo)))[1:].replace("M", "L", 1) + "Z"
    s = areia(k, d, cor)
    if com_pontas:
        s += areia(k, pontas(baixo, seed), cor)
    return s


def mistura(pts, cor, seed, n=4, faixa=5):
    """na divisa, uma faixa de 2 a 5 px onde os grãos das duas cores se misturam"""
    r = random.Random(seed)
    s = ""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for _ in range(n):
            t = r.random(); x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t + r.uniform(-faixa, faixa)
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.uniform(1.1, 2.2):.1f}"/>'
    return f'<g fill="{cor}">{s}</g>'


def graos(k, x0, y0, w, h, cor, n, seed, r=(1.2, 2.6)):
    """grãos soltos que vazaram de uma camada para outra"""
    rr = random.Random(seed)
    s = "".join(f'<circle cx="{x0 + rr.random() * w:.1f}" cy="{y0 + rr.random() * h:.1f}" r="{rr.uniform(*r):.1f}"/>' for _ in range(n))
    return f'<g fill="{cor}" opacity=".75">{s}</g>'


def tunel(k, d, w=46, parede=HUMUS):
    """túnel cavado: parede de areia compactada (grão e borda que esfarela), o vão encostado no vidro
    e a sombra da parede de cima caindo dentro"""
    return (f'<path d="{d}" fill="none" stroke="{parede}" stroke-width="{w + 30}" stroke-dasharray="1.5 5 2.5 9 1 7" stroke-linecap="round" opacity=".75"/>'
            f'<path d="{d}" fill="none" stroke="{parede}" stroke-width="{w + 18}" stroke-linecap="round" stroke-linejoin="round" filter="url(#{k}-ar)"/>'
            f'<path d="{d}" fill="none" stroke="#6e4f36" stroke-width="{w + 4}" stroke-linecap="round" stroke-linejoin="round" filter="url(#{k}-ar)"/>'
            f'<path d="{d}" fill="none" stroke="#9a744e" stroke-width="{w + 12}" stroke-dasharray="1.2 6 2 11 1 8" stroke-linecap="round" opacity=".55"/>'
            f'<path d="{d}" fill="none" stroke="#4a3424" stroke-width="{w - 4}" stroke-linecap="round" stroke-linejoin="round" filter="url(#{k}-ar)"/>'
            f'<path d="{d}" transform="translate(0,{w * .3:.1f})" fill="none" stroke="#7a5a3c" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="1.5 11 2 17" opacity=".9"/>'
            f'<path d="{d}" transform="translate(0,-{w * .3:.1f})" fill="none" stroke="#1f140c" stroke-opacity=".28" stroke-width="{w * .2:.1f}" stroke-linecap="round" filter="url(#{k}-fino)"/>'
)


def camara(k, cx, cy, rx, ry, parede=HUMUS, rot=0):
    """câmara: o oco arredondado que as formigas cavam, com chão achatado"""
    d = f"M{cx - rx},{cy + ry * .35} C{cx - rx},{cy - ry * 1.05} {cx + rx},{cy - ry * 1.05} {cx + rx},{cy + ry * .35} C{cx + rx * .7},{cy + ry} {cx - rx * .7},{cy + ry} {cx - rx},{cy + ry * .35}Z"
    tf = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    return (f'<path d="{d}" fill="{parede}" stroke="{parede}" stroke-width="18" stroke-linejoin="round" filter="url(#{k}-ar)"{tf}/>'
            f'<path d="{d}" fill="#6e4f36" stroke="#6e4f36" stroke-width="5" filter="url(#{k}-ar)"{tf}/>'
            f'<path d="{d}" fill="{TUNEL}" filter="url(#{k}-ar)"{tf}/>'
            f'<path d="M{cx - rx * .7},{cy - ry * .35} C{cx - rx * .5},{cy - ry * .8} {cx + rx * .5},{cy - ry * .8} {cx + rx * .7},{cy - ry * .35}" fill="none" stroke="#1f140c" stroke-opacity=".55" stroke-width="{ry * .22:.1f}" stroke-linecap="round" filter="url(#{k}-fino)"{tf}/>'
            f'<path d="M{cx - rx * .8},{cy + ry * .55} C{cx - rx * .3},{cy + ry * .78} {cx + rx * .3},{cy + ry * .78} {cx + rx * .8},{cy + ry * .55}" fill="none" stroke="#5a3d27" stroke-width="{max(4, ry * .12):.1f}" stroke-linecap="round" filter="url(#{k}-ar)"{tf}/>')


def vidro(k, w, h, r=22, moldura=18):
    """a placa de vidro por cima (reflexos em faixa, filetes verticais de luz, borda clara) e a moldura de madeira do formicário"""
    s = f'<rect x="0" y="0" width="{w}" height="{h}" fill="url(#{k}-vid)"/>'
    if moldura:
        m = moldura
        s += (f'<path d="M0,0 H{w} V{h} H0Z M{m},{m} V{h - m} H{w - m} V{m}Z" fill="#6b4426" fill-rule="evenodd" filter="url(#{k}-fino)"/>'
              f'<path d="M{m},{m} H{w - m} V{h - m} H{m}Z" fill="none" stroke="#2b1a0e" stroke-width="3"/>'
              f'<path d="M{m + 1.5},{m + 1.5} H{w - m - 1.5} V{h - m - 1.5} H{m + 1.5}Z" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="1"/>'
              f'<path d="M4,{m * .45} H{w - 4}" stroke="#9a6a3c" stroke-opacity=".7" stroke-width="2"/>'
              f'<path d="M{m + 6},{m + 6} H{w - m - 6}" stroke="#fff" stroke-opacity=".22" stroke-width="5"/>'
              f'<path d="M{m + 6},{m + 6} V{h - m - 6}" stroke="#fff" stroke-opacity=".16" stroke-width="5"/>')
        # o vidro: reflexos diagonais largos e um fino, a borda do vidro clara por dentro da moldura e o brilho no canto
        s += (f'<path d="M{w * .02},{m} L{w * .12},{m} L{m},{h * .55} L{m},{h * .3}Z" fill="#fff" opacity=".05"/>'
              f'<path d="M{w * .19},{m} L{w * .205},{m} L{w * .04},{h - m} L{w * .025},{h - m}Z" fill="#fff" opacity=".1"/>'
              f'<path d="M{w * .7},{m} L{w * .78},{m} L{w * .6},{h - m} L{w * .52},{h - m}Z" fill="#fff" opacity=".07"/>'
              f'<path d="M{m + 2},{m + 2} H{w - m - 2} V{h - m - 2} H{m + 2}Z" fill="none" stroke="#d9e6e2" stroke-opacity=".55" stroke-width="3"/>'
              '')
        for x, y in ((m / 2, m / 2), (w - m / 2, m / 2), (m / 2, h - m / 2), (w - m / 2, h - m / 2)):
            s += f'<circle cx="{x}" cy="{y}" r="5" fill="#c9b48a"/><path d="M{x - 3},{y - 3} l6,6" stroke="#6b4426" stroke-width="1.4"/>'
    return s

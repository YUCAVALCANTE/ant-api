import random, math
import sys, subprocess
sys.path.insert(0, '/home/user/ant-api/ferramentas/arte')
from areia import *
from bichos import ada, tico, ruth
from cena import cena
def foto(nome, svgc, w, h, esc=1, transp=True):
    open(f'/tmp/arte/{nome}.html','w').write(f"<!doctype html><html><head><style>html,body{{margin:0;background:transparent}}svg{{display:block}}</style></head><body>{svgc}</body></html>")
    subprocess.run(["node","/home/user/ant-api/ferramentas/arte/render.cjs",f"/tmp/arte/{nome}.html",f"/tmp/arte/img/{nome}.png",str(w),str(h),str(esc),"1" if transp else "0"],check=True)
def sv(vb,w,h,c): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">{c}</svg>'
# grão: só os pontinhos claros e escuros, transparente (vai por cima de qualquer cor)
g = '''<defs><filter id="g" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="1" seed="11" stitchTiles="stitch" result="g"/>
<feColorMatrix in="g" type="matrix" values="0 0 0 0 .12  0 0 0 0 .07  0 0 0 0 .03  -3.2 0 0 0 1.55" result="e"/>
<feColorMatrix in="g" type="matrix" values="0 0 0 0 1  0 0 0 0 .97  0 0 0 0 .9  3.4 0 0 0 -2.05" result="c"/>
<feComponentTransfer in="e" result="e2"><feFuncA type="linear" slope=".45"/></feComponentTransfer>
<feComponentTransfer in="c" result="c2"><feFuncA type="linear" slope=".5"/></feComponentTransfer>
<feMerge><feMergeNode in="e2"/><feMergeNode in="c2"/></feMerge></filter></defs><rect width="256" height="256" filter="url(#g)"/>'''
foto("grao", sv("0 0 256 256",256,256,g),256,256)
foto("cena", sv("0 0 1440 860",1440,860,cena()),1440,860,1,False)
foto("ada", sv("-150 -200 290 260",290,260,defs("a", .6)+ada("a")),290,260,2)
foto("tico", sv("-70 -75 190 110",190,110,defs("t", .6)+tico("t")),190,110,2)
foto("ruth", sv("-85 -75 205 100",205,100,defs("r", .6)+ruth("r")),205,100,2)
# fundo das telas de dentro: só as camadas de areia, sem céu (começa já no subsolo), mais alto
from cena import cena as _c
import re
fundo = _c("fd", 1440, 1200, so_areia=True)
foto("fundo", sv("0 160 1440 1040",1440,1040,fundo),1440,1040,1,False)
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


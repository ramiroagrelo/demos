# Carrusel 29/11 "Tiro 1 contra tiro 500" (Metáfora animada, paleta Hormigón).
# python3 armar.py  -> escribe lamina-01..07.html y renderiza las láminas de imagen (02, 05, 06, 07) al doble -> 1080x1350 JPEG 95.
# Las animadas (01, 03, 04) se graban con: python3 ../../plantilla/ig_video.py lamina-0N.html <seg> slide-0N.mp4
import os, math, random, asyncio, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = open(os.path.join(AQUI, "../../plantilla/newaves-isotipo-blanco.svg")).read()
N = 7
INK = "#141414"; YEL = "#F5C400"; BG = "#D6D5D1"

CSS = """
@font-face{font-family:Anton;src:url(fonts/anton-latin-400-normal.woff2)}
@font-face{font-family:Figtree;font-weight:500;src:url(fonts/figtree-latin-500-normal.woff2)}
@font-face{font-family:Figtree;font-weight:800;src:url(fonts/figtree-latin-800-normal.woff2)}
@font-face{font-family:Caveat;font-weight:700;src:url(fonts/caveat-latin-700-normal.woff2)}
@font-face{font-family:Mono;font-weight:700;src:url(fonts/space-mono-latin-700-normal.woff2)}
*{box-sizing:border-box}
html,body{margin:0;width:1080px;height:1350px;overflow:hidden}
body{font-family:Figtree;color:#141414;background:#D6D5D1;position:relative}
body:before{content:"";position:absolute;inset:0;pointer-events:none;z-index:0;opacity:.55;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='260' height='260'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .16 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"),
 url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1350'><filter id='m'><feTurbulence type='fractalNoise' baseFrequency='.012' numOctaves='4' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .22 -.02'/></filter><rect width='100%' height='100%' filter='url(%23m)'/></svg>");background-repeat:repeat,no-repeat;background-size:260px 260px,1080px 1350px}
body.negro{background:#121212;color:#EDEBE6}
body.negro:before{opacity:.35}
.top{position:absolute;top:62px;left:84px;right:84px;display:flex;justify-content:space-between;align-items:center;font-family:Mono;font-size:24px;letter-spacing:1.5px;text-transform:uppercase;z-index:3}
.top .l{display:flex;gap:14px;align-items:center}
.top .sq{width:18px;height:18px;background:#F5C400;box-shadow:0 0 0 3px #141414}
body.negro .top .sq{box-shadow:0 0 0 3px #EDEBE6}
.rule{position:absolute;top:110px;left:84px;right:84px;height:3px;background:currentColor;opacity:.85;z-index:3}
.foot{position:absolute;left:84px;right:84px;bottom:56px;display:flex;align-items:center;justify-content:space-between;z-index:3}
.who{display:flex;align-items:center;gap:16px;font-weight:800;font-size:29px}
.logo{width:62px;height:62px;border-radius:50%;background:#141414;display:flex;align-items:center;justify-content:center}
body.negro .logo{background:#2A2A2A}
.logo svg{width:37px;height:auto}
.firma{font-family:Caveat;font-weight:700;font-size:56px;transform:rotate(-4deg);line-height:1}
.firma u{text-decoration:none;border-bottom:4px solid #F5C400;padding:0 4px}
.k{font-family:Mono;font-size:28px;letter-spacing:2px;text-transform:uppercase}
.anton{font-family:Anton;font-weight:400;text-transform:uppercase;letter-spacing:.5px;line-height:.92}
.yb{background:#F5C400;color:#141414;padding:0 14px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.hand{font-family:Caveat;font-weight:700}
.h2{font-weight:800;font-size:82px;line-height:1.02;letter-spacing:-2px}
.chip{font-family:Mono;font-size:26px;letter-spacing:1px;padding:8px 16px;border:3px solid #141414;background:#D6D5D1;display:inline-block;white-space:nowrap}
.chip.y{background:#F5C400}
.abs{position:absolute}
.scene{position:absolute;inset:0;z-index:2}
.scene svg{position:absolute;left:0;top:0;overflow:visible}
.fly{position:absolute;left:0;top:0;width:130px;height:24px;offset-anchor:100% 50%;offset-rotate:auto;offset-distance:0%}
.ejemplo{font-size:22px;opacity:.55}
"""

def page(i, body, negro=False, etiqueta="La práctica", swipe=True):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body class="{"negro" if negro else ""}">'
            f'<div class="top"><div class="l"><span class="sq"></span>newaves · {etiqueta}</div><div>{i:02d}/{N:02d}{" →" if swipe else ""}</div></div><div class="rule"></div>'
            f'{body}'
            f'<div class="foot"><div class="who"><div class="logo">{LOGO}</div>@somosnewaves</div><div class="firma"><u>Rami</u></div></div>'
            '</body></html>')

# ---------- dibujos ----------
def archer(x, y, s=1.0, state="drawn", cls="", extra_style=""):
    """Arquero de palitos mirando a la derecha. (x,y) = pies. state: drawn | released | both (para animar)."""
    st = f'stroke="{INK}" stroke-width="{6/s:.2f}" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    body = (f'<circle cx="0" cy="-232" r="25" {st}/>'
            f'<path d="M0 -205 L0 -92 M0 -92 L-38 0 M0 -92 L36 0" {st}/>'
            f'<path d="M0 -186 L78 -186" {st}/>'
            f'<path d="M72 -272 Q 152 -186 72 -100" {st}/>')
    drawn = (f'<g class="st-drawn"><path d="M0 -186 L-36 -168 L-8 -186" {st}/>'
             f'<path d="M72 -272 L-8 -186 L72 -100" stroke="{INK}" stroke-width="{2.4/s:.2f}" fill="none"/>'
             f'<path d="M-8 -186 L128 -186" {st}/><path d="M128 -186 L112 -195 L112 -177 Z" fill="{INK}" stroke="{INK}" stroke-width="{3/s:.2f}" stroke-linejoin="round"/>'
             f'<path d="M-4 -186 L-18 -196 M-4 -186 L-18 -176" stroke="{YEL}" stroke-width="{5/s:.2f}" stroke-linecap="round"/></g>')
    released = (f'<g class="st-rel"><path d="M0 -186 L-30 -160 L-46 -190" {st}/>'
                f'<path d="M72 -272 L72 -100" stroke="{INK}" stroke-width="{2.4/s:.2f}" fill="none"/></g>')
    inner = body
    if state in ("drawn", "both"): inner += drawn
    if state in ("released", "both"): inner += released
    return f'<g class="{cls}" style="{extra_style}" transform="translate({x} {y}) scale({s})">{inner}</g>'

def target(cx, cy, r, floor_y, cls="", center_cls=""):
    st = f'stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"'
    legs = (f'<path d="M{cx-r*0.55:.0f} {cy+r*0.7:.0f} L{cx-r*0.85:.0f} {floor_y} M{cx+r*0.55:.0f} {cy+r*0.7:.0f} L{cx+r*0.85:.0f} {floor_y} M{cx} {cy+r*0.9:.0f} L{cx+r*0.15:.0f} {floor_y}" {st}/>')
    rings = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ECEAE4" stroke="{INK}" stroke-width="6"/>'
    for k, f in ((0.8, "#ECEAE4"), (0.6, "#ECEAE4"), (0.4, "#ECEAE4")):
        rings += f'<circle cx="{cx}" cy="{cy}" r="{r*k:.1f}" fill="{f}" stroke="{INK}" stroke-width="5"/>'
    rings += f'<circle class="{center_cls}" cx="{cx}" cy="{cy}" r="{r*0.2:.1f}" fill="{YEL}" stroke="{INK}" stroke-width="5" style="transform-origin:{cx}px {cy}px"/>'
    return f'<g class="{cls}">{legs}{rings}</g>'

def stuck(x, y, cls="", style="", gris=False):
    """Flecha clavada vista de frente: el culatín y un pedazo de varilla saliendo hacia el lector."""
    c = "#8C8B87" if gris else INK
    return (f'<g class="{cls}" style="transform-origin:{x}px {y}px;{style}">'
            f'<path d="M{x} {y} L{x-26} {y+30}" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="{x-28}" cy="{y+32}" r="8" fill="{YEL if not gris else "#BDBBB5"}" stroke="{c}" stroke-width="3.5"/>'
            f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/></g>')

ARROW_SVG = (f'<svg width="130" height="24" viewBox="0 0 130 24" style="position:static;overflow:visible">'
             f'<path d="M4 12 L122 12" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
             f'<path d="M130 12 L110 2 L110 22 Z" fill="{INK}"/>'
             f'<path d="M6 12 L-8 2 M6 12 L-8 22 M18 12 L4 2 M18 12 L4 22" stroke="{YEL}" stroke-width="5" stroke-linecap="round"/></svg>')

def svg(inner):
    return f'<svg width="1080" height="1350" viewBox="0 0 1080 1350">{inner}</svg>'

# ---------- 01 portada (animada, 7 s) ----------
FA, FB = 885, 1195          # pisos de los dos carriles
NA, NB = FA - 149, FB - 149 # altura de la flecha (escala .8)
def l01():
    css = f"""
    .fa{{offset-path:path('M252 {NA} Q 540 {NA-50} 830 {FA-125}');animation:vuela .7s 1.1s cubic-bezier(.3,.1,.6,1) forwards;opacity:0}}
    .fb{{offset-path:path('M252 {NB} Q 470 {NB-60} 668 {FB-6}');animation:vuela .75s 1.15s cubic-bezier(.3,.1,.7,1) forwards;opacity:0}}
    @keyframes vuela{{0%{{offset-distance:0%;opacity:1}}99%{{opacity:1}}100%{{offset-distance:100%;opacity:0}}}}
    .nock{{animation:fuera .01s 1.1s forwards}}
    .rel{{opacity:0;animation:dentro .01s 1.1s forwards}}
    @keyframes fuera{{to{{opacity:0}}}} @keyframes dentro{{to{{opacity:1}}}}
    .hitA{{opacity:0;animation:pop .35s 1.8s cubic-bezier(.2,1.6,.4,1) forwards}}
    .hitB{{opacity:0;animation:dentro .01s 1.9s forwards}}
    @keyframes pop{{0%{{opacity:1;transform:scale(1.8)}}100%{{opacity:1;transform:scale(1)}}}}
    .cen{{animation:latido .5s 1.85s 2 ease-in-out}}
    @keyframes latido{{50%{{transform:scale(1.45)}}}}
    .ok{{opacity:0;animation:pop .35s 2.3s cubic-bezier(.2,1.6,.4,1) forwards;transform-origin:left center}}
    .no{{opacity:0;animation:pop .35s 2.5s cubic-bezier(.2,1.6,.4,1) forwards;transform-origin:left center}}
    .tray{{stroke-dasharray:10 14;opacity:0;animation:dentro .01s 1.8s forwards}}
    .cir{{stroke-dasharray:1000;stroke-dashoffset:1000;animation:traza .9s 3.0s ease-out forwards}}
    @keyframes traza{{to{{stroke-dashoffset:0}}}}
    .ojo{{opacity:0;animation:dentro .3s 3.8s forwards}}
    """
    ca = FA - 125; cb = FB - 125
    sc = ""
    sc += f'<path d="M84 {FA} L996 {FA}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    sc += f'<path d="M84 {FB} L996 {FB}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    sc += target(830, ca, 108, FA, center_cls="cen")
    sc += target(830, cb, 108, FB)
    for y in (FA, FB):
        sc += f'<g class="nock">{archer(150, y, 0.8, "drawn")}</g>'
        sc += f'<g class="rel">{archer(150, y, 0.8, "released")}</g>'
    sc += f'<path class="tray" d="M252 {NA} Q 540 {NA-50} 815 {ca-3}" stroke="{INK}" stroke-width="3" fill="none" opacity=".45"/>'
    sc += f'<path class="tray" d="M252 {NB} Q 470 {NB-60} 625 {FB-52}" stroke="{INK}" stroke-width="3" fill="none" opacity=".45"/>'
    sc += stuck(830, ca, cls="hitA")
    x2, y2 = 668, FB - 4; x1, y1 = 620, FB - 58
    sc += (f'<g class="hitB"><path d="M{x1} {y1} L{x2} {y2}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
           f'<path d="M{x1+2} {y1+2} L{x1-16} {y1-2} M{x1+2} {y1+2} L{x1} {y1-16} M{x1+13} {y1+14} L{x1-5} {y1+10} M{x1+13} {y1+14} L{x1+11} {y1-4}" stroke="{YEL}" stroke-width="5" stroke-linecap="round"/></g>')
    sc += (f'<path class="cir" d="M700 {ca-80} C 760 {ca-150}, 960 {ca-150}, 975 {ca-10} C 990 {ca+110}, 920 {ca+150}, 820 {ca+148} '
           f'C 700 {ca+146}, 660 {ca+60}, 690 {ca-40}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    body = f"""<style>{css}</style>
    <div class="abs" style="left:84px;top:150px;right:84px;z-index:3">
      <div class="k">Dos arqueros · el mismo blanco</div>
      <div class="anton" style="font-size:122px;margin-top:22px;line-height:1">Tiro 1 contra</div>
      <div class="anton" style="font-size:172px;margin-top:22px;line-height:1"><span class="yb" style="display:inline-block;padding:10px 20px 4px">tiro 500</span></div>
      <div class="hand" style="font-size:60px;margin-top:10px;transform:rotate(-2deg);transform-origin:left">¿a quién le apostás?</div>
    </div>
    <div class="scene">{svg(sc)}
      <div class="fly fa">{ARROW_SVG}</div><div class="fly fb">{ARROW_SVG}</div>
    </div>
    <div class="abs ok" style="left:290px;top:{FA-58}px;z-index:3"><span class="chip y">tiro 1 · centro</span></div>
    <div class="abs no" style="left:290px;top:{FB-58}px;z-index:3"><span class="chip">tiro 1 · afuera</span></div>
    <div class="abs ojo hand" style="left:500px;top:{ca-160}px;font-size:44px;transform:rotate(-6deg);z-index:3">a la primera</div>
    """
    return page(1, body)

# ---------- 02 imagen ----------
def l02():
    sc = target(740, 860, 220, 1182)
    sc += f'<path d="M84 1182 L996 1182" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    sc += stuck(740, 860)
    st = f'stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    sc += (f'<g transform="translate(200 1182)"><circle cx="0" cy="-262" r="28" {st}/>'
           f'<path d="M0 -234 L0 -104 M0 -104 L-42 0 M0 -104 L40 0 M0 -210 L-58 -290 M0 -210 L58 -292" {st}/>'
           f'<path d="M30 -330 Q 90 -290 86 -250" {st}/><path d="M30 -330 L86 -250" stroke="{INK}" stroke-width="2.4"/>'
           f'<path d="M-92 -300 L-74 -318 M-98 -270 L-74 -272 M-70 -336 L-64 -312" {st}/></g>')
    # nota a mano con flecha
    sc += f'<path d="M960 560 C 990 640, 900 720, 780 830" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M796 802 L776 834 L812 830" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    body = f"""
    <div class="abs" style="left:84px;top:180px;right:84px;z-index:3">
      <div class="k">Arquero 1</div>
      <div class="h2" style="margin-top:22px">A uno le salió<br>a la <span class="yb">primera.</span></div>
    </div>
    <div class="scene">{svg(sc)}</div>
    <div class="abs hand" style="left:850px;top:490px;font-size:54px;transform:rotate(4deg);z-index:3">tiro 1</div>
    """
    return page(2, body)

# ---------- 03 animada (9 s): el otro sigue tirando ----------
VALS = [1,2,4,7,12,18,26,37,50,64,80,100,125,150,180,210,240,280,320,360,400,440,475,499]
T0, DT = 0.9, 0.27
def hits():
    random.seed(29)
    pts = []
    n = len(VALS)
    for i in range(n):
        frac = i / (n - 1)
        r = 205 - 180 * frac + random.uniform(-14, 14)   # de afuera hacia el centro
        r = max(r, 26)
        a = random.uniform(0, 2 * math.pi)
        pts.append((800 + r * math.cos(a), 860 + r * math.sin(a) * 0.95))
    return pts

def l03():
    css = f"""
    .fl{{offset-path:path('M316 876 Q 560 815 790 858');animation:vuela {DT}s {T0-DT:.2f}s linear {len(VALS)} forwards;opacity:0}}
    @keyframes vuela{{0%{{offset-distance:0%;opacity:1}}95%{{opacity:1}}100%{{offset-distance:100%;opacity:0}}}}
    .dr{{animation:tira {DT}s {T0-DT:.2f}s steps(1) {len(VALS)}}}
    .rl{{opacity:0;animation:tira2 {DT}s {T0-DT:.2f}s steps(1) {len(VALS)}}}
    @keyframes tira{{0%{{opacity:1}}55%{{opacity:0}}100%{{opacity:1}}}}
    @keyframes tira2{{0%{{opacity:0}}55%{{opacity:1}}100%{{opacity:0}}}}
    .h{{opacity:0;animation:pop .22s cubic-bezier(.2,1.6,.4,1) forwards}}
    @keyframes pop{{0%{{opacity:1;transform:scale(1.9)}}100%{{opacity:1;transform:scale(1)}}}}
    .c{{position:absolute;right:0;top:0;opacity:0;animation-name:on;animation-timing-function:step-end}}
    .c.last{{animation-fill-mode:forwards}}
    @keyframes on{{0%,100%{{opacity:1}}}}
    @keyframes ver{{to{{opacity:1}}}}
    .cerca{{opacity:0;animation:ver .3s {T0+DT*len(VALS)+0.3:.2f}s forwards}}
    .flecha{{stroke-dasharray:420;stroke-dashoffset:420;animation:traza .8s {T0+DT*len(VALS)+0.1:.2f}s ease-out forwards}}
    @keyframes traza{{to{{stroke-dashoffset:0}}}}
    """
    sc = f'<path d="M84 1110 L996 1110" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    sc += target(800, 860, 215, 1110)
    sc += f'<g class="dr">{archer(150, 1110, 1.12, "drawn")}</g><g class="rl">{archer(150, 1110, 1.12, "released")}</g>'
    for i, (x, y) in enumerate(hits()):
        sc += stuck(round(x), round(y), cls="h", style=f"animation-delay:{T0 + i*DT:.2f}s")
    sc += f'<path class="flecha" d="M960 560 C 1010 640, 990 700, 930 742" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    counter = f'<div class="c" style="animation-delay:0s;animation-duration:{T0:.2f}s">001</div>' + "".join(
        f'<div class="c{" last" if i == len(VALS)-1 else ""}" style="animation-delay:{T0 + i*DT:.2f}s;animation-duration:{DT:.2f}s">{v:03d}</div>' for i, v in enumerate(VALS))
    body = f"""<style>{css}</style>
    <div class="abs" style="left:84px;top:180px;right:84px;z-index:3">
      <div class="k">Arquero 2</div>
      <div class="h2" style="margin-top:22px">El otro siguió<br><span class="yb">tirando.</span></div>
    </div>
    <div class="abs" style="right:84px;top:200px;z-index:3;text-align:right">
      <div class="k" style="opacity:.7">tiro n°</div>
      <div class="anton" style="position:relative;width:250px;height:150px;font-size:150px;margin-top:8px">{counter}</div>
    </div>
    <div class="scene">{svg(sc)}<div class="fly fl">{ARROW_SVG}</div></div>
    <div class="abs hand cerca" style="left:640px;top:470px;font-size:52px;transform:rotate(-3deg);z-index:3">cada vez más cerca</div>
    """
    return page(3, body)

# ---------- 04 animada (6 s): tiro 500 ----------
def l04():
    css = """
    .fl{offset-path:path('M316 876 Q 560 800 800 860');animation:vuela 1.3s .9s cubic-bezier(.25,.1,.5,1) forwards;opacity:0}
    @keyframes vuela{0%{offset-distance:0%;opacity:1}99%{opacity:1}100%{offset-distance:100%;opacity:0}}
    .dr{animation:fuera .01s .9s forwards} .rl{opacity:0;animation:ver .01s .9s forwards}
    @keyframes fuera{to{opacity:0}} @keyframes ver{to{opacity:1}}
    .hit{opacity:0;animation:pop .4s 2.2s cubic-bezier(.2,1.6,.4,1) forwards}
    @keyframes pop{0%{opacity:1;transform:scale(2)}100%{opacity:1;transform:scale(1)}}
    .cen{animation:latido .5s 2.2s 2 ease-in-out}
    @keyframes latido{50%{transform:scale(1.5)}}
    .ray{stroke-dasharray:60;stroke-dashoffset:60;animation:traza .35s 2.3s ease-out forwards}
    .cir{stroke-dasharray:1500;stroke-dashoffset:1500;animation:traza 1s 2.9s ease-out forwards}
    @keyframes traza{to{stroke-dashoffset:0}}
    .n499{animation:fuera .01s 2.2s forwards} .n500{opacity:0;animation:ver .01s 2.2s forwards}
    .cen-t{opacity:0;animation:ver .3s 3.7s forwards}
    """
    sc = f'<path d="M84 1110 L996 1110" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    sc += target(800, 860, 215, 1110, center_cls="cen")
    for (x, y) in hits():
        sc += stuck(round(x), round(y), gris=True)
    sc += f'<g class="dr">{archer(150, 1110, 1.12, "drawn")}</g><g class="rl">{archer(150, 1110, 1.12, "released")}</g>'
    sc += stuck(800, 860, cls="hit")
    for k in range(8):
        a = k * math.pi / 4 + math.pi / 8
        x1, y1 = 800 + 70 * math.cos(a), 860 + 70 * math.sin(a)
        x2, y2 = 800 + 120 * math.cos(a), 860 + 120 * math.sin(a)
        sc += f'<path class="ray" d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" stroke="{YEL}" stroke-width="10" stroke-linecap="round"/>'
    sc += f'<path class="cir" d="M600 700 C 680 600, 960 600, 1015 760 C 1060 900, 960 1080, 800 1082 C 620 1084, 560 940, 575 820" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    body = f"""<style>{css}</style>
    <div class="abs" style="left:84px;top:180px;right:84px;z-index:3">
      <div class="k">Arquero 2</div>
      <div class="anton" style="font-size:190px;margin-top:18px;position:relative;height:180px">
        <span class="n499 abs" style="left:0;top:0">Tiro 499</span>
        <span class="n500 abs" style="left:0;top:0">Tiro <span class="yb">500</span></span>
      </div>
    </div>
    <div class="scene">{svg(sc)}<div class="fly fl">{ARROW_SVG}</div></div>
    <div class="abs hand cen-t" style="left:160px;top:560px;font-size:70px;transform:rotate(-4deg);z-index:3">centro. y ya sabe por qué.</div>
    """
    return page(4, body)

# ---------- 05 imagen: 6 meses después ----------
def tally(x0, y0, groups, cols, gw, gh):
    out = ""
    for g in range(groups):
        cx = x0 + (g % cols) * gw; cy = y0 + (g // cols) * gh
        for k in range(4):
            xx = cx + 4 + k * (gw - 12) / 4
            out += f'<path d="M{xx:.1f} {cy+3} L{xx+1.5:.1f} {cy+gh-9}" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'
        out += f'<path d="M{cx:.1f} {cy+gh-12} L{cx+gw-6:.1f} {cy+5}" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'
    return out

def l05():
    sc = ""
    # tarjeta izquierda
    sc += f'<rect x="84" y="500" width="420" height="630" fill="#ECEAE4" stroke="{INK}" stroke-width="5"/>'
    sc += f'<path d="M294 640 L296 860" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
    # tarjeta derecha
    sc += f'<rect x="576" y="500" width="420" height="630" fill="#ECEAE4" stroke="{INK}" stroke-width="5"/>'
    sc += tally(606, 566, 100, 10, 36, 30)
    body = f"""
    <div class="abs" style="left:84px;top:180px;right:84px;z-index:3">
      <div class="k">6 meses después</div>
      <div class="h2" style="margin-top:22px;font-size:76px">Volvé a medir a los dos.</div>
    </div>
    <div class="scene">{svg(sc)}</div>
    <div class="abs" style="left:84px;top:520px;width:420px;text-align:center;z-index:3" ><span class="k">uno</span></div>
    <div class="abs" style="left:576px;top:520px;width:420px;text-align:center;z-index:3"><span class="k">el otro</span></div>
    <div class="abs" style="left:84px;top:930px;width:420px;text-align:center;z-index:3">
      <div class="anton" style="font-size:96px">1</div><div style="font-weight:800;font-size:38px;margin-top:6px">acierto</div></div>
    <div class="abs" style="left:576px;top:930px;width:420px;text-align:center;z-index:3">
      <div class="anton" style="font-size:96px"><span class="yb">500</span></div><div style="font-weight:800;font-size:38px;margin-top:6px">tiros de práctica</div></div>
    <div class="abs hand" style="left:84px;top:1146px;right:84px;font-size:44px;text-align:center;z-index:3">¿A cuál le das el próximo tiro importante?</div>
    """
    return page(5, body)

# ---------- 06 imagen (negro): la bajada a contenido ----------
def l06():
    cells = ""
    # 100 cuadraditos = 100 posts (20 x 5)
    s, g = 37, 9
    x0, y0 = 84, 800
    for k in range(100):
        x = x0 + (k % 20) * (s + g); y = y0 + (k // 20) * (s + g)
        if k == 0:
            cells += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="none" stroke="#EDEBE6" stroke-width="3"/>'
        elif k == 99:
            cells += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{YEL}"/><circle cx="{x+s/2}" cy="{y+s/2}" r="9" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="{x+s/2}" cy="{y+s/2}" r="3" fill="{INK}"/>'
        else:
            cells += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#3A3A3A"/>'
    cells += f'<path d="M100 1060 C 90 1100, 120 1120, 160 1112" stroke="#EDEBE6" stroke-width="4" fill="none" stroke-linecap="round"/>'
    cells += f'<path d="M960 1060 C 980 1100, 950 1124, 905 1114" stroke="{YEL}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    body = f"""
    <div class="abs" style="left:84px;top:200px;right:84px;z-index:3">
      <div class="k" style="color:#F5C400">Ahora, en tu Instagram</div>
      <div class="h2" style="margin-top:30px;font-size:84px">Tu post 1 no tiene<br>que pegar.</div>
      <div class="anton" style="font-size:142px;margin-top:40px;color:#F5C400;white-space:nowrap">Tu post 100, sí.</div>
    </div>
    <div class="scene">{svg(cells)}</div>
    <div class="abs hand" style="left:84px;top:1112px;font-size:44px;color:#EDEBE6;z-index:3">post 1</div>
    <div class="abs hand" style="right:84px;top:1112px;font-size:44px;color:#F5C400;z-index:3">post 100</div>
    """
    return page(6, body, negro=True)

# ---------- 07 imagen: cierre compartir ----------
def l07():
    sc = (f'<path d="M150 1040 C 300 1120, 420 900, 560 960 C 660 1000, 640 1080, 720 1050" stroke="{INK}" stroke-width="4" fill="none" stroke-dasharray="4 16" stroke-linecap="round"/>'
          f'<g transform="translate(730 900) rotate(-18)">'
          f'<path d="M0 120 L260 0 L170 230 L120 150 Z" fill="#ECEAE4" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
          f'<path d="M120 150 L260 0" stroke="{INK}" stroke-width="5"/>'
          f'<path d="M120 150 L110 215 L150 182" fill="{YEL}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></g>')
    body = f"""
    <div class="abs" style="left:84px;top:200px;right:84px;z-index:3">
      <div class="k">Antes de irte</div>
      <div class="anton" style="font-size:112px;margin-top:30px;line-height:1.12">Mandáselo<br>a alguien que<br>está por <span class="yb">largar.</span></div>
      <div style="font-weight:500;font-size:42px;line-height:1.3;margin-top:44px;max-width:820px">Ese que no publica porque el primero “tiene que salir bien”.</div>
    </div>
    <div class="scene">{svg(sc)}</div>
    """
    return page(7, body, swipe=False)

LAMINAS = {1: l01, 2: l02, 3: l03, 4: l04, 5: l05, 6: l06, 7: l07}
IMAGEN = [2, 5, 6, 7]

async def render(nums):
    from playwright.async_api import async_playwright
    from PIL import Image
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"))
        pg = await (await b.new_context(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)).new_page()
        for n in nums:
            h = os.path.join(AQUI, f"lamina-{n:02d}.html")
            await pg.goto("file://" + h); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
            big = os.path.join(AQUI, f"_tmp{n}.png"); await pg.screenshot(path=big)
            Image.open(big).convert("RGB").resize((1080, 1350), Image.LANCZOS).save(
                os.path.join(AQUI, f"slide-{n:02d}.jpg"), "JPEG", quality=95, subsampling=0, optimize=True)
            os.remove(big)
        await b.close()

if __name__ == "__main__":
    for n, f in LAMINAS.items():
        open(os.path.join(AQUI, f"lamina-{n:02d}.html"), "w").write(f())
    asyncio.run(render(IMAGEN))
    print("ok")

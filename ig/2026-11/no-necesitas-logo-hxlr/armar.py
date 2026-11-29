# Carrusel 29/11 "No necesitás un logo. Necesitás un sistema." (Clase de marca, estructura de @julioiero).
# Plantilla repetida en cada lámina: "No necesitás: 1 cosa" / "Necesitás: estas 4". Marca de ejemplo inventada: Horno Lento.
# python3 armar.py -> escribe lamina-01..07.html y renderiza las de imagen (02, 04, 06, 07) al doble -> 1080x1350 JPEG 95.
# Animadas (01, 03, 05): python3 ../../plantilla/ig_video.py lamina-0N.html <seg> slide-0N.mp4
import os, asyncio
AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO_NW = open(os.path.join(AQUI, "../../plantilla/newaves-isotipo-blanco.svg")).read()
N = 7
INK = "#151515"; RED = "#E0301E"; BG = "#F1EEE8"
# Marca de ejemplo
VERDE = "#2F5D3A"; TRIGO = "#E9B44C"; CREMA = "#F5ECDD"; CAFE = "#3B2A20"

CSS = """
@font-face{font-family:Archivo;font-weight:900;src:url(fonts/archivo-latin-900-normal.woff2)}
@font-face{font-family:Archivo;font-weight:800;src:url(fonts/archivo-latin-800-normal.woff2)}
@font-face{font-family:Fraunces;font-weight:900;src:url(fonts/fraunces-latin-900-normal.woff2)}
@font-face{font-family:Fraunces;font-weight:700;src:url(fonts/fraunces-latin-700-normal.woff2)}
@font-face{font-family:Fraunces;font-weight:900;font-style:italic;src:url(fonts/fraunces-latin-900-italic.woff2)}
@font-face{font-family:Fraunces;font-weight:700;font-style:italic;src:url(fonts/fraunces-latin-700-italic.woff2)}
@font-face{font-family:DM;font-weight:400;src:url(fonts/dm-sans-latin-400-normal.woff2)}
@font-face{font-family:DM;font-weight:500;src:url(fonts/dm-sans-latin-500-normal.woff2)}
@font-face{font-family:DM;font-weight:700;src:url(fonts/dm-sans-latin-700-normal.woff2)}
@font-face{font-family:Figtree;font-weight:500;src:url(fonts/figtree-latin-500-normal.woff2)}
@font-face{font-family:Figtree;font-weight:800;src:url(fonts/figtree-latin-800-normal.woff2)}
@font-face{font-family:Caveat;font-weight:700;src:url(fonts/caveat-latin-700-normal.woff2)}
@font-face{font-family:Mono;font-weight:700;src:url(fonts/space-mono-latin-700-normal.woff2)}
*{box-sizing:border-box;margin:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:Figtree;color:#151515;background:radial-gradient(120% 90% at 30% 10%,#F7F5F0 0%,#F1EEE8 55%,#E6E2DA 100%);position:relative}
body:before{content:"";position:absolute;inset:0;pointer-events:none;z-index:50;opacity:.5;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='260' height='260'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .12 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>");background-size:260px 260px}
.top{position:absolute;top:54px;left:72px;right:72px;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;font-family:Mono;font-size:21px;letter-spacing:1.6px;text-transform:uppercase}
.top .l{display:flex;gap:12px;align-items:center}.top .sq{width:15px;height:15px;background:#E0301E}
.top .r{text-align:right}
.rule{position:absolute;top:92px;left:72px;right:72px;height:3px;background:#151515}
.foot{position:absolute;left:72px;right:72px;bottom:44px;display:flex;align-items:center;justify-content:space-between}
.who{display:flex;align-items:center;gap:12px;font-weight:800;font-size:24px}
.logo{width:48px;height:48px;border-radius:50%;background:#151515;display:flex;align-items:center;justify-content:center}
.logo svg{width:29px;height:auto}
.ej{font-family:Mono;font-size:17px;letter-spacing:1px;text-transform:uppercase;opacity:.55}
.abs{position:absolute}
.no{font-family:Figtree;font-weight:500;font-size:34px;color:#6B665E}
.big{font-family:Archivo;font-weight:900;font-size:96px;line-height:.95;letter-spacing:-2px}
.si{font-family:Archivo;font-weight:900;font-size:58px;letter-spacing:-1px;line-height:1}
.si i{font-family:Fraunces;font-style:italic;font-weight:900;color:#E0301E;letter-spacing:0}
.strike{position:relative;display:inline-block}
.strike:after{content:"";position:absolute;left:-6px;right:-6px;top:54%;height:9px;background:#E0301E;transform:rotate(-3deg)}
.card{position:absolute;background:#FFFFFF;border-radius:18px;box-shadow:0 2px 0 rgba(0,0,0,.06),0 14px 30px -18px rgba(0,0,0,.35);overflow:hidden}
.tag{position:absolute;left:18px;bottom:16px;font-family:Mono;font-size:17px;letter-spacing:1px;text-transform:uppercase;background:#151515;color:#fff;padding:5px 10px;border-radius:6px}
.use{position:absolute;right:18px;bottom:18px;font-family:DM;font-weight:500;font-size:19px;color:#6B665E;text-align:right}
.divi{position:absolute;left:72px;right:72px;height:2px;background:repeating-linear-gradient(90deg,#151515 0 10px,transparent 10px 20px);opacity:.5}
.num{position:absolute;width:40px;height:40px;border-radius:50%;background:#E0301E;color:#fff;font-family:Mono;font-size:18px;display:flex;align-items:center;justify-content:center}
.hand{font-family:Caveat;font-weight:700}
"""

def page(i, body, etiqueta="Clase de marca", ejemplo=True, swipe=True):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="top"><div class="l"><span class="sq"></span>{etiqueta}</div><div>@somosnewaves</div><div class="r">{i:02d}/{N:02d}{" →" if swipe else ""}</div></div><div class="rule"></div>'
            f'{body}'
            f'<div class="foot"><div class="who"><div class="logo">{LOGO_NW}</div>@somosnewaves</div>'
            f'<div class="ej">{"Horno Lento es una marca de ejemplo" if ejemplo else ""}</div></div>'
            '</body></html>')

# ---------- marca de ejemplo ----------
def iso(main=VERDE, inner=CREMA, loaf=TRIGO, base=CAFE, score=CAFE, size=100):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100">'
            f'<path d="M8 95 V52 A42 42 0 0 1 92 52 V95 Z" fill="{main}"/>'
            f'<path d="M27 95 V66 A23 23 0 0 1 73 66 V95 Z" fill="{inner}"/>'
            f'<ellipse cx="50" cy="84" rx="18" ry="9.5" fill="{loaf}"/>'
            f'<path d="M41 86 L45 80 M48 87 L52 80 M55 86 L59 80" stroke="{score}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<rect x="2" y="93" width="96" height="6" rx="2" fill="{base}"/></svg>')

def wordmark(color=CAFE, size=56, sub=True, subcolor=None, align="center"):
    s = (f'<div style="font-family:Fraunces;font-weight:900;font-size:{size}px;letter-spacing:{size*0.04:.1f}px;color:{color};line-height:1;text-align:{align};white-space:nowrap">HORNO LENTO</div>')
    if sub:
        s += (f'<div style="font-family:DM;font-weight:500;font-size:{size*0.30:.0f}px;letter-spacing:{size*0.09:.1f}px;color:{subcolor or color};'
              f'text-transform:uppercase;margin-top:{size*0.22:.0f}px;text-align:{align};white-space:nowrap">panadería de masa madre</div>')
    return s

def logo_principal(scale=1.0, mono=False):
    c = "#FFFFFF" if mono else CAFE
    ic = iso(*(("#FFFFFF", CAFE, "#FFFFFF", "#FFFFFF", CAFE) if mono else ()), size=int(96*scale))
    return f'<div style="display:flex;flex-direction:column;align-items:center;gap:{14*scale:.0f}px">{ic}{wordmark(c, int(46*scale), subcolor=("#E8DCCB" if mono else VERDE))}</div>'

def logo_horizontal(scale=1.0):
    return (f'<div style="display:flex;align-items:center;gap:{16*scale:.0f}px">{iso(size=int(78*scale))}'
            f'<div>{wordmark(CAFE, int(40*scale), subcolor=VERDE, align="left")}</div></div>')

def cell(x, y, w, h, inner, tag, use, bg="#FFFFFF", cls="", style="", tagdark=False):
    tg = f'<div class="tag" style="{"background:#fff;color:#151515" if tagdark else ""}">{tag}</div>'
    us = f'<div class="use" style="{"color:#E8DCCB" if tagdark else ""}">{use}</div>' if use else ""
    return (f'<div class="card {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};{style}">'
            f'<div style="position:absolute;inset:0 0 50px 0;display:flex;align-items:center;justify-content:center">{inner}</div>{tg}{us}</div>')

# grilla 2x2 de abajo
GX = [72, 552]; GY = [700, 980]; GW = 456; GH = 256

def head(no_txt, si_html, ex_html, ex_bg="#FFFFFF", ex_cls="", ex_style=""):
    """Mitad de arriba: 'No necesitás:' + la cosa (tachada) + 1 ejemplo grande. Abajo, 'Necesitás:'."""
    return f"""
    <div class="abs" style="left:72px;top:150px;width:430px">
      <div class="no">No necesitás:</div>
      <div class="big" style="margin-top:18px">{no_txt}</div>
    </div>
    <div class="card {ex_cls}" style="left:540px;top:140px;width:468px;height:400px;background:{ex_bg};{ex_style}">
      <div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">{ex_html}</div>
    </div>
    <div class="divi" style="top:585px"></div>
    <div class="abs si" style="left:72px;top:612px">{si_html}</div>
    """

# ---------- 01 portada animada ----------
def l01():
    css = """
    @keyframes go{from{transform:translate(240px,102px) scale(1.7)}to{transform:none}}
    @keyframes pop{0%{opacity:0;transform:scale(.4)}70%{opacity:1;transform:scale(1.04)}100%{opacity:1;transform:scale(1)}}
    @keyframes inn{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
    @keyframes draw{from{stroke-dashoffset:400}to{stroke-dashoffset:0}}
    .c1{animation:go 1.1s cubic-bezier(.6,0,.2,1) 1.6s both;transform-origin:50% 50%}
    .c2{animation:pop .6s ease-out 2.7s both}.c3{animation:pop .6s ease-out 3.1s both}.c4{animation:pop .6s ease-out 3.5s both}
    .nota{animation:inn .5s ease-out 4.3s both}
    .nota path{stroke-dasharray:400;animation:draw .8s ease-out 4.5s both}
    """
    cards = (cell(GX[0], GY[0], GW, GH, logo_principal(0.85), "Principal", "", cls="c1") +
             cell(GX[1], GY[0], GW, GH, logo_horizontal(0.9), "Horizontal", "", cls="c2") +
             cell(GX[0], GY[1], GW, GH, iso(size=150), "Isotipo", "", cls="c3") +
             cell(GX[1], GY[1], GW, GH, logo_principal(0.85, mono=True), "Monocromo", "", bg=CAFE, cls="c4", tagdark=True))
    body = f"""<style>{css}</style>
    <div class="abs" style="left:72px;top:140px;right:60px">
      <div class="big" style="font-size:138px;line-height:.92">No necesitás<br><span class="strike">un logo.</span></div>
      <div style="font-family:Fraunces;font-style:italic;font-weight:900;font-size:104px;color:#E0301E;margin-top:26px;line-height:1">Necesitás un sistema.</div>
    </div>
    {cards}
    <div class="abs nota hand" style="left:600px;top:600px;font-size:44px;color:#151515;transform:rotate(-4deg)">y esto es solo el logo
      <svg class="abs" style="left:330px;top:-10px;overflow:visible" width="80" height="90"><path d="M10 10 C 60 10, 70 40, 50 80 M50 80 L38 64 M50 80 L64 68" stroke="#E0301E" stroke-width="5" fill="none" stroke-linecap="round"/></svg></div>
    """
    return page(1, body)

# ---------- 02 logo ----------
def l02():
    ex = logo_principal(1.0)
    top = head("un logo.", 'Necesitás: <i>4 versiones.</i>', ex)
    cards = (cell(GX[0], GY[0], GW, GH, logo_principal(0.85), "Principal", "carteles, web") +
             cell(GX[1], GY[0], GW, GH, logo_horizontal(0.9), "Horizontal", "encabezados, mails") +
             cell(GX[0], GY[1], GW, GH, iso(size=150), "Isotipo", "foto de perfil, sellos") +
             cell(GX[1], GY[1], GW, GH, logo_principal(0.85, mono=True), "Monocromo", "sobre fotos, bolsas", bg=CAFE, tagdark=True))
    return page(2, top + cards)

# ---------- 03 colores animada ----------
def l03():
    css = """
    @keyframes fill{from{transform:scaleY(0)}to{transform:scaleY(1)}}
    @keyframes inn{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
    .sw{position:absolute;inset:0;transform-origin:50% 100%}
    .f1{animation:fill .7s cubic-bezier(.5,0,.2,1) 1.0s both}.f2{animation:fill .7s cubic-bezier(.5,0,.2,1) 1.7s both}
    .f3{animation:fill .7s cubic-bezier(.5,0,.2,1) 2.4s both}.f4{animation:fill .7s cubic-bezier(.5,0,.2,1) 3.1s both}
    .t1{animation:inn .4s ease-out 1.5s both}.t2{animation:inn .4s ease-out 2.2s both}.t3{animation:inn .4s ease-out 2.9s both}.t4{animation:inn .4s ease-out 3.6s both}
    .ghost{position:absolute;inset:14px;border:3px dashed #B9B3A8;border-radius:12px}
    .hex{font-family:Mono;font-size:40px;letter-spacing:1px}
    .nm{font-family:Archivo;font-weight:900;font-size:34px}
    .us{font-family:DM;font-weight:500;font-size:21px;margin-top:6px;opacity:.85}
    """
    def sw(k, x, y, color, txt, name, hexc, use):
        return (f'<div class="card" style="left:{x}px;top:{y}px;width:{GW}px;height:{GH}px;background:#fff">'
                f'<div class="ghost"></div><div class="sw f{k}" style="background:{color}"></div>'
                f'<div class="abs t{k}" style="left:26px;top:24px;color:{txt}"><div class="nm">{name}</div><div class="us">{use}</div></div>'
                f'<div class="abs t{k} hex" style="left:26px;bottom:22px;color:{txt}">{hexc}</div></div>')
    ex = (f'<div style="position:absolute;inset:0;background:{VERDE}"></div>'
          f'<div class="hex" style="position:absolute;left:28px;bottom:24px;color:#fff;font-family:Mono;font-size:44px">#2F5D3A</div>'
          f'<div style="position:absolute;left:28px;top:24px;color:#fff;font-family:Archivo;font-weight:900;font-size:34px">Verde horno</div>')
    top = head("un color.", 'Necesitás: <i>4, con su código.</i>', ex)
    cards = (sw(1, GX[0], GY[0], VERDE, "#fff", "Principal", "#2F5D3A", "logo, botones, carteles") +
             sw(2, GX[1], GY[0], TRIGO, CAFE, "Acento", "#E9B44C", "ofertas, detalles, “nuevo”") +
             sw(3, GX[0], GY[1], CREMA, CAFE, "Neutro", "#F5ECDD", "fondos, mucho aire") +
             sw(4, GX[1], GY[1], CAFE, "#fff", "Oscuro", "#3B2A20", "textos, precios"))
    return page(3, f"<style>{css}</style>" + top + cards)

# ---------- 04 tipografía ----------
def l04():
    ex = ('<div style="text-align:center">'
          '<div style="font-family:Fraunces;font-style:italic;font-weight:900;font-size:92px;color:#3B2A20;line-height:1">Horno<br>Lento</div>'
          '<div class="hand" style="font-size:36px;color:#6B665E;margin-top:18px">“qué linda letra”</div></div>')
    top = head("una letra<br>linda.", 'Necesitás: <i>4 usos.</i>', ex)
    def t(x, y, sample, tag, font):
        return (f'<div class="card" style="left:{x}px;top:{y}px;width:{GW}px;height:{GH}px">'
                f'<div style="position:absolute;left:26px;right:26px;top:26px;bottom:62px;display:flex;align-items:center">{sample}</div>'
                f'<div class="tag">{tag}</div><div class="use" style="font-family:Mono;font-size:17px;letter-spacing:.5px">{font}</div></div>')
    cards = (t(GX[0], GY[0], f'<div style="font-family:Fraunces;font-weight:900;font-size:66px;line-height:1;color:{CAFE}">Pan de<br>campo</div>', "Títulos", "Fraunces Black") +
             t(GX[1], GY[0], f'<div style="font-family:DM;font-weight:400;font-size:29px;line-height:1.35;color:{CAFE}">Fermentado 24 horas y horneado a la mañana, todos los días.</div>', "Texto", "DM Sans") +
             t(GX[0], GY[1], f'<div style="font-family:Mono;font-size:31px;line-height:1.45;color:{CAFE};letter-spacing:.5px">LUN A SÁB<br>7 A 13 H<br>PEDIDOS: 24 H</div>', "Datos", "Space Mono") +
             t(GX[1], GY[1], f'<div class="hand" style="font-size:82px;line-height:1;color:{VERDE};transform:rotate(-4deg)">¡recién<br>salido!</div>', "A mano", "Caveat"))
    return page(4, top + cards)

# ---------- 05 formatos animada ----------
def mock(w, h):
    m = min(w, h)
    return (f'<div style="width:{w}px;height:{h}px;background:{VERDE};border-radius:{m*0.05:.0f}px;position:relative;overflow:hidden;flex:none">'
            f'<div style="position:absolute;left:{m*0.09:.0f}px;top:{m*0.09:.0f}px">{iso(main=CREMA, inner=VERDE, loaf=TRIGO, base=CREMA, score=CAFE, size=int(m*0.2))}</div>'
            f'<div style="position:absolute;left:{m*0.09:.0f}px;right:{m*0.07:.0f}px;bottom:{m*0.09:.0f}px;color:{CREMA}">'
            f'<div style="font-family:Fraunces;font-weight:900;font-size:{m*0.135:.0f}px;line-height:.98">Medialunas<br>de manteca</div>'
            f'<div class="hand" style="font-size:{m*0.13:.0f}px;color:{TRIGO};margin-top:{m*0.03:.0f}px;line-height:1">salen a las 8</div></div></div>')

def l05():
    css = """
    @keyframes inn{0%{opacity:0;transform:translateY(40px) scale(.85)}100%{opacity:1;transform:none}}
    .m1{animation:inn .6s cubic-bezier(.3,0,.2,1) 1.0s both}.m2{animation:inn .6s cubic-bezier(.3,0,.2,1) 1.6s both}
    .m3{animation:inn .6s cubic-bezier(.3,0,.2,1) 2.2s both}.m4{animation:inn .6s cubic-bezier(.3,0,.2,1) 2.8s both}
    .lbl{position:absolute;left:18px;bottom:16px}
    """
    def f(k, x, y, w, h, tag, use):
        return (f'<div class="card" style="left:{x}px;top:{y}px;width:{GW}px;height:{GH}px;background:#FBFAF7">'
                f'<div class="m{k}" style="position:absolute;left:0;right:0;top:16px;height:{GH-80}px;display:flex;align-items:center;justify-content:center">{mock(w, h)}</div>'
                f'<div class="tag">{tag}</div><div class="use">{use}</div></div>')
    ex = mock(250, 312)
    top = head("un post.", 'Necesitás: <i>4 medidas.</i>', ex, ex_bg="#FBFAF7")
    H = GH - 84
    cards = (f(1, GX[0], GY[0], int(H*9/16), H, "Historia 9:16", "historias, estados") +
             f(2, GX[1], GY[0], int(H*4/5), H, "Feed 4:5", "Instagram") +
             f(3, GX[0], GY[1], H, H, "Cuadrado 1:1", "WhatsApp, catálogo") +
             f(4, GX[1], GY[1], int(H*16/9), H, "Horizontal 16:9", "web, portada"))
    return page(5, f"<style>{css}</style>" + top + cards)

# ---------- 06 todo junto ----------
def l06():
    tw, th, gap = 222, 150, 16
    x0, y0 = 72, 500
    tiles = []
    def tile(i, j, inner, bg="#fff"):
        x = x0 + j*(tw+gap); y = y0 + i*(th+gap); n = i*4 + j + 1
        return (f'<div class="card" style="left:{x}px;top:{y}px;width:{tw}px;height:{th}px;background:{bg};border-radius:12px">'
                f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">{inner}</div></div>'
                f'<div class="num" style="left:{x-12}px;top:{y-12}px;{"background:#151515" if n == 1 else ""}">{n:02d}</div>')
    # fila 1: logos
    tiles += [tile(0, 0, logo_principal(0.45)), tile(0, 1, logo_horizontal(0.48)), tile(0, 2, iso(size=96)),
              tile(0, 3, logo_principal(0.45, mono=True), bg=CAFE)]
    # fila 2: colores
    for j, (c, t, hx) in enumerate([(VERDE, "#fff", "#2F5D3A"), (TRIGO, CAFE, "#E9B44C"), (CREMA, CAFE, "#F5ECDD"), (CAFE, "#fff", "#3B2A20")]):
        tiles.append(tile(1, j, f'<div style="position:absolute;left:16px;bottom:12px;font-family:Mono;font-size:22px;color:{t}">{hx}</div>', bg=c))
    # fila 3: letras
    tiles += [tile(2, 0, f'<div style="font-family:Fraunces;font-weight:900;font-size:62px;color:{CAFE}">Aa</div>'),
              tile(2, 1, f'<div style="font-family:DM;font-weight:400;font-size:62px;color:{CAFE}">Aa</div>'),
              tile(2, 2, f'<div style="font-family:Mono;font-size:56px;color:{CAFE}">Aa</div>'),
              tile(2, 3, f'<div class="hand" style="font-size:72px;color:{VERDE}">Aa</div>')]
    # fila 4: formatos
    hh = th - 34
    tiles += [tile(3, 0, mock(int(hh*9/16), hh)), tile(3, 1, mock(int(hh*4/5), hh)), tile(3, 2, mock(hh, hh)), tile(3, 3, mock(int(hh*16/9*0.98), int(hh*0.98)))]
    rows = ""
    for i, lab in enumerate(["logo", "color", "letra", "formato"]):
        pass
    body = f"""
    <div class="abs" style="left:72px;top:140px;right:72px">
      <div class="no">Ahora miralo todo junto.</div>
      <div class="big" style="font-size:92px;margin-top:16px">El logo era<br><span style="color:#E0301E">1 de 16</span> piezas.</div>
      <div style="font-family:DM;font-weight:500;font-size:31px;line-height:1.35;margin-top:22px;max-width:900px;color:#3F3A33">Con estas 16 decisiones tomadas, cualquiera de tu equipo arma un post que se ve como tu marca.</div>
    </div>
    {''.join(tiles)}
    """
    return page(6, body)

# ---------- 07 cierre ----------
def bolsa():
    return (f'<svg width="330" height="400" viewBox="0 0 330 400" style="overflow:visible">'
            f'<path d="M30 70 L300 70 L318 395 L12 395 Z" fill="#C9A577"/>'
            f'<path d="M30 70 L60 40 L270 40 L300 70 Z" fill="#B8935F"/>'
            f'<path d="M30 70 L300 70 L304 110 L26 110 Z" fill="#B48D5A" opacity=".55"/>'
            f'<path d="M110 40 C 110 -20, 220 -20, 220 40" stroke="{CAFE}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<foreignObject x="40" y="140" width="250" height="230"><div xmlns="http://www.w3.org/1999/xhtml" style="display:flex;justify-content:center">'
            f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px">{iso(main=CAFE, inner="#C9A577", loaf=CAFE, base=CAFE, score="#C9A577", size=110)}'
            f'{wordmark(CAFE, 25, subcolor=CAFE)}</div></div></foreignObject></svg>')

def l07():
    body = f"""
    <div class="abs" style="left:72px;top:150px;right:72px">
      <div class="no">Antes de irte</div>
      <div class="big" style="font-size:104px;margin-top:20px">Guardalo para<br>cuando armes<br>tu marca.</div>
      <div style="font-family:Fraunces;font-style:italic;font-weight:900;font-size:62px;line-height:1.1;margin-top:40px;max-width:640px">Y mandáselo a quien está por <span style="color:#E0301E">pagar un logo</span> y nada más.</div>
    </div>
    <div class="abs" style="right:70px;top:700px;transform:rotate(6deg)">{bolsa()}</div>
    <div class="abs" style="left:72px;top:1110px;display:flex;align-items:center;gap:18px">
      <div style="background:#151515;color:#fff;font-family:Archivo;font-weight:900;font-size:36px;padding:18px 26px;border-radius:14px">Seguí a @somosnewaves</div>
      <div class="hand" style="font-size:40px;line-height:1.05">marca y diseño<br>para tu negocio</div>
    </div>
    """
    return page(7, body, swipe=False)

LAMINAS = {1: l01, 2: l02, 3: l03, 4: l04, 5: l05, 6: l06, 7: l07}
IMAGEN = [2, 4, 6, 7]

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
    nums = [int(a) for a in __import__("sys").argv[1:]] or IMAGEN
    asyncio.run(render(nums))
    print("ok")

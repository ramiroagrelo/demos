# Arma las 8 láminas de "Adiviná la marca" (familia Color pleno). Animadas: 01 a 05 y 07. Imagen: 06 y 08.
import os
AQUI = os.path.dirname(os.path.abspath(__file__)); TOTAL = 8
AM, RO, LI, TU, CR, NG = "#FFE600", "#E3202B", "#7D69AC", "#81D8D0", "#F4EEE2", "#141414"
def pagina(n, css, cuerpo, pie="DESLIZÁ →", top="ADIVINÁ LA MARCA", tc=NG):
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="base.css"><style>{css}</style></head><body>
<div class="top" style="color:{tc}"><div>{top}</div><div>{n:02d} / {TOTAL:02d}</div></div>
{cuerpo}
<div class="grain"></div>
<div class="foot"><div class="who"><img src="../../plantilla/newaves-isotipo-blanco.svg">@somosnewaves</div><div class="sw">{pie}</div></div>
</body></html>"""
L = {}

# 01 · portada: 4 franjas de color que bajan + 4 signos de pregunta
bandas = "".join(f'<div class="bd b{i+1}" style="left:{i*270}px;background:{c}"><span class="A q" style="color:{t}">?</span></div>' for i, (c, t) in enumerate([(AM, NG), (RO, CR), (LI, CR), (TU, NG)]))
L[1] = pagina(1, f"""
body{{background:{NG}}}
.top{{display:none}}
.bd{{position:absolute;top:0;width:270px;height:1246px;animation:blink .5s ease-in-out}}
.b1{{animation-delay:1.0s}}.b2{{animation-delay:1.6s}}.b3{{animation-delay:2.2s}}.b4{{animation-delay:2.8s}}
@keyframes blink{{50%{{filter:brightness(1.25)}}}}
.q{{position:absolute;left:0;right:0;top:770px;text-align:center;font-size:300px;opacity:.14;animation:pop2 .45s cubic-bezier(.2,1.5,.4,1) forwards}}
@keyframes pop2{{from{{opacity:.14;transform:scale(.5) rotate(-10deg)}}to{{opacity:1;transform:none}}}}
.b1 .q{{animation-delay:1.0s}}.b2 .q{{animation-delay:1.6s}}.b3 .q{{animation-delay:2.2s}}.b4 .q{{animation-delay:2.8s}}
.card{{position:absolute;left:60px;right:60px;top:96px;background:{CR};border:6px solid {NG};box-shadow:14px 14px 0 {NG};padding:34px 44px 40px;transform:rotate(-2deg);z-index:4}}
.card .k{{font-weight:700;font-size:24px;letter-spacing:6px}}
.card h1{{margin:10px 0 0;font-size:216px;letter-spacing:-1px}}
.card h1 em{{font-family:Fraunces;font-style:italic;font-weight:900;text-transform:none;font-size:180px;letter-spacing:-6px;color:{RO}}}
.note{{position:absolute;left:96px;top:598px;z-index:5;transform:rotate(-3deg);background:{NG};color:{CR};padding:12px 30px 16px;border-radius:14px}}
.note .hand{{font-size:66px}}
.pill{{position:absolute;left:70px;top:1120px;z-index:5;background:{NG};color:{CR};font-weight:700;font-size:36px;padding:20px 38px;border-radius:60px;opacity:0;animation:up .5s ease-out 3.7s forwards}}
.pill b{{color:{AM}}}
""", f"""
{bandas}
<div class="card"><div class="k">UN JUEGO DE 20 SEGUNDOS</div><h1 class="A">Adiviná<br><em>la marca.</em></h1></div>
<div class="note"><span class="hand">solo te doy el color →</span></div>
<div class="pill"><b>4 colores. 0 logos.</b> ¿Cuántas sacás?</div>
""")

# 02 a 05 · un color a sangre, la pregunta y la marca que aparece (de borroso a nítido)
def color(n, k, bg, tx, nombre, dato, fs, extra=""):
    return pagina(n, f"""
body{{background:{bg};color:{tx}}}
.tag{{position:absolute;left:70px;top:150px;font-weight:700;font-size:30px;letter-spacing:5px;border:4px solid {tx};border-radius:50px;padding:10px 26px}}
.ask{{position:absolute;left:70px;right:70px;top:250px;font-size:130px}}
.qq{{position:absolute;left:0;right:0;top:420px;text-align:center;font-size:720px;line-height:1;animation:out .5s ease-in 2.4s forwards}}
@keyframes out{{to{{opacity:0;transform:scale(1.5);filter:blur(30px)}}}}
.dots{{position:absolute;left:70px;top:1150px;display:flex;gap:16px;animation:hide .3s linear 2.4s forwards}}
.dots i{{width:34px;height:34px;border-radius:50%;border:5px solid {tx}}}
.dots i:before{{content:"";display:block;width:100%;height:100%;border-radius:50%;background:{tx};transform:scale(0);animation:dot .3s ease-out forwards}}
.dots i:nth-child(1):before{{animation-delay:.6s}}.dots i:nth-child(2):before{{animation-delay:1.2s}}.dots i:nth-child(3):before{{animation-delay:1.8s}}
@keyframes dot{{to{{transform:scale(1.05)}}}}
.nm{{position:absolute;left:70px;right:70px;top:500px;font-size:{fs}px;opacity:0;filter:blur(40px);transform:scale(.8);transform-origin:0 50%;animation:in .7s cubic-bezier(.2,.9,.2,1) 2.7s forwards}}
@keyframes in{{to{{opacity:1;filter:blur(0);transform:none}}}}
.dato{{position:absolute;left:70px;right:70px;top:1040px;font-size:50px;font-weight:700;line-height:1.2;opacity:0;animation:up .5s ease-out 3.7s forwards}}
.ok{{position:absolute;right:70px;top:140px;transform:rotate(6deg);opacity:0;animation:pop .4s cubic-bezier(.2,1.5,.4,1) 3.3s forwards}}
.ok .hand{{font-size:70px}}
""", f"""
<div class="tag">COLOR {k} DE 4</div>
<div class="ask A">¿Quién es?</div>
<div class="qq A">?</div>
<div class="dots"><i></i><i></i><i></i></div>
<div class="nm A">{nombre}</div>
<div class="ok"><span class="hand">{extra}</span></div>
<div class="dato">{dato}</div>
""", tc=tx)
L[2] = color(2, 1, AM, NG, "Mercado<br>Libre", "No leíste nada.<br>Ya sabías.", 250, "obvio")
L[3] = color(3, 2, RO, CR, "Coca-<br>Cola", "El mismo rojo en la lata,<br>en el camión y en el cartel.", 250, "fácil")
L[4] = color(4, 3, LI, CR, "Milka", "Hasta la vaca es lila.", 400, "¿viste?")
L[5] = color(5, 4, TU, NG, "Tiffany", "El color tiene nombre propio:<br>Tiffany Blue.", 330, "la difícil")

# 06 · la lección
fich = "".join(f'<div class="f"><div class="sq" style="background:{c}"></div><b>{t}</b></div>' for c, t in [(AM, "Mercado Libre"), (RO, "Coca-Cola"), (LI, "Milka"), (TU, "Tiffany")])
L[6] = pagina(6, f"""
h1{{position:absolute;left:70px;right:70px;top:150px;margin:0;font-size:186px}}
h1 span{{color:{RO}}}
.fs{{position:absolute;left:70px;right:70px;top:740px;display:flex;gap:20px}}
.f{{flex:1;text-align:center;font-size:25px}}
.sq{{height:190px;border:5px solid {NG};box-shadow:8px 8px 0 {NG};margin-bottom:22px}}
.f:nth-child(odd) .sq{{transform:rotate(-2deg)}}.f:nth-child(even) .sq{{transform:rotate(2deg)}}
.ls{{position:absolute;left:70px;right:70px;top:1030px;font-size:52px;font-weight:700;line-height:1.18}}
.ls em{{font-family:Fraunces;font-weight:900;font-size:60px;color:{RO}}}
""", f"""
<h1 class="A">4 colores.<br>Y no viste<br><span>ni un logo.</span></h1>
<div class="fs">{fich}</div>
<div class="ls">Eso es una marca: que te reconozcan <em>antes</em> de leerte.</div>
""", top="LA LECCIÓN")

# 07 · ¿y a vos? tres posts de un negocio inventado: de 3 marcas distintas a 1 sola
def post(i, bg, fam, tx, txt, col):
    return f"""<div class="p p{i}"><div class="a" style="background:{bg};color:{col};font-family:{fam}">{txt}</div><div class="b A">{txt}</div><div class="nm"></div></div>"""
L[7] = pagina(7, f"""
h1{{position:absolute;left:70px;right:70px;top:140px;margin:0;font-size:200px}}
.sub{{position:absolute;left:70px;right:70px;top:372px;font-size:46px;font-weight:700;line-height:1.2}}
.ps{{position:absolute;left:70px;right:70px;top:540px;display:flex;gap:22px}}
.p{{flex:1;height:400px;position:relative;border:5px solid {NG};box-shadow:8px 8px 0 {NG};overflow:hidden}}
.p1{{transform:rotate(-2deg)}}.p3{{transform:rotate(2deg)}}
.p .a,.p .b{{position:absolute;inset:0;display:flex;align-items:center;padding:22px;font-size:42px;line-height:1.08}}
.p .a{{animation:hide .5s ease-in-out forwards}}
.p .b{{background:#C8553D;color:{CR};font-size:54px;opacity:0;animation:show .5s ease-in-out forwards}}
.p1 .a,.p1 .b{{animation-delay:3.0s}}.p2 .a,.p2 .b{{animation-delay:3.4s}}.p3 .a,.p3 .b{{animation-delay:3.8s}}
.p .nm{{position:absolute;left:24px;bottom:22px;width:120px;height:22px;background:{NG};z-index:2}}
.tapa{{position:absolute;left:70px;top:962px;font-size:25px;letter-spacing:1px;font-weight:700;opacity:.6}}
.res{{position:absolute;left:70px;right:70px;top:1030px;height:150px}}
.res div{{position:absolute;left:0;top:0;font-size:108px;white-space:nowrap}}
.r1{{color:{RO};animation:hide .3s linear 3.0s forwards}}
.r2{{opacity:0;animation:up .5s ease-out 4.5s forwards}}
.r2 span{{background:{AM};padding:0 16px}}
""", f"""
<h1 class="A">¿Y a vos?</h1>
<div class="sub">Tapá tu nombre en tus últimos 3 posts.<br>¿Se nota que son tuyos?</div>
<div class="ps">
{post(1, "#F3B6C8", "Fraunces;font-style:italic;font-weight:900", "", "2x1 en suculentas", "#5B1A33")}
{post(2, "#2F5BD0", "Caveat;font-weight:700;font-size:58px", "", "Llegaron los helechos", "#fff")}
{post(3, "#F2912B", "DM;font-weight:700", "", "Sábado abierto", NG)}
</div>
<div class="tapa">▬ nombre tapado · ejemplo: un vivero inventado</div>
<div class="res"><div class="A r1">3 posts. 3 marcas.</div><div class="A r2">3 posts. <span>1 marca.</span></div></div>
""", top="AHORA VOS")

# 08 · cierre
L[8] = pagina(8, f"""
body{{background:{NG};color:{CR}}}
.st{{position:absolute;left:0;right:0;top:0;height:26px;display:flex}}.st i{{flex:1}}
h1{{position:absolute;left:70px;right:70px;top:140px;margin:0;font-size:136px;white-space:nowrap}}
h1 span{{color:{AM}}}
.sub{{position:absolute;left:70px;right:70px;top:580px;font-size:44px;line-height:1.25}}
.sub b{{font-weight:700}}
.cta{{position:absolute;left:70px;right:70px;top:800px;background:{AM};color:{NG};padding:32px 40px 36px;transform:rotate(-1.5deg);box-shadow:12px 12px 0 {RO}}}
.cta .k{{font-size:23px;font-weight:700;letter-spacing:5px}}
.cta .t{{font-size:74px;margin-top:8px}}
.fol{{position:absolute;right:70px;top:1160px;transform:rotate(-2deg)}}
.fol .hand{{font-size:52px;color:{TU}}}
""", f"""
<div class="st"><i style="background:{AM}"></i><i style="background:{RO}"></i><i style="background:{LI}"></i><i style="background:{TU}"></i></div>
<h1 class="A">Elegí una cosa.<br>Repetila<br><span>hasta aburrirte.</span></h1>
<div class="sub">Un color, una letra o una frase.<br><b>Cuando vos ya te cansaste, el resto recién se está enterando.</b></div>
<div class="cta"><div class="k">HACÉ LA PRUEBA</div><div class="t A">Mandáselo a tu socio,<br>el que cambia el logo<br>cada 3 meses.</div></div>
<div class="fol"><span class="hand">y seguinos para más marca →</span></div>
""", pie="COMPARTILO ↗", top="PARA LLEVAR", tc=CR)

for n, h in L.items():
    open(os.path.join(AQUI, f"lamina-{n:02d}.html"), "w").write(h)
print("ok", sorted(L))

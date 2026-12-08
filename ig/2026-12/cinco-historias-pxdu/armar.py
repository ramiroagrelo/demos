# IG 8/12/2026 · "5 historias seguidas. La quinta vende." · Estilo: Nota o tuit a mano (cuaderno cuadriculado + fucsia)
# Uso: python3 armar.py  -> lamina-0N.html, slide-0N.jpg (slide-01.mp4 con ig_video.py), vista-previa.jpg
import asyncio, os, subprocess
from playwright.async_api import async_playwright
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); F = "../../plantilla/fonts"
N = 9
INK = "#17151A"; FU = "#FF2D78"; MA = "#FFC53D"
CSS = f"""
@font-face{{font-family:Figtree;font-weight:500;src:url({F}/figtree-latin-500-normal.woff2)}}
@font-face{{font-family:Figtree;font-weight:700;src:url({F}/figtree-latin-700-normal.woff2)}}
@font-face{{font-family:Figtree;font-weight:800;src:url({F}/figtree-latin-800-normal.woff2)}}
@font-face{{font-family:Caveat;font-weight:700;src:url({F}/caveat-latin-700-normal.woff2)}}
@font-face{{font-family:Shantell;font-weight:800;src:url(fuentes/shantell-sans-latin-800-normal.woff2)}}
@font-face{{font-family:Shantell;font-weight:700;src:url(fuentes/shantell-sans-latin-700-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;overflow:hidden}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#FBFAF4;color:{INK};font-family:Figtree;font-weight:500;
 background-image:linear-gradient(#8FA9CF38 2px,transparent 2px),linear-gradient(90deg,#8FA9CF38 2px,transparent 2px);background-size:45px 45px;background-position:-1px 22px}}
.top{{position:absolute;left:64px;right:64px;top:50px;display:flex;justify-content:space-between;align-items:center;font-size:27px;font-weight:700;color:#8B8794}}
.top b{{font-family:Caveat;font-size:42px;color:{INK};line-height:.8}}
.foot{{position:absolute;left:64px;right:64px;bottom:46px;display:flex;justify-content:space-between;align-items:flex-end;font-size:26px;color:#8B8794;font-weight:700}}
.foot .go{{font-family:Caveat;font-size:46px;color:{FU};line-height:.8}}
.abs{{position:absolute}}
h1{{font-family:Shantell;font-weight:800;line-height:1;letter-spacing:-2px}}
.hand{{font-family:Caveat;font-weight:700;color:{FU};line-height:.95}}
.sub{{font-size:40px;line-height:1.22;font-weight:700}}
.ej{{font-size:21px;color:#8B8794;letter-spacing:1.5px;font-weight:700}}
.pill{{display:inline-block;background:{INK};color:#fff;font-weight:800;font-size:27px;letter-spacing:3px;padding:11px 22px;border-radius:40px}}
mark{{background:linear-gradient(transparent 14%,{MA} 14%,{MA} 92%,transparent 92%);color:inherit;padding:0 8px;margin:0 -8px;border-radius:4px}}
svg.d{{position:absolute;overflow:visible;fill:none;stroke:{FU};stroke-width:7;stroke-linecap:round;stroke-linejoin:round}}
.st{{position:absolute;border:5px solid {INK};box-shadow:12px 12px 0 {INK};overflow:hidden;color:#fff}}
.st .bars{{position:absolute;display:flex}}
.st .bars i{{flex:1;background:#ffffff66;border-radius:9px;overflow:hidden;position:relative}}
.st .bars i.f{{background:#fff}}
.st .who{{position:absolute;display:flex;align-items:center;font-weight:700}}
.st .who u{{display:block;border-radius:50%;background:#fff;border:3px solid {INK}}}
.st .who span{{opacity:.75;font-weight:500}}
.st .c{{position:absolute;left:0;right:0;font-weight:800;text-align:center;letter-spacing:-1px;line-height:1.08}}
.stk{{position:absolute;background:#fff;color:{INK};border-radius:22px;text-align:center;font-weight:800;box-shadow:0 6px 0 #00000030}}
"""
def page(n, body, extra=""):
    foot_r = '<span class="go">deslizá →</span>' if n < N else '<span></span>'
    return f"""<!doctype html><html lang="es"><meta charset="utf-8"><style>{CSS}{extra}</style><body><div class="s">
<div class="top"><b>historias que venden</b><span>{n} / {N}</span></div>{body}
<div class="foot"><span>@somosnewaves</span>{foot_r}</div></div></body></html>"""

def arrow(x, y, w, h, path, head, cls="", style=""):
    return f'<svg class="d {cls}" style="left:{x}px;top:{y}px;{style}" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><path d="{path}"/><path d="{head}"/></svg>'

def story(x, y, w, bg, inner, active=1, rot=0, cls="", who=True, style=""):
    h = round(w * 16 / 9); k = w / 460
    bars = "".join(f'<i class="{"f" if i < active else ("a" if i == active else "")}"></i>' for i in range(1, 6))
    whoh = f'<div class="who" style="left:{26*k:.0f}px;top:{50*k:.0f}px;font-size:{25*k:.0f}px;gap:{12*k:.0f}px"><u style="width:{46*k:.0f}px;height:{46*k:.0f}px"></u>eje.pilates<span>· ejemplo</span></div>' if who else ""
    return f"""<div class="st {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{34*k:.0f}px;background:{bg};transform:rotate({rot}deg);{style}">
<div class="bars" style="left:{22*k:.0f}px;right:{22*k:.0f}px;top:{22*k:.0f}px;height:{max(6,9*k):.0f}px;gap:{8*k:.0f}px">{bars}</div>{whoh}{inner}</div>"""

S = {}
# ---------- 01 portada (animada) ----------
minis = [("#FFB020", '<div class="g">?</div>', "frená"),
         ("#2A2630", '<div class="g" style="font-size:50px">“vos”</div>', "nombrá"),
         ("#3BA7A0", '<svg class="pic" viewBox="0 0 100 80"><rect x="6" y="6" width="88" height="68" rx="10" fill="none" stroke="#fff" stroke-width="7"/><circle cx="34" cy="30" r="8" fill="#fff"/><path d="M12 68 L40 44 L56 58 L70 46 L90 66" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/></svg>', "mostrá"),
         ("#7A5CFF", '<div class="g" style="font-size:40px"><s>“pero…”</s></div>', "destrabá"),
         (FU, '<div class="g">$</div>', "vendé")]
cards = ""
for i, (bg, inner, lab) in enumerate(minis, 1):
    x = 64 + (i - 1) * 194
    cards += story(x, 660, 176, bg, inner, active=0, rot=[-2, 1.5, -1, 2, -1.5][i - 1], cls=f"m m{i}", who=False)
    cards += f'<div class="abs lab" style="left:{x-9}px;top:1000px;width:194px"><b>{i}</b>{lab}</div>'
banim = "".join(f".m{i} .bars i:nth-child({i}):after{{animation-delay:{0.5+0.85*(i-1):.2f}s}}.m{i}{{animation:pop{i} .5s {0.5+0.85*(i-1):.2f}s both}}@keyframes pop{i}{{40%{{transform:rotate({[-2,1.5,-1,2,-1.5][i-1]}deg) scale(1.09)}}}}" for i in range(1, 6))
S[1] = (f"""
<h1 class="abs" style="left:60px;top:128px;font-size:150px;letter-spacing:-4px">5 historias<br>seguidas.</h1>
<div class="hand abs" style="left:64px;top:452px;font-size:168px;transform:rotate(-3deg)">La quinta vende.</div>
{cards}
<svg class="d circ" style="left:812px;top:626px" width="236" height="450" viewBox="0 0 236 450"><path pathLength="1" d="M120 14 C40 10 12 80 14 220 C16 360 50 436 124 434 C200 432 224 350 222 216 C220 90 190 22 96 18"/></svg>
<div class="abs" style="left:64px;top:1116px;font-size:44px;font-weight:800;line-height:1.18;letter-spacing:-.5px;width:560px">Las otras 4 no venden nada.<br><mark>Por eso funciona.</mark></div>
<div class="hand abs nota" style="left:690px;top:1150px;font-size:60px;transform:rotate(-4deg)">acá recién pedís</div>
{arrow(900, 1086, 110, 80, "M20 70 C40 40 60 26 86 12", "M58 8 L88 10 L82 40", "fl")}
""", f"""
.m .g{{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;font-family:Shantell;font-weight:800;font-size:120px;line-height:1}}
.m .g s{{text-decoration-thickness:6px}}
.m .pic{{position:absolute;left:38px;top:108px;width:96px}}
.m .bars i:after{{content:"";position:absolute;inset:0;background:#fff;transform-origin:0 50%;transform:scaleX(0)}}
.m .bars i:nth-child(-n+0):after{{transform:none}}
@keyframes fill{{to{{transform:scaleX(1)}}}}
.m .bars i:after{{animation:fill .8s linear both;animation-play-state:paused}}
.m1 .bars i:nth-child(1):after,.m2 .bars i:nth-child(2):after,.m3 .bars i:nth-child(3):after,.m4 .bars i:nth-child(4):after,.m5 .bars i:nth-child(5):after{{animation-play-state:running}}
.m2 .bars i:nth-child(-n+1),.m3 .bars i:nth-child(-n+2),.m4 .bars i:nth-child(-n+3),.m5 .bars i:nth-child(-n+4){{background:#fff}}
{banim}
.lab{{text-align:center;font-family:Caveat;font-weight:700;font-size:44px;line-height:1;white-space:nowrap}}
.lab b{{display:inline-block;font-family:Figtree;font-weight:800;font-size:22px;background:{INK};color:#fff;width:34px;height:34px;line-height:34px;border-radius:50%;margin-right:6px;position:relative;top:-6px}}
@keyframes dr{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
.circ path{{stroke-dasharray:1;stroke-dashoffset:1;animation:dr .7s 4.9s ease-out both}}
@keyframes fi{{from{{opacity:0}}to{{opacity:1}}}}
.nota{{animation:fi .4s 5.5s both}}.fl{{animation:fi .4s 5.7s both}}
""")

# ---------- 02 lo que subís hoy ----------
promo = """<div class="c" style="top:250px;font-size:74px;color:#17151A">PROMO<br>20% OFF</div>
<div class="c" style="top:470px;font-size:34px;font-weight:700;color:#5B5761;letter-spacing:0">Solo por esta semana.<br>Escribime al privado.</div>"""
S[2] = (f"""
<h1 class="abs" style="left:62px;top:138px;font-size:104px">Lo que subís hoy:</h1>
{story(92, 318, 430, "#D8D5CC", promo, active=0, rot=-3, cls="gris")}
<svg class="d" style="left:120px;top:470px;stroke-width:12" width="390" height="480" viewBox="0 0 390 480"><path d="M14 20 C120 150 260 330 372 462"/><path d="M370 14 C260 160 130 320 20 466"/></svg>
<div class="hand abs" style="left:600px;top:372px;font-size:76px;transform:rotate(-2deg);color:{INK}">1 historia sola.</div>
<div class="hand abs" style="left:600px;top:540px;font-size:76px;transform:rotate(1.5deg)">Pide plata<br>de la nada.</div>
<div class="hand abs" style="left:600px;top:790px;font-size:76px;transform:rotate(-1.5deg);color:{INK}">Nadie la estaba<br>esperando.</div>
{arrow(560, 1010, 150, 130, "M130 10 C120 70 80 104 22 112", "M46 86 L20 112 L52 128")}
<div class="ej abs" style="left:98px;top:1118px">EJEMPLO</div>
<div class="abs" style="left:64px;top:1150px;font-size:50px;font-weight:800;line-height:1.15;letter-spacing:-1px">Es pedir la venta <mark>sin haber saludado.</mark></div>
""", f".gris .bars i{{background:#17151A33}}.gris .who{{color:{INK}}}")

# ---------- 03 a 07: una historia por lámina ----------
def paso(n, verbo, sub, bg, inner, nota, ny, apath, ahead, ay, rot, extra_html=""):
    return f"""
<span class="pill abs" style="left:64px;top:132px">HISTORIA {n} DE 5</span>
<h1 class="abs" style="left:60px;top:204px;font-size:112px">{verbo}</h1>
<div class="sub abs" style="left:64px;top:378px;width:450px;font-size:47px">{sub}</div>
{story(552, 372, 452, bg, inner, active=n, rot=rot, cls="big")}
<div class="hand abs" style="left:64px;top:{ny}px;font-size:78px;width:450px;transform:rotate(-2.5deg)">{nota}</div>
{arrow(330, ay, 200, 110, apath, ahead)}
<div class="ej abs" style="left:64px;top:1196px">EJEMPLO · ESTUDIO INVENTADO</div>{extra_html}"""
BIG = ".big .bars i.a{background:#fff}"
A1 = ("M10 90 C60 96 130 80 184 30", "M150 22 L186 28 L178 64")
A2 = ("M10 20 C70 10 140 30 186 76", "M152 80 L188 78 L184 42")

S[3] = (paso(1, "Frená el dedo.", "Una pregunta que tu cliente contesta sin pensar.", "#FFB020",
 f"""<div class="c" style="top:196px;padding:0 34px;font-size:56px;color:{INK}">¿Te levantás de la silla y te duele la espalda?</div>
<div class="stk" style="left:44px;right:44px;top:500px;padding:22px 20px 24px;font-size:26px;letter-spacing:1px">¿TE PASA?
<div style="display:flex;gap:12px;margin-top:14px"><b style="flex:1;border:3px solid {INK};border-radius:14px;padding:14px 0;font-size:27px;line-height:36px">SÍ</b><b style="flex:2.2;border:3px solid {INK};border-radius:14px;padding:14px 0;font-size:27px;line-height:36px;white-space:nowrap;background:{INK};color:#fff">TODO EL DÍA</b></div></div>""",
 "Con encuesta: el que toca, ya se quedó.", 700, *A1, 990, 2), BIG + f".big .who{{color:{INK}}}.big .bars i{{background:#17151A33}}.big .bars i.a{{background:{INK}}}")

S[4] = (paso(2, "Ponele nombre.", "Decí lo que le pasa mejor que él.", "#2A2630",
 f"""<div class="c" style="top:250px;padding:0 30px;font-size:60px">No es<br>la edad.</div>
<div class="c" style="top:430px;padding:0 30px;font-size:60px;color:{MA}">Son 8 horas sentada.</div>
<div class="c" style="top:640px;padding:0 40px;font-size:27px;font-weight:500;letter-spacing:0;opacity:.8">Y la silla no tiene la culpa de todo.</div>""",
 "Que piense: “me está hablando a mí”.", 640, *A2, 930, -2), BIG)

escena = """<svg style="position:absolute;left:0;top:0" width="442" height="794" viewBox="0 0 442 794">
<rect width="442" height="794" fill="#CFE6E2"/><rect y="520" width="442" height="274" fill="#E9C99A"/>
<path d="M0 560 H442 M0 620 H442 M0 700 H442" stroke="#D5B07C" stroke-width="3"/>
<rect x="236" y="150" width="166" height="250" rx="8" fill="#FDF6DC" stroke="#17151A" stroke-width="5"/><path d="M319 150 V400 M236 275 H402" stroke="#17151A" stroke-width="5"/>
<circle cx="360" cy="212" r="26" fill="#FFC53D"/>
<rect x="40" y="556" width="250" height="30" rx="15" fill="#FF2D78" stroke="#17151A" stroke-width="5"/>
<circle cx="322" cy="566" r="30" fill="#7A5CFF" stroke="#17151A" stroke-width="5"/><circle cx="322" cy="566" r="11" fill="none" stroke="#17151A" stroke-width="4"/>
<rect x="60" y="434" width="64" height="74" rx="8" fill="#B5683C" stroke="#17151A" stroke-width="5"/>
<path d="M92 434 C70 380 50 350 40 300 M92 434 C92 370 100 330 96 270 M92 434 C114 384 138 360 150 316" fill="none" stroke="#2E7D5B" stroke-width="12" stroke-linecap="round"/>
</svg><div style="position:absolute;left:0;right:0;top:0;height:170px;background:linear-gradient(#17151A99,transparent)"></div>"""
S[5] = (paso(3, "Mostrá.", "Cómo lo resolvés, en una sola imagen.", "#CFE6E2",
 escena + f"""<div class="stk" style="left:34px;right:34px;top:626px;padding:20px 16px;font-size:33px;line-height:1.15;letter-spacing:-.5px;transform:rotate(-1.5deg)">Así es una clase:<br>6 personas, 50 minutos.</div>""",
 "Todavía no vendés. Solo mostrás.", 700, *A1, 900, 2), BIG)

S[6] = (paso(4, "Sacale la excusa.", "Contestá el “pero” antes de que lo piense.", "#7A5CFF",
 f"""<div class="c" style="top:226px;padding:0 10px;font-size:45px;white-space:nowrap"><span style="position:relative;display:inline-block;opacity:.9">“No tengo tiempo”<svg class="d" style="left:-10px;top:14px;stroke:{MA};stroke-width:6" width="390" height="36" viewBox="0 0 390 36"><path d="M4 22 C120 4 270 32 386 12"/></svg></span></div>
<div class="c" style="top:370px;padding:0 34px;font-size:40px;font-weight:700;letter-spacing:0">Hay turno a las</div>
<div class="stk" style="left:44px;right:44px;top:440px;padding:18px 0;font-size:68px;letter-spacing:-2px">7:30</div>
<div class="stk" style="left:44px;right:44px;top:566px;padding:18px 0;font-size:68px;letter-spacing:-2px">20:00</div>""",
 "La excusa que más escuchás en tu rubro.", 700, *A2, 990, -2), BIG)

S[7] = (paso(5, "Ahora sí: vendé.", "Una sola cosa para hacer. Y fácil.", FU,
 f"""<div class="c" style="top:200px;padding:0 30px;font-size:64px">Clase de prueba esta semana.</div>
<div class="stk" style="left:38px;right:38px;top:486px;padding:0 0 22px;font-size:30px;line-height:1.2;overflow:hidden"><div style="background:{INK};color:#fff;font-size:24px;letter-spacing:1.5px;padding:14px 0;margin-bottom:18px">RESPONDÉ ESTA HISTORIA</div>Escribí <mark>PRUEBA</mark><br>y te paso los horarios</div>""",
 "Recién acá pedís. Y ya no es de la nada.", 680, *A1, 990, 2), BIG)

# ---------- 08 por qué funciona ----------
filas = [("lo frena.", "#FFB020"), ("le pone nombre a lo que le pasa.", "#2A2630"), ("le muestra la salida.", "#3BA7A0"), ("le saca la excusa.", "#7A5CFF"), ("solo le dice dónde tocar.", FU)]
rows = "".join(f'<div class="row abs" style="top:{590+i*112}px"><b style="background:{c}">{i+1}</b><span>La {i+1} {t}</span></div>' for i, (t, c) in enumerate(filas))
S[8] = (f"""
<h1 class="abs" style="left:60px;top:136px;font-size:120px;letter-spacing:-3px">La quinta no<br>vende sola.</h1>
<div class="hand abs" style="left:64px;top:398px;font-size:128px;transform:rotate(-2.5deg)">Venden las 4 de antes.</div>
<svg class="d" style="left:104px;top:620px;stroke:{INK};stroke-width:5;stroke-dasharray:4 16" width="10" height="470" viewBox="0 0 10 470"><path d="M5 0 V470"/></svg>
{rows}
<div class="abs" style="left:64px;top:1160px;font-size:40px;font-weight:800;letter-spacing:-.5px"><mark>Mismo orden. Cualquier rubro.</mark></div>
""", f"""
.row{{left:64px;display:flex;align-items:center;gap:28px;font-size:46px;font-weight:700;letter-spacing:-.5px}}
.row b{{width:86px;height:86px;border-radius:24px;border:5px solid {INK};box-shadow:6px 6px 0 {INK};color:#fff;font-family:Shantell;font-weight:800;font-size:50px;line-height:76px;text-align:center;position:relative}}
""")

# ---------- 09 pedido ----------
fan = ""
for i, (bg, inner, lab) in enumerate(minis):
    fan += story(142 + i * 150, 838 + abs(i - 2) * 22, 190, bg, f'<div class="n">{i+1}</div><div class="ln"></div><div class="ln" style="top:67%;width:44%"></div>', active=0, rot=(i - 2) * 7, cls="fan", who=False)
S[9] = (f"""
<h1 class="abs" style="left:62px;top:136px;font-size:124px">Comentá</h1>
<div class="abs" style="left:56px;top:286px;background:{FU};color:#fff;border:5px solid {INK};box-shadow:12px 12px 0 {INK};border-radius:28px;padding:10px 38px 22px;transform:rotate(-3deg);font-family:Shantell;font-weight:800;font-size:142px;letter-spacing:-2px;line-height:1.05">SECUENCIA</div>
<div class="abs" style="left:64px;top:540px;font-size:48px;font-weight:700;line-height:1.2;letter-spacing:-.5px;width:960px">y te mando por mensaje <mark>las 5 historias escritas para 8 rubros.</mark><br>Para copiar y subir hoy.</div>
{fan}
<div class="hand abs" style="left:400px;top:1232px;font-size:58px;transform:rotate(-2deg);white-space:nowrap">cambiás 2 palabras y es tuya</div>
""", f"""
.fan{{box-shadow:8px 8px 0 {INK}}}.fan .bars i{{background:#fff}}
.fan .n{{position:absolute;left:0;right:0;top:20%;text-align:center;font-family:Shantell;font-weight:800;font-size:92px}}
.fan .ln{{position:absolute;left:18%;top:58%;width:64%;height:11px;border-radius:8px;background:#ffffffcc}}
""")

async def main():
    for n, (body, extra) in S.items():
        open(f"{D}/lamina-{n:02d}.html", "w").write(page(n, body, extra))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"))
        pg = await (await b.new_context(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)).new_page()
        for n in S:
            if n == 1: continue
            await pg.goto(f"file://{D}/lamina-{n:02d}.html"); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"{D}/_t.png")
            Image.open(f"{D}/_t.png").convert("RGB").resize((1080, 1350), Image.LANCZOS).save(f"{D}/slide-{n:02d}.jpg", "JPEG", quality=95, subsampling=0)
        await b.close()
    os.remove(f"{D}/_t.png")
asyncio.run(main())
subprocess.run(["python3", f"{D}/../../plantilla/ig_video.py", f"{D}/lamina-01.html", "7", f"{D}/slide-01.mp4"], check=True)
os.replace(f"{D}/slide-01.jpg", f"{D}/cuadro-final-01.jpg")
g = Image.new("RGB", (5*432+6*20, 2*540+3*20), "#DDDCD6")
for i in range(N):
    f = f"{D}/cuadro-final-01.jpg" if i == 0 else f"{D}/slide-{i+1:02d}.jpg"
    g.paste(Image.open(f).resize((432, 540), Image.LANCZOS), (20+(i%5)*452, 20+(i//5)*560))
g.save(f"{D}/vista-previa.jpg", "JPEG", quality=92)
print("listo")

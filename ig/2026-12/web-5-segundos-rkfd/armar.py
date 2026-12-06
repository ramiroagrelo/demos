# IG 6/12/2026 · Estilo "Polaroids en blanco y negro" · negro carbón + blanco + amarillo #FFD400
# Las "fotos" son pantallas de una web de ejemplo dibujadas en HTML (Gemini falló 2 veces).
# Uso: python3 armar.py  (genera lamina-NN.html, slide-NN.jpg, slide-01.mp4 y vista-previa.jpg)
import os, asyncio, subprocess
from playwright.async_api import async_playwright
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); N = 8
Y = "#FFD400"
NOISE = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E"
def ff(name, file, weight=400, style="normal"):
    return f"@font-face{{font-family:{name};font-weight:{weight};font-style:{style};src:url(fuentes/{file}.woff2)}}"
CSS = "".join([ff("S","space-grotesk-latin-700-normal",700), ff("N","newsreader-latin-500-italic",500,"italic"),
  ff("M","space-mono-latin-700-normal",700), ff("C","caveat-latin-700-normal",700),
  ff("F","figtree-latin-500-normal",500), ff("F","figtree-latin-800-normal",800)]) + """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;background:radial-gradient(110% 80% at 50% 40%,#1D1D1F 0%,#111112 60%,#0A0A0B 100%);color:#F5F3EE;font-family:S;font-weight:700;position:relative}
.g{position:absolute;inset:0;opacity:.16;mix-blend-mode:screen;pointer-events:none;background-image:url("NOISE");z-index:50}
.top{position:absolute;top:58px;left:72px;right:72px;display:flex;justify-content:space-between;font-family:M;font-size:22px;letter-spacing:.04em;color:#8C8A85;text-transform:uppercase}
.pie{position:absolute;bottom:54px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;font-family:M;font-size:23px;color:#8C8A85}
.tag{position:absolute;left:72px;top:132px;font-family:N;font-style:italic;font-weight:500;font-size:44px;color:#F5F3EE;display:flex;align-items:center;gap:18px}
.tag i{width:22px;height:22px;background:#FFD400;display:block;box-shadow:0 0 24px rgba(255,212,0,.8)}
h1{position:absolute;left:72px;right:60px;letter-spacing:-.045em;line-height:.95}
.y{color:#FFD400}
.fin{position:absolute;left:72px;right:60px;font-family:N;font-style:italic;font-weight:500;font-size:50px;line-height:1.1;color:#F5F3EE}
.fin b{display:block;font-family:S;font-style:normal;font-weight:700;font-size:62px;letter-spacing:-.03em;color:#FFD400;text-transform:uppercase;margin-top:10px;line-height:1}
/* polaroid */
.pol{position:absolute;background:#F3F1EA;padding:20px 20px 0;box-shadow:0 30px 60px rgba(0,0,0,.6),0 2px 0 rgba(255,255,255,.5) inset}
.ph{position:relative;overflow:hidden;background:#D9D9D9;filter:grayscale(1) contrast(1.12)}
.ph:after{content:"";position:absolute;inset:0;background-image:url("NOISE");opacity:.5;mix-blend-mode:multiply}
.ph:before{content:"";position:absolute;inset:0;background:radial-gradient(90% 90% at 50% 45%,rgba(0,0,0,0) 55%,rgba(0,0,0,.34) 100%);z-index:3}
.cap{font-family:C;font-weight:700;color:#1A1A1A;line-height:.98;display:flex;flex-direction:column;justify-content:center;padding:0 6px}
.cap small{font-size:.74em;color:#55524C;display:block;margin-top:2px}
.tape{position:absolute;font-family:M;font-size:26px;letter-spacing:.08em;padding:8px 20px;z-index:6;white-space:nowrap}
.tape.si{background:#FFD400;color:#111;box-shadow:0 6px 16px rgba(0,0,0,.4)}
.tape.no{background:#111112;color:#F5F3EE;border:2.5px solid #F5F3EE}
/* web de ejemplo dentro de la foto (em) */
.web{position:absolute;inset:0;background:#EFEFEF;font-family:F;font-weight:500;color:#1A1A1A;display:flex;flex-direction:column}
.nav{display:flex;align-items:center;justify-content:space-between;padding:.9em 1.1em;background:#fff;font-weight:800;font-size:.92em}
.nav span{display:flex;align-items:center;gap:.45em}.nav span:before{content:"";width:1.1em;height:1.1em;border-radius:50%;background:#1A1A1A}
.nav u{width:1.5em;height:.95em;border-top:.17em solid #1A1A1A;border-bottom:.17em solid #1A1A1A;position:relative}.nav u:after{content:"";position:absolute;left:0;right:0;top:.22em;border-top:.17em solid #1A1A1A}
.hero{height:7.2em;background:linear-gradient(160deg,#B9B9B9,#7D7D7D 55%,#9B9B9B);position:relative;overflow:hidden;flex:none}
.hero:before{content:"";position:absolute;right:2em;top:1.2em;width:3em;height:3em;border-radius:50%;background:#E3E3E3}
.hero:after{content:"";position:absolute;left:-10%;right:-10%;bottom:-2.6em;height:5em;border-radius:50%;background:#5E5E5E}
.bd{padding:1.05em 1.1em;display:flex;flex-direction:column;gap:.6em;flex:1}
.hl{font-weight:800;font-size:1.72em;line-height:1.02;letter-spacing:-.03em}
.sub{font-size:1.02em;line-height:1.2;color:#4D4D4D}
.btn{align-self:flex-start;background:#1A1A1A;color:#fff;font-weight:800;font-size:1em;padding:.6em 1.1em;border-radius:2em}
.btn.big{align-self:stretch;text-align:center;font-size:1.25em;padding:.75em .6em}
.fld{height:1.75em;border:.09em solid #9A9A9A;border-radius:.3em;background:#fff;font-size:.82em;color:#8A8A8A;display:flex;align-items:center;padding:0 .6em}
.st{display:flex;gap:.6em;align-items:center;font-weight:800;font-size:1.18em;line-height:1.05}
.st b{flex:none;width:1.55em;height:1.55em;border-radius:50%;background:#1A1A1A;color:#fff;display:flex;align-items:center;justify-content:center;font-size:.9em}
.ej{position:absolute;font-family:M;font-size:19px;color:#77756F;letter-spacing:.03em}
""".replace("NOISE", NOISE)

def nav(): return '<div class="nav"><span>Clima Roca</span><u></u></div>'
WEB = {
 "vaga": nav() + '<div class="hero"></div><div class="bd"><div class="hl">Bienvenidos</div><div class="sub">Soluciones integrales a tu medida.</div><div class="btn">Conocé más</div></div>',
 "que":  nav() + '<div class="hero" style="height:4.6em"></div><div class="bd"><div class="hl">Instalamos aires acondicionados en Córdoba.</div><div class="btn">Pedir presupuesto</div></div>',
 "todos": nav() + '<div class="bd" style="gap:.8em;padding-top:1.4em"><div class="hl" style="font-size:1.45em">Para hogares, comercios, empresas, industrias, consorcios y más.</div><div class="sub">Atendemos todo tipo de proyectos.</div></div>',
 "paraquien": nav() + '<div class="bd" style="gap:.8em;padding-top:1.4em"><div class="sub" style="font-weight:800;letter-spacing:.08em;font-size:.8em">¿ES PARA VOS?</div><div class="hl" style="font-size:1.62em">Para casas y departamentos de Córdoba capital.</div><div class="sub">Si es una fábrica, no somos nosotros.</div></div>',
 "consulta": nav() + '<div class="bd" style="gap:.9em;padding-top:1.6em"><div class="hl" style="font-size:1.5em">¿Te interesa?</div><div class="sub">Contactanos para recibir más información sobre nuestros servicios.</div><div class="btn">Consultanos</div></div>',
 "pasos": nav() + '<div class="bd" style="gap:.72em;padding-top:1.2em"><div class="sub" style="font-weight:800;letter-spacing:.08em;font-size:.8em">CÓMO SE COMPRA</div><div class="st"><b>1</b>Pedís el presupuesto</div><div class="st"><b>2</b>Vamos a tu casa a medir</div><div class="st"><b>3</b>Lo instalamos esa semana</div></div>',
 "form": nav() + '<div class="bd" style="gap:.42em;padding-top:.9em"><div class="hl" style="font-size:1.1em">Formulario de contacto</div>' + "".join(f'<div class="fld">{t}</div>' for t in ("Nombre *","Apellido *","Empresa *","Teléfono *","Correo *","Asunto *")) + '<div class="fld" style="height:2.6em;align-items:flex-start;padding-top:.3em">Mensaje *</div></div>',
 "wsp": nav() + '<div class="hero" style="height:3.4em"></div><div class="bd" style="gap:.7em"><div class="hl" style="font-size:1.4em">¿Tenés una duda? Escribinos.</div><div class="btn big">Escribinos por WhatsApp</div><div class="sub" style="text-align:center">Contestamos en el día.</div></div>',
 "timer": '<div style="position:absolute;inset:0;background:#2B2B2B;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#F1F1F1;font-family:M"><div style="font-size:4.6em;line-height:1">0:05</div><div style="font-family:F;font-weight:800;font-size:1.05em;margin-top:.5em;letter-spacing:.12em">SEGUNDOS</div></div>',
 "atras": '<div class="nav" style="font-size:.86em"><span style="gap:.5em">← Volver a los resultados</span></div><div class="bd" style="gap:.75em;padding-top:1.1em">' + "".join(f'<div style="background:#fff;border-radius:.4em;padding:.7em .8em"><div style="height:.75em;width:{w}%;background:#3A3A3A;border-radius:.2em"></div><div style="height:.5em;width:88%;background:#BDBDBD;border-radius:.2em;margin-top:.5em"></div><div style="height:.5em;width:60%;background:#BDBDBD;border-radius:.2em;margin-top:.35em"></div></div>' for w in (62,74,50)) + '</div>',
 "lista": '<div style="position:absolute;inset:0;background:#F4F4F4;padding:1.2em 1.1em;display:flex;flex-direction:column;gap:.72em;font-weight:800;font-size:1.12em;line-height:1.05;justify-content:center">' + "".join(f'<div style="display:flex;justify-content:space-between;align-items:center;gap:.4em;border-bottom:.08em solid #BBB;padding-bottom:.55em"><span>{q}</span><span style="font-size:1.35em">{m}</span></div>' for q, m in (("¿Qué hacen?","✓"),("¿Es para mí?","✓"),("¿Cómo se compra?","✗"),("¿Cómo les escribo?","✓"))) + '</div>',
}
def pol(kind, x, y, w, ph, rot, cap, small="", fs=22, capfs=46, caph=112, extra="", cls=""):
    """Polaroid: x,y posición; w ancho total; ph alto de la foto; fs tamaño base de la web de adentro."""
    s = f'<small>{small}</small>' if small else ""
    return f'''<div class="pol {cls}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)">
<div class="ph" style="height:{ph}px"><div class="web" style="font-size:{fs}px">{WEB[kind]}</div></div>{extra}
<div class="cap" style="height:{caph}px;font-size:{capfs}px"><span>{cap}</span>{s}</div></div>'''
def equis(w, h, top=20, left=20):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position:absolute;left:{left}px;top:{top}px;z-index:5" fill="none" stroke="#111" stroke-width="8" opacity=".9" stroke-linecap="round"><path d="M{w*.14} {h*.12} C{w*.4} {h*.4} {w*.6} {h*.62} {w*.87} {h*.9}" /><path d="M{w*.88} {h*.1} C{w*.62} {h*.38} {w*.36} {h*.66} {w*.12} {h*.9}" /></svg>'
def page(i, body, tag="la prueba de los 5 segundos"):
    flecha = "deslizá →" if i < N else "seguinos"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="top"><span>{i:02d} / {N:02d}</span><span>{tag}</span></div>
{body}
<div class="pie"><span>@somosnewaves</span><span>{flecha}</span></div><div class="g"></div></body></html>"""

L = {}
# 01 portada animada (7 s): el reloj baja de 0:05 a 0:00 y cae el sello "SE FUE."
L[1] = page(1, f"""<style>
.r{{position:absolute;left:72px;top:812px;font-family:M;font-size:150px;line-height:1;color:{Y};display:flex;letter-spacing:-.04em}}
.r .d{{height:1em;overflow:hidden;display:block}}
.r .d span{{display:block;height:1em;animation:cnt 5s steps(1,end) .6s forwards}}
@keyframes cnt{{0%{{transform:translateY(0)}}20%{{transform:translateY(-1em)}}40%{{transform:translateY(-2em)}}60%{{transform:translateY(-3em)}}80%{{transform:translateY(-4em)}}100%{{transform:translateY(-5em)}}}}
.bar{{position:absolute;left:72px;top:978px;width:356px;height:14px;background:#3A3A3C}}
.bar i{{display:block;height:100%;background:{Y};transform-origin:left;animation:dr 5s linear .6s forwards}}
@keyframes dr{{to{{transform:scaleX(0)}}}}
.nt{{position:absolute;left:72px;top:1016px;font-family:C;font-size:50px;line-height:1;color:#F5F3EE;width:360px}}
.dim{{position:absolute;inset:0;background:#000;opacity:0;z-index:4;animation:dm .4s ease-out 5.7s forwards}}
@keyframes dm{{to{{opacity:.55}}}}
.sello{{position:absolute;left:44px;top:236px;z-index:7;font-family:S;font-size:92px;letter-spacing:-.03em;color:#111;background:{Y};padding:6px 26px 12px;transform:rotate(-9deg) scale(2.2);opacity:0;animation:se .32s cubic-bezier(.2,1.4,.4,1) 5.75s forwards;box-shadow:0 14px 30px rgba(0,0,0,.5)}}
@keyframes se{{to{{transform:rotate(-9deg) scale(1);opacity:1}}}}
</style>
<div class="tag" style="top:128px"><i></i>Tu web no tiene que ser linda.</div>
<h1 style="top:212px;font-size:121px">Tiene que contestar <span class="y">4&nbsp;preguntas</span> en <span class="y">5&nbsp;segundos.</span></h1>
<div class="r"><span>0:0</span><span class="d"><span>5<br>4<br>3<br>2<br>1<br>0</span></span></div>
<div class="bar"><i></i></div>
<div class="nt">lo que te mira alguien que recién entra</div>
{pol("vaga", 486, 722, 500, 376, 4, "linda, ¿no?", "", fs=25.5, capfs=56, caph=96, extra='<div class="dim"></div><div class="sello">SE FUE.</div>')}
<div class="ej" style="left:72px;bottom:112px">web de ejemplo</div>
""")

# 02
L[2] = page(2, f"""
<div class="tag"><i></i>Así entra alguien a tu web</div>
<h1 style="top:206px;font-size:128px">Nadie la lee.<br>La <span class="y">mira.</span></h1>
{pol("vaga", 52, 500, 372, 330, -5, "1. Entra", "con una mano", fs=18.5, capfs=48, caph=124)}
{pol("timer", 390, 566, 372, 330, 3, "2. Mira 5 s", "busca 4 cosas", fs=24, capfs=48, caph=124)}
{pol("atras", 760, 486, 372, 330, 6, "3. Se queda", "o se va", fs=19, capfs=48, caph=124)}
<div class="fin" style="top:1066px">Si no las encuentra, vuelve atrás<b>y le escribe a otro.</b></div>
<div class="ej" style="right:72px;top:132px;line-height:56px">web de ejemplo</div>
""")

def preg(i, n, titulo, no_kind, si_kind, no_cap, si_cap, fin1, fin2, fs_no=23.5, fs_si=23.5):
    return page(i, f"""
<div class="tag"><i></i>Pregunta {n} de 4</div>
<h1 style="top:{204 if len(titulo) < 14 else 232}px;font-size:{148 if len(titulo) < 14 else 99}px;white-space:nowrap">{titulo}</h1>
{pol(no_kind, 54, 420, 478, 440, -4, no_cap, fs=fs_no, capfs=47, caph=112, extra=equis(438,440) + '<div class="tape no" style="left:-16px;top:-22px;transform:rotate(-3deg)">ASÍ NO</div>')}
{pol(si_kind, 548, 470, 478, 440, 3.5, si_cap, fs=fs_si, capfs=47, caph=112, extra='<div class="tape si" style="right:-14px;top:-22px;transform:rotate(4deg)">ASÍ SÍ</div>')}
<div class="fin" style="top:1098px">{fin1}<b>{fin2}</b></div>
<div class="ej" style="right:72px;top:132px;line-height:56px">web de ejemplo</div>
""")
L[3] = preg(3, 1, "¿Qué hacés?", "vaga", "que", "“¿y esto qué vende?”", "“ah, aires. Listo.”", "Si hay que pensarlo,", "no está claro.")
L[4] = preg(4, 2, "¿Es para mí?", "todos", "paraquien", "“¿yo entro ahí?”", "“sí, ese soy yo.”", "Si es para todos,", "no es para nadie.")
L[5] = preg(5, 3, "¿Cómo se compra?", "consulta", "pasos", "“¿y después qué pasa?”", "“ah, son 3 pasos.”", "Si hay que adivinar el paso que sigue,", "no hay paso.")
L[6] = preg(6, 4, "¿Cómo te escribo?", "form", "wsp", "“7 campos… después.”", "“le escribo ya.”", "El timbre va en la puerta,", "no al fondo del pasillo.", fs_no=22)

# 07 la prueba
L[7] = page(7, f"""
<div class="tag"><i></i>Hacésela a la tuya, hoy</div>
<h1 style="top:206px;font-size:118px">La prueba de los <span class="y">5&nbsp;segundos.</span></h1>
{pol("que", 40, 506, 344, 300, -4, "1. Abrí tu web", "en el celu", fs=17, capfs=44, caph=128)}
{pol("timer", 368, 560, 344, 300, 2.5, "2. Mostrala 5 s", "a un desconocido", fs=22, capfs=44, caph=128)}
{pol("lista", 696, 500, 344, 300, 5, "3. Preguntá las 4", "sin ayudar", fs=19.5, capfs=44, caph=128)}
<div class="fin" style="top:1066px">Lo que no supo contestar<b>es lo que hay que arreglar.</b></div>
""")

# 08 cierre
L[8] = page(8, f"""<style>
.k{{position:absolute;left:72px;top:372px;font-family:S;font-size:236px;letter-spacing:-.05em;line-height:1;background:{Y};color:#111;padding:0 34px 14px;transform:rotate(-3deg);box-shadow:0 24px 50px rgba(0,0,0,.55)}}
.li{{position:absolute;left:72px;top:800px;width:530px;display:flex;flex-direction:column;gap:26px;font-size:39px;line-height:1.08;letter-spacing:-.02em}}
.li div{{display:flex;gap:18px}}.li i{{flex:none;width:20px;height:20px;background:{Y};margin-top:12px}}
</style>
<div class="tag"><i></i>Te la mando por mensaje</div>
<h1 style="top:206px;font-size:150px">Comentá</h1>
<div class="k">WEB</div>
<div class="fin" style="top:690px;font-size:50px">y te mando la prueba completa:</div>
<div class="li"><div><i></i><span>Las 4 preguntas con el así no y el así sí de 8 rubros.</span></div><div><i></i><span>La frase de arriba de tu web, para completar.</span></div><div><i></i><span>La hoja para anotar qué te contestaron.</span></div></div>
{pol("lista", 652, 770, 380, 330, 5, "la prueba", "de los 5 segundos", fs=20.5, capfs=50, caph=112)}
""", tag="comentá web")

async def main():
    for i, h in L.items(): open(f"{H}/lamina-{i:02d}.html", "w").write(h)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"))
        pg = await (await b.new_context(viewport={"width":1080,"height":1350}, device_scale_factor=2)).new_page()
        for i in range(2, N+1):
            await pg.goto(f"file://{H}/lamina-{i:02d}.html"); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"{H}/_t.png")
            Image.open(f"{H}/_t.png").convert("RGB").resize((1080,1350), Image.LANCZOS).save(f"{H}/slide-{i:02d}.jpg","JPEG",quality=95,subsampling=0)
        await b.close()
    os.remove(f"{H}/_t.png")
asyncio.run(main())
subprocess.run(["python3", os.path.join(H,"../../plantilla/ig_video.py"), f"{H}/lamina-01.html", "7", f"{H}/slide-01.mp4"], check=True)
os.replace(f"{H}/slide-01.jpg", f"{H}/cuadro-final-01.jpg")
ims = [Image.open(f"{H}/cuadro-final-01.jpg")] + [Image.open(f"{H}/slide-{i:02d}.jpg") for i in range(2, N+1)]
w, h, g = 432, 540, 16
V = Image.new("RGB", (4*w+5*g, 2*h+3*g), "#3A3A3C")
for k, im in enumerate(ims): V.paste(im.resize((w,h), Image.LANCZOS), (g+(k%4)*(w+g), g+(k//4)*(h+g)))
V.save(f"{H}/vista-previa.jpg","JPEG",quality=92)
print("listo")

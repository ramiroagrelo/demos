# IG 7/12/2026 · Estilo "Revista editorial" · Paleta Lila: lila claro + tinta violeta + rojo tomate
# Juego: 2 fichas de una peluquería inventada (A y B). Es la misma, con 10 minutos de arreglos.
# Uso: python3 armar.py  (genera lamina-NN.html, slide-NN.jpg, slide-01.mp4 y vista-previa.jpg)
import os, asyncio, subprocess
from playwright.async_api import async_playwright
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); N = 6
INK = "#23124D"; RED = "#F0432E"; LILA = "#E6DEFA"; GRN = "#1B8A4B"
NOISE = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E"
def ff(name, file, weight=400, style="normal"):
    return f"@font-face{{font-family:{name};font-weight:{weight};font-style:{style};src:url(fuentes/{file}.woff2)}}"
CSS = "".join([ff("B","barlow-condensed-latin-800-normal",800), ff("B","barlow-condensed-latin-600-normal",600),
  ff("S","bodoni-moda-latin-500-italic",500,"italic"), ff("C","caveat-latin-700-normal",700),
  ff("F","figtree-latin-500-normal",500), ff("F","figtree-latin-800-normal",800)]) + """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;background:linear-gradient(170deg,#EDE7FC 0%,#E6DEFA 45%,#D9CEF5 100%);color:#23124D;font-family:B;font-weight:800;position:relative}
.g{position:absolute;inset:0;opacity:.22;mix-blend-mode:multiply;pointer-events:none;background-image:url("NOISE");z-index:50}
.top{position:absolute;top:54px;left:64px;right:64px;display:flex;justify-content:space-between;font-family:F;font-weight:800;font-size:20px;letter-spacing:.14em;text-transform:uppercase;border-bottom:3px solid #23124D;padding-bottom:16px}
.pie{position:absolute;bottom:46px;left:64px;right:64px;display:flex;justify-content:space-between;align-items:center;font-family:F;font-weight:800;font-size:22px;letter-spacing:.04em;color:#23124D}
.pie span:last-child{opacity:.6}
h1{position:absolute;left:64px;right:56px;font-family:B;font-weight:800;text-transform:uppercase;line-height:.86;letter-spacing:-.012em}
.r{color:#F0432E}
.it{position:absolute;left:64px;right:64px;font-family:S;font-style:italic;font-weight:500;line-height:1.08;letter-spacing:-.01em}
.ej{position:absolute;font-family:F;font-weight:500;font-size:19px;color:#6B5E94;letter-spacing:.02em}
.hand{position:absolute;font-family:C;font-weight:700;color:#F0432E;line-height:.95}
/* ficha (em) */
.fi{position:absolute;background:#fff;border-radius:1.5em;box-shadow:0 1.6em 3em rgba(35,18,77,.26),0 0 0 .1em rgba(35,18,77,.08);font-family:F;font-weight:500;color:#1D1D24;overflow:hidden}
.fi .ph{height:8.6em;display:flex;gap:.3em;background:#fff}
.fi .ph>div{flex:1;position:relative;overflow:hidden}
.fi .nof{flex:1;background:repeating-linear-gradient(135deg,#ECECF0 0 1.1em,#E2E2E8 1.1em 2.2em);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.4em;color:#8B8B97;font-weight:800;font-size:1em}
.fi .bd{padding:1.05em 1.25em 1.3em;display:flex;flex-direction:column;gap:.62em}
.fi .nm{font-weight:800;font-size:1.72em;letter-spacing:-.025em;line-height:1}
.fi .st{display:flex;align-items:center;gap:.4em;font-size:1.06em;color:#55555F}
.fi .st b{color:#E8A400;letter-spacing:.06em;font-size:1.08em}
.fi .es{font-size:1.16em;font-weight:800}
.fi .es i{font-style:normal;font-weight:500;color:#55555F}
.fi .rv{background:#F3F2F7;border-radius:.9em;padding:.75em .9em;font-size:1em;line-height:1.22;display:flex;flex-direction:column;gap:.4em}
.fi .rv small{font-size:.86em;color:#8B8B97;font-weight:800}
.fi .rv .re{border-left:.22em solid #1B8A4B;padding-left:.6em;font-weight:800;color:#1D1D24}
.fi .bt{display:flex;gap:.5em}
.fi .bt span{flex:1;text-align:center;font-weight:800;font-size:1em;padding:.62em .3em;border-radius:2em;border:.11em solid #C9C9D3;color:#55555F}
.fi .bt span.on{background:#23124D;border-color:#23124D;color:#fff}
.letra{position:absolute;width:104px;height:104px;border-radius:50%;background:#23124D;color:#fff;font-family:B;font-weight:800;font-size:78px;display:flex;align-items:center;justify-content:center;z-index:5;box-shadow:0 10px 22px rgba(35,18,77,.35)}
""".replace("NOISE", NOISE)

CAM = '<svg viewBox="0 0 48 48" width="2.6em" height="2.6em" fill="none" stroke="#8B8B97" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="14" width="38" height="26" rx="5"/><path d="M17 14l3-5h8l3 5"/><circle cx="24" cy="27" r="7"/><path d="M6 6l36 38" stroke="#8B8B97"/></svg>'
# tres "fotos" ilustradas (no son fotos reales)
F1 = '<svg viewBox="0 0 100 100" preserveAspectRatio="xMidYMid slice" width="100%" height="100%"><rect width="100" height="100" fill="#F6C9B8"/><rect y="70" width="100" height="30" fill="#D9A28F"/><rect x="14" y="30" width="72" height="44" fill="#FFF6EE"/><rect x="10" y="20" width="80" height="14" rx="2" fill="#F0432E"/><path d="M10 34h80l-4 8H14z" fill="#23124D"/><rect x="22" y="46" width="24" height="28" fill="#BFD9EE"/><rect x="56" y="46" width="20" height="28" fill="#23124D"/><circle cx="72" cy="61" r="1.6" fill="#FFD23F"/></svg>'
F2 = '<svg viewBox="0 0 100 100" preserveAspectRatio="xMidYMid slice" width="100%" height="100%"><rect width="100" height="100" fill="#CFE3D6"/><rect y="74" width="100" height="26" fill="#A9C9B5"/><ellipse cx="50" cy="38" rx="22" ry="27" fill="#fff" stroke="#23124D" stroke-width="3"/><path d="M40 28l12 16M52 24l8 10" stroke="#BFD9EE" stroke-width="3" stroke-linecap="round"/><rect x="34" y="66" width="32" height="12" rx="4" fill="#F0432E"/><rect x="47" y="78" width="6" height="14" fill="#23124D"/><rect x="36" y="90" width="28" height="4" rx="2" fill="#23124D"/></svg>'
F3 = '<svg viewBox="0 0 100 100" preserveAspectRatio="xMidYMid slice" width="100%" height="100%"><rect width="100" height="100" fill="#FFE49A"/><g fill="none" stroke="#23124D" stroke-width="5" stroke-linecap="round"><circle cx="32" cy="70" r="11"/><circle cx="68" cy="70" r="11"/><path d="M39 61L70 20M61 61L30 20"/></g><circle cx="50" cy="47" r="3" fill="#F0432E"/></svg>'

def ficha(kind, x, y, w, fs, rot=0, nombre=None, extra="", cls=""):
    if kind == "A":
        ph = f'<div class="nof">{CAM}<span>Sin fotos</span></div>'
        es = f'<div class="es"><span style="color:{RED}">Cerrado</span> <i>· sin horario cargado</i></div>'
        rv = '<div class="rv"><span>“¿Atienden los sábados?”</span><small>Hace 8 meses · sin respuesta</small></div>'
        bt = '<div class="bt"><span>Cómo llegar</span><span>Llamar</span></div>'
    else:
        ph = f'<div>{F1}</div><div>{F2}</div><div>{F3}</div>'
        es = f'<div class="es"><span style="color:{GRN}">Abierto</span> <i>· Cierra 20:00</i></div>'
        rv = '<div class="rv"><span>“¿Atienden los sábados?”</span><div class="re">Dueña: “Sí, de 9 a 14. ¡Te espero!”</div></div>'
        bt = '<div class="bt"><span class="on">Escribir</span><span>Cómo llegar</span></div>'
    nm = nombre or f"Peluquería {kind}"
    return f'''<div class="fi {cls}" style="left:{x}px;top:{y}px;width:{w}px;font-size:{fs}px;transform:rotate({rot}deg)">
<div class="ph">{ph}</div><div class="bd"><div class="nm">{nm}</div><div class="st"><b>★★★★☆</b> 4,1 (38)</div>{es}{rv}{bt}</div>{extra}</div>'''

def page(i, body, tag="deslizá →", style=""):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{style}</style></head><body>
<div class="top"><span>newaves</span><span>N.º 11 · La ficha</span><span>7 dic 2026</span></div>
{body}
<div class="pie"><span>@somosnewaves</span><span>{i:02d} / {N:02d} · {tag}</span></div><div class="g"></div></body></html>'''

def flecha(x, y, w, h, d, rot=0):
    return f'<svg style="position:absolute;left:{x}px;top:{y}px;transform:rotate({rot}deg);z-index:8" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" stroke="{RED}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'

L = {}
# 01 portada (animada)
L[1] = page(1, f'''
<h1 style="top:132px;font-size:142px;white-space:nowrap">2 peluquerías.<br>La misma cuadra.</h1>
<div class="it" style="top:400px;font-size:100px">¿A cuál <span class="r">vas?</span></div>
{ficha("A", 52, 596, 468, 18.6, -2.2, cls="fa")}
{ficha("B", 560, 580, 468, 18.6, 2, cls="fb")}
<div class="letra la" style="left:30px;top:548px">A</div>
<div class="letra lb" style="left:946px;top:534px">B</div>
<div class="tap"></div>
<div class="sello"><span>¿A<br>o B?</span></div>
<div class="ej" style="left:64px;bottom:96px">fichas de ejemplo · negocio inventado</div>
''', style=f'''
.fa{{animation:ba 6s both}} .fb{{animation:bb 6s both}}
@keyframes ba{{0%,14%{{transform:rotate(-2.2deg) scale(1)}}22%,34%{{transform:rotate(-2.2deg) scale(1.035)}}42%,100%{{transform:rotate(-2.2deg) scale(1)}}}}
@keyframes bb{{0%,44%{{transform:rotate(2deg) scale(1)}}52%,64%{{transform:rotate(2deg) scale(1.035)}}72%,100%{{transform:rotate(2deg) scale(1)}}}}
.tap{{position:absolute;width:86px;height:86px;border-radius:50%;background:rgba(240,67,46,.32);border:5px solid {RED};z-index:9;left:497px;top:1240px;opacity:0;animation:tp 6s both}}
@keyframes tp{{0%{{left:497px;top:1240px;opacity:0}}8%{{opacity:1}}20%,34%{{left:240px;top:850px;opacity:1;transform:scale(1)}}27%{{transform:scale(.8)}}50%,64%{{left:750px;top:840px;opacity:1;transform:scale(1)}}57%{{transform:scale(.8)}}74%{{left:497px;top:1090px;opacity:1}}80%,100%{{left:497px;top:1090px;opacity:0}}}}
.sello{{position:absolute;left:446px;top:1040px;width:188px;height:188px;border-radius:50%;background:{RED};color:#fff;font-family:B;font-weight:800;font-size:64px;line-height:.86;display:flex;align-items:center;justify-content:center;text-align:center;text-transform:uppercase;z-index:10;box-shadow:0 18px 40px rgba(35,18,77,.4);transform:rotate(-8deg) scale(0);animation:se 6s both}}
.sello span{{display:block;margin-top:-6px}}
@keyframes se{{0%,76%{{transform:rotate(-8deg) scale(0)}}82%{{transform:rotate(-8deg) scale(1.15)}}86%,100%{{transform:rotate(-8deg) scale(1)}}}}
''')

# 02 elegiste la B
L[2] = page(2, f'''
<h1 style="top:128px;font-size:168px">Elegiste <span class="r">la B.</span></h1>
<div class="it" style="top:292px;font-size:58px">Y no miraste ni el precio ni el corte.</div>
{ficha("B", 64, 420, 560, 22.2, -1.5)}
<div class="hand" style="left:668px;top:470px;font-size:66px;width:360px">tiene fotos</div>
{flecha(640, 540, 150, 70, '<path d="M140 10C100 50 60 56 12 40"/><path d="M34 22L12 40l26 12"/>')}
<div class="hand" style="left:672px;top:716px;font-size:66px;width:370px">dice que está abierta</div>
{flecha(560, 730, 110, 60, '<path d="M100 20C70 8 40 12 10 34"/><path d="M14 10l-4 24 24 2"/>')}
<div class="hand" style="left:672px;top:936px;font-size:66px;width:370px">contesta lo que le preguntan</div>
{flecha(630, 916, 60, 70, '<path d="M50 60C46 36 34 20 10 12"/><path d="M30 8L10 12l10 20"/>')}
<div class="it" style="top:1150px;font-size:54px">Las dos tienen <span class="r">las mismas estrellas.</span></div>
<div class="ej" style="right:64px;top:1238px">ficha de ejemplo</div>
''')

# 03 giro
L[3] = page(3, f'''
<h1 style="top:124px;font-size:204px;line-height:1;white-space:nowrap">Es la <span class="r">misma</span><br>peluquería.</h1>
{ficha("A", 70, 690, 340, 13, -4, nombre="Peluquería Roma")}
{ficha("B", 670, 676, 340, 13, 4, nombre="Peluquería Roma")}
<div style="position:absolute;left:440px;top:740px;width:200px;text-align:center;font-family:B;font-weight:800;font-size:250px;line-height:1;color:{RED}">=</div>
<div class="hand" style="left:90px;top:580px;font-size:64px;color:{INK}">ayer</div>
<div class="hand" style="left:600px;top:568px;font-size:64px;width:410px;text-align:right;white-space:nowrap">10 minutos después</div>
<div class="it" style="top:1160px;font-size:52px">Misma dueña. Mismo local. Mismo precio.</div>
<div class="ej" style="left:440px;width:200px;text-align:center;top:990px">negocio inventado,<br>de ejemplo</div>
''')

# 04 los 3 cambios
def fila(y, n, lab, antes, desp):
    return f'''<div class="row" style="top:{y}px"><div class="nn">{n}</div><div class="lab">{lab}</div>
<div class="an">{antes}</div><div class="fl">→</div><div class="de">{desp}</div></div>'''
L[4] = page(4, f'''
<h1 style="top:128px;font-size:200px">10 minutos.<br><span class="r">3 cambios.</span></h1>
{fila(520, 1, "El horario", "Cerrado", f'<span><b style="color:{GRN}">Abierto</b><br>Cierra 20:00</span>')}
{fila(712, 2, "Las fotos", "Sin fotos", f'<span class="mini">{F1}</span><span class="mini">{F2}</span><span class="mini">{F3}</span>')}
{fila(904, 3, "Las respuestas", "Sin respuesta", '“Sí, de 9 a 14.”')}
<div class="it" style="top:1120px;font-size:56px">No cambió el corte.<br>Cambió <span class="r">lo que se ve antes de entrar.</span></div>
''', style=f'''
.row{{position:absolute;left:64px;right:64px;height:164px;background:#fff;border-radius:28px;box-shadow:0 14px 30px rgba(35,18,77,.16);display:flex;align-items:center;padding:0 28px;gap:20px;font-family:F}}
.nn{{flex:none;width:64px;height:64px;border-radius:50%;background:{INK};color:#fff;font-family:B;font-weight:800;font-size:46px;display:flex;align-items:center;justify-content:center}}
.lab{{flex:none;width:250px;font-family:B;font-weight:800;font-size:54px;text-transform:uppercase;line-height:.9}}
.an{{flex:none;width:190px;text-align:center;font-weight:800;font-size:29px;color:#8B8B97;text-decoration:line-through;text-decoration-color:{RED};text-decoration-thickness:4px}}
.fl{{flex:none;font-family:B;font-weight:800;font-size:60px;color:{RED};margin-top:-8px}}
.de{{flex:1;font-weight:800;font-size:31px;color:#1D1D24;display:flex;gap:10px;align-items:center;justify-content:center;text-align:center;line-height:1.12}}
.de b{{font-weight:800}} .de{{gap:8px}}
.mini{{width:82px;height:82px;border-radius:12px;overflow:hidden;display:block}}
''')

# 05 ahora vos
L[5] = page(5, f'''
<h1 style="top:128px;font-size:186px;white-space:nowrap">Ahora<br><span class="r">buscate</span> vos.</h1>
<div class="bus"><svg width="54" height="54" viewBox="0 0 48 48" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"><circle cx="20" cy="20" r="13"/><path d="M30 30l13 13"/></svg><span>tu rubro + tu barrio</span><i></i></div>
<div class="hand" style="left:124px;top:752px;font-size:59px;width:900px;white-space:nowrap">como te buscaría alguien que no te conoce</div>
{flecha(64, 716, 60, 80, '<path d="M50 70C20 60 10 40 16 10"/><path d="M4 26L16 10l14 14"/>')}
<div class="pasos"><div><b>1</b><span>Desde el celu, en Google.</span></div><div><b>2</b><span>Mirá tu ficha como si fueras cliente.</span></div><div><b>3</b><span>¿Horario, fotos y respuestas están al día?</span></div></div>
<div class="it" style="top:1140px;font-size:46px">Se arregla desde tu<br>Perfil de Empresa de Google.</div>
''', style=f'''
.bus{{position:absolute;left:64px;right:64px;top:572px;height:128px;background:#fff;border-radius:64px;border:5px solid {INK};box-shadow:0 14px 30px rgba(35,18,77,.2);display:flex;align-items:center;gap:24px;padding:0 40px;font-family:F;font-weight:500;font-size:50px;color:#1D1D24}}
.bus i{{width:5px;height:60px;background:{RED};margin-left:-12px}}
.pasos{{position:absolute;left:64px;right:64px;top:884px;display:flex;flex-direction:column;gap:22px;font-family:F;font-weight:800;font-size:40px;letter-spacing:-.015em}}
.pasos div{{display:flex;align-items:center;gap:22px}}
.pasos b{{flex:none;width:60px;height:60px;border-radius:50%;background:{INK};color:#fff;font-family:B;font-size:42px;display:flex;align-items:center;justify-content:center}}
''')

# 06 cierre
L[6] = page(6, f'''
<h1 style="top:128px;font-size:214px">¿Qué ficha sos <span class="r">hoy?</span></h1>
<div class="ab" style="left:150px;background:#fff;color:{INK};border:8px solid {INK}">A</div>
<div class="ab" style="left:590px;background:{RED};color:#fff;border:8px solid {RED}">B</div>
<div class="hand" style="left:100px;top:900px;width:440px;text-align:center;font-size:56px;white-space:nowrap;color:{INK}">cerrado y sin fotos</div>
<div class="hand" style="left:590px;top:900px;width:340px;text-align:center;font-size:60px">al día</div>
<div class="it" style="top:1010px;font-size:76px;text-align:center">Comentá <span class="r">A</span> o <span class="r">B.</span></div>
<div class="env">Mandáselo a alguien que sigue con el horario de 2019.</div>
''', tag="comentá A o B", style=f'''
.ab{{position:absolute;top:540px;width:340px;height:340px;border-radius:50%;font-family:B;font-weight:800;font-size:270px;display:flex;align-items:center;justify-content:center;box-shadow:0 20px 44px rgba(35,18,77,.25)}}
.env{{position:absolute;left:64px;right:64px;top:1128px;background:{INK};color:#fff;border-radius:26px;padding:24px 30px;font-family:F;font-weight:800;font-size:36px;line-height:1.15;text-align:center;letter-spacing:-.01em}}
''')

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
subprocess.run(["python3", os.path.join(H,"../../plantilla/ig_video.py"), f"{H}/lamina-01.html", "6", f"{H}/slide-01.mp4"], check=True)
os.replace(f"{H}/slide-01.jpg", f"{H}/cuadro-final-01.jpg")
ims = [Image.open(f"{H}/cuadro-final-01.jpg")] + [Image.open(f"{H}/slide-{i:02d}.jpg") for i in range(2, N+1)]
w, h, g = 432, 540, 16
V = Image.new("RGB", (3*w+4*g, 2*h+3*g), "#3B2A6B")
for k, im in enumerate(ims): V.paste(im.resize((w,h), Image.LANCZOS), (g+(k%3)*(w+g), g+(k//3)*(h+g)))
V.save(f"{H}/vista-previa.jpg","JPEG",quality=92)
print("listo")

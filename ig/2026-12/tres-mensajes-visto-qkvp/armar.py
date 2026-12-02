# IG 2/12/2026 · "3 mensajes para el que te clavó el visto" · Estilo: Nota a mano
# Uso: python3 armar.py  -> lamina-0N.html, slide-0N.jpg (y slide-01.mp4 con ig_video.py), vista-previa.jpg
import asyncio, os, subprocess
from playwright.async_api import async_playwright
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); F = "../../plantilla/fonts"
N = 8
CSS = f"""
@font-face{{font-family:Figtree;font-weight:500;src:url({F}/figtree-latin-500-normal.woff2)}}
@font-face{{font-family:Figtree;font-weight:700;src:url({F}/figtree-latin-700-normal.woff2)}}
@font-face{{font-family:Figtree;font-weight:800;src:url({F}/figtree-latin-800-normal.woff2)}}
@font-face{{font-family:Caveat;font-weight:700;src:url({F}/caveat-latin-700-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;overflow:hidden}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#FCFCF9;color:#161616;font-family:Figtree;font-weight:500;
 background-image:radial-gradient(#00000012 1.6px,transparent 1.7px);background-size:36px 36px;background-position:18px 18px}}
.top{{position:absolute;left:64px;right:64px;top:52px;display:flex;justify-content:space-between;font-size:28px;font-weight:700;color:#B98A00}}
.top span:last-child{{color:#9A9A94;font-weight:500}}
.foot{{position:absolute;left:64px;right:64px;bottom:48px;display:flex;justify-content:space-between;align-items:flex-end;font-size:26px;color:#8C8C86;font-weight:700}}
.foot .go{{font-family:Caveat;font-size:44px;color:#E3261F;line-height:.8}}
.abs{{position:absolute}}
h1{{font-weight:800;font-size:100px;line-height:1.0;letter-spacing:-3px}}
h2{{font-weight:800;font-size:84px;line-height:1.02;letter-spacing:-2.5px}}
.hand{{font-family:Caveat;font-weight:700;color:#E3261F;line-height:.95}}
.sub{{font-size:38px;line-height:1.25;color:#5E5E59}}
.b{{background:#ECEBE4;border-radius:40px 40px 10px 40px;padding:34px 40px 30px;font-size:43px;line-height:1.3;color:#161616;box-shadow:0 2px 0 #00000010}}
.b .meta{{display:block;text-align:right;font-size:24px;color:#8C8C86;margin-top:10px;font-weight:700}}
.ej{{font-size:22px;color:#9A9A94;letter-spacing:1px}}
.pill{{display:inline-block;background:#161616;color:#fff;font-weight:800;font-size:28px;letter-spacing:3px;padding:12px 24px;border-radius:40px}}
mark{{background:linear-gradient(transparent 12%,#FFE04A 12%,#FFE04A 92%,transparent 92%);color:inherit;padding:0 6px;margin:0 -6px;border-radius:4px}}
svg.up{{transform:scaleY(-1)}}
svg.d{{position:absolute;overflow:visible;fill:none;stroke:#E3261F;stroke-width:7;stroke-linecap:round;stroke-linejoin:round}}
"""
def page(n, body, extra=""):
    foot_r = '<span class="go">deslizá →</span>' if n < N else '<span></span>'
    return f"""<!doctype html><html lang="es"><meta charset="utf-8"><style>{CSS}{extra}</style><body><div class="s">
<div class="top"><span>‹ Notas</span><span>{n} / {N}</span></div>{body}
<div class="foot"><span>@somosnewaves</span>{foot_r}</div></div></body></html>"""

def arrow(x, y, w, h, path, head, cls=""):
    return f'<svg class="d {cls}" style="left:{x}px;top:{y}px" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><path d="{path}"/><path d="{head}"/></svg>'

S = {}
# ---------- 01 portada (animada) ----------
boxes = "".join(f'<div class="bx"><i>día {i}</i><svg class="d x x{i}" width="70" height="70" viewBox="0 0 70 70" style="left:19px;top:44px"><path pathLength="1" d="M8 10 C24 26 44 46 62 60"/><path pathLength="1" d="M60 8 C44 26 26 44 10 62"/></svg></div>' for i in range(1, 8))
xanim = "".join(f".x{i} path:nth-child(1){{animation-delay:{1.3+0.42*(i-1):.2f}s}}.x{i} path:nth-child(2){{animation-delay:{1.45+0.42*(i-1):.2f}s}}" for i in range(1, 8))
S[1] = (f"""
<h1 class="abs" style="left:64px;top:132px">Le mandaste<br>el presupuesto.</h1>
<div class="hand abs" style="left:60px;top:338px;font-size:150px;transform:rotate(-2.5deg)">Te clavó el visto.</div>
<div class="b abs" style="right:64px;top:540px;width:640px">
 <div class="file"><b>PDF</b><span>Presupuesto.pdf</span></div>
 Ahí te lo paso. Cualquier duda me decís.</div>
<div class="abs visto" style="right:84px;top:836px;font-size:34px;font-weight:700;color:#6F6F6A">Visto 10:44</div>
<svg class="d circ" style="right:44px;top:814px" width="270" height="86" viewBox="0 0 270 86"><path pathLength="1" d="M40 20 C110 2 215 4 250 30 C276 54 220 78 135 80 C60 82 8 68 12 44 C16 20 80 8 160 10"/></svg>
<div class="row abs" style="left:64px;top:930px">{boxes}</div>
<div class="hand abs nada" style="right:70px;top:1056px;font-size:62px;transform:rotate(-3deg)">…y nada.</div>
<div class="abs" style="left:64px;top:1142px;font-size:54px;font-weight:800;line-height:1.2;letter-spacing:-1px"><span class="hl">3 mensajes para que conteste.</span>
 <span class="hand" style="font-size:60px;letter-spacing:0">&nbsp;(sin rogar)</span></div>
""", f"""
.file{{display:flex;align-items:center;gap:18px;background:#fff;border-radius:22px;padding:16px 20px;margin-bottom:20px;font-size:32px;font-weight:700}}
.file b{{background:#161616;color:#fff;font-size:22px;letter-spacing:1px;padding:14px 10px;border-radius:10px}}
.row{{display:flex;gap:16px}}
.bx{{width:122px;height:122px;border:4px solid #161616;border-radius:18px;background:#fff;position:relative;text-align:center}}
.bx i{{font-style:normal;font-size:24px;font-weight:700;color:#5E5E59;display:block;margin-top:10px}}
@keyframes dr{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
.circ path,.x path{{stroke-dasharray:1;stroke-dashoffset:1;animation:dr .5s ease-out both}}
.circ path{{animation-duration:.7s;animation-delay:.4s}}
.x path{{animation-duration:.14s}}{xanim}
@keyframes fi{{from{{opacity:0;transform:rotate(-3deg) translateY(14px)}}to{{opacity:1;transform:rotate(-3deg)}}}}
.nada{{animation:fi .35s 4.4s both}}
.hl{{background:linear-gradient(#FFE04A,#FFE04A) no-repeat 0 60%/0% 78%;padding:0 8px;margin:0 -8px;animation:sw .7s 5s ease-out both}}
@keyframes sw{{to{{background-size:100% 78%}}}}
""")
# ---------- 02 lo que escribís hoy ----------
def old(top, txt, w, rot):
    return f"""<div class="b abs" style="right:64px;top:{top}px;transform:rotate({rot}deg)">{txt}
<svg class="d" style="left:-14px;top:50%;margin-top:-22px" width="{w}" height="44" viewBox="0 0 {w} 44"><path d="M4 26 C{w*0.3:.0f} 6 {w*0.6:.0f} 40 {w-6} 16"/></svg></div>"""
S[2] = (f"""
<h2 class="abs" style="left:64px;top:140px">Lo que le<br>escribís hoy:</h2>
{old(400, "Hola! ¿Pudiste verlo?", 500, -1)}
{old(560, "¿Alguna novedad?", 425, 1)}
{old(720, "Sigo atento, cualquier cosa avisame", 760, -0.6)}
<div class="ej abs" style="right:70px;top:860px">EJEMPLO</div>
{arrow(150, 800, 220, 150, "M200 12 C120 20 40 60 30 130", "M12 104 L30 132 L56 112")}
<div class="hand abs" style="left:64px;top:940px;font-size:92px;transform:rotate(-2deg)">Las 3 dicen lo mismo:<br>“contestame”.</div>
<div class="sub abs" style="left:64px;top:1140px;width:900px;font-size:36px">Y contestarte le da trabajo:<br>tiene que decidir algo que venía pateando.</div>
""", "")
# ---------- 03 giro ----------
S[3] = ("""
<h1 class="abs" style="left:64px;top:190px;font-size:128px">El visto<br>no es un no.</h1>
<div class="hand abs" style="left:64px;top:520px;font-size:104px;transform:rotate(-2deg);color:#161616">Es un “ahora no puedo<br>pensar en esto”.</div>
<svg class="d" style="left:64px;top:780px" width="620" height="30" viewBox="0 0 620 30"><path d="M4 16 C150 4 300 26 440 12 C520 6 580 14 614 18"/></svg>
<div class="abs" style="left:64px;top:880px;width:950px;font-size:60px;font-weight:800;line-height:1.22;letter-spacing:-1.5px">Tu trabajo:<br><mark>que contestarte</mark><br><mark>le lleve 5 segundos.</mark></div>
""", "")
# ---------- 04-06 los 3 mensajes ----------
def msg(n, dia, nombre, sub, txt, n1, n2, a1x, a2x):
    return f"""
<div class="abs" style="left:64px;top:140px"><span class="pill">MENSAJE {n}</span><span class="hand" style="font-size:66px;margin-left:22px;position:relative;top:14px">{dia}</span></div>
<h1 class="abs" style="left:64px;top:232px;font-size:108px">{nombre}</h1>
<div class="sub abs" style="left:64px;top:362px;width:900px">{sub}</div>
<div class="b abs" style="right:64px;top:505px;width:850px;font-size:46px">{txt}<span class="meta">10:43</span></div>
<div class="ej abs" style="left:170px;top:520px;transform:rotate(-90deg);transform-origin:0 0;left:128px;top:610px">EJEMPLO</div>
{arrow(a1x, 930, 120, 130, "M96 8 C70 30 40 70 34 116", "M14 92 L34 120 L58 98", "up")}
<div class="hand abs" style="left:64px;top:1052px;font-size:66px;transform:rotate(-2deg);width:470px">{n1}</div>
{arrow(a2x, 930, 120, 130, "M24 8 C50 30 80 70 86 116", "M62 98 L86 120 L106 92", "up")}
<div class="hand abs" style="left:580px;top:1052px;font-size:66px;transform:rotate(1.5deg);width:450px;color:#161616">{n2}</div>
"""
S[4] = (msg(1, "día 2", "La duda.", "Nombrá la duda más común de tu rubro.<br>Si acertás, contesta. Si no, te dice cuál es.",
  "Hola Caro. Después del presupuesto casi siempre queda una duda con <mark>los plazos</mark>. ¿Es eso o es otra cosa?",
  "acá va la duda<br>de TU rubro", "se contesta<br>en 1 palabra", 250, 720), "")
S[5] = (msg(2, "día 5", "Las 2 opciones.", "Que no tenga que escribir. Que elija.",
  "Caro, para que no te quede colgado:<br><mark>1)</mark> arrancamos con todo<br><mark>2)</mark> empezamos con algo más chico<br>Con un 1 o un 2 me alcanza.",
  "contesta con<br>un número", "la opción 2<br>baja el miedo", 250, 720).replace("top:505px", "top:470px"), "")
S[6] = (msg(3, "día 10", "La puerta.", "Cerrás vos. Sin reproche y con la puerta abierta.",
  "Caro, <mark>cierro tu presupuesto por ahora</mark> así no te lleno el chat. Si más adelante lo querés retomar, me escribís y lo reactivo.",
  "nada de<br>“veo que no te interesa”", "y vos dejás<br>de esperar", 250, 720), "")
# ---------- 07 reglas ----------
def regla(top, n, txt):
    return f"""<div class="abs" style="left:64px;top:{top}px;display:flex;gap:28px;align-items:flex-start;width:950px">
<div class="hand" style="font-size:120px;line-height:.8;width:80px">{n}</div><div style="font-size:54px;font-weight:800;line-height:1.15;letter-spacing:-1.2px">{txt}</div></div>"""
tl = "".join(f'<div class="t"><b>{a}</b><span>{b}</span></div>' for a, b in [("día 0", "presupuesto"), ("día 2", "la duda"), ("día 5", "1 o 2"), ("día 10", "la puerta")])
S[7] = (f"""
<h2 class="abs" style="left:64px;top:140px">Las 3 reglas<br>del seguimiento.</h2>
{regla(400, 1, "Tres mensajes.<br>Ni uno más.")}
{regla(590, 2, "Nunca<br>“¿pudiste verlo?”")}
{regla(780, 3, "Siempre una pregunta que se contesta <mark>en 1 palabra.</mark>")}
<div class="tl abs" style="left:64px;top:1030px">{tl}</div>
""", """
.tl{display:flex;width:952px;border-top:5px solid #161616;padding-top:0}
.t{flex:1;position:relative;padding-top:30px}
.t:before{content:"";position:absolute;left:0;top:-15px;width:24px;height:24px;border-radius:50%;background:#E3261F;border:4px solid #161616}
.t b{display:block;font-size:34px;font-weight:800}.t span{font-family:Caveat;font-weight:700;font-size:44px;color:#E3261F}
""")
# ---------- 08 cierre ----------
S[8] = ("""
<div class="abs" style="left:64px;top:170px;font-size:84px;font-weight:800;letter-spacing:-2.5px">Comentá</div>
<h1 class="abs" style="left:100px;top:300px;font-size:250px;letter-spacing:-8px">VISTO</h1>
<svg class="d" style="left:40px;top:262px;stroke-width:9" width="960" height="340" viewBox="0 0 960 340"><path d="M120 60 C360 6 760 10 900 100 C990 180 860 300 500 318 C200 330 20 270 30 170 C40 80 240 30 560 34"/></svg>
<div class="abs" style="left:64px;top:680px;width:950px;font-size:58px;font-weight:800;line-height:1.2;letter-spacing:-1.4px">y te mando los 3 mensajes<br><mark>para copiar y pegar,</mark><br>con versiones para servicios,<br>productos y oficios.</div>
<svg class="d" style="left:90px;top:1010px" width="130" height="120" viewBox="0 0 130 120"><path d="M110 8 C70 14 34 50 28 104"/><path d="M8 80 L28 108 L54 88"/></svg>
<div class="hand abs" style="left:64px;top:1120px;font-size:70px;transform:rotate(-2deg)">te llega por mensaje. Gratis.</div>
""", "")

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
g = Image.new("RGB", (4*540+5*24, 2*675+3*24), "#DDDCD6")
for i in range(N):
    f = f"{D}/cuadro-final-01.jpg" if i == 0 else f"{D}/slide-{i+1:02d}.jpg"
    g.paste(Image.open(f).resize((540, 675), Image.LANCZOS), (24+(i%4)*564, 24+(i//4)*699))
g.save(f"{D}/vista-previa.jpg", "JPEG", quality=92)
print("listo")

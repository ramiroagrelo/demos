# IG 5/12/2026 · Estilo "Experimento con marca" · gris claro + negro + frambuesa
# Uso: python3 armar.py  (genera lamina-NN.html, slide-NN.jpg, slide-01.mp4 y vista-previa.jpg)
import os, asyncio, subprocess
from playwright.async_api import async_playwright
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); N = 7
FR = "#D4145A"; INK = "#1B1917"
def ff(name, file, weight=400, style="normal"):
    return f"@font-face{{font-family:{name};font-weight:{weight};font-style:{style};src:url(fuentes/{file}.woff2)}}"
CSS = "".join([
 ff("D","dm-sans-latin-800-normal",800), ff("D","dm-sans-latin-600-normal",600), ff("G","gochi-hand-latin-400-normal"),
 ff("Ban","bangers-latin-400-normal"), ff("Pac","pacifico-latin-400-normal"), ff("Qui","quicksand-latin-400-normal"),
 ff("Cor","cormorant-garamond-latin-500-normal",500), ff("Cor","cormorant-garamond-latin-500-italic",500,"italic"),
 ff("Rye","rye-latin-400-normal"), ff("Fre","fredoka-latin-600-normal",600), ff("Cin","cinzel-latin-600-normal",600),
 ff("Gre","great-vibes-latin-400-normal"), ff("Uni","unifrakturcook-latin-700-normal",700)]) + """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;background:radial-gradient(120% 90% at 50% 35%,#F1F0EC 0%,#E4E3DE 60%,#D6D5CF 100%);color:#1B1917;font-family:D;font-weight:800;position:relative}
.g{position:absolute;inset:0;opacity:.10;mix-blend-mode:multiply;pointer-events:none;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E")}
.top{position:absolute;top:60px;left:72px;right:72px;display:flex;justify-content:space-between;font-weight:600;font-size:25px;letter-spacing:.03em;color:#6B6862}
.pie{position:absolute;bottom:56px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;font-weight:600;font-size:25px;color:#6B6862}
.c{position:absolute;left:72px;right:72px;top:132px;bottom:118px;display:flex;flex-direction:column}
h1{font-size:96px;line-height:1;letter-spacing:-.035em}
.fr{color:#D4145A}
.h{font-family:G;font-weight:400;color:#D4145A;line-height:1}
.ej{font-weight:600;font-size:21px;color:#8A8780;letter-spacing:.02em}
/* frasco */
.jar{width:10em;position:relative;flex:none}
.jar .lid{height:1.75em;width:8.3em;margin:0 auto;border-radius:.4em .4em .12em .12em;background:repeating-linear-gradient(90deg,#2C2825 0 .22em,#3A3531 .22em .44em);box-shadow:inset 0 .35em 0 rgba(255,255,255,.13)}
.jar .neck{height:.55em;width:7.5em;margin:0 auto;background:linear-gradient(90deg,#B9B6AE,#F4F3EF 35%,#DAD8D1 70%,#A9A69E)}
.jar .body{height:13em;border-radius:1.3em 1.3em 1.7em 1.7em;background:linear-gradient(90deg,#7C0A33 0%,#B81452 22%,#D4145A 55%,#A40F47 85%,#6F082D 100%);position:relative;overflow:hidden;box-shadow:inset 0 .5em .6em rgba(255,255,255,.28),inset 0 -.5em .7em rgba(0,0,0,.25)}
.jar .body:before{content:"";position:absolute;left:.55em;top:.9em;bottom:1em;width:.42em;border-radius:1em;background:rgba(255,255,255,.33)}
.jar .lab{position:absolute;left:.8em;right:.8em;top:3em;height:7.2em;background:#FBF6EA;border-radius:.28em;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#1B1917;box-shadow:0 .08em .2em rgba(0,0,0,.25);overflow:hidden;font-weight:400}
.jar:after{content:"";position:absolute;left:.3em;right:.3em;bottom:-.55em;height:1.1em;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.28),rgba(0,0,0,0));z-index:-1}
.l1 b{font-family:Ban;font-weight:400;font-size:1.82em;line-height:.95;display:block;transform:rotate(-5deg);letter-spacing:.02em}
.l1 i{font-family:Ban;font-style:normal;font-size:1.25em;display:block;transform:rotate(-5deg);color:#D4145A;margin-top:.1em;letter-spacing:.03em}
.l2 b{font-family:Pac;font-weight:400;font-size:1.62em;line-height:1.1;display:block}
.l2 i{font-family:Pac;font-style:normal;font-size:.98em;display:block;margin-top:.1em}
.l3 b{font-family:Qui;font-weight:400;font-size:1.22em;letter-spacing:.11em;display:block}
.l3 i{font-family:Qui;font-style:normal;font-size:.8em;letter-spacing:.3em;display:block;margin-top:.7em;padding-top:.7em;border-top:.06em solid #1B1917}
.l4 b{font-family:Cor;font-weight:500;font-size:.86em;letter-spacing:.3em;display:block;margin-right:-.3em}
.l4 i{font-family:Cor;font-style:italic;font-weight:500;font-size:1.75em;display:block;margin-top:.15em;line-height:1}
.l4 u{display:block;width:1.6em;height:.05em;background:#1B1917;margin:.5em auto 0}
.n{width:58px;height:58px;border-radius:50%;background:#1B1917;color:#F1F0EC;font-size:32px;display:flex;align-items:center;justify-content:center;margin:26px auto 0}
"""
LAB = {1:'<div class="lab l1"><b>MERME<br>LADA</b><i>FRAMBUESA</i></div>',
       2:'<div class="lab l2"><b>Mermelada</b><i>de frambuesa</i></div>',
       3:'<div class="lab l3"><b>mermelada</b><i>frambuesa</i></div>',
       4:'<div class="lab l4"><b>MERMELADA</b><i>Frambuesa</i><u></u></div>'}
def jar(k, size, extra=""):
    return f'<div class="jar" style="font-size:{size}px">{extra}<div class="lid"></div><div class="neck"></div><div class="body">{LAB[k]}</div></div>'
def page(i, body, tag="experimento de marca"):
    flecha = "deslizá →" if i < N else "seguinos"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="top"><span>{i:02d} / {N:02d}</span><span>{tag}</span></div>
{body}
<div class="pie"><span>@somosnewaves</span><span>{flecha}</span></div><div class="g"></div></body></html>"""
def arrow(d, w=120, h=90, style=""):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="{style}" fill="none" stroke="{FR}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'

L = {}
# 01 portada (animada): 4 frascos en fila + etiquetas de precio "$ ?" que caen de a una
tags = lambda k: f'<div class="tag" style="animation-delay:{0.9+k*0.75:.2f}s">$ ?</div>'
L[1] = page(1, f"""<style>
.row{{display:flex;justify-content:space-between;margin-top:104px}}
.q{{font-size:138px;line-height:.94;letter-spacing:-.045em;margin-top:58px}}
.tag{{position:absolute;right:-.5em;top:-1.5em;font-family:G;font-size:2.5em;line-height:1;color:#D4145A;background:#FBF6EA;border:.09em solid #D4145A;border-radius:.24em;padding:.1em .28em .04em;transform:rotate(9deg) scale(0);transform-origin:20% 100%;z-index:3;animation:p .45s cubic-bezier(.3,1.7,.5,1) forwards;white-space:nowrap}}
@keyframes p{{to{{transform:rotate(9deg) scale(1)}}}}
.nota{{position:absolute;right:80px;bottom:318px;font-size:54px;transform:rotate(-5deg);text-align:center}}
.ul{{stroke-dasharray:520;stroke-dashoffset:520;animation:d .7s ease-out 4.2s forwards}}
@keyframes d{{to{{stroke-dashoffset:0}}}}
</style><div class="c">
<h1 style="margin-top:22px;font-size:90px;white-space:nowrap">4 frascos.<br>La misma mermelada.</h1>
<div class="row">{''.join(f'<div>{jar(k,22.4,tags(k-1))}<div class="n">{k}</div></div>' for k in (1,2,3,4))}</div>
<div class="q">¿Cuál es<br>la más <span class="fr" style="position:relative">cara?<svg width="330" height="30" viewBox="0 0 330 30" style="position:absolute;left:0;bottom:-18px" fill="none" stroke="{FR}" stroke-width="8" stroke-linecap="round"><path class="ul" d="M6 18 C 80 4, 170 26, 324 10"/></svg></span></div>
</div><div class="h nota">elegí una<br>antes de deslizar</div>""")

# 02 la revelación: solo cambió la letra
caps = {1:"la del súper,<br>en oferta", 2:"la que hacía<br>tu abuela", 3:"la de la<br>dietética", 4:"la que llevás<br>de regalo"}
cell = lambda k: f"""<div class="cell">{jar(k,26.5)}<div class="cap">{arrow('<path d="M112 20 C 70 6, 34 22, 12 52"/><path d="M10 26 L 11 54 L 38 46"/>',120,70,"display:block;margin:0 0 6px -6px")}<div class="h">{caps[k]}</div></div></div>"""
L[2] = page(2, f"""<style>
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:50px 10px;margin-top:56px}}
.cell{{display:flex;align-items:center;gap:14px}}
.cap .h{{font-size:45px;line-height:1.02}}
</style><div class="c">
<h1 style="font-size:84px;margin-top:10px">Adentro hay lo mismo.<br><span class="fr">Solo cambié la letra.</span></h1>
<div class="grid">{''.join(cell(k) for k in (1,2,3,4))}</div></div>""")

# 03 mismo nombre, 4 negocios
def cartel(font, txt, cap, st=""):
    return f"""<div class="sg"><div class="pl"><span style="font-family:{font};{st}">{txt}</span></div><div class="aw"></div><div class="h">{cap}</div></div>"""
SG = """
.sg{text-align:center}
.pl{height:200px;background:#FBF6EA;border:6px solid #1B1917;border-radius:14px 14px 0 0;display:flex;align-items:center;justify-content:center;font-weight:400;overflow:hidden}
.aw{height:58px;border:6px solid #1B1917;border-top:0;border-radius:0 0 22px 22px;background:repeating-linear-gradient(90deg,#1B1917 0 39px,#FBF6EA 39px 78px)}
.sg .h{font-size:50px;margin-top:20px}
"""
L[3] = page(3, f"""<style>{SG}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:54px 44px;margin-top:56px}}
</style><div class="c">
<h1 style="font-size:84px;margin-top:10px">Ahora un cartel.<br>Mismo nombre.</h1>
<div style="font-size:54px;letter-spacing:-.02em;margin-top:18px" class="fr">¿Qué vende cada uno?</div>
<div class="grid">
{cartel("Rye","VERA","¿barbería?","font-size:104px;letter-spacing:.04em")}
{cartel("Fre","vera","¿juguetería?","font-size:128px;font-weight:600;letter-spacing:-.01em;margin-top:-14px")}
{cartel("Cin","VERA","¿abogados?","font-size:92px;font-weight:600;letter-spacing:.22em;margin-right:-.22em")}
{cartel("Gre","Vera","¿tortas de boda?","font-size:150px;margin-top:8px")}
</div>
<div class="ej" style="margin-top:auto;text-align:center">"Vera" es un nombre de ejemplo.</div></div>""")

# 04 cuando la letra no va
L[4] = page(4, f"""<style>{SG}
.sg{{position:relative;margin-top:52px}}
.pl{{height:250px;flex-direction:column}}
.sg .h{{font-size:60px;margin-top:22px}}
</style><div class="c">
<h1 style="font-size:92px;margin-top:10px">Y cuando la letra<br>no va con el negocio…</h1>
<div class="sg"><div class="pl"><span style="font-family:Fre;font-weight:600;font-size:112px;line-height:1;color:{FR}">vera &amp; asoc.</span><span style="font-family:Fre;font-weight:600;font-size:46px;margin-top:8px">abogados</span></div><div class="aw"></div><div class="h">¿le dejás tu juicio?</div></div>
<div class="sg"><div class="pl"><span style="font-family:Uni;font-weight:700;font-size:112px;line-height:1">Pelotero Vera</span><span style="font-family:Uni;font-weight:700;font-size:46px;margin-top:8px">cumpleaños infantiles</span></div><div class="aw"></div><div class="h">¿y el cumple de tu hijo?</div></div>
</div>""")

# 05 la regla
fle = arrow('<path d="M8 30 C 40 14, 80 14, 122 30"/><path d="M98 10 L 124 31 L 96 48"/>',134,60,"flex:none")
L[5] = page(5, f"""<style>
.r{{display:flex;align-items:center;gap:26px;height:190px;border-top:5px solid #1B1917}}
.r:last-child{{border-bottom:5px solid #1B1917}}
.w{{width:440px;flex:none;font-weight:400;line-height:1}}
.r .h{{font-size:52px;line-height:1.02}}
</style><div class="c">
<h1 style="font-size:98px;margin-top:10px">Antes de leer el nombre, <span class="fr">ya leyeron la letra.</span></h1>
<div style="margin-top:60px">
<div class="r"><div class="w" style="font-family:Cor;font-weight:500;font-size:84px;letter-spacing:.3em">CARO</div>{fle}<div class="h">fina y<br>con aire</div></div>
<div class="r"><div class="w" style="font-family:Ban;font-size:122px;color:{FR};transform:rotate(-4deg);letter-spacing:.02em">¡OFERTA!</div>{fle}<div class="h">gruesa y<br>apretada</div></div>
<div class="r"><div class="w" style="font-family:Pac;font-size:100px">casero</div>{fle}<div class="h">como escrita<br>a mano</div></div>
</div>
<div style="font-weight:600;font-size:40px;line-height:1.25;margin-top:44px;letter-spacing:-.01em">Tu letra le pone precio a lo que vendés.<br>Aunque nunca la hayas elegido.</div>
</div>""")

# 06 la prueba
L[6] = page(6, f"""<style>
.s{{display:flex;align-items:flex-start;gap:30px;margin-top:44px}}
.s b{{flex:none;width:96px;height:96px;border-radius:50%;background:#1B1917;color:#F1F0EC;font-size:54px;display:flex;align-items:center;justify-content:center}}
.s span{{font-size:66px;line-height:1.04;letter-spacing:-.03em;padding-top:10px}}
.vs{{display:flex;gap:16px;margin:20px 0 0 126px}}
.vs div{{flex:1;height:104px;background:#FBF6EA;border:4px solid #1B1917;border-radius:12px;display:flex;align-items:center;justify-content:center;font-weight:400;overflow:hidden}}
</style><div class="c" style="justify-content:center">
<div class="h" style="font-size:60px;transform:rotate(-2deg);margin-bottom:6px">hacela con tu negocio:</div>
<h1 style="font-size:100px">La prueba de<br>los 4 frascos.</h1>
<div class="s"><b>1</b><span>Escribí tu marca en 4 letras distintas.</span></div>
<div class="vs"><div style="font-family:Ban;font-size:46px">TU MARCA</div><div style="font-family:Pac;font-size:36px">Tu marca</div><div style="font-family:Qui;font-size:32px;letter-spacing:.1em">tu marca</div><div style="font-family:Cor;font-style:italic;font-weight:500;font-size:46px">Tu marca</div></div>
<div class="s"><b>2</b><span>Mostráselas a 3 clientes.</span></div>
<div class="s"><b>3</b><span>Preguntá: <span class="fr" style="padding:0">“¿cuál cobra más caro?”</span></span></div>
<div style="font-weight:600;font-size:40px;line-height:1.25;margin-top:50px;letter-spacing:-.01em">Si ninguno señala la que usás hoy,<br>ya sabés por dónde empezar.</div>
</div>""")

# 07 cierre
L[7] = page(7, f"""<style>
.row{{display:flex;justify-content:space-between;margin-top:54px}}
.cm{{font-size:76px;letter-spacing:-.03em;line-height:1;margin-top:56px}}
.cm b{{display:inline-flex;width:92px;height:92px;border-radius:50%;background:#1B1917;color:#F1F0EC;align-items:center;justify-content:center;font-size:54px;vertical-align:middle;margin:0 2px;position:relative;top:-6px}}
.send{{margin-top:46px;border-top:5px solid #1B1917;padding-top:30px;font-size:54px;line-height:1.04}}
</style><div class="c">
<h1 style="font-size:124px;margin-top:14px;letter-spacing:-.045em">¿Cuál <span class="fr">comprarías</span> vos?</h1>
<div class="row">{''.join(f'<div>{jar(k,22.4)}<div class="n">{k}</div></div>' for k in (1,2,3,4))}</div>
<div class="cm">Comentá <b>1</b><b>2</b><b>3</b> o <b>4</b></div>
<div class="h send">Y mandáselo a alguien que eligió<br>la letra de su negocio en 2 minutos.</div>
</div>""")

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
# vista previa: grilla 4 + 3
ims = [Image.open(f"{H}/cuadro-final-01.jpg")] + [Image.open(f"{H}/slide-{i:02d}.jpg") for i in range(2, N+1)]
w, h, g = 432, 540, 16
V = Image.new("RGB", (4*w+5*g, 2*h+3*g), "#1B1917")
for k, im in enumerate(ims): V.paste(im.resize((w,h), Image.LANCZOS), (g+(k%4)*(w+g), g+(k//4)*(h+g)))
V.save(f"{H}/vista-previa.jpg","JPEG",quality=92)
print("listo")

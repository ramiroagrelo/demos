# IG 9/12/2026 · Estilo "Solo texto grande" · bordó + durazno + crema
# Uso: python3 armar.py  (genera lamina-NN.html, slide-NN.jpg, slide-01.mp4 y vista-previa.jpg)
import os, asyncio, subprocess
from playwright.async_api import async_playwright
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); N = 7
YEARS = ["2006", "2012", "2018", "2026"]
CSS = """
@font-face{font-family:Y;font-weight:900;src:url(fuentes/big-shoulders-display-latin-900-normal.woff2)}
@font-face{font-family:G;font-weight:800;src:url(fuentes/schibsted-grotesk-latin-800-normal.woff2)}
@font-face{font-family:G;font-weight:600;src:url(fuentes/schibsted-grotesk-latin-600-normal.woff2)}
@font-face{font-family:L;font-style:italic;src:url(fuentes/lora-latin-500-italic.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;background:#5A1022;color:#FFF1E2;font-family:G;font-weight:800;position:relative}
body.inv{background:#FFB48A;color:#5A1022}
.g{position:absolute;inset:0;opacity:.2;mix-blend-mode:multiply;pointer-events:none;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E")}
.top{position:absolute;top:64px;left:72px;right:72px;display:flex;justify-content:space-between;font-weight:600;font-size:26px;letter-spacing:.04em;opacity:.85}
.pie{position:absolute;bottom:60px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;font-weight:600;font-size:26px}
.c{position:absolute;left:72px;right:72px;top:140px;bottom:250px;display:flex;flex-direction:column;justify-content:center}
.yr{font-family:Y;font-weight:900;font-size:470px;line-height:.82;letter-spacing:-.01em;color:#FFB48A;margin-left:-8px}
h1{font-size:88px;line-height:1.02;letter-spacing:-.035em}
.s{font-family:L;font-style:italic;font-weight:500;letter-spacing:-.01em;color:#FFB48A;font-size:58px;line-height:1.12}
.inv .s{color:#5A1022}
/* línea de tiempo que cruza todas las láminas */
.tl{position:absolute;left:72px;right:72px;bottom:150px;display:flex;justify-content:space-between;align-items:flex-end}
.tl:before{content:"";position:absolute;left:0;right:0;bottom:13px;height:4px;background:currentColor;opacity:.35}
.tl span{position:relative;display:flex;flex-direction:column;align-items:center;gap:12px;font-weight:600;font-size:26px;opacity:.5}
.tl span:after{content:"";width:30px;height:30px;border-radius:50%;background:#5A1022;border:4px solid currentColor}
.inv .tl span:after{background:#FFB48A}
.tl span.on{opacity:1;color:#FFB48A}
.tl span.on:after{background:#FFB48A;border-color:#FFB48A;box-shadow:0 0 0 8px rgba(255,180,138,.25)}
.inv .tl span.on{color:#5A1022}.inv .tl span.on:after{background:#5A1022;border-color:#5A1022;box-shadow:none}
"""
def tl(on=None, all_on=False):
    return '<div class="tl">' + "".join(f'<span class="{"on" if (all_on or y == on) else ""}">{y}</span>' for y in YEARS) + "</div>"
def page(i, body, cls="", line=""):
    flecha = "deslizá →" if i < N else "seguinos"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}">
<div class="top"><span>{i:02d} / {N:02d}</span><span>qué rápido pasa el tiempo</span></div>
{body}
{line}
<div class="pie"><span>@somosnewaves</span><span>{flecha}</span></div><div class="g"></div></body></html>"""
def era(i, y, frase, remate):
    return page(i, f"""<div class="c"><div class="yr">{y}</div>
<h1 style="margin-top:34px">{frase}</h1><div class="s" style="margin-top:30px">{remate}</div></div>""", line=tl(y))

L = {}
# 01 portada animada: el año rueda de 2006 a 2026 (el primer cuadro ya es portada completa)
L[1] = page(1, """<style>
.c{justify-content:flex-start;top:150px}
.win{height:440px;overflow:hidden;margin:26px 0 0 -8px}
.col{animation:r 5.2s cubic-bezier(.7,0,.2,1) .5s forwards}
.col div{font-family:Y;font-weight:900;font-size:470px;line-height:440px;height:440px;color:#FFB48A;letter-spacing:-.01em}
@keyframes r{0%,12%{transform:translateY(0)}26%,40%{transform:translateY(-440px)}54%,68%{transform:translateY(-880px)}84%,100%{transform:translateY(-1320px)}}
.tl span{animation:o .3s linear forwards;animation-delay:var(--d)}
.tl span:after{animation:d .3s linear forwards;animation-delay:var(--d)}
@keyframes o{to{opacity:1;color:#FFB48A}}
@keyframes d{to{background:#FFB48A;border-color:#FFB48A}}
</style><div class="c">
<h1 style="font-size:104px">¿En qué año se quedó tu negocio?</h1>
<div class="win"><div class="col"><div>2006</div><div>2012</div><div>2018</div><div>2026</div></div></div>
<div class="s" style="margin-top:22px">Tus clientes ya están en el último.</div></div>""",
    line='<div class="tl">' + "".join(f'<span style="--d:{d}s">{y}</span>' for y, d in zip(YEARS, [0.2, 1.5, 3.0, 4.6])) + "</div>")
L[2] = era(2, "2006", "Te buscaban en la guía. Y repartías volantes.", "Ganaba el aviso más grande.")
L[3] = era(3, "2012", "“Buscanos en Facebook.” La foto del local y un sorteo.", "Ganaba el que juntaba más “me gusta”.")
L[4] = era(4, "2018", "El feed prolijo. Nueve fotos combinadas y un logo nuevo.", "Ganaba el perfil más lindo.")
L[5] = era(5, "2026", "Te ven en un video corto. Y deciden antes de que termine.", "Gana el que explica mejor qué resuelve.")
L[6] = page(6, """<div class="c"><h1 style="font-size:124px">En 20 años cambió dónde te buscan.</h1>
<div class="s" style="font-size:84px;line-height:1.06;margin-top:52px">Lo que no cambió: te compran cuando entienden qué les resolvés.</div></div>""", "inv", tl(all_on=True))
L[7] = page(7, """<style>.c{bottom:140px}
.o{display:flex;gap:18px;margin-top:44px}
.o b{font-family:Y;font-weight:900;font-size:92px;line-height:1;padding:16px 0 12px;border-radius:22px;border:5px solid #FFB48A;color:#FFB48A;flex:1;min-width:0;text-align:center}
.o b:last-child{background:#FFB48A;color:#5A1022}</style>
<div class="c"><h1 style="font-size:112px">¿En qué año se quedó tu negocio?</h1>
<div class="o"><b>2006</b><b>2012</b><b>2018</b><b>2026</b></div>
<h1 style="font-size:64px;margin-top:40px;white-space:nowrap">Comentá el año. Nadie te juzga.</h1>
<div class="s" style="font-size:66px;margin-top:60px">Mandáselo a alguien que sigue en 2012.</div></div>""")
for i, h in L.items(): open(f"{H}/lamina-{i:02d}.html", "w").write(h)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"))
        pg = await (await b.new_context(viewport={"width":1080,"height":1350}, device_scale_factor=2)).new_page()
        for i in range(2, N+1):
            await pg.goto(f"file://{H}/lamina-{i:02d}.html"); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"{H}/t.png")
            Image.open(f"{H}/t.png").convert("RGB").resize((1080,1350), Image.LANCZOS).save(f"{H}/slide-{i:02d}.jpg","JPEG",quality=95,subsampling=0)
        await b.close()
    os.remove(f"{H}/t.png")
asyncio.run(main())
subprocess.run(["python3", os.path.join(H,"../../plantilla/ig_video.py"), f"{H}/lamina-01.html", "7", f"{H}/slide-01.mp4"], check=True)
os.replace(f"{H}/slide-01.jpg", f"{H}/cuadro-final-01.jpg")
ims = [Image.open(f"{H}/cuadro-final-01.jpg")] + [Image.open(f"{H}/slide-{i:02d}.jpg") for i in range(2,N+1)]
w,h,g = 540,675,18
V = Image.new("RGB", (4*w+5*g, 2*h+3*g), "#1C070C")
for k,im in enumerate(ims): V.paste(im.resize((w,h), Image.LANCZOS), (g+(k%4)*(w+g), g+(k//4)*(h+g)))
V.save(f"{H}/vista-previa.jpg","JPEG",quality=92)

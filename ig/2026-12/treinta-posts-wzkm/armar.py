# IG 3/12/2026 · Estilo "Solo texto grande" · naranja + negro + crema
# Uso: python3 armar.py  (genera lamina-NN.html, slide-NN.jpg, slide-01.mp4 y vista-previa.jpg)
import os, asyncio, subprocess
from playwright.async_api import async_playwright
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); N = 6
CSS = """
@font-face{font-family:B;font-weight:800;src:url(fuentes/bricolage-grotesque-latin-800-normal.woff2)}
@font-face{font-family:B;font-weight:600;src:url(fuentes/bricolage-grotesque-latin-600-normal.woff2)}
@font-face{font-family:S;font-style:italic;src:url(fuentes/instrument-serif-latin-400-italic.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;background:#FF5A1F;color:#141210;font-family:B;font-weight:800;position:relative}
body.n{background:#141210;color:#FFF3E0}
.g{position:absolute;inset:0;opacity:.16;mix-blend-mode:multiply;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E")}
.top{position:absolute;top:64px;left:72px;right:72px;display:flex;justify-content:space-between;font-weight:600;font-size:26px;letter-spacing:.04em}
.pie{position:absolute;bottom:60px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;font-weight:600;font-size:26px}
.c{position:absolute;left:72px;right:72px;top:150px;bottom:140px;display:flex;flex-direction:column;justify-content:center}
h1{font-size:128px;line-height:.98;letter-spacing:-.035em}
.s{font-family:S;font-style:italic;font-weight:400;letter-spacing:-.01em}
.cr{color:#FFF3E0} .or{color:#FF5A1F}
.t{text-decoration:line-through;text-decoration-thickness:10px}
"""
def page(i, body, cls=""):
    flecha = "deslizá →" if i < N else "seguinos"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}">
<div class="top"><span>{i:02d} / {N:02d}</span><span>ventas</span></div>
{body}
<div class="pie"><span>@somosnewaves</span><span>{flecha}</span></div><div class="g"></div></body></html>"""

tiles = "".join(f'<i style="animation-delay:{0.6+k*0.12:.2f}s"></i>' for k in range(30))
L = {}
L[1] = page(1, f"""<style>
.c{{justify-content:flex-start;top:140px}}
.num{{font-size:560px;line-height:.8;letter-spacing:-.06em;margin:18px 0 0 -18px}}
.sub{{font-size:92px;line-height:1;letter-spacing:-.03em;margin-top:26px}}
.q{{font-size:84px;line-height:1.02;margin-top:30px;color:#FFF3E0}}
.grid{{display:grid;grid-template-columns:repeat(15,1fr);gap:12px;margin-top:44px}}
.grid i{{aspect-ratio:1;border:4px solid #141210;border-radius:8px;animation:f .01s linear forwards}}
@keyframes f{{to{{background:#141210}}}}
.cero{{position:absolute;right:72px;top:232px;width:250px;height:250px;border-radius:50%;background:#141210;color:#FFF3E0;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(9deg) scale(0);animation:p .5s cubic-bezier(.3,1.6,.5,1) 4.5s forwards}}
.cero b{{font-size:120px;line-height:.9}} .cero span{{font-size:27px;font-weight:600;text-align:center;line-height:1.1;margin-top:6px}}
@keyframes p{{to{{transform:rotate(9deg) scale(1)}}}}
</style><div class="c">
<div class="sub">Publicaste</div><div class="num">30</div><div class="sub">veces este mes.</div>
<div class="q s">¿En cuántos posts dijiste qué vendés?</div>
<div class="grid">{tiles}</div></div>
<div class="cero"><b>0</b><span>dicen qué<br>vendés</span></div>""")
L[2] = page(2, """<div class="c"><h1>Tus seguidores saben qué desayunaste.</h1>
<h1 class="s cr" style="font-size:104px;margin-top:44px;line-height:1.02">Y a dónde te fuiste de vacaciones. Y cómo se llama tu perro.</h1></div>""")
L[3] = page(3, """<div class="c"><h1 class="s cr" style="font-size:112px;margin-bottom:36px">Lo que no saben:</h1>
<h1 style="font-size:150px">Qué vendés.</h1><h1 style="font-size:150px">Cuánto sale.</h1><h1 style="font-size:150px">Cómo se compra.</h1></div>""")
L[4] = page(4, """<div class="c"><h1 style="font-size:138px">No es que no quieran <span class="t">comprarte.</span></h1>
<h1 class="s or" style="font-size:132px;margin-top:56px;line-height:1">Es que nunca les dijiste cómo.</h1></div>""", "n")
L[5] = page(5, """<style>.r{display:flex;align-items:center;gap:34px;margin-top:38px}
.r b{flex:none;width:124px;height:124px;border-radius:50%;background:#141210;color:#FF5A1F;font-size:72px;display:flex;align-items:center;justify-content:center}
.r span{font-size:104px;letter-spacing:-.035em;line-height:1}</style>
<div class="c"><h1 class="s cr" style="font-size:112px;line-height:1;margin-bottom:20px">Esta semana, un solo post con 3 cosas:</h1>
<div class="r"><b>1</b><span>Qué vendés.</span></div><div class="r"><b>2</b><span>Para quién.</span></div><div class="r"><b>3</b><span>Cómo te escriben.</span></div></div>""")
L[6] = page(6, """<style>.o{display:flex;gap:28px;margin-top:48px}.o b{font-size:120px;padding:10px 48px 18px;border-radius:28px;background:#141210;color:#FFF3E0;line-height:1}.o b+b{background:#FFF3E0;color:#141210}
.o em{font-style:normal;font-weight:600;font-size:40px;align-self:center}</style>
<div class="c"><h1 style="font-size:122px">¿Tu último post decía qué vendés?</h1>
<div class="o"><b>SÍ</b><em>o</em><b>NO</b></div>
<h1 class="s" style="font-size:66px;margin-top:26px">Comentalo. Sin trampa.</h1>
<h1 class="s cr" style="font-size:78px;margin-top:64px;line-height:1.04">Seguinos si querés más clientes y menos “después te aviso”.</h1></div>""")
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
V = Image.new("RGB", (3*w+4*g, 2*h+3*g), "#141210")
for k,im in enumerate(ims): V.paste(im.resize((w,h), Image.LANCZOS), (g+(k%3)*(w+g), g+(k//3)*(h+g)))
V.save(f"{H}/vista-previa.jpg","JPEG",quality=92)

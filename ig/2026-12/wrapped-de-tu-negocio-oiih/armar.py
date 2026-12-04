# IG 4/12/2026 · Estilo "Titular de noticia" · papel salmón + tinta negra + azul eléctrico
# Uso: python3 armar.py  (genera lamina-NN.html, slide-NN.jpg, slide-01.mp4 y vista-previa.jpg)
import os, asyncio, subprocess
from playwright.async_api import async_playwright
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); N = 7
CSS = """
@font-face{font-family:P;font-weight:900;src:url(fuentes/playfair-display-latin-900-normal.woff2)}
@font-face{font-family:P;font-weight:900;font-style:italic;src:url(fuentes/playfair-display-latin-900-italic.woff2)}
@font-face{font-family:F;font-weight:500;src:url(fuentes/libre-franklin-latin-500-normal.woff2)}
@font-face{font-family:F;font-weight:800;src:url(fuentes/libre-franklin-latin-800-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box;font-variant-numeric:lining-nums}
body{width:1080px;height:1350px;overflow:hidden;background:#F2D0B8;color:#16130F;font-family:F;font-weight:500;position:relative}
.g{position:absolute;inset:0;opacity:.22;mix-blend-mode:multiply;pointer-events:none;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E")}
.mast{position:absolute;top:54px;left:64px;right:64px;border-top:8px solid #16130F;border-bottom:2px solid #16130F;padding:14px 0 12px;display:flex;justify-content:space-between;align-items:baseline;font-size:23px;letter-spacing:.06em;text-transform:uppercase}
.mast b{font-family:P;font-weight:900;font-size:34px;letter-spacing:0;text-transform:none}
.pie{position:absolute;bottom:52px;left:64px;right:64px;border-top:2px solid #16130F;padding-top:16px;display:flex;justify-content:space-between;font-size:24px;letter-spacing:.03em}
.c{position:absolute;left:64px;right:64px;top:170px;bottom:120px;display:flex;flex-direction:column;justify-content:center}
.k{align-self:flex-start;background:#1E3AFF;color:#F2D0B8;font-weight:800;font-size:27px;letter-spacing:.12em;padding:9px 18px 8px;margin-bottom:34px}
h1{font-family:P;font-weight:900;font-size:124px;line-height:.98;letter-spacing:-.025em}
.i{font-style:italic;color:#1E3AFF}
p{font-size:45px;line-height:1.24;margin-top:34px}
p b,.b{font-weight:800}
.f{font-size:22px;line-height:1.3;opacity:.8;margin-top:22px}
"""
def page(i, body):
    flecha = "deslizá →" if i < N else "comentá RESUMEN"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="mast"><span>Viernes 4 de diciembre de 2026</span><b>Noticias para dueños</b><span>{i:02d} / {N:02d}</span></div>
{body}
<div class="pie"><span>@somosnewaves</span><span>{flecha}</span></div><div class="g"></div></body></html>"""
L = {}
L[1] = page(1, """<style>
@property --n{syntax:'<integer>';initial-value:500;inherits:false}
#c1{justify-content:flex-start;top:186px}
h1{font-size:128px}
.num{font-family:P;font-weight:900;font-size:340px;line-height:1;letter-spacing:-.04em;color:#1E3AFF;margin:6px 0 -22px -8px;counter-reset:n var(--n);animation:c 5s linear .2s both}
.num::after{content:counter(n)}
@keyframes c{0%{--n:500}5%{--n:500}6%{--n:0}20%{--n:38}40%{--n:140}60%{--n:290}80%{--n:430}92%,100%{--n:500}}
.m{font-family:P;font-weight:900;font-size:80px;line-height:1;letter-spacing:-.02em}
.u{display:inline-block;position:relative}
.u::after{content:"";position:absolute;left:0;bottom:-6px;height:12px;width:100%;background:#1E3AFF;transform-origin:left;animation:u .6s ease-out 5s both}
@keyframes u{from{transform:scaleX(0)}to{transform:scaleX(1)}}
</style><div class="c" id="c1"><div class="k">MARKETING · ESTA SEMANA</div>
<h1>Spotify no pagó esta publicidad.</h1>
<div class="num"></div>
<div class="m">millones de veces se la compartieron. <span class="u">En 24 horas.</span></div>
<div class="f" style="font-size:24px;margin-top:32px">Dato de Spotify sobre Wrapped 2025 (TechCrunch, 4/12/2025).<br>El de 2026 salió este miércoles.</div></div>""")
L[2] = page(2, """<style>.d{display:grid;grid-template-columns:1fr 1fr 1fr;margin-top:50px;border-top:2px solid #16130F;border-bottom:2px solid #16130F}
.d div{padding:22px 20px 24px 0}.d div+div{border-left:2px solid #16130F;padding-left:22px}
.d b{display:block;font-family:P;font-weight:900;font-size:86px;line-height:1;color:#1E3AFF;letter-spacing:-.03em}.d span{display:block;font-size:26px;line-height:1.2;margin-top:10px}</style>
<div class="c"><div class="k">QUÉ PASÓ</div>
<h1>El miércoles salió Wrapped 2026.</h1>
<p>Es el resumen que Spotify le arma a cada usuario: <b>tus</b> canciones, <b>tus</b> artistas, <b>tus</b> minutos del año.</p>
<div class="d"><div><b>2016</b><span>lo hace desde ese año</span></div><div><b>200 M</b><span>personas lo abrieron en 24 h (2025)</span></div><div><b>500 M</b><span>veces compartido en 24 h (2025)</span></div></div>
<div class="f">Fuente: Spotify, vía TechCrunch y Music Business Worldwide (diciembre de 2025).</div></div>""")
L[3] = page(3, """<div class="c"><div class="k">EL TRUCO</div>
<h1 style="font-size:134px">Wrapped no habla de Spotify.</h1>
<h1 class="i" style="font-size:146px;margin-top:26px;white-space:nowrap">Habla de vos.</h1>
<p style="font-size:48px;margin-top:48px">Nadie comparte una publicidad.<br><b>Todos compartimos algo que habla bien de nosotros.</b></p></div>""")
L[4] = page(4, """<style>.l{margin-top:40px;border-top:2px solid #16130F}
.l div{display:flex;align-items:baseline;gap:26px;padding:22px 0 20px;border-bottom:2px solid #16130F}
.l b{flex:none;width:330px;font-family:P;font-weight:900;font-size:50px;letter-spacing:-.02em}
.l span{font-size:40px;line-height:1.15}</style>
<div class="c"><div class="k">TU NEGOCIO</div>
<h1>Vos tenés los <span class="i">mismos</span> datos.</h1>
<div class="l"><div><b>Peluquería</b><span>cuántas veces vino este año</span></div>
<div><b>Gimnasio</b><span>cuántas clases hizo</span></div>
<div><b>Cafetería</b><span>qué pide siempre</span></div>
<div><b>Contador</b><span>cuántos trámites le resolviste</span></div></div>
<p style="font-size:42px">Están en tu agenda, tu planilla o tu WhatsApp.</p></div>""")
L[5] = page(5, """<style>.c{justify-content:flex-start;top:186px}
.card{margin:36px auto 0;width:640px;background:#1E3AFF;color:#F2D0B8;border-radius:36px;padding:44px 48px 46px;transform:rotate(-2.5deg);box-shadow:16px 18px 0 #16130F}
.card small{display:block;font-weight:800;font-size:23px;letter-spacing:.14em}
.card h2{font-family:P;font-weight:900;font-style:italic;font-size:92px;line-height:1;margin:14px 0 22px}
.card .r{border-top:2px solid rgba(242,208,184,.55);padding:16px 0 14px;display:flex;align-items:baseline;gap:20px}
.card .r b{font-family:P;font-weight:900;font-size:76px;line-height:1;letter-spacing:-.03em}
.card .r span{font-size:30px;line-height:1.15}
.card .r.t b{font-size:50px}
.card em{display:block;font-style:normal;font-weight:800;font-size:31px;line-height:1.2;border-top:2px solid rgba(242,208,184,.55);padding-top:18px}</style>
<div class="c"><div class="k">ASÍ SE VE</div>
<h1 style="font-size:92px">El resumen del año de <span class="i">tu</span> cliente.</h1>
<div class="card"><small>TU 2026 EN CAFÉ LUNES</small><h2>Sofi,</h2>
<div class="r"><b>87</b><span>cafés con nosotros</span></div>
<div class="r t"><b>Flat white</b><span>tu pedido de siempre</span></div>
<div class="r t"><b>Los martes</b><span>tu día</span></div>
<em>Sos de las 10 personas que más vinieron. Gracias.</em></div>
<div class="f" style="position:absolute;bottom:0;left:0">Ejemplo. Café y clienta inventados.</div></div>""")
L[6] = page(6, """<style>.s{display:flex;gap:30px;align-items:flex-start;margin-top:34px}
.s b{flex:none;font-family:P;font-weight:900;font-size:120px;line-height:.8;color:#1E3AFF;width:86px}
.s span{font-size:50px;line-height:1.14;font-weight:800;padding-top:4px}.s span i{font-style:normal;font-weight:500}</style>
<div class="c"><div class="k">CÓMO SE HACE</div>
<h1>3 pasos.<br>Una tarde.</h1>
<div class="s" style="margin-top:50px"><b>1</b><span>Elegí 3 datos por cliente.</span></div>
<div class="s"><b>2</b><span>Armá una tarjeta con su nombre.</span></div>
<div class="s"><b>3</b><span>Mandásela por WhatsApp antes del 31. <i>Sin venderle nada.</i></span></div>
<h1 class="i" style="font-size:60px;line-height:1.08;margin-top:54px;letter-spacing:-.01em">Si le gusta, la sube. Y ahí te ve gente que no te conocía.</h1></div>""")
L[7] = page(7, """<div class="c"><div class="k">TE LA DEJAMOS ARMADA</div>
<h1 style="font-size:120px">Comentá</h1>
<div style="align-self:flex-start;background:#1E3AFF;color:#F2D0B8;font-family:P;font-weight:900;font-size:176px;line-height:1;letter-spacing:-.02em;padding:14px 34px 30px;margin:22px 0 8px;transform:rotate(-2deg);box-shadow:14px 16px 0 #16130F">RESUMEN</div>
<p style="font-size:50px;margin-top:56px">y te mando por mensaje <b>la plantilla del resumen del año</b> para tus clientes:</p>
<p style="font-size:42px;margin-top:22px">→ qué datos usar según tu rubro<br>→ la tarjeta lista para editar<br>→ el mensaje para mandarla</p></div>""")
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
V = Image.new("RGB", (4*w+5*g, 2*h+3*g), "#16130F")
for k,im in enumerate(ims): V.paste(im.resize((w,h), Image.LANCZOS), (g+(k%4)*(w+g), g+(k//4)*(h+g)))
V.save(f"{H}/vista-previa.jpg","JPEG",quality=92)

# Renderiza las láminas de imagen al doble y las reduce a 1080x1350 (JPEG 95); arma vista-previa.jpg.
import sys, os, asyncio
from playwright.async_api import async_playwright
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); ANIM = {1: 6, 2: 6, 3: 6, 4: 6, 5: 6, 7: 7}; TOTAL = 8
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"))
        pg = await (await b.new_context(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)).new_page()
        for n in range(1, TOTAL + 1):
            if n in ANIM: continue
            await pg.goto("file://" + os.path.join(AQUI, f"lamina-{n:02d}.html")); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
            await pg.screenshot(path="/tmp/_l.png")
            Image.open("/tmp/_l.png").convert("RGB").resize((1080, 1350), Image.LANCZOS).save(os.path.join(AQUI, f"slide-{n:02d}.jpg"), "JPEG", quality=95, subsampling=0)
        await b.close()
if "solo-vista" not in sys.argv: asyncio.run(main())
g = Image.new("RGB", (4 * 432 + 5 * 16, 2 * 540 + 3 * 16), "#02050B")
for n in range(1, TOTAL + 1):
    f = os.path.join(AQUI, f"cuadro-final-{n:02d}.jpg" if n in ANIM else f"slide-{n:02d}.jpg")
    im = Image.open(f).resize((432, 540), Image.LANCZOS); i = n - 1
    g.paste(im, (16 + (i % 4) * 448, 16 + (i // 4) * 556))
g.save(os.path.join(AQUI, "vista-previa.jpg"), "JPEG", quality=92)
print("ok")

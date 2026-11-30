# Arma los HTML de las 9 láminas (Noche en movimiento). 01, 05 y 07 son animadas (ig_video.py); el resto, imagen.
import os
AQUI = os.path.dirname(os.path.abspath(__file__))
TOTAL = 9
def pagina(n, css, cuerpo, pie="DESLIZÁ →"):
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="noche.css"><style>{css}</style></head><body>
<div class="top"><div>newaves<span class="dot">.</span></div><div class="c">{n:02d} / {TOTAL}</div></div>
{cuerpo}
<div class="foot"><div class="who"><img src="../../plantilla/newaves-isotipo-blanco.svg">@somosnewaves</div><div class="sw">{pie}</div></div>
</body></html>"""
CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="#070D1A" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
def track(k):
    nombres = ["COMENTARIO", "MENSAJE", "RECURSO", "AGENDA"]
    w = [0, 267, 533, 800][k-1]
    ns = "".join(f'<div class="nd {"now" if i+1==k else "on" if i+1<k else ""}">{t}</div>' for i, t in enumerate(nombres))
    return f'<div class="track"><i style="width:{w}px"></i><div class="ns">{ns}</div></div>'
L = {}

# 01 · portada animada: un comentario baja por el embudo hasta la agenda
L[1] = pagina(1, """
h1{font-size:118px;line-height:.96;letter-spacing:-3.5px;top:140px}
.note{position:absolute;left:80px;top:392px;transform:rotate(-2deg)}
.note .hand{font-size:60px}
.fn{position:absolute;left:0;right:0;top:500px}
.st{position:absolute;left:50%;transform:translateX(-50%);height:124px;border-radius:26px;background:#111B2D;border:2.5px solid #22314C;display:flex;align-items:center;gap:22px;padding:0 30px;overflow:hidden}
.st .in{display:flex;align-items:center;gap:22px;width:100%;opacity:.3;animation:show .45s ease-out forwards}
.st .k{font-size:19px;font-weight:800;letter-spacing:3px;color:#8D99AE}
.st .v{font-size:33px;font-weight:700;line-height:1.15;white-space:nowrap}
.st .ic{flex:none;width:70px;height:70px;border-radius:20px;background:#1B2A44;display:flex;align-items:center;justify-content:center}
.st .ic svg{width:40px;height:40px}
.s1{top:0;width:920px}.s2{top:162px;width:790px}.s3{top:324px;width:660px}.s4{top:486px;width:530px}
.st{animation:lit .45s ease-out forwards}
@keyframes lit{to{border-color:#38E0A0;box-shadow:0 0 50px rgba(56,224,160,.18)}}
.s1,.s1 .in{animation-delay:1.0s}.s2,.s2 .in{animation-delay:2.9s}.s3,.s3 .in{animation-delay:4.8s}.s4,.s4 .in{animation-delay:6.7s}
.s4{animation-name:lit4}
@keyframes lit4{to{border-color:#38E0A0;background:#38E0A0;box-shadow:0 0 90px rgba(56,224,160,.45)}}
.s4 .k{animation:dk .45s ease-out 6.7s forwards}.s4 .v{animation:dk2 .45s ease-out 6.7s forwards}
@keyframes dk{to{color:#0B3B2A}}@keyframes dk2{to{color:#070D1A}}
.s4 .ic{animation:dk3 .45s ease-out 6.7s forwards}
@keyframes dk3{to{background:#070D1A}}
.kw{color:#38E0A0;font-weight:800;clip-path:inset(0 100% 0 0);display:inline-block;animation:type .5s steps(6,end) 1.25s forwards;vertical-align:bottom}
.t2{clip-path:inset(0 100% 0 0);display:inline-block;animation:type .7s steps(22,end) 3.15s forwards}
.t3{clip-path:inset(0 100% 0 0);display:inline-block;animation:type .7s steps(22,end) 5.05s forwards}
.t4{clip-path:inset(0 100% 0 0);display:inline-block;animation:type .6s steps(18,end) 6.95s forwards}
.ok{margin-left:auto;flex:none;width:58px;height:58px;border-radius:50%;background:#070D1A;display:flex;align-items:center;justify-content:center;opacity:0;animation:pop .4s cubic-bezier(.2,1.4,.4,1) 7.6s forwards}
.ok svg{width:32px;height:32px}
.pipe{position:absolute;left:538px;width:4px;height:38px;background:#22314C;border-radius:2px}
.p1{top:124px}.p2{top:286px}.p3{top:448px}
.pipe i{position:absolute;left:-9px;top:-11px;width:22px;height:22px;border-radius:50%;background:#38E0A0;box-shadow:0 0 22px #38E0A0;opacity:0;animation:drop .75s ease-in forwards}
.p1 i{animation-delay:2.1s}.p2 i{animation-delay:4.0s}.p3 i{animation-delay:5.9s}
@keyframes drop{0%{opacity:0;top:-11px}15%{opacity:1}85%{opacity:1}100%{opacity:0;top:27px}}
.pipe b{position:absolute;inset:0;background:#38E0A0;border-radius:2px;transform:scaleY(0);transform-origin:50% 0;animation:fill .75s ease-in forwards}
.p1 b{animation-delay:2.1s}.p2 b{animation-delay:4.0s}.p3 b{animation-delay:5.9s}
@keyframes fill{to{transform:scaleY(1)}}
.ejx{position:absolute;right:80px;top:1118px}
.fin{position:absolute;left:80px;right:80px;top:1158px;font-size:33px;font-weight:700;height:44px}
.fin span{position:absolute;left:0;top:0;white-space:nowrap}
.f0{color:#AEB8C8;font-weight:500;animation:hide .3s linear 7.5s forwards}
.f1{color:#38E0A0;opacity:0;animation:fade .45s ease-out 7.9s forwards}
.f1 em{font-style:normal;color:#AEB8C8;font-weight:500}
""", f"""
<h1>Un comentario<br><span class="g">no vale nada.</span></h1>
<div class="note"><span class="hand">hasta que pasa esto ↓</span></div>
<div class="fn">
 <div class="st s1"><div class="in"><div class="avt" style="width:70px;height:70px;font-size:26px">CP</div><div><div class="k">1 · COMENTARIO</div><div class="v">caro.pasteleria&nbsp; <span class="kw">EMBUDO</span></div></div></div></div>
 <div class="pipe p1"><b></b><i></i></div>
 <div class="st s2"><div class="in"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="#38E0A0" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 3L3 10.5l7 2.8L13 21l8-18z"/><path d="M10 13.3L21 3"/></svg></div><div><div class="k">2 · MENSAJE</div><div class="v"><span class="t2">“Acá va lo que pediste 👇”</span></div></div></div></div>
 <div class="pipe p2"><b></b><i></i></div>
 <div class="st s3"><div class="in"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="#38E0A0" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9.5 12h6M9.5 16h6"/></svg></div><div><div class="k">3 · RECURSO</div><div class="v"><span class="t3">Algo que le sirve hoy</span></div></div></div></div>
 <div class="pipe p3"><b></b><i></i></div>
 <div class="st s4"><div class="in"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="#38E0A0" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg></div><div><div class="k">4 · AGENDA</div><div class="v"><span class="t4">Llamada · jue 10:00</span></div></div><div class="ok"><svg viewBox="0 0 24 24" fill="none" stroke="#38E0A0" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div></div></div>
</div>
<div class="ejx ej">ejemplo</div>
<div class="fin"><span class="f0">Un comentario solo es un numerito…</span><span class="f1">✓ Ahora es una llamada. <em>Te muestro los 4 pasos →</em></span></div>
""")

# 02 · dolor
def com(ini, user, txt, extra=""):
    return f'<div class="cm {extra}"><div class="avt" style="width:64px;height:64px;font-size:23px">{ini}</div><div><b>{user}</b> {txt}<div class="mt">Responder</div></div><div class="hr">♡</div></div>'
L[2] = pagina(2, """
h1{font-size:84px}
.cms{position:absolute;left:80px;right:80px;top:372px;padding:14px 36px}
.cm{display:flex;gap:22px;align-items:center;padding:20px 0;border-top:1px solid #1E2B44;font-size:32px;font-weight:500;color:#E9EEF6}
.cm:first-child{border-top:0}
.cm b{font-weight:800;margin-right:8px}
.cm .mt{font-size:21px;color:#5E6B82;font-weight:700;margin-top:3px}
.cm .hr{margin-left:auto;color:#5E6B82;font-size:30px}
.cm.q{position:relative}
.cm.q:after{content:"";position:absolute;left:-14px;right:-14px;top:8px;bottom:8px;border:3px solid #F07A7A;border-radius:18px}
.note{position:absolute;left:520px;top:858px;transform:rotate(-3deg)}
.note .hand{font-size:46px;color:#F07A7A}
.nums{position:absolute;left:80px;right:80px;top:940px;display:flex;gap:20px}
.nm{flex:1;padding:22px 26px}
.nm b{display:block;font-size:76px;font-weight:800;line-height:1;letter-spacing:-2px}
.nm span{font-size:24px;font-weight:700;color:#8D99AE;letter-spacing:1px}
.nm.z b{color:#F07A7A}
.ejx{position:absolute;left:80px;top:1098px}
.bottom{position:absolute;left:80px;right:80px;top:1136px;font-size:44px;font-weight:800;letter-spacing:-.5px}
""", f"""
<h1>Así termina<br>casi todo post:</h1>
<div class="cms card">
{com("MD","marian.deco","🔥🔥🔥")}
{com("EP","estudio.pilar","Muy bueno!!")}
{com("LF","lucho.fit","👏👏")}
{com("SC","sofi.ceramica","Info?","q")}
</div>
<div class="note"><span class="hand">↑ esta quería comprar</span></div>
<div class="nums"><div class="nm card"><b>4</b><span>COMENTARIOS</span></div><div class="nm card z"><b>0</b><span>MENSAJES</span></div><div class="nm card z"><b>0</b><span>LLAMADAS</span></div></div>
<div class="ejx ej">ejemplo · cuentas inventadas</div>
<div class="bottom">Aplausos. <span class="x">Y nadie te escribió.</span></div>
""")

# 03 · giro: la puerta (ilustración en SVG)
L[3] = pagina(3, """
h1{font-size:96px;line-height:1.0}
.door{position:absolute;left:0;top:455px;width:1080px;height:470px}
.lead{position:absolute;left:80px;right:80px;top:955px;font-size:36px}
.track{top:1100px}
""", f"""
<h1>El comentario<br>no es la meta.<br><span class="g">Es la puerta.</span></h1>
<svg class="door" viewBox="0 0 1080 470">
 <defs>
  <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#38E0A0" stop-opacity=".55"/><stop offset="1" stop-color="#38E0A0" stop-opacity="0"/></linearGradient>
  <linearGradient id="in" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8DF5CD"/><stop offset="1" stop-color="#38E0A0"/></linearGradient>
  <radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#38E0A0" stop-opacity=".30"/><stop offset="1" stop-color="#38E0A0" stop-opacity="0"/></radialGradient>
 </defs>
 <ellipse cx="560" cy="200" rx="430" ry="250" fill="url(#halo)"/>
 <line x1="80" y1="372" x2="1000" y2="372" stroke="#22314C" stroke-width="3"/>
 <rect x="432" y="28" width="216" height="344" rx="6" fill="#0B1424" stroke="#2A3A57" stroke-width="5"/>
 <rect x="446" y="42" width="188" height="330" fill="url(#in)"/>
 <path d="M446 372 L634 372 L900 470 L300 470 Z" fill="url(#beam)"/>
 <path d="M446 42 L560 20 L560 398 L446 372 Z" fill="#16233A" stroke="#2A3A57" stroke-width="4" stroke-linejoin="round"/>
 <circle cx="540" cy="212" r="8" fill="#38E0A0"/>
 <g transform="translate(180,180)"><rect x="0" y="0" width="170" height="74" rx="24" fill="#111B2D" stroke="#22314C" stroke-width="3"/><path d="M118 72 l22 26 l2 -27z" fill="#111B2D" stroke="#22314C" stroke-width="3" stroke-linejoin="round"/><rect x="100" y="66" width="46" height="8" fill="#111B2D"/><circle cx="50" cy="37" r="8" fill="#38E0A0"/><circle cx="85" cy="37" r="8" fill="#38E0A0" opacity=".65"/><circle cx="120" cy="37" r="8" fill="#38E0A0" opacity=".35"/></g>
 <path d="M362 252 C 392 268, 408 262, 424 250" fill="none" stroke="#38E0A0" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 12"/>
</svg>
<div class="lead">Del otro lado hay una persona con un problema. <b>Así la hacemos pasar, en 4 pasos:</b></div>
{track(1).replace('nd now','nd on').replace('class="nd "','class="nd on"').replace('width:0px','width:800px')}
""")

# 04 · paso 1
L[4] = pagina(4, """
h1{font-size:92px;top:215px}
.step{position:absolute;left:80px;top:150px}
.lead{position:absolute;left:80px;right:80px;top:440px}
.no,.si{position:absolute;left:80px;right:80px;padding:26px 36px}
.no{top:545px}.si{top:740px;border-color:#38E0A0}
.lb{font-size:20px;font-weight:800;letter-spacing:4px;margin-bottom:10px}
.no .lb{color:#F07A7A}.si .lb{color:#38E0A0}
.no .t{font-size:36px;font-weight:700;color:#8D99AE}
.no .t s{text-decoration-color:#F07A7A;text-decoration-thickness:4px}
.no .t em{font-style:normal;font-family:Caveat;color:#F07A7A;font-size:44px;margin-left:18px}
.si .t{font-size:40px;font-weight:800;line-height:1.25}
.si .t b{background:#38E0A0;color:#070D1A;border-radius:10px;padding:0 12px}
.si .o{font-size:25px;color:#AEB8C8;font-weight:500;margin-top:14px;line-height:1.45}
.si .o b{color:#fff}
.note{position:absolute;right:80px;top:1036px;transform:rotate(-2deg)}
.note .hand{font-size:44px}
.track{top:1150px}
""", f"""
<span class="step">PASO 01 · EL COMENTARIO</span>
<h1>Una palabra.<br><span class="g">Una promesa.</span></h1>
<div class="lead">Nadie comenta porque sí. Comenta si sabe <b>qué se lleva.</b></div>
<div class="no card"><div class="lb">ASÍ NO</div><div class="t"><s>Comentá INFO y te cuento más</s><em>¿info de qué?</em></div></div>
<div class="si card"><div class="lb">ASÍ SÍ</div><div class="t">Comentá <b>MENÚ</b> y te mando el menú de la semana con la lista de compras.</div><div class="o">Otros: <b>RUTINA</b> → la rutina de 20 minutos · <b>PLANILLA</b> → la planilla de gastos</div></div>
<div class="ej" style="position:absolute;left:80px;top:1050px">ejemplos</div>
<div class="note"><span class="hand">si no podés nombrarlo, todavía no lo tenés</span></div>
{track(1)}
""")

# 05 · paso 2 animado: el comentario se vuelve mensaje
L[5] = pagina(5, """
h1{font-size:86px;top:215px}
.step{position:absolute;left:80px;top:150px}
.lead{position:absolute;left:80px;right:80px;top:432px;font-size:32px}
.cmt{position:absolute;left:80px;width:560px;top:545px;padding:18px 26px;display:flex;gap:18px;align-items:center;font-size:30px;font-weight:500}
.cmt b{font-weight:800}.cmt .kw{color:#38E0A0;font-weight:800}
.cmt .tm{font-size:20px;color:#5E6B82;font-weight:700}
.clock{position:absolute;right:80px;top:545px;width:330px;height:104px;border-radius:30px;border:2px solid #22314C;background:#111B2D;display:flex;align-items:center;justify-content:center;gap:16px;font-size:26px;font-weight:700;color:#AEB8C8}
@property --m{syntax:'<integer>';initial-value:0;inherits:false}
.clock b{font-size:50px;font-weight:800;color:#38E0A0;counter-reset:m var(--m);animation:cnt 2.4s steps(2,end) 1.2s forwards}
.clock b:before{content:counter(m)}
@keyframes cnt{to{--m:2}}
.wire{position:absolute;left:150px;top:649px;width:4px;height:50px;background:#22314C}
.wire i{position:absolute;left:-9px;width:22px;height:22px;border-radius:50%;background:#38E0A0;box-shadow:0 0 22px #38E0A0;animation:dr 1.1s ease-in 1.2s 2 both}
@keyframes dr{0%{top:-11px;opacity:0}20%{opacity:1}80%{opacity:1}100%{top:39px;opacity:0}}
.dm{position:absolute;left:80px;right:80px;top:699px;height:410px;padding:0;overflow:hidden}
.dm .hd{display:flex;align-items:center;gap:16px;padding:16px 28px;border-bottom:2px solid #22314C;font-size:26px;font-weight:800}
.dm .hd span{margin-left:auto;font-size:18px;font-weight:500;color:#5E6B82}
.bb{position:absolute;font-size:28px;font-weight:500;line-height:1.3;padding:14px 22px;border-radius:24px;opacity:0;animation:pop .35s cubic-bezier(.2,1.3,.4,1) forwards}
.me{right:28px;background:#38E0A0;color:#070D1A;font-weight:700;border-bottom-right-radius:6px;transform-origin:100% 100%}
.her{left:28px;background:#1E2B44;color:#fff;border-bottom-left-radius:6px;transform-origin:0 100%}
.b1{top:92px;animation-delay:3.4s}
.b2{top:160px;animation-delay:4.3s;display:flex;align-items:center;gap:14px;background:#0B1424;color:#fff;border:2px solid #38E0A0}
.b2 svg{width:34px;height:34px}.b2 small{display:block;font-size:19px;color:#8D99AE;font-weight:500}
.b3{top:262px;animation-delay:5.6s}
.b4{top:332px;animation-delay:6.7s}
.bot{position:absolute;left:80px;right:80px;top:1122px;font-size:0}
.track{top:1150px}
.tip{position:absolute;left:80px;right:80px;top:1108px;font-size:23px;color:#8D99AE;font-weight:500;display:none}
""", f"""
<span class="step">PASO 02 · EL MENSAJE</span>
<h1>Contestá <span class="g">en minutos.</span><br>No mañana.</h1>
<div class="lead">El que comentó tiene ganas <b>ahora</b>. Pocos comentarios: a mano. Muchos: una app como ManyChat lo manda sola.</div>
<div class="cmt card"><div class="avt" style="width:60px;height:60px;font-size:22px">CP</div><div><b>caro.pasteleria</b> <span class="kw">MENÚ</span><div class="tm">recién</div></div></div>
<div class="clock"><span>respondido en</span><b></b><span>min</span></div>
<div class="wire"><i></i></div>
<div class="dm card">
 <div class="hd"><div class="avt" style="width:48px;height:48px;font-size:18px">CP</div>caro.pasteleria<span>mensaje privado · ejemplo</span></div>
 <div class="bb me b1">¡Hola Caro! Acá va el menú 👇</div>
 <div class="bb me b2"><svg viewBox="0 0 24 24" fill="none" stroke="#38E0A0" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9.5 12h6M9.5 16h6"/></svg><div>Menú de la semana<small>tusitio.com/menu · abrir</small></div></div>
 <div class="bb her b3">Graciaas, justo lo que necesitaba 🙌</div>
 <div class="bb me b4">Cualquier duda, escribime por acá.</div>
</div>
{track(2)}
""")

# 06 · paso 3
L[6] = pagina(6, """
h1{font-size:86px;top:215px}
.step{position:absolute;left:80px;top:150px}
.lead{position:absolute;left:80px;right:80px;top:432px;font-size:32px}
.ph{position:absolute;left:80px;top:540px;width:380px;height:560px;border-radius:44px;border:5px solid #2A3A57;background:#0B1424;padding:30px 26px;overflow:hidden}
.ph:before{content:"";position:absolute;left:50%;top:12px;width:90px;height:8px;border-radius:4px;background:#2A3A57;transform:translateX(-50%)}
.ph .tg{display:inline-block;margin-top:14px;font-size:13px;font-weight:800;letter-spacing:2px;background:#38E0A0;color:#070D1A;border-radius:20px;padding:4px 10px}
.ph .tt{white-space:nowrap;font-size:31px;font-weight:800;line-height:1.05;letter-spacing:-.5px;margin:16px 0 22px}
.ph .rw{display:flex;gap:14px;align-items:center;background:#111B2D;border:1.5px solid #22314C;border-radius:16px;padding:17px 16px;margin-bottom:14px;font-size:21px;font-weight:700}
.ph .rw i{flex:none;width:30px;height:30px;border-radius:50%;background:#38E0A0;color:#070D1A;font-style:normal;font-weight:800;font-size:16px;display:flex;align-items:center;justify-content:center}
.ph .bt{margin-top:24px;background:#38E0A0;color:#070D1A;font-weight:800;font-size:21px;text-align:center;border-radius:30px;padding:14px;box-shadow:0 0 40px rgba(56,224,160,.35)}
.ph .e{position:absolute;left:0;right:0;bottom:12px;text-align:center}
.how{position:absolute;left:500px;right:80px;top:540px}
.how .hh{font-size:22px;font-weight:800;letter-spacing:3px;color:#38E0A0;margin-bottom:8px}
.it{display:flex;gap:20px;padding:20px 0;border-top:1px solid #1E2B44;font-size:29px;font-weight:700;line-height:1.25}
.it:nth-child(2){border-top:0}
.it i{flex:none;width:50px;height:50px;border-radius:50%;border:3px solid #38E0A0;color:#38E0A0;font-style:normal;font-weight:800;font-size:24px;display:flex;align-items:center;justify-content:center}
.it span{display:block;font-size:22px;color:#AEB8C8;font-weight:500;margin-top:5px;line-height:1.35}
.note{position:absolute;left:500px;top:1040px;transform:rotate(-2deg)}
.note .hand{font-size:42px}
""", f"""
<span class="step">PASO 03 · EL RECURSO</span>
<h1>Que resuelva<br><span class="g">una sola cosa.</span></h1>
<div class="lead">No un PDF de 40 páginas. <b>Una página que se usa hoy.</b></div>
<div class="ph">
 <span class="tg">GRATIS</span>
 <div class="tt">Menú de la semana</div>
 <div class="rw"><i>1</i>Las 7 cenas</div>
 <div class="rw"><i>2</i>La lista de compras</div>
 <div class="rw"><i>3</i>Qué dejar listo antes</div>
 <div class="bt">Agendar una consulta →</div>
 <div class="e ej">ejemplo</div>
</div>
<div class="how">
 <div class="hh">ASÍ LO ARMAMOS CON IA</div>
 <div class="it"><i>1</i><div>Le pasamos las notas a Claude<span>Tal como salen, desordenadas.</span></div></div>
 <div class="it"><i>2</i><div>Le pedimos una página corta<span>Problema, pasos, ejemplo y un botón.</span></div></div>
 <div class="it"><i>3</i><div>La leemos y la corregimos<span>La IA arma. Lo que sabés, lo ponés vos.</span></div></div>
</div>
<div class="note"><span class="hand">el prompt va en el mapa →</span></div>
{track(3)}
""")

# 07 · paso 4 animado: el botón al final del recurso llena la agenda
dias = ["LUN","MAR","MIÉ","JUE","VIE"]
cal = "".join(f'<div class="d"><b>{d}</b><i></i><i class="{"hit" if d=="JUE" else ""}">{"<u>10:00 · Caro</u>" if d=="JUE" else ""}</i><i></i></div>' for d in dias)
L[7] = pagina(7, """
h1{font-size:86px;top:215px}
.step{position:absolute;left:80px;top:150px}
.lead{position:absolute;left:80px;right:80px;top:432px;font-size:32px}
.pg{position:absolute;left:80px;width:420px;top:540px;height:560px;padding:0;overflow:hidden}
.pg .bar{position:absolute;left:0;right:0;top:0;height:54px;background:#16233A;border-bottom:2px solid #22314C;z-index:2;display:flex;align-items:center;padding:0 22px;font-size:19px;color:#8D99AE;font-weight:700;border-radius:28px 28px 0 0}
.pg .sc{position:absolute;left:28px;right:28px;top:78px;animation:scroll 2.4s cubic-bezier(.5,0,.3,1) 0.8s forwards}
@keyframes scroll{to{transform:translateY(-362px)}}
.pg .tt{font-size:34px;font-weight:800;line-height:1.08;margin-bottom:18px}
.pg .ln{height:14px;border-radius:7px;background:#22314C;margin-bottom:14px}
.pg .bx{height:96px;border-radius:16px;background:#16233A;border:1.5px solid #22314C;margin:20px 0}
.pg .q{font-family:Caveat;font-weight:700;color:#38E0A0;font-size:36px;margin:26px 0 8px}
.pg .bt{background:#38E0A0;color:#070D1A;font-weight:800;font-size:26px;text-align:center;border-radius:40px;padding:20px;animation:press .5s ease-in-out 4.0s}
@keyframes press{50%{transform:scale(.93);box-shadow:0 0 70px rgba(56,224,160,.7)}}
.tap{position:absolute;left:250px;top:446px;width:64px;height:64px;border-radius:50%;border:5px solid #fff;opacity:0;z-index:3;animation:tap .9s ease-out 3.75s forwards}
@keyframes tap{0%{opacity:0;transform:scale(1.6)}30%{opacity:1;transform:scale(.8)}60%{opacity:.9;transform:scale(1)}100%{opacity:0;transform:scale(1.7)}}
.arr{position:absolute;left:500px;top:780px;width:60px;height:4px;background:#22314C}
.arr b{position:absolute;inset:0;background:#38E0A0;transform:scaleX(0);transform-origin:0 50%;animation:gx .5s ease-out 4.5s forwards}
@keyframes gx{to{transform:scaleX(1)}}
.cal{position:absolute;left:560px;right:80px;top:540px;height:560px;padding:24px 22px;animation:lit .4s ease-out 5.0s forwards}
@keyframes lit{to{border-color:#38E0A0;box-shadow:0 0 60px rgba(56,224,160,.2)}}
.cal .hh{font-size:21px;font-weight:800;letter-spacing:3px;color:#8D99AE;margin-bottom:16px}
.cal .g{display:flex;flex-direction:column;gap:12px}
.d{display:grid;grid-template-columns:64px 1fr 1.9fr 1fr;gap:8px;align-items:center}
.d b{font-size:19px;font-weight:800;color:#8D99AE;letter-spacing:1px}
.d i{height:66px;border-radius:12px;background:#16233A;border:1.5px solid #22314C;position:relative;overflow:hidden}
.d i.hit:before{content:"";position:absolute;inset:0;background:#38E0A0;transform:scaleX(0);transform-origin:0 50%;animation:gx .5s ease-out 5.2s forwards}
.d u{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-decoration:none;font-style:normal;font-size:21px;font-weight:800;color:#070D1A;opacity:0;animation:show .3s linear 5.6s forwards;white-space:nowrap}
.cal .okl{margin-top:20px;font-size:26px;font-weight:800;color:#38E0A0;opacity:0;animation:fade .4s ease-out 6.1s forwards}
.cal .e{position:absolute;right:22px;top:26px}
""", f"""
<span class="step">PASO 04 · LA AGENDA</span>
<h1>La llamada se<br>ofrece <span class="g">al final.</span></h1>
<div class="lead">No en el primer mensaje. <b>Después de ayudar.</b></div>
<div class="pg card">
 <div class="bar">tusitio.com/menu</div>
 <div class="sc">
  <div class="tt">Menú de la semana</div>
  <div class="ln"></div><div class="ln" style="width:82%"></div><div class="ln" style="width:64%"></div>
  <div class="bx"></div>
  <div class="ln"></div><div class="ln" style="width:74%"></div>
  <div class="bx"></div>
  <div class="ln" style="width:88%"></div><div class="ln" style="width:58%"></div>
  <div class="bx"></div>
  <div class="ln"></div><div class="ln" style="width:70%"></div>
  <div class="q">¿lo armamos para vos?</div>
  <div class="bt">Agendar una llamada →</div>
 </div>
 <div class="tap"></div>
</div>
<div class="arr"><b></b></div>
<div class="cal card">
 <div class="hh">TU AGENDA</div><div class="e ej">ejemplo</div>
 <div class="g">{cal}</div>
 <div class="okl">✓ Llamada agendada</div>
</div>
{track(4)}
""")

# 08 · frase
L[8] = pagina(8, """
body{background:radial-gradient(70% 45% at 50% 62%,#12354A 0%,#070D1A 75%)}
h1{font-size:112px;line-height:1.0;top:330px;letter-spacing:-3px}
.lead{position:absolute;left:80px;right:80px;top:800px;font-size:38px}
.track{top:1060px}
""", f"""
<h1>No juntamos<br>comentarios.<br><span class="g">Abrimos<br>conversaciones.</span></h1>
<div class="lead">Un comentario suelto es un numerito.<br><b>Con los 4 pasos, es alguien con quien hablar.</b></div>
{track(4).replace('nd now','nd on')}
""")

# 09 · pedido
L[9] = pagina(9, """
h1{font-size:110px;top:150px}
.btn{position:absolute;left:80px;top:290px;display:inline-flex;align-items:center;background:#38E0A0;color:#070D1A;border-radius:120px;padding:26px 62px;font-size:104px;font-weight:800;letter-spacing:-1px;box-shadow:0 0 90px rgba(56,224,160,.35)}
.note{position:absolute;left:640px;top:318px;transform:rotate(-6deg)}
.note .hand{font-size:50px}
.lead{position:absolute;left:80px;right:80px;top:505px;font-size:40px;color:#fff;font-weight:700}
.box{position:absolute;left:80px;right:80px;top:590px;padding:14px 40px}
.li{display:flex;gap:26px;align-items:center;padding:24px 0;border-top:1px solid #1E2B44;font-size:35px;font-weight:700}
.li:first-child{border-top:0}
.li span{display:block;font-size:25px;color:#AEB8C8;font-weight:500;margin-top:4px}
.ck{flex:none;width:50px;height:50px;border-radius:50%;background:#38E0A0;display:flex;align-items:center;justify-content:center}
.ck svg{width:28px;height:28px}
.small{position:absolute;left:80px;right:80px;top:1085px;font-size:34px;color:#AEB8C8;line-height:1.35;font-weight:500}
.small b{color:#fff}
""", f"""
<h1>Comentá</h1>
<div class="btn">EMBUDO</div>
<div class="note"><span class="hand">← y te llega<br>por mensaje</span></div>
<div class="lead">y te mando el mapa completo:</div>
<div class="box card">
 <div class="li"><div class="ck">{CHECK}</div><div>Los 4 pasos, uno por uno<span>Qué va en cada uno y qué error evitar.</span></div></div>
 <div class="li"><div class="ck">{CHECK}</div><div>Los mensajes para copiar<span>La respuesta, el privado y el seguimiento.</span></div></div>
 <div class="li"><div class="ck">{CHECK}</div><div>El prompt para armar tu recurso<span>Le pasás tus notas a la IA y sale la página.</span></div></div>
</div>
<div class="small">Sí: este carrusel es el embudo.<br><b>Comentá y miralo funcionar.</b></div>""", pie="GUARDALO ↓")

for n, h in L.items():
    open(os.path.join(AQUI, f"lamina-{n:02d}.html"), "w").write(h)
print("ok", sorted(L))

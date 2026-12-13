#!/usr/bin/env python3
"""Genera la landing de Capturia (capturia.es) en los 7 idiomas.

Uso:  python3 build/generar.py
Escribe en ../docs/: index.html (español), en/, fr/, it/, pt/, de/, ar/ y sitemap.xml.
Para cambiar textos, edita build/textos.py y vuelve a ejecutarlo.
"""
from pathlib import Path
from textos import TEXTOS

# ---------------- Configuración ----------------
DOMINIO = "https://capturia.es"
PLAY_URL = "https://play.google.com/store/apps/details?id=com.capturia.app"
# Cuando la app esté publicada en App Store, pega aquí su enlace
# (p. ej. "https://apps.apple.com/es/app/capturia/id1234567890").
# Mientras esté vacío, el botón sale como "Próximamente".
APPSTORE_URL = "https://apps.apple.com/app/id6823500695"  # publicada en App Store (1.0, 25/11/2026)
# Cuando la app esté publicada en Google Play, pon esto a True.
# Mientras sea False, el botón de Google Play sale como "Próximamente".
PLAY_PUBLICADA = True  # en producción en Google Play desde finales de 10/2026
# Textos legales y manual (repo Capturia-Legal) con dominio propio desde el 20/11/2026.
LEGAL = "https://legal.capturia.es/"
EMAIL = "soporte@capturia.es"
PRECIOS = {"plus_mes": "1,49 €", "plus_anio": "11,99 €", "premium_mes": "1,99 €", "premium_anio": "15,99 €"}
IDIOMAS = ["es", "en", "fr", "it", "pt", "de", "ar"]
# ------------------------------------------------

RAIZ = Path(__file__).resolve().parent.parent / "docs"

# Versión del CSS en el enlace (?v=...): cambia sola cada vez que cambia estilo.css, así el
# navegador no se queda con la versión antigua guardada en caché (GitHub Pages la guarda 10 min).
import hashlib
# Saltos de línea normalizados (11/11/2026): así la versión es la misma en Windows (CRLF) y en
# cualquier otro equipo (LF), y solo cambia si cambia de verdad el CSS.
VERSION_CSS = hashlib.md5((RAIZ / "assets" / "estilo.css").read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:8]


def url_idioma(l):
    return "/" if l == "es" else f"/{l}/"


def legal(l, seccion):
    sub = "" if l == "es" else f"{l}/"
    if seccion == "privacidad":
        return f"{LEGAL}{sub}"
    if seccion == "manual":
        return f"{LEGAL}manual/{l}.html"
    return f"{LEGAL}{seccion}/{sub}"


ICONO_PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 2.8v18.4c0 .5.5.8 1 .6l15.6-9.2c.4-.3.4-.9 0-1.2L5 2.2c-.5-.2-1 .1-1 .6z"/></svg>'
ICONO_MOVIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M7 1h10a2 2 0 0 1 2 2v18a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V3a2 2 0 0 1 2-2zm0 3v15h10V4H7zm5 16.2a1 1 0 1 0 0 2 1 1 0 0 0 0-2z"/></svg>'


def botones(t):
    if PLAY_PUBLICADA:
        play = (f'<a class="tienda" href="{PLAY_URL}" rel="noopener">{ICONO_PLAY}'
                f'<span><small>{t["btn_play_small"]}</small>Google Play</span></a>')
    else:
        play = (f'<span class="tienda pronto" aria-disabled="true">{ICONO_PLAY}'
                f'<span><small>{t["btn_play_soon"]}</small>Google Play</span></span>')
    if APPSTORE_URL:
        ios = (f'<a class="tienda" href="{APPSTORE_URL}" rel="noopener">{ICONO_MOVIL}'
               f'<span><small>{t["btn_ios_small"]}</small>App Store</span></a>')
    else:
        ios = (f'<span class="tienda pronto" aria-disabled="true">{ICONO_MOVIL}'
               f'<span><small>{t["btn_ios_soon"]}</small>App Store</span></span>')
    return f'<div class="tiendas">{play}{ios}</div>'


def plan(nombre, precio_html, items, destacado=False, etiqueta=""):
    lis = "".join(f"<li>{i}</li>" for i in items)
    cls = "plan destacado" if destacado else "plan"
    eti = f'<span class="etiqueta">{etiqueta}</span>' if etiqueta else ""
    return f'<article class="{cls}">{eti}<h3>{nombre}</h3><p class="precio">{precio_html}</p><ul>{lis}</ul></article>'


# 21/11/2026: galería por idioma. Los textos de cada imagen están en textos.py ("galeria").
# Imágenes: español en docs/assets/galeria/01.webp, 02.webp…; resto de idiomas en
# docs/assets/galeria/<idioma>/01.webp, 02.webp… Si un idioma no tiene imágenes, no sale la galería.
def hero_img(l):
    """Captura del móvil de la portada: la del idioma si existe (assets/captura-app-<idioma>.webp)."""
    if l != "es" and (RAIZ / "assets" / f"captura-app-{l}.webp").exists():
        return f"/assets/captura-app-{l}.webp"
    return "/assets/captura-app.webp"


def galeria_rutas(l, n):
    """Rutas de las imágenes que existen de verdad (seguidas desde 01) para ese idioma."""
    sub = "" if l == "es" else f"{l}/"
    rutas = []
    for i in range(1, n + 1):
        if not (RAIZ / "assets" / "galeria" / sub / f"{i:02d}.webp").exists():
            break
        rutas.append(f"/assets/galeria/{sub}{i:02d}.webp")
    return rutas


PECES = {
    "es": ("Lubina", "Calamar", "Dorada"), "en": ("Sea bass", "Squid", "Gilthead bream"),
    "fr": ("Bar", "Calmar", "Dorade royale"), "it": ("Spigola", "Calamaro", "Orata"),
    "pt": ("Robalo", "Lula", "Dourada"), "de": ("Wolfsbarsch", "Kalmar", "Dorade"),
    "ar": ("قاروص", "حبّار", "دنيس"),
}


def pagina(l):
    t = TEXTOS[l]
    p1, p2, p3 = PECES[l]
    galeria = ""
    rutas = galeria_rutas(l, len(t["galeria"]))
    if rutas:
        figs = "".join(
            f'<img src="{r}" alt="{a}" width="440" height="956" loading="lazy">'
            for r, a in zip(rutas, t["galeria"]))
        puntos = "".join(
            f'<button type="button" aria-label="{t["galeria_img"].format(i=i, n=len(rutas))}"></button>'
            for i in range(1, len(rutas) + 1))
        galeria = f'''  <section class="galeria" aria-label="{t["galeria_h2"]}">
    <h2>{t["galeria_h2"]}</h2>
    <div class="carrusel-marco">
      <button class="flecha anterior" type="button" aria-label="{t["galeria_ant"]}">‹</button>
      <div class="carrusel" id="carrusel">{figs}</div>
      <button class="flecha siguiente" type="button" aria-label="{t["galeria_sig"]}">›</button>
    </div>
    <div class="puntos" id="puntos">{puntos}</div>
  </section>
'''
    rtl = l == "ar"
    alt = "\n".join(
        f'<link rel="alternate" hreflang="{x}" href="{DOMINIO}{url_idioma(x)}">' for x in IDIOMAS
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{DOMINIO}/">'
    selector = "".join(
        f'<option value="{url_idioma(x)}" data-l="{x}"{" selected" if x == l else ""}>{TEXTOS[x]["nombre"]}</option>'
        for x in IDIOMAS
    )
    feats = "".join(
        f'<article class="func"><span class="ico" aria-hidden="true">{e}</span><h3>{h}</h3><p>{p}</p></article>'
        for e, h, p in t["features"]
    )
    # Sección "Plus y Premium" (20/11/2026), traducida a los 7 idiomas el 21/11/2026.
    extra = ""
    if t.get("extra_features"):
        tarjetas = "".join(
            f'<article class="func"><span class="ico" aria-hidden="true">{e}</span>'
            f'<span class="plan-eti {pl.lower()}">{pl}</span><h3>{h}</h3><p>{p}</p></article>'
            for e, h, p, pl in t["extra_features"]
        )
        extra = f'''  <section id="plus-premium" class="seccion plus-premium">
    <h2>{t["extra_h2"]}</h2>
    <p class="sub">{t["extra_p"]}</p>
    <div class="rejilla">{tarjetas}</div>
  </section>
'''
    faqs = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    mes, anio, o = t["mes"], t["anio"], t["o"]
    planes = (
        plan("Free", f'<strong>{t["gratis"]}</strong>', t["plan_free"])
        + plan("Plus", f'<strong>{PRECIOS["plus_mes"]}</strong>{mes}<br><span>{o} {PRECIOS["plus_anio"]}{anio}</span>', t["plan_plus"])
        + plan("Premium", f'<strong>{PRECIOS["premium_mes"]}</strong>{mes}<br><span>{o} {PRECIOS["premium_anio"]}{anio}</span>',
               t["plan_premium"], destacado=True, etiqueta=t["popular"])
    )
    # En la página en español (raíz) se redirige una sola vez al idioma del navegador,
    # salvo que el visitante ya haya elegido idioma con el selector.
    redir = ""
    if l == "es":
        redir = """<script>
(function(){try{
  if(localStorage.getItem('capturia-idioma'))return;
  var d=['en','fr','it','pt','de','ar'],n=(navigator.language||'es').slice(0,2).toLowerCase();
  if(d.indexOf(n)>-1)location.replace('/'+n+'/');
}catch(e){}})();
</script>"""

    return f"""<!DOCTYPE html>
<html lang="{l}"{' dir="rtl"' if rtl else ''}>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{t["title"]}</title>
<meta name="description" content="{t["description"]}">
<link rel="canonical" href="{DOMINIO}{url_idioma(l)}">
{alt}
<meta property="og:type" content="website">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["description"]}">
<meta property="og:url" content="{DOMINIO}{url_idioma(l)}">
<meta property="og:image" content="{DOMINIO}/assets/og.png">
<meta name="theme-color" content="#3d2b12">
<link rel="icon" href="/assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<link rel="stylesheet" href="/assets/estilo.css?v={VERSION_CSS}">
{redir}
</head>
<body>

<header class="barra">
  <a class="marca" href="{url_idioma(l)}">
    <img src="/assets/logo.png" alt="" width="36" height="36" onerror="this.replaceWith(Object.assign(document.createElement('span'),{{className:'logo-emoji',textContent:'🎣'}}))">
    <span>Capturia</span>
  </a>
  <nav class="menu">
    <a href="#funciones">{t["nav_func"]}</a>
    <a href="#planes">{t["nav_planes"]}</a>
    <a href="#preguntas">{t["nav_faq"]}</a>
  </nav>
  <label class="idioma"><span class="oculto">{t["idioma"]}</span>
    <select id="idioma" aria-label="{t["idioma"]}">{selector}</select>
  </label>
</header>

<section class="hero">
  <div class="hero-in">
    <div class="hero-txt">
      <p class="tag">{t["hero_tag"]}</p>
      <h1>{t["hero_h1"]}</h1>
      <p class="lead">{t["hero_p"]}</p>
      {botones(t)}
      <p class="nota-hero">{t["hero_note"]}</p>
    </div>
    <div class="hero-movil" aria-hidden="true">
      <div class="movil">
        <img src="{hero_img(l)}" alt="" onerror="this.remove()">
        <div class="movil-relleno">
          <div class="mv-cab">🎣 Capturia</div>
          <div class="mv-card"><b>🐟 {p1}</b><span>2,350 kg · 58 cm</span><em>🌤 18° · 🌊 1,2 m · 9 s</em></div>
          <div class="mv-card"><b>🦑 {p2}</b><span>0,640 kg</span><em>🌙 · 🌊 0,8 m · 7 s</em></div>
          <div class="mv-card"><b>🐟 {p3}</b><span>1,120 kg · 41 cm</span><em>⛅ 16° · 🌊 1,5 m · 11 s</em></div>
          <div class="mv-nav"><i></i><i></i><i></i><i></i><i></i></div>
        </div>
      </div>
    </div>
  </div>
  <svg class="ola" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true"><path d="M0 40c120 30 240 45 360 30S600 10 720 20s240 50 360 50 240-30 360-40v60H0z"/></svg>
</section>

<main>
  <section id="funciones" class="seccion">
    <h2>{t["func_h2"]}</h2>
    <p class="sub">{t["func_p"]}</p>
    <div class="rejilla">{feats}</div>
  </section>

{extra}{galeria}
  <section class="privacidad">
    <div class="priv-in">
      <span class="ico-grande" aria-hidden="true">🔒</span>
      <div><h2>{t["priv_h2"]}</h2><p>{t["priv_p"]}</p></div>
    </div>
  </section>

  <section id="planes" class="seccion">
    <h2>{t["planes_h2"]}</h2>
    <p class="sub">{t["planes_p"]}</p>
    <div class="planes">{planes}</div>
    <p class="nota-planes">{t["planes_nota"]}</p>
  </section>

  <section id="preguntas" class="seccion estrecha">
    <h2>{t["faq_h2"]}</h2>
    <div class="faq">{faqs}</div>
  </section>

  <section class="cta">
    <h2>{t["cta_h2"]}</h2>
    <p>{t["cta_p"]}</p>
    {botones(t)}
  </section>
</main>

<footer>
  <nav class="legal">
    <a href="{legal(l, 'privacidad')}">{t["f_priv"]}</a>
    <a href="{legal(l, 'terminos')}">{t["f_term"]}</a>
    <a href="{legal(l, 'condiciones')}">{t["f_cond"]}</a>
    <a href="{legal(l, 'eliminar-cuenta')}">{t["f_borrar"]}</a>
    <a href="{legal(l, 'manual')}">{t["f_manual"]}</a>
    <a href="mailto:{EMAIL}">{t["f_contacto"]}</a>
  </nav>
  <p>{t["f_hecho"]}</p>
  <p class="copy">© 2026 Capturia</p>
</footer>

<script>
document.getElementById('idioma').addEventListener('change', function(e){{
  var o=e.target.selectedOptions[0];
  try{{localStorage.setItem('capturia-idioma', o.dataset.l);}}catch(err){{}}
  location.href=e.target.value;
}});
// Galería: puntos y flechas (solo si ese idioma tiene imágenes)
(function(){{
  var c=document.getElementById('carrusel'), p=document.getElementById('puntos');
  if(!c||!p)return;
  var imgs=[].slice.call(c.querySelectorAll('img')), dots=[].slice.call(p.children);
  function ir(i){{ i=Math.max(0,Math.min(imgs.length-1,i)); c.scrollTo({{left: imgs[i].offsetLeft-(c.clientWidth-imgs[i].clientWidth)/2, behavior:'smooth'}}); }}
  function actual(){{
    if(c.scrollLeft<=2)return 0;
    if(c.scrollLeft+c.clientWidth>=c.scrollWidth-2)return imgs.length-1;
    var centro=c.scrollLeft+c.clientWidth/2, mejor=0, d=1e9;
    imgs.forEach(function(im,i){{ var x=Math.abs(im.offsetLeft+im.clientWidth/2-centro); if(x<d){{d=x;mejor=i;}} }});
    return mejor;
  }}
  function pintar(){{
    var a=actual(); dots.forEach(function(b,i){{ b.classList.toggle('activo', i===a); b.setAttribute('aria-current', i===a?'true':'false'); }});
    document.querySelector('.flecha.anterior').disabled = c.scrollLeft<=2;
    document.querySelector('.flecha.siguiente').disabled = c.scrollLeft+c.clientWidth>=c.scrollWidth-2;
  }}
  dots.forEach(function(b,i){{ b.addEventListener('click', function(){{ ir(i); }}); }});
  document.querySelector('.flecha.anterior').addEventListener('click', function(){{ c.scrollBy({{left: -c.clientWidth*0.8, behavior:'smooth'}}); }});
  document.querySelector('.flecha.siguiente').addEventListener('click', function(){{ c.scrollBy({{left: c.clientWidth*0.8, behavior:'smooth'}}); }});
  var t; c.addEventListener('scroll', function(){{ clearTimeout(t); t=setTimeout(pintar,60); }}, {{passive:true}});
  window.addEventListener('resize', pintar); pintar();
}})();
</script>
</body>
</html>
"""


# ---------------- Página del QR de los clubes (13/12/2026) ----------------
# capturia.es/club/?c=CÓDIGO: la abre la cámara al escanear el QR de un club. Intenta abrir
# Capturia con capturia://club?c=CÓDIGO (la app manda la solicitud de entrada, que aprueban el
# presidente o la junta) y, si no está instalada, enseña a descargarla. Una sola página para los 7
# idiomas (elige por el idioma del navegador) y sin indexar.
TEXTOS_CLUB = {
    "es": {"titulo": "Únete a un club en Capturia", "h1": "Solicitud para entrar en el club",
           "p": "Abre Capturia para enviar tu solicitud. El presidente o la junta del club la aprobarán.",
           "abrir": "Abrir en Capturia", "codigo": "Código del club",
           "sin_app": "¿Aún no tienes Capturia? Descárgala, crea tu cuenta y vuelve a escanear el QR, o escribe el código en Comunidad › Clubes › Unirme con código.",
           "sin_codigo": "Este enlace no tiene código de club."},
    "en": {"titulo": "Join a club on Capturia", "h1": "Request to join the club",
           "p": "Open Capturia to send your request. The club president or board will approve it.",
           "abrir": "Open in Capturia", "codigo": "Club code",
           "sin_app": "Don't have Capturia yet? Download it, create your account and scan the QR again, or type the code in Community › Clubs › Join with a code.",
           "sin_codigo": "This link has no club code."},
    "fr": {"titulo": "Rejoindre un club sur Capturia", "h1": "Demande pour rejoindre le club",
           "p": "Ouvrez Capturia pour envoyer votre demande. Le président ou le bureau du club l'approuvera.",
           "abrir": "Ouvrir dans Capturia", "codigo": "Code du club",
           "sin_app": "Vous n'avez pas encore Capturia ? Téléchargez-la, créez votre compte et scannez à nouveau le QR, ou saisissez le code dans Communauté › Clubs › Rejoindre avec un code.",
           "sin_codigo": "Ce lien ne contient pas de code de club."},
    "it": {"titulo": "Entra in un club su Capturia", "h1": "Richiesta di ingresso nel club",
           "p": "Apri Capturia per inviare la tua richiesta. Il presidente o il direttivo del club la approveranno.",
           "abrir": "Apri in Capturia", "codigo": "Codice del club",
           "sin_app": "Non hai ancora Capturia? Scaricala, crea il tuo account e scansiona di nuovo il QR, oppure scrivi il codice in Community › Club › Entra con codice.",
           "sin_codigo": "Questo link non contiene un codice di club."},
    "pt": {"titulo": "Entra num clube na Capturia", "h1": "Pedido para entrar no clube",
           "p": "Abre a Capturia para enviar o teu pedido. O presidente ou a direção do clube vão aprová-lo.",
           "abrir": "Abrir na Capturia", "codigo": "Código do clube",
           "sin_app": "Ainda não tens a Capturia? Descarrega-a, cria a tua conta e volta a ler o QR, ou escreve o código em Comunidade › Clubes › Entrar com código.",
           "sin_codigo": "Esta ligação não tem código de clube."},
    "de": {"titulo": "Einem Verein in Capturia beitreten", "h1": "Beitrittsanfrage für den Verein",
           "p": "Öffne Capturia, um deine Anfrage zu senden. Der Vorsitzende oder der Vorstand bestätigt sie.",
           "abrir": "In Capturia öffnen", "codigo": "Vereinscode",
           "sin_app": "Du hast Capturia noch nicht? Lade sie herunter, erstelle dein Konto und scanne den QR erneut, oder gib den Code unter Community › Vereine › Mit Code beitreten ein.",
           "sin_codigo": "Dieser Link enthält keinen Vereinscode."},
    "ar": {"titulo": "انضم إلى نادٍ في Capturia", "h1": "طلب الانضمام إلى النادي",
           "p": "افتح Capturia لإرسال طلبك. سيوافق عليه رئيس النادي أو مجلس إدارته.",
           "abrir": "فتح في Capturia", "codigo": "رمز النادي",
           "sin_app": "ليس لديك Capturia بعد؟ نزّلها وأنشئ حسابك ثم امسح رمز QR مجدداً، أو اكتب الرمز في المجتمع › الأندية › الانضمام برمز.",
           "sin_codigo": "هذا الرابط لا يحتوي على رمز نادٍ."},
}


def pagina_club():
    import json as _json
    textos = _json.dumps(TEXTOS_CLUB, ensure_ascii=False)
    t = TEXTOS_CLUB["es"]
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex">
<title>{t["titulo"]}</title>
<meta name="theme-color" content="#3d2b12">
<link rel="icon" href="/assets/favicon.png" type="image/png">
<link rel="stylesheet" href="/assets/estilo.css?v={VERSION_CSS}">
<style>
  .club-qr {{ max-width: 520px; margin: 0 auto; padding: 32px 20px 48px; text-align: center; }}
  .club-qr img.logo {{ width: 84px; height: 84px; border-radius: 20px; }}
  .club-qr h1 {{ font-size: 1.5rem; margin: 16px 0 8px; }}
  .club-qr .codigo {{ display: inline-block; margin: 14px 0 6px; padding: 10px 18px; border-radius: 12px;
    background: rgba(188,153,99,.18); font-size: 1.5rem; font-weight: 800; letter-spacing: .06em; }}
  .club-qr .abrir {{ display: block; margin: 22px auto 12px; padding: 14px 18px; max-width: 320px; border-radius: 999px;
    background: #3d2b12; color: #fff; font-weight: 700; text-decoration: none; font-size: 1.05rem; }}
  .club-qr .sin-app {{ font-size: .95rem; opacity: .85; margin: 22px 0 14px; }}
  .club-qr .tiendas {{ justify-content: center; }}
</style>
</head>
<body>
<main class="club-qr">
  <img class="logo" src="/assets/logo.png" alt="Capturia">
  <h1 id="h1">{t["h1"]}</h1>
  <p id="p">{t["p"]}</p>
  <div id="con-codigo">
    <small id="lcodigo">{t["codigo"]}</small><br>
    <span class="codigo" id="codigo"></span>
    <a class="abrir" id="abrir" href="#">{t["abrir"]}</a>
  </div>
  <p id="sin-codigo" hidden>{t["sin_codigo"]}</p>
  <p class="sin-app" id="sin-app">{t["sin_app"]}</p>
  {botones(TEXTOS["es"])}
</main>
<script>
(function(){{
  var T={textos};
  var l=(navigator.language||'es').slice(0,2).toLowerCase(); if(!T[l]) l='es';
  var t=T[l]; document.documentElement.lang=l; if(l==='ar') document.documentElement.dir='rtl';
  document.title=t.titulo;
  ['h1','p','sin-app'].forEach(function(id){{ document.getElementById(id).textContent=t[id==='sin-app'?'sin_app':id]; }});
  document.getElementById('lcodigo').textContent=t.codigo;
  document.getElementById('abrir').textContent=t.abrir;
  document.getElementById('sin-codigo').textContent=t.sin_codigo;
  var q=new URLSearchParams(location.search), c=(q.get('c')||'').trim().toUpperCase().replace(/[^A-Z0-9-]/g,'');
  if(!c){{ document.getElementById('con-codigo').hidden=true; document.getElementById('sin-codigo').hidden=false; return; }}
  document.getElementById('codigo').textContent=c;
  var esquema='capturia://club?c='+encodeURIComponent(c);
  var android=/android/i.test(navigator.userAgent);
  // Android: intent con la Play Store de respaldo si Capturia no está instalada.
  var enlace=android
    ? 'intent://club?c='+encodeURIComponent(c)+'#Intent;scheme=capturia;package=com.capturia.app;S.browser_fallback_url='+encodeURIComponent('{PLAY_URL}')+';end'
    : esquema;
  document.getElementById('abrir').href=enlace;
  // Primer intento automático al abrir la página desde la cámara.
  setTimeout(function(){{ location.href=enlace; }}, 300);
}})();
</script>
</body>
</html>
"""


def main():
    for l in IDIOMAS:
        destino = RAIZ / ("index.html" if l == "es" else f"{l}/index.html")
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(pagina(l), encoding="utf-8")
    # 13/12/2026: página del QR de los clubes (sin indexar, no va en el sitemap).
    (RAIZ / "club").mkdir(parents=True, exist_ok=True)
    (RAIZ / "club" / "index.html").write_text(pagina_club(), encoding="utf-8")
    urls = "".join(f"<url><loc>{DOMINIO}{url_idioma(l)}</loc></url>" for l in IDIOMAS)
    (RAIZ / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n',
        encoding="utf-8")
    (RAIZ / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n", encoding="utf-8")
    (RAIZ / "CNAME").write_text("capturia.es\n", encoding="utf-8")
    print("Generadas", len(IDIOMAS), "páginas en", RAIZ)


if __name__ == "__main__":
    main()

"""Genera el catálogo de IPAL: web/productos/index.html y una ficha por pieza.

Para cambiar un texto, una etiqueta o añadir una pieza, edita PRODUCTOS y vuelve a ejecutar:
    python build_productos.py
"""
import html, json, os
from datetime import date
from urllib.parse import quote
from PIL import Image

WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'web')
SITE = 'https://ipalhandmade.es'
IG = 'ipal_handmadejewels'

# Subapartados del catálogo, en el orden en que se ven. Cada pieza elige el suyo con `tipo`.
# Los que no tienen piezas no se publican: aparecen solos al añadir la primera.
CATEGORIAS = [
    dict(slug='pulseras', nombre='Pulseras', titulo='Pulseras hechas a mano',
         texto='Pulseras hechas a mano, pensadas para llevar a diario, solas o combinadas con otras.'),
    dict(slug='collares', nombre='Collares', titulo='Collares hechos a mano',
         texto='Collares, colgantes y gargantillas hechos a mano con materiales como el yute, las conchas, el nácar, la madera o las perlas.'),
    dict(slug='pendientes', nombre='Pendientes', titulo='Pendientes hechos a mano',
         texto='Pendientes hechos a mano con yute natural y flecos de colores. Ligeros y llenos de alegría.'),
    dict(slug='chupeteros', nombre='Chupeteros', titulo='Chupeteros hechos a mano',
         texto='Chupeteros de macramé con cuentas de madera, hechos a mano. Se pueden hacer en varios colores.'),
    dict(slug='bolsos', nombre='Bolsos', titulo='Bolsos hechos a mano',
         texto='Bolsos hechos a mano, uno a uno.'),
]

PRODUCTOS = [
    dict(slug='la-espiral', tipo='collares', nombre='La espiral', titulo='Colgante de yute en espiral',
         fotos=[('yute-espiral-2', 'Colgante de yute en espiral con cordón negro, hecho a mano por IPAL'),
                ('yute-espiral', 'Colgante La espiral de IPAL llevado con camisa blanca')],
         etiquetas=['Yute natural', 'Cordón negro', 'Elaborado a mano'],
         desc='La espiral es uno de los símbolos de IPAL. Presente en nuestra identidad y en esta creación, toma forma entre vueltas de yute natural y un cordón oscuro que recorre su centro. Un diseño de inspiración orgánica que une sencillez, textura y carácter.',
         como='La cuerda de yute natural se enrolla a mano, vuelta a vuelta, hasta formar la espiral. Cada giro se fija con cuidado para que la pieza mantenga su forma, y por el centro se pasa el cordón oscuro que la sostiene. Los remates finales se hacen uno a uno, a mano.'),
    dict(slug='flor-de-mar', tipo='collares', nombre='Flor de mar', titulo='Collar artesanal de conchas cauri',
         fotos=[('conchas', 'Collar Flor de mar de IPAL con conchas cauri sobre fibra natural'),
                ('conchas-2', 'Collar de conchas cauri Flor de mar llevado con vestido de lino')],
         etiquetas=['Concha cauri', 'Fibra natural', 'Detalles artesanales'],
         desc='Las conchas cauri se entrelazan una a una sobre una base de fibra natural, formando una pieza llena de textura y personalidad. Una creación inspirada en la calma del mar, la luz del verano y la belleza de los materiales naturales.',
         como='Sobre una base redonda de fibra natural se colocan y se cosen las conchas cauri una a una, como pétalos, hasta formar la flor. Después se añade el cordón de yute para colgarla y se revisan todos los remates para que la pieza quede firme y ligera.'),
    dict(slug='luna-llena', tipo='collares', nombre='Luna llena', titulo='Colgante de disco de nácar',
         fotos=[('nacar', 'Colgante Luna llena de IPAL: disco de nácar con cordón de cuero')],
         etiquetas=['Nácar', 'Cuero', 'Elaborado a mano'],
         desc='Un disco de nácar que refleja la luz de forma natural, acompañado de un cordón oscuro que realza su sencillez. Una pieza de contrastes suaves, donde la delicadeza del material y la fuerza de su forma encuentran el equilibrio.',
         como='Se elige un disco de nácar de brillo uniforme y se une a la tira de cuero oscuro con una pieza metálica. El largo se ajusta para que el colgante caiga a la altura justa, y los cierres y acabados se revisan a mano.'),
    dict(slug='raices', tipo='collares', nombre='Raíces', titulo='Collar largo de madera con borlas',
         fotos=[('madera-borlas', 'Collar Raíces de IPAL con cuentas de madera y borlas de colores')],
         etiquetas=['Madera natural', 'Borlas', 'Tonos mediterráneos'],
         desc='Cuentas de madera ensartadas a mano se combinan con borlas en tonos tierra, rosa y aguamarina. Una creación llena de textura y color, inspirada en la naturaleza y en la belleza de los pequeños detalles.',
         como='Las cuentas de madera se ensartan a mano, una a una, sobre el cordón. Las borlas se forman con hilos en tonos tierra, rosa y aguamarina, que se atan y se recortan a mano antes de colocarlas a lo largo del collar.'),
    dict(slug='abanico-de-color', tipo='pendientes', nombre='Abanico de color', titulo='Pendientes de yute y flecos multicolor',
         fotos=[('pendientes-color', 'Pendientes Abanico de color de IPAL, de yute con flecos multicolor')],
         etiquetas=['Yute', 'Flecos de colores', 'Elaborado a mano'],
         desc='Unos pendientes llenos de alegría: un abanico de yute natural del que caen flecos de colores vivos. Ligeros, llamativos y perfectos para dar luz a cualquier look.',
         como='La base en forma de abanico se trabaja con yute natural y bajo ella se colocan los flecos de colores, que se recortan a mano hasta que quedan parejos. Se completan con pequeñas cuentas de color y el gancho para la oreja.'),
    dict(slug='cuero-trenzado', tipo='pulseras', nombre='Cuero trenzado', titulo='Pulsera artesanal de cuero',
         fotos=[('pulsera-cuero', 'Pulsera de cuero trenzado de IPAL con pieza metálica')],
         etiquetas=['Cuero trenzado', 'Detalle metálico', 'Elaborado a mano'],
         desc='Una pulsera sobria y con carácter, de cuero trenzado en tono marrón y rematada con una pieza metálica. Pensada para llevar a diario, sola o combinada con otras.',
         como='Las tiras de cuero se trenzan a mano hasta formar el cordón de la pulsera, que se remata con una pieza metálica. La medida se ajusta para que quede cómoda en la muñeca.'),
    dict(slug='perlas-y-cordon', tipo='collares', nombre='Perlas y cordón', titulo='Collar de varias vueltas con detalles perlados',
         fotos=[('perlas', 'Collar Perlas y cordón de IPAL, de varias vueltas con perlas')],
         etiquetas=['Perlas', 'Cordón', 'Varias vueltas'],
         desc='Varias vueltas de cordón salpicadas de perlas, con una perla más grande en el centro. El mar en versión discreta: delicado, luminoso y fácil de llevar.',
         como='Se preparan varias vueltas de cordón y se anudan las perlas una a una a lo largo de cada hilo, con una perla mayor en el centro. Los nudos se hacen a mano para que cada perla quede en su sitio.'),
    dict(slug='hamsa', tipo='collares', nombre='Hamsa', titulo='Collar largo con colgante y borla',
         fotos=[('hamsa', 'Collar Hamsa de IPAL, largo, con colgante de mano de Hamsa y borla')],
         etiquetas=['Colgante Hamsa', 'Cuentas', 'Borla'],
         desc='Un collar largo con la mano de Hamsa, símbolo de protección, rematada con una borla blanca. Una pieza con significado para llevar cerca del corazón.',
         como='Las cuentas se ensartan a mano sobre un cordón largo, que se completa con el colgante de la mano de Hamsa y una borla blanca atada y recortada a mano.'),
    dict(slug='aro-y-cordon', tipo='collares', nombre='Aro y cordón', titulo='Gargantilla de cordón con detalle metálico',
         fotos=[('choker-plata', 'Gargantilla Aro y cordón de IPAL con aro metálico y cuentas plateadas')],
         etiquetas=['Cordón', 'Aro metálico', 'Cuentas plateadas'],
         desc='Un cordón negro que rodea el cuello y sostiene un aro metálico, acompañado de cuentas plateadas. Una pieza gráfica y minimalista, de contraste limpio.',
         como='El cordón negro se anuda alrededor del aro metálico y se completa con cuentas plateadas a cada lado. Su largo permite llevarla como gargantilla, ajustada al cuello, o más suelta.'),
    dict(slug='chupetero-macrame', tipo='chupeteros', nombre='Nube', titulo='Chupetero de macramé con cuentas de madera',
         fotos=[('chupetero-macrame-azul', 'Chupetero Nube de IPAL, de cordón de macramé con cuentas de madera azules y pinza de madera y metal, en su bolsa de regalo')],
         etiquetas=['Cordón de macramé', 'Cuentas de madera', 'Pinza de madera y metal'],
         desc='Un chupetero de cordón de macramé que gira sobre sí mismo, con cuentas de madera azules que asoman entre los nudos. Suave de color y lleno de textura, un detalle sencillo para acompañar los primeros meses. También se puede hacer en otros colores.'),
]

TIPOS = {c['slug']: c for c in CATEGORIAS}
for _p in PRODUCTOS:
    if _p['tipo'] not in TIPOS:
        raise SystemExit(f"{_p['nombre']}: el tipo «{_p['tipo']}» no está en CATEGORIAS")


def piezas(c):
    """Piezas de un subapartado, con el número que tienen en el catálogo completo."""
    return [(i, p) for i, p in enumerate(PRODUCTOS, 1) if p['tipo'] == c['slug']]


VISIBLES = [c for c in CATEGORIAS if piezas(c)]

e = lambda s: html.escape(s, quote=True)
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">'
ICONS = '<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#eeede4">'


def size(name, thumb=False):
    return Image.open(os.path.join(WEB, 'img', 'thumb' if thumb else '', name + '.webp')).size


def head(title, desc, url, image, ld, search):
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(search)}">
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
{ICONS}
<meta property="og:type" content="website"><meta property="og:site_name" content="IPAL Handmade Jewels"><meta property="og:locale" content="es_ES">
<meta property="og:url" content="{url}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{image}"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{FONTS}
<link rel="stylesheet" href="/css/tienda.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<header id="top">
  <nav class="wrap" aria-label="Principal">
    <a class="brand" href="/">IPAL</a>
    <div class="links" id="menu">
      <a href="/#historia">Historia</a>
      <a href="/#taller">El taller</a>
      <a href="/#piezas">Piezas</a>
      <a href="/productos" aria-current="page">Productos</a>
      <a href="/#contacto">Contacto</a>
    </div>
    <a class="btn" href="https://ig.me/m/{IG}" target="_blank" rel="noopener">Escríbenos</a>
    <button class="burger" id="burger" type="button" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu"><span></span><span></span></button>
  </nav>
</header>
'''


FOOT = f'''<footer>
  <div class="wrap">
    <a class="brand" href="/">IPAL</a>
    <span>IPAL Handmade Jewels · Joyas artesanales hechas a mano · <a href="https://www.instagram.com/{IG}/" target="_blank" rel="noopener">Instagram @{IG}</a></span>
    <a href="/productos">Todos los productos</a>
  </div>
</footer>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="/js/tienda.js"></script>
</body>
</html>
'''


def card(p, i, delay=0):
    f, alt = p['fotos'][0]
    w, h = size(f, True)
    tags = ''.join(f'<li>{e(t)}</li>' for t in p['etiquetas'])
    return f'''      <a class="card rv" href="/productos/{p['slug']}" style="--dl:{delay:.2f}s">
        <div class="ph"><img src="/img/thumb/{f}.webp" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"></div>
        <div class="meta">
          <span class="num">{i:02d}</span>
          <h2>{e(p['nombre'])}</h2>
          <div class="sub">{e(p['titulo'])}</div>
          <ul class="tags">{tags}</ul>
          <span class="more">Ver la pieza →</span>
        </div>
      </a>
'''


def breadcrumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def filtros(activa=None):
    enlaces = [('/productos', 'Todos', activa is None)] + [
        (f"/productos/{c['slug']}", c['nombre'], c is activa) for c in VISIBLES]
    return '<nav class="cats rv" style="--dl:.2s" aria-label="Tipos de producto">' + ''.join(
        f'<a href="{u}"{" aria-current=\"page\"" if act else ""}>{e(n)}</a>' for u, n, act in enlaces) + '</nav>'


def build_listado(archivo, url, titulo, desc, search, migas, kicker, h1, intro, lista, imagen, categoria=None):
    """Página con cuadrícula de piezas. `lista` son pares (número, pieza)."""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url + "#page", "url": url, "name": titulo,
         "description": desc, "inLanguage": "es-ES", "isPartOf": {"@id": SITE + "/#web"}, "about": {"@id": SITE + "/#org"}},
        {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": k + 1, "url": f"{SITE}/productos/{p['slug']}", "name": p['nombre']}
            for k, (_, p) in enumerate(lista)]},
        breadcrumbs(migas)]}
    cards = ''.join(card(p, i, (k % 3) * .08) for k, (i, p) in enumerate(lista))
    crumbs = ''.join(f'<li><a href="{u.replace(SITE, "")}">{e(n)}</a></li>' for n, u in migas[:-1]) + f'<li>{e(migas[-1][0])}</li>'
    page = head(titulo, desc, url, imagen, ld, search)
    page += f'''<main>
  <section class="wrap cat-head">
    <div>
      <ol class="crumbs rv">{crumbs}</ol>
      <span class="kicker rv">{e(kicker)}</span>
      <h1 class="rv" style="--dl:.08s">{e(h1)}</h1>
    </div>
    <p class="rv" style="--dl:.16s">{e(intro)}</p>
    {filtros(categoria)}
  </section>
  <section class="wrap grid" aria-label="{e(h1 if categoria else 'Productos')}">
{cards}  </section>
</main>
'''
    os.makedirs(os.path.join(WEB, 'productos'), exist_ok=True)
    open(os.path.join(WEB, 'productos', archivo), 'w', encoding='utf-8').write(page + FOOT)


def build_catalogo():
    url = f'{SITE}/productos'
    build_listado(
        'index.html', url, 'Productos | IPAL Handmade Jewels · Joyas hechas a mano',
        'Todas las joyas hechas a mano de IPAL: collares, colgantes, pendientes y pulseras de yute, conchas, nácar, perlas, madera y cuero.',
        'Catálogo de joyas artesanales de IPAL con foto, nombre, tipo de pieza y materiales de cada producto. Cuadrícula de tarjetas en tonos verde salvia sobre papel crudo; cada tarjeta lleva a la ficha de la pieza. Página de productos o catálogo de una tienda de joyas hechas a mano.',
        [("Inicio", SITE + "/"), ("Productos", url)], 'Desde el taller', 'Nuestras piezas',
        'Cada creación está hecha a mano, sin producción en serie. Elige la que más te guste, descubre cómo se hace y pide la tuya por Instagram.',
        list(enumerate(PRODUCTOS, 1)), f'{SITE}/og-ipal.jpg')


def build_categorias():
    for c in CATEGORIAS:
        lista = piezas(c)
        if not lista:
            ruta = os.path.join(WEB, 'productos', c['slug'] + '.html')
            if os.path.exists(ruta):
                os.remove(ruta)
            continue
        url = f"{SITE}/productos/{c['slug']}"
        build_listado(
            c['slug'] + '.html', url, f"{c['titulo']} | IPAL Handmade Jewels",
            f"{c['texto']} Descubre las piezas de IPAL y pide la tuya por Instagram.",
            f"{c['nombre']} de IPAL, marca de joyas artesanales: foto, nombre y materiales de cada pieza, con enlace a su ficha.",
            [("Inicio", SITE + "/"), ("Productos", SITE + "/productos"), (c['nombre'], url)],
            'Nuestras piezas', c['nombre'], c['texto'], lista,
            f"{SITE}/img/{lista[0][1]['fotos'][0][0]}.webp", c)


def build_ficha(i, p):
    url = f"{SITE}/productos/{p['slug']}"
    cat = TIPOS[p['tipo']]
    f0, alt0 = p['fotos'][0]
    w, h = size(f0)
    desc = f"{p['nombre']}: {p['titulo'].lower()} de IPAL Handmade Jewels. " + ', '.join(p['etiquetas']) + '. Pieza hecha a mano.'
    msg = f"Hola, quiero encargar «{p['nombre']}» ({p['titulo'].lower()})."
    ig = f"https://ig.me/m/{IG}?text={quote(msg)}"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": f"{p['nombre']} · {p['titulo']} | IPAL",
         "description": desc, "inLanguage": "es-ES", "isPartOf": {"@id": SITE + "/#web"},
         "primaryImageOfPage": {"@type": "ImageObject", "url": f"{SITE}/img/{f0}.webp", "width": w, "height": h}},
        breadcrumbs([("Inicio", SITE + "/"), ("Productos", SITE + "/productos"),
                     (cat['nombre'], f"{SITE}/productos/{cat['slug']}"), (p['nombre'], url)])]}
    thumbs = ''
    if len(p['fotos']) > 1:
        thumbs = '<div class="thumbs">' + ''.join(
            f'<button type="button" aria-pressed="{str(k == 0).lower()}" aria-label="Ver foto {k + 1}" data-src="/img/{f}.webp" data-alt="{e(a)}"><img src="/img/thumb/{f}.webp" alt="" width="88" height="88" loading="lazy"></button>'
            for k, (f, a) in enumerate(p['fotos'])) + '</div>'
    tags = ''.join(f'<li>{e(t)}</li>' for t in p['etiquetas'])
    # 'como' es opcional: sin él, la ficha no lleva el apartado «Cómo se hace».
    como = f'''
        <h2>Cómo se hace</h2>
        <p class="how">{e(p['como'])}</p>''' if p.get('como') else ''
    busca = 'descripción y cómo se fabrica a mano' if como else 'y descripción'
    otros = [q for q in PRODUCTOS if q is not p]
    rel = [otros[(i + k) % len(otros)] for k in range(3)]
    rel_cards = ''.join(card(q, PRODUCTOS.index(q) + 1, k * .08) for k, q in enumerate(rel))
    page = head(f"{p['nombre']} · {p['titulo']} | IPAL Handmade Jewels", desc, url, f"{SITE}/img/{f0}.webp", ld,
                f"Ficha de la pieza {p['nombre']} de IPAL, {p['titulo'].lower()}: foto grande, materiales{', ' if como else ' '}{busca}, con un botón para pedirla por Instagram. Página de producto de una marca de joyas artesanales.")
    page += f'''<main>
  <article class="wrap prod">
    <div class="gallery">
      <div class="big"><img id="big" src="/img/{f0}.webp" alt="{e(alt0)}" width="{w}" height="{h}" fetchpriority="high" decoding="async"></div>
      {thumbs}
    </div>
    <div class="info">
      <ol class="crumbs rv"><li><a href="/">Inicio</a></li><li><a href="/productos">Productos</a></li><li><a href="/productos/{cat['slug']}">{e(cat['nombre'])}</a></li><li>{e(p['nombre'])}</li></ol>
      <h1 class="rv" style="--dl:.06s">{e(p['nombre'])}</h1>
      <p class="sub rv" style="--dl:.12s">{e(p['titulo'])}</p>
      <p class="desc rv" style="--dl:.18s">{e(p['desc'])}</p>
      <div class="rv" style="--dl:.24s">
        <h2>Materiales</h2>
        <ul class="tags">{tags}</ul>{como}
      </div>
      <div class="order rv" style="--dl:.3s">
        <a class="btn" id="order" href="{ig}" target="_blank" rel="noopener" data-msg="{e(msg)}">Pide el tuyo <span>→</span></a>
        <small>Se abre Instagram con el mensaje para @{IG}. Cada pieza se hace a mano, así que puede haber pequeñas variaciones.</small>
      </div>
    </div>
  </article>
  <section class="wrap related" aria-labelledby="rel">
    <h2 id="rel" class="rv">También te puede gustar</h2>
    <div class="grid">
{rel_cards}    </div>
  </section>
</main>
'''
    open(os.path.join(WEB, 'productos', p['slug'] + '.html'), 'w', encoding='utf-8').write(page + FOOT)


def build_sitemap():
    today = date.today().isoformat()
    home_imgs = ['conchas', 'yute-espiral-2', 'conchas-2', 'nacar', 'madera-borlas', 'taller-manos']
    def url(loc, imgs):
        im = ''.join(f'\n    <image:image><image:loc>{SITE}/img/{x}.webp</image:loc></image:image>' for x in imgs)
        return f'  <url>\n    <loc>{loc}</loc>\n    <lastmod>{today}</lastmod>{im}\n  </url>\n'
    body = url(SITE + '/', home_imgs) + url(SITE + '/productos', [])
    body += ''.join(url(f"{SITE}/productos/{c['slug']}", []) for c in VISIBLES)
    body += ''.join(url(f"{SITE}/productos/{p['slug']}", [f for f, _ in p['fotos']]) for p in PRODUCTOS)
    open(os.path.join(WEB, 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + body + '</urlset>\n')


def build_llms():
    """Rehace la lista de piezas de llms.txt y conserva el resto del texto."""
    ruta = os.path.join(WEB, 'llms.txt')
    s = open(ruta, encoding='utf-8').read()
    ini, fin = s.index('## Catálogo'), s.index('## Proceso')
    lista = ''.join(f"- {p['nombre']} ({p['titulo'].lower()}; {', '.join(p['etiquetas'])}): {SITE}/productos/{p['slug']}\n" for p in PRODUCTOS)
    cats = ''.join(f"- {c['nombre']}: {SITE}/productos/{c['slug']}\n" for c in VISIBLES)
    open(ruta, 'w', encoding='utf-8').write(
        s[:ini] + f'## Catálogo\n- Todos los productos: {SITE}/productos\n' + cats + lista + '\n' + s[fin:])


if __name__ == '__main__':
    build_catalogo()
    build_categorias()
    for i, p in enumerate(PRODUCTOS):
        build_ficha(i, p)
    build_sitemap()
    build_llms()
    print('ok:', 1 + len(VISIBLES) + len(PRODUCTOS), 'páginas + sitemap')

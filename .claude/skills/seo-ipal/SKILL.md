---
name: seo-ipal
description: Cómo está hecho el SEO de ipalhandmade.es y cómo mantenerlo. Úsala al crear páginas, cambiar títulos o descripciones, mover direcciones o cuando pregunten por la posición en Google.
---

# SEO de IPAL

Objetivo: salir primero al buscar la marca (ipal joyas, ipal handmade, ipal jewels) y que cada pieza aparezca en búsquedas concretas («collar de conchas hecho a mano»).

## Cada página necesita
- `<title>` único que acabe en «IPAL Handmade Jewels» y descripción única de unos 150 caracteres.
- `canonical` a `https://ipalhandmade.es/...`, sin www, sin `.html` y sin barra final.
- Un solo `h1`. Etiquetas Open Graph con imagen.
- Datos estructurados JSON-LD. La marca se define en la portada (`#org`) con sus nombres alternativos e Instagram; las demás páginas la enlazan.
- Fotos WebP con `width`, `height` y `alt` descriptivo; `loading="lazy"` salvo la principal.

El generador ya lo hace en catálogo y fichas, y rehace `sitemap.xml` y `llms.txt`. Una página nueva fuera de él hay que añadirla a mano al sitemap (función `build_sitemap`).

## No hagas
- Cambiar el `slug` de una pieza publicada sin añadir una redirección en `web/vercel.json`.
- Texto oculto, listas de palabras clave o valoraciones y precios inventados.
- Prometer posiciones: «ipal» a secas lo comparten otras marcas y «joyas hechas a mano» es muy competida.

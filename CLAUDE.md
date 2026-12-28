# Web de IPAL Handmade Jewels

Web de una marca de joyas artesanales: https://ipalhandmade.es. HTML, CSS y JavaScript sin framework. Quien pide los cambios no tiene por qué saber programar: háblale en español, claro y sin tecnicismos.

## Reglas importantes

- **Todo lo que llega a la rama `main` se publica solo** en ipalhandmade.es, normalmente en un par de minutos. No publiques con `vercel deploy`: la web y GitHub dejarían de coincidir.
- **Este repositorio es público.** Nunca subas claves, teléfonos, correos, direcciones, datos de clientes ni fotos originales sin procesar.
- Antes de empezar, trae los últimos cambios (`git pull`): trabajan varias personas.
- Trabaja en una rama y abre un pull request. Enseña el resultado y fusiona a `main` solo cuando la persona diga que sí.
- No inventes materiales, precios, medidas ni plazos. Si falta un dato de una pieza, pregúntalo.
- No cambies los textos de la portada sin que lo pidan: están aprobados por la marca.

## Skills del proyecto

Están en `.claude/skills/`. Úsalas siempre que encajen, aunque no las nombren:
`nueva-pieza` (catálogo y fotos), `diseno-ipal` (aspecto y textos) y `seo-ipal` (Google).

## Archivos

| Archivo | Qué es |
|---|---|
| `build_productos.py` | Lista `PRODUCTOS` con todas las piezas. Genera el catálogo, las fichas, el sitemap y `llms.txt` |
| `preparar_foto.py` | Convierte una foto a los dos tamaños de la web y borra sus metadatos |
| `web/index.html` | Portada; se edita a mano |
| `web/css/tienda.css`, `web/js/tienda.js` | Estilos y comportamiento del catálogo y las fichas |
| `web/productos/`, `web/sitemap.xml` | **Generados: no los edites a mano**, se sobrescriben |
| `web/vercel.json` | Direcciones sin `.html`, redirección de www y caché |

## Añadir una pieza

1. Reúne: foto, nombre, tipo de pieza, materiales y, si se puede, cómo se hace.
2. Instala lo necesario una vez: `pip install -r requirements.txt`.
3. Prepara cada foto: `python preparar_foto.py RUTA_FOTO nombre-de-la-foto` (minúsculas, sin tildes, con guiones).
4. Añade un bloque a `PRODUCTOS` copiando el formato de otro:
   - `slug`: dirección de la ficha, sin tildes. No lo cambies una vez publicada.
   - `tipo`: su subapartado: `pulseras`, `collares`, `pendientes`, `chupeteros` o `bolsos` (lista `CATEGORIAS`). Colgantes y gargantillas van en `collares`. Un subapartado sin piezas no se publica; aparece solo al añadir la primera.
   - `fotos`: lista de `(nombre-de-la-foto, descripción)`. La primera es la principal.
   - `etiquetas`: unas tres, cortas, con los materiales reales.
   - `desc` y `como`: dos o tres frases cada uno, cálidas y sencillas, como las demás.
5. Ejecuta `python build_productos.py`.
6. Mira cómo queda, en ordenador y en móvil (375 px), antes de publicar.

El orden de `PRODUCTOS` es el orden y la numeración del catálogo.

## Otros cambios

- **Cambiar una foto:** prepárala con un nombre nuevo y actualiza `fotos`. No reutilices el nombre: los navegadores guardan las fotos 30 días.
- **Quitar una pieza:** borra su bloque, borra `web/productos/<slug>.html`, busca enlaces a ella en `web/index.html` y ejecuta el generador.
- **Cambiar la cabecera o el menú:** hay que hacerlo en dos sitios, `web/index.html` y `build_productos.py`.

## Verlo en local

`python -m http.server 8000 --directory web` y abre `http://localhost:8000`. En local las fichas se abren con `.html` al final (`/productos/hamsa.html`); en la web real, sin él.

## Estilo

- Colores en variables CSS: papel `#eeede4`, salvia `#7d8a5f`, oliva `#2f3527`, yute `#a98457`. Hay modo claro y oscuro.
- Letras: Marcellus (logo), Cormorant Garamond (títulos) y Jost (texto).
- Tono natural, cercano y tranquilo. Animaciones suaves, respetando `prefers-reduced-motion`.
- En móvil la página nunca debe desplazarse hacia los lados.

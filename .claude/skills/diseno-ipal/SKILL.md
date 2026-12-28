---
name: diseno-ipal
description: Estilo visual, animaciones y tono de los textos de la web de IPAL. Úsala antes de crear o cambiar secciones, colores, letras, animaciones o textos de la web.
---

# Diseño de IPAL

La web nace del logo: papel crudo, verde salvia, hojas de acuarela y la espiral. Debe sentirse artesanal, tranquila y cuidada; las fotos mandan.

## Aspecto
- Usa siempre las variables de color y letra de `web/css/tienda.css` (`--paper`, `--sage`, `--jute`, `--deep`, `--serif`…). No añadas colores ni letras nuevas. Comprueba el modo claro y el oscuro.
- Títulos en Cormorant Garamond, texto en Jost y Marcellus solo para el logo.
- Mucho aire, líneas finas, esquinas de 6 px en las fotos y botones redondeados. Evita sombras fuertes, degradados y emojis.
- La espiral y las hojas son detalles de marca: con moderación y sin tapar texto.

## Animaciones
- `.rv` hace aparecer un elemento al bajar; `.ri` descubre una foto. Suaves, una sola vez y con la curva `--ease`.
- En `.ri` el recorte va en la imagen, no en el contenedor: si se recorta el elemento observado, no llega a aparecer nunca.
- La foto grande de una ficha se muestra al instante, sin animación.
- Respeta `prefers-reduced-motion`.

## Móvil
- Prueba a 375 px. `document.documentElement.scrollWidth` no puede superar el ancho de la pantalla.
- Zonas para pulsar de 44 px como mínimo. El menú móvil es el botón `#burger`.

## Textos
- Español de España, cercano y sereno, con frases cortas. Naturaleza, manos, calma y detalle.
- Sin superlativos vacíos, urgencias ni exclamaciones. Nada que no sea verdad sobre la pieza.

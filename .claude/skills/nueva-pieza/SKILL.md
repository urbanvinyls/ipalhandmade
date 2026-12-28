---
name: nueva-pieza
description: Añadir, cambiar o quitar una joya del catálogo de IPAL (fotos, nombre, materiales, descripción). Úsala cuando pidan subir una pieza o fotos nuevas, corregir una ficha o retirar un producto.
---

# Añadir o cambiar una pieza

1. **Pide lo que falte**, en una sola pregunta: fotos, nombre, qué es (collar, pulsera…), materiales y cómo se hace. No deduzcas materiales de la foto: propón y confirma.
2. **Mira las fotos** antes de usarlas. La principal debe enseñar la pieza entera y nítida. En el catálogo se recorta en vertical (4:5): comprueba que no corta la joya. Si hay capturas con botones o textos encima, recórtalos.
3. **Prepáralas** con `python preparar_foto.py RUTA nombre-de-la-foto`. No subas nunca el original.
4. **Edita `PRODUCTOS`** en `build_productos.py`, siguiendo «Añadir una pieza» y «Otros cambios» de `CLAUDE.md`.
5. **Escribe los textos** con el tono de las demás piezas (ver la skill `diseno-ipal`):
   - `titulo`: tipo de pieza y material principal, como lo buscaría alguien: «Collar artesanal de conchas cauri».
   - `desc`: dos o tres frases, qué se ve y qué transmite.
   - `como`: el proceso real, en presente y sin exagerar.
   - Descripción de cada foto: qué pieza es, de qué está hecha y que es de IPAL.
6. **Genera** con `python build_productos.py`.
7. **Comprueba** el catálogo y la ficha, en ordenador y a 375 px: fotos sin deformar, sin desplazamiento lateral y el botón «Pide el tuyo» con el nombre correcto.
8. **Enséñalo** y publica solo con un sí claro. Después confirma que la ficha abre en ipalhandmade.es.

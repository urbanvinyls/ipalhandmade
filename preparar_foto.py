"""Prepara una foto para la web de IPAL.

    python preparar_foto.py RUTA_DE_LA_FOTO nombre-de-la-foto

Crea web/img/<nombre>.webp (máx. 1600 px) y web/img/thumb/<nombre>.webp (máx. 760 px),
endereza la foto y elimina los metadatos (ubicación, móvil, fecha).
"""
import os, re, sys
from PIL import Image, ImageOps

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'web', 'img')


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    origen, nombre = sys.argv[1:]
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', nombre):
        sys.exit('El nombre solo puede llevar minúsculas sin tildes, números y guiones: collar-azul')
    destino = os.path.join(IMG, nombre + '.webp')
    if os.path.exists(destino):
        sys.exit(f'Ya existe {nombre}.webp. Usa otro nombre (por ejemplo {nombre}-2): los navegadores guardan las fotos 30 días.')
    foto = ImageOps.exif_transpose(Image.open(origen)).convert('RGB')
    limpia = Image.new('RGB', foto.size)
    limpia.paste(foto)
    if max(limpia.size) < 1000:
        print(f'Aviso: la foto es pequeña ({limpia.width}x{limpia.height}); mejor de 1200 px o más.')
    for ruta, lado in ((destino, 1600), (os.path.join(IMG, 'thumb', nombre + '.webp'), 760)):
        copia = limpia.copy()
        copia.thumbnail((lado, lado), Image.LANCZOS)
        copia.save(ruta, 'WEBP', quality=80, method=6)
        print(os.path.relpath(ruta), copia.size)


if __name__ == '__main__':
    main()

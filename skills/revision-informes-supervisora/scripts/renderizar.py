"""Convierte páginas de un PDF en imágenes PNG para mirarlas (firmas, escaneos sin texto, maquetación).

Uso:
    python renderizar.py ARCHIVO.pdf SALIDA_DIR [--paginas 1,3-5] [--buscar "TEXTO"] [--zoom 1.5]

--buscar renderiza solo las páginas que contienen ese texto (sin distinguir mayúsculas).
Sin --paginas ni --buscar renderiza todas (máximo 40, para no llenar el disco).
Imprime la lista de PNG generados.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import fitz

MAX_PAGINAS = 40


def rango(texto: str, total: int) -> list[int]:
    paginas: list[int] = []
    for parte in texto.split(","):
        if "-" in parte:
            a, b = parte.split("-")
            paginas.extend(range(int(a), int(b) + 1))
        else:
            paginas.append(int(parte))
    return [p for p in paginas if 1 <= p <= total]


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf")
    parser.add_argument("salida")
    parser.add_argument("--paginas")
    parser.add_argument("--buscar")
    parser.add_argument("--zoom", type=float, default=1.5)
    args = parser.parse_args()

    documento = fitz.open(args.pdf)
    total = documento.page_count
    if args.paginas:
        paginas = rango(args.paginas, total)
    elif args.buscar:
        clave = args.buscar.lower()
        paginas = [i + 1 for i, p in enumerate(documento) if clave in p.get_text().lower()]
    else:
        paginas = list(range(1, total + 1))
    paginas = paginas[:MAX_PAGINAS]

    salida = Path(args.salida)
    salida.mkdir(parents=True, exist_ok=True)
    base = Path(args.pdf).stem
    for numero in paginas:
        imagen = documento[numero - 1].get_pixmap(matrix=fitz.Matrix(args.zoom, args.zoom))
        destino = salida / f"{base}_p{numero:02d}.png"
        imagen.save(str(destino))
        print(destino)
    if not paginas:
        print("Ninguna página coincide.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

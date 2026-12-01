"""Corrige un dato en un .docx conservando el formato (para ajustes que la supervisora autoriza hacer sin el contratista).

Uso:
    python reemplazar.py ENTRADA.docx SALIDA.docx --cambio "texto viejo" "texto nuevo" [--cambio "a" "b" ...]
        [--esperado N]

- Busca en el cuerpo, tablas, encabezados, pies y cuadros de texto, aunque el texto esté partido en varios
  tramos de formato. El texto nuevo toma el formato del primer tramo del texto viejo.
- --esperado N: falla (y no guarda) si el total de reemplazos de algún cambio no es N. Úselo siempre que sepa
  cuántas veces debe aparecer, para no tocar de más.
- Nunca sobrescribe la entrada. Imprime cuántos reemplazos hizo de cada cambio y en qué parte del archivo.
"""
from __future__ import annotations

import argparse
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

from lxml import etree

NS_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
PARTES = ("word/document.xml", "word/header", "word/footer", "word/footnotes.xml")


def reemplazar_en_parrafo(parrafo, viejo: str, nuevo: str) -> int:
    nodos = [t for t in parrafo.iter(f"{NS_W}t") if next(t.iterancestors(f"{NS_W}p")) is parrafo]
    cuenta = 0
    while True:
        texto = "".join(t.text or "" for t in nodos)
        inicio = texto.find(viejo)
        if inicio < 0 or not viejo:
            return cuenta
        fin = inicio + len(viejo)
        posicion, primero = 0, True
        for t in nodos:
            contenido = t.text or ""
            a, b = posicion, posicion + len(contenido)
            posicion = b
            if b <= inicio or a >= fin:
                continue
            corte_ini, corte_fin = max(inicio - a, 0), min(fin - a, len(contenido))
            reemplazo = nuevo if primero else ""
            t.text = contenido[:corte_ini] + reemplazo + contenido[corte_fin:]
            t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
            primero = False
        cuenta += 1


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("entrada")
    parser.add_argument("salida")
    parser.add_argument("--cambio", nargs=2, action="append", required=True, metavar=("VIEJO", "NUEVO"))
    parser.add_argument("--esperado", type=int)
    args = parser.parse_args()
    entrada, salida = Path(args.entrada).resolve(), Path(args.salida).resolve()
    if entrada == salida:
        print("ERROR: la salida no puede ser el mismo archivo de entrada", file=sys.stderr)
        return 2

    totales = {viejo: 0 for viejo, _ in args.cambio}
    with tempfile.TemporaryDirectory() as temporal:
        copia = Path(temporal) / "doc.docx"
        with zipfile.ZipFile(entrada) as origen, zipfile.ZipFile(copia, "w", zipfile.ZIP_DEFLATED) as destino:
            for item in origen.infolist():
                datos = origen.read(item.filename)
                if item.filename.startswith(PARTES) and item.filename.endswith(".xml"):
                    raiz = etree.fromstring(datos)
                    for viejo, nuevo in args.cambio:
                        hechos = sum(reemplazar_en_parrafo(p, viejo, nuevo) for p in raiz.iter(f"{NS_W}p"))
                        if hechos:
                            print(f"{item.filename}: «{viejo}» → «{nuevo}» ×{hechos}")
                        totales[viejo] += hechos
                    datos = etree.tostring(raiz, xml_declaration=True, encoding="UTF-8", standalone=True)
                destino.writestr(item, datos)
        if args.esperado is not None and any(n != args.esperado for n in totales.values()):
            print(f"ERROR: se esperaban {args.esperado} reemplazos por cambio y hubo {totales}. No se guardó nada.",
                  file=sys.stderr)
            return 1
        shutil.copyfile(copia, salida)
    print(f"Guardado: {salida.name} · totales {totales}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

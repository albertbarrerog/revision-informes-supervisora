"""Pega la imagen de la firma de la supervisora encima de su nombre en un .docx.

Uso:
    python firmar_docx.py ENTRADA.docx SALIDA.docx --firma firma.png --nombre "NOMBRE APELLIDO"
        [--ancho-cm 4.5] [--subir-cm 1.3] [--ocurrencia ultima|todas]

Cómo funciona:
- Busca los párrafos (cuerpo, tablas, encabezados no) cuyo texto contiene el nombre (sin distinguir tildes ni
  mayúsculas). Por defecto firma solo la ÚLTIMA aparición, que en los formatos municipales es la línea de firmas.
- Inserta la imagen como objeto flotante "delante del texto", anclado al carácter donde empieza el nombre y subido
  `--subir-cm` sobre la línea. No mueve ni borra texto: el documento conserva su paginación.
- Nunca sobrescribe la entrada: SALIDA debe ser otra ruta.
Imprime un JSON con lo que hizo. Código de salida 1 si no encontró el nombre.
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
import unicodedata
from pathlib import Path

import docx
from docx.oxml.ns import qn
from docx.shared import Cm
from docx.text.paragraph import Paragraph
from lxml import etree

EMU_POR_CM = 360000
NS_WP = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"


def normalizar(texto: str) -> str:
    sin_tildes = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return " ".join(sin_tildes.upper().split())


def parrafos(documento):
    """Todos los párrafos del cuerpo, incluidos los de tablas, en el orden en que aparecen en el documento."""
    cuerpo = documento.element.body
    for elemento in cuerpo.iter(qn("w:p")):
        yield Paragraph(elemento, documento._body)


def a_flotante(inline, subir_cm: float):
    """Convierte un wp:inline en wp:anchor delante del texto, anclado al carácter y subido sobre la línea."""
    extent = inline.find(f"{{{NS_WP}}}extent")
    anchor = etree.Element(
        f"{{{NS_WP}}}anchor",
        distT="0", distB="0", distL="0", distR="0", simplePos="0", relativeHeight="251659264",
        behindDoc="0", locked="0", layoutInCell="1", allowOverlap="1",
    )
    etree.SubElement(anchor, f"{{{NS_WP}}}simplePos", x="0", y="0")
    pos_h = etree.SubElement(anchor, f"{{{NS_WP}}}positionH", relativeFrom="character")
    etree.SubElement(pos_h, f"{{{NS_WP}}}posOffset").text = "0"
    pos_v = etree.SubElement(anchor, f"{{{NS_WP}}}positionV", relativeFrom="line")
    etree.SubElement(pos_v, f"{{{NS_WP}}}posOffset").text = str(-int(subir_cm * EMU_POR_CM))
    anchor.append(copy.deepcopy(extent))
    etree.SubElement(anchor, f"{{{NS_WP}}}effectExtent", l="0", t="0", r="0", b="0")
    etree.SubElement(anchor, f"{{{NS_WP}}}wrapNone")
    for etiqueta in ("docPr", "cNvGraphicFramePr"):
        nodo = inline.find(f"{{{NS_WP}}}{etiqueta}")
        if nodo is not None:
            anchor.append(copy.deepcopy(nodo))
    anchor.append(copy.deepcopy(inline.find(qn("a:graphic"))))
    inline.getparent().replace(inline, anchor)


def firmar_parrafo(parrafo, nombre_norm: str, firma: Path, ancho_cm: float, subir_cm: float) -> bool:
    """Inserta la firma justo antes del run donde empieza el nombre. Devuelve False si no lo ubica."""
    acumulado = ""
    for run in parrafo.runs:
        if nombre_norm.split()[0] in normalizar(acumulado + run.text) and nombre_norm.split()[0] not in normalizar(acumulado):
            nuevo = parrafo.add_run()
            nuevo.add_picture(str(firma), width=Cm(ancho_cm))
            run._r.addprevious(nuevo._r)
            a_flotante(nuevo._r.find(".//" + qn("wp:inline")), subir_cm)
            return True
        acumulado += run.text
    return False


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("entrada")
    parser.add_argument("salida")
    parser.add_argument("--firma", required=True)
    parser.add_argument("--nombre", required=True, help="Nombre como aparece en la línea de firma")
    parser.add_argument("--ancho-cm", type=float, default=4.5)
    parser.add_argument("--subir-cm", type=float, default=1.3)
    parser.add_argument("--ocurrencia", choices=["ultima", "todas"], default="ultima")
    args = parser.parse_args()

    entrada, salida = Path(args.entrada).resolve(), Path(args.salida).resolve()
    if entrada == salida:
        print("ERROR: la salida no puede ser el mismo archivo de entrada", file=sys.stderr)
        return 2
    documento = docx.Document(str(entrada))
    nombre_norm = normalizar(args.nombre)
    candidatos = [p for p in parrafos(documento) if nombre_norm in normalizar(p.text)]
    if not candidatos:
        print(json.dumps({"ok": False, "motivo": f"no aparece «{args.nombre}» en {entrada.name}"}, ensure_ascii=False))
        return 1
    objetivo = candidatos if args.ocurrencia == "todas" else candidatos[-1:]
    firmados = [p.text.strip()[:80] for p in objetivo
                if firmar_parrafo(p, nombre_norm, Path(args.firma), args.ancho_cm, args.subir_cm)]
    salida.parent.mkdir(parents=True, exist_ok=True)
    documento.save(str(salida))
    print(json.dumps({"ok": bool(firmados), "archivo": salida.name, "apariciones_del_nombre": len(candidatos),
                      "firmados": firmados}, ensure_ascii=False))
    return 0 if firmados else 1


if __name__ == "__main__":
    sys.exit(main())

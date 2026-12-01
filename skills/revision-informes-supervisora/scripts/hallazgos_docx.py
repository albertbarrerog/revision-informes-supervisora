"""Genera el documento Word de hallazgos de la revisión a partir de un JSON.

Uso:
    python hallazgos_docx.py revision.json "SALIDA.docx"

Estructura del JSON (los campos de texto admiten saltos de línea con \\n):
{
  "titulo": "Revisión del Informe N.º 2",
  "contrato": "Contrato de Prestación de Servicios N.º 1234/2026 — Programa de Recreación",
  "ficha": [["Contratista", "Nombre — C.C."], ["Informe revisado", "N.º 2 · 03-10 → 02-11-2026 · Acta Parcial N.º 02"], ...],
  "veredicto": "DEVOLVER PARA AJUSTES" | "APROBAR" | "APROBAR CON AJUSTES DE LA SUPERVISIÓN",
  "concepto": "Párrafo con el porqué del veredicto.",
  "bien": ["Lo que está correcto y no se toca", ...],
  "hallazgos": [{"id": "C1", "severidad": "CRÍTICO|ALTO|MEDIO|BAJO", "donde": "01, 02 · A5",
                 "hallazgo": "Qué está mal y la evidencia", "solicitud": "Qué se le pide al contratista",
                 "quien": "Contratista" | "Supervisión (ajuste sin el contratista)"}],
  "alcances": [{"alcance": "1. Texto corto", "calificacion_02": "Sobresaliente",
                "calificacion_sugerida": "Satisfactorio", "comentario": "Texto sugerido para el 02"}],
  "recomendaciones": ["Para el punto de recomendaciones del Informe de Supervisión", ...],
  "no_revisado": ["Lo que esta revisión no cubrió", ...]
}
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

COLOR_SEVERIDAD = {"CRÍTICO": "C00000", "ALTO": "E26B0A", "MEDIO": "BF8F00", "BAJO": "5B6770"}
ORDEN_SEVERIDAD = ["CRÍTICO", "ALTO", "MEDIO", "BAJO"]
SIGNIFICADO = {
    "CRÍTICO": "Impide firmar: el informe se devuelve.",
    "ALTO": "Contradicción o soporte insuficiente; debe corregirse antes de firmar.",
    "MEDIO": "Debilidad que puede generar observación; conviene corregirla ahora o dejarla para el próximo informe.",
    "BAJO": "Forma o detalle; opcional.",
}


def sombrear(celda, color: str) -> None:
    propiedades = celda._tc.get_or_add_tcPr()
    sombra = OxmlElement("w:shd")
    sombra.set(qn("w:val"), "clear")
    sombra.set(qn("w:color"), "auto")
    sombra.set(qn("w:fill"), color)
    propiedades.append(sombra)


def tabla(documento, encabezados: list[str], filas: list[list[str]], anchos_cm: list[float]):
    t = documento.add_table(rows=1, cols=len(encabezados))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, texto in enumerate(encabezados):
        celda = t.rows[0].cells[i]
        celda.text = ""
        run = celda.paragraphs[0].add_run(texto)
        run.bold = True
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        sombrear(celda, "1F3864")
    for fila in filas:
        celdas = t.add_row().cells
        for i, texto in enumerate(fila):
            celdas[i].text = ""
            lineas = str(texto).split("\n")
            parrafo = celdas[i].paragraphs[0]
            for j, linea in enumerate(lineas):
                if j:
                    parrafo = celdas[i].add_paragraph()
                parrafo.add_run(linea)
    for fila in t.rows:
        for i, ancho in enumerate(anchos_cm):
            fila.cells[i].width = Cm(ancho)
    return t


def titulo(documento, texto: str, nivel: int = 1) -> None:
    encabezado = documento.add_heading(texto, level=nivel)
    for run in encabezado.runs:
        run.font.color.rgb = RGBColor(0x1F, 0x38, 0x64)


def vinetas(documento, items: list[str]) -> None:
    for item in items:
        documento.add_paragraph(item, style="List Bullet")


def construir(datos: dict, salida: Path) -> None:
    documento = Document()
    seccion = documento.sections[0]
    seccion.orientation = WD_ORIENT.LANDSCAPE
    seccion.page_width, seccion.page_height = seccion.page_height, seccion.page_width
    for margen in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(seccion, margen, Cm(1.8))
    estilo = documento.styles["Normal"]
    estilo.font.name = "Arial"
    estilo.font.size = Pt(10)

    aviso = documento.add_paragraph()
    run = aviso.add_run("DOCUMENTO DE TRABAJO DE LA SUPERVISIÓN — hallazgos sugeridos; la decisión es de la supervisora")
    run.italic = True
    run.font.size = Pt(8)
    titulo(documento, datos.get("titulo", "Revisión del informe"), 0)
    documento.add_paragraph(datos.get("contrato", ""))
    if datos.get("ficha"):
        tabla(documento, ["Dato", "Valor"], datos["ficha"], [6, 18])

    titulo(documento, "1. Concepto")
    parrafo = documento.add_paragraph()
    run = parrafo.add_run(datos.get("veredicto", "") + ". ")
    run.bold = True
    parrafo.add_run(datos.get("concepto", ""))
    if datos.get("bien"):
        titulo(documento, "Lo que está bien (no se toca)", 2)
        vinetas(documento, datos["bien"])

    hallazgos = sorted(datos.get("hallazgos", []), key=lambda h: ORDEN_SEVERIDAD.index(h["severidad"]))
    titulo(documento, "2. Hallazgos")
    if not hallazgos:
        documento.add_paragraph("Sin hallazgos.")
    else:
        conteo = [[s, str(sum(h["severidad"] == s for h in hallazgos)), SIGNIFICADO[s]] for s in ORDEN_SEVERIDAD]
        tabla(documento, ["Severidad", "Cantidad", "Qué significa"], conteo, [3, 2.5, 18.5])
        documento.add_paragraph()
        filas = [[h["id"], h["severidad"], h["donde"], h["hallazgo"], h["solicitud"], h.get("quien", "")]
                 for h in hallazgos]
        t = tabla(documento, ["N.º", "Severidad", "Documento / alcance", "Hallazgo y evidencia",
                              "Lo que se solicita", "Quién lo corrige"], filas, [1.3, 2, 3, 8.2, 6.5, 3])
        for i, h in enumerate(hallazgos, start=1):
            for run in t.rows[i].cells[1].paragraphs[0].runs:
                run.bold = True
                run.font.color.rgb = RGBColor.from_string(COLOR_SEVERIDAD[h["severidad"]])

    if datos.get("alcances"):
        titulo(documento, "3. Lectura alcance por alcance")
        filas = [[a["alcance"], a.get("calificacion_02", ""), a.get("calificacion_sugerida", ""),
                  a.get("comentario", "")] for a in datos["alcances"]]
        tabla(documento, ["Alcance", "Calificación en el 02", "Calificación sugerida",
                          "Observación sugerida para el Informe de Supervisión"], filas, [6, 3, 3, 12])
    if datos.get("recomendaciones"):
        titulo(documento, "4. Recomendaciones sugeridas para el Informe de Supervisión")
        vinetas(documento, datos["recomendaciones"])
    titulo(documento, "5. Qué cubre y qué no cubre esta revisión")
    vinetas(documento, datos.get("no_revisado") or ["(no se declaró)"])
    documento.save(str(salida))


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    datos = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    invalidos = [h.get("id") for h in datos.get("hallazgos", []) if h.get("severidad") not in ORDEN_SEVERIDAD]
    if invalidos:
        print(f"ERROR: severidad no válida en {invalidos}; use {ORDEN_SEVERIDAD}", file=sys.stderr)
        return 1
    construir(datos, Path(sys.argv[2]))
    print(f"Documento de hallazgos: {sys.argv[2]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

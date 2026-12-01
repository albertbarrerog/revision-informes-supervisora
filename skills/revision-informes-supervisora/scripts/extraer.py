"""Inventario y texto de un expediente de informe (carpeta con Word, Excel, PDF, imágenes y ZIP).

Uso:
    python extraer.py CARPETA_DEL_INFORME SALIDA_DIR

Escribe en SALIDA_DIR:
- inventario.md: una fila por archivo con tipo real, páginas, tamaño, SHA-256 corto, si el PDF tiene texto,
  cuántos resaltados amarillos tiene, autor y último editor (metadatos) y alertas.
- texto/<archivo>.txt: el texto completo de cada documento. En Word incluye encabezados, pies, cuadros de texto
  y tablas (fila por fila, celdas separadas por " | "). En Excel, celda por celda con su coordenada.
  En PDF, página por página. Los textos resaltados en amarillo van marcados como [[AMARILLO: ...]].
No modifica nada de la carpeta de origen.
"""
from __future__ import annotations

import hashlib
import re
import sys
import zipfile
from pathlib import Path

NS_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
FALLBACK = "{http://schemas.openxmlformats.org/markup-compatibility/2006}Fallback"


def en_fallback(nodo) -> bool:
    """Word guarda cada cuadro de texto dos veces (versión moderna y de respaldo); se lee solo una."""
    return any(a.tag == FALLBACK for a in nodo.iterancestors())
EXT_OFFICE = {".docx", ".xlsx", ".pptx"}
EXT_IMAGEN = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".heic", ".webp"}


def tipo_real(ruta: Path) -> str:
    cabecera = ruta.read_bytes()[:8]
    if cabecera.startswith(b"%PDF"):
        return "pdf"
    if cabecera.startswith(b"PK"):
        return "zip/office"
    if cabecera.startswith(b"\xff\xd8"):
        return "jpeg"
    if cabecera.startswith(b"\x89PNG"):
        return "png"
    if cabecera.startswith(b"\xd0\xcf\x11\xe0"):
        return "office-antiguo"
    return "texto u otro"


def sha_corto(ruta: Path) -> str:
    return hashlib.sha256(ruta.read_bytes()).hexdigest()[:12]


def metadatos_office(z: zipfile.ZipFile) -> str:
    if "docProps/core.xml" not in z.namelist():
        return ""
    xml = z.read("docProps/core.xml").decode("utf-8", "ignore")
    autor = re.search(r"<dc:creator>(.*?)</dc:creator>", xml)
    editor = re.search(r"<cp:lastModifiedBy>(.*?)</cp:lastModifiedBy>", xml)
    creado = re.search(r"<dcterms:created[^>]*>(.*?)</dcterms:created>", xml)
    modificado = re.search(r"<dcterms:modified[^>]*>(.*?)</dcterms:modified>", xml)
    return (f"autor: {autor.group(1) if autor else '-'} · último editor: {editor.group(1) if editor else '-'}"
            f" · creado: {creado.group(1)[:10] if creado else '-'} · modificado: {modificado.group(1)[:10] if modificado else '-'}")


def imagenes_office(z: zipfile.ZipFile, prefijo: str) -> tuple[list[str], list[str]]:
    """Devuelve (sha corto de cada imagen, imágenes que ninguna parte del documento muestra = ocultas/huérfanas)."""
    medios = [n for n in z.namelist() if n.startswith(prefijo + "media/")]
    if not medios:
        return [], []
    usados: set[str] = set()
    for rels in (n for n in z.namelist() if n.endswith(".rels")):
        contenido = z.read(rels).decode("utf-8", "ignore")
        parte = rels.replace("_rels/", "").removesuffix(".rels")
        if parte in z.namelist():
            xml_parte = z.read(parte).decode("utf-8", "ignore")
            for rid, destino in re.findall(r'Id="([^"]+)"[^>]*Target="([^"]+)"', contenido):
                if "media/" in destino and f'"{rid}"' in xml_parte:
                    usados.add(destino.split("media/")[-1])
    huerfanas = [m for m in medios if m.split("media/")[-1] not in usados]
    return [hashlib.sha256(z.read(m)).hexdigest()[:12] for m in medios], huerfanas


def texto_parrafo_docx(p) -> tuple[str, int]:
    """Texto de un w:p con los resaltados amarillos marcados. Devuelve (texto, n.º de tramos amarillos)."""
    partes, amarillos, en_amarillo, buffer = [], 0, False, []
    for r in p.iter(f"{NS_W}r"):
        if en_fallback(r) or next(r.iterancestors(f"{NS_W}p")) is not p:
            continue  # los runs de un cuadro de texto se leen con su propio párrafo
        texto = "".join(t.text or "" for t in r.iter(f"{NS_W}t"))
        if r.find(f"{NS_W}tab") is not None:
            texto = "\t" + texto
        resaltado = r.find(f"{NS_W}rPr/{NS_W}highlight")
        sombreado = r.find(f"{NS_W}rPr/{NS_W}shd")
        es_amarillo = (resaltado is not None and resaltado.get(f"{NS_W}val") == "yellow") or (
            sombreado is not None and (sombreado.get(f"{NS_W}fill") or "").upper() in {"FFFF00", "FFFF99"})
        if es_amarillo:
            buffer.append(texto)
            en_amarillo = True
            continue
        if en_amarillo:
            partes.append(f"[[AMARILLO: {''.join(buffer)}]]")
            amarillos += 1
            buffer, en_amarillo = [], False
        partes.append(texto)
    if en_amarillo:
        partes.append(f"[[AMARILLO: {''.join(buffer)}]]")
        amarillos += 1
    return "".join(partes), amarillos


def extraer_docx(ruta: Path) -> tuple[str, int, str]:
    from lxml import etree

    lineas, total_amarillos = [], 0
    with zipfile.ZipFile(ruta) as z:
        meta = metadatos_office(z)
        partes = [n for n in z.namelist() if re.match(r"word/(document|header\d*|footer\d*)\.xml$", n)]
        partes.sort(key=lambda n: (0 if "document" in n else 1, n))
        for nombre in partes:
            raiz = etree.fromstring(z.read(nombre))
            lineas.append(f"\n===== {nombre} =====")
            for fila_o_p in raiz.iter(f"{NS_W}tr", f"{NS_W}p"):
                if en_fallback(fila_o_p):
                    continue
                if fila_o_p.tag == f"{NS_W}tr":
                    celdas = []
                    for tc in fila_o_p.findall(f"{NS_W}tc"):
                        textos = [texto_parrafo_docx(p) for p in tc.iter(f"{NS_W}p")]
                        total_amarillos += sum(a for _, a in textos)
                        celdas.append(" ".join(t for t, _ in textos).strip())
                    lineas.append("FILA: " + " | ".join(celdas))
                elif not any(a.tag == f"{NS_W}tc" for a in fila_o_p.iterancestors()):
                    texto, amarillos = texto_parrafo_docx(fila_o_p)
                    total_amarillos += amarillos
                    if texto.strip():
                        lineas.append(texto)
        hashes, huerfanas = imagenes_office(z, "word/")
        lineas.append(f"(imágenes en el documento: {len(hashes)} · sha: {', '.join(hashes)})")
        if huerfanas:
            meta += f" · IMÁGENES OCULTAS (no se ven en la página): {', '.join(huerfanas)}"
    return "\n".join(lineas), total_amarillos, meta


def extraer_xlsx(ruta: Path) -> tuple[str, int, str]:
    import openpyxl

    with zipfile.ZipFile(ruta) as z:
        meta = metadatos_office(z)
    libro = openpyxl.load_workbook(ruta, data_only=False)
    libro_valores = openpyxl.load_workbook(ruta, data_only=True)
    lineas, amarillos = [], 0
    for hoja in libro.worksheets:
        valores = libro_valores[hoja.title]
        lineas.append(f"\n===== hoja {hoja.title} ({hoja.dimensions}) =====")
        for fila in hoja.iter_rows():
            for celda in fila:
                if celda.value is None:
                    continue
                color = (celda.fill.fgColor.rgb or "") if celda.fill and celda.fill.fill_type else ""
                # En Excel el amarillo suele ser la casilla de captura del formato oficial (p. ej. el 07:
                # "Escriba los valores necesarios en las casillas de color amarillo"): se marca, no se cuenta.
                marca = " [[CASILLA AMARILLA DEL FORMATO]]" if isinstance(color, str) and color.upper().endswith(
                    "FFFF00") else ""
                calculado = valores[celda.coordinate].value
                extra = f"  → {calculado}" if isinstance(celda.value, str) and celda.value.startswith("=") else ""
                lineas.append(f"{celda.coordinate}: {celda.value}{extra}{marca}")
    return "\n".join(lineas), amarillos, meta


def extraer_pdf(ruta: Path) -> tuple[str, int, bool]:
    import fitz

    documento = fitz.open(ruta)
    lineas, con_texto = [], 0
    for i, pagina in enumerate(documento, start=1):
        texto = pagina.get_text()
        con_texto += len(texto.strip()) > 40
        lineas.append(f"\n===== página {i} =====\n{texto}")
    escaneado = con_texto < documento.page_count
    return "\n".join(lineas), documento.page_count, escaneado


def procesar(ruta: Path, origen: Path, carpeta_texto: Path) -> dict:
    if len(str(ruta.resolve())) > 240:
        raise OSError(f"ruta de {len(str(ruta.resolve()))} caracteres: Windows no la abre bien. Use una carpeta raíz "
                      "más corta (p. ej. C:/Supervision) o nombres de carpeta más cortos")
    real = tipo_real(ruta)
    ext = ruta.suffix.lower()
    nombre_relativo = str(ruta.relative_to(origen))
    fila = {"archivo": nombre_relativo, "tipo": real, "paginas": "", "kb": round(ruta.stat().st_size / 1024),
            "sha": sha_corto(ruta), "amarillos": "", "meta": "", "alertas": []}
    texto = ""
    if ext in EXT_OFFICE and real != "zip/office":
        fila["alertas"].append(f"la extensión dice {ext} pero el archivo es {real} (no es un Office real)")
    elif ext == ".docx":
        texto, fila["amarillos"], fila["meta"] = extraer_docx(ruta)
    elif ext == ".xlsx":
        texto, fila["amarillos"], fila["meta"] = extraer_xlsx(ruta)
    elif ext == ".pdf":
        texto, fila["paginas"], escaneado = extraer_pdf(ruta)
        if escaneado:
            fila["alertas"].append("páginas sin texto (escaneo o imagen): hay que mirarlas con renderizar.py")
    elif ext == ".zip":
        with zipfile.ZipFile(ruta) as z:
            texto = "\n".join(f"{i.filename}  ({round(i.file_size / 1024)} KB)" for i in z.infolist())
            fila["paginas"] = f"{len(z.infolist())} archivos"
    elif ext in EXT_IMAGEN:
        fila["alertas"].append("imagen: revisar a ojo (fecha visible, de qué es, si es del período)")
    elif ext in {".doc", ".xls"}:
        fila["alertas"].append("formato antiguo: abrirlo en Office y guardarlo como .docx/.xlsx para leerlo")
    if "IMÁGENES OCULTAS" in fila["meta"]:
        fila["alertas"].append("trae imágenes ocultas: extraerlas y mirarlas (pueden ser firmas o rastros de otro documento)")
    if fila["amarillos"]:
        fila["alertas"].append(f"{fila['amarillos']} tramos en amarillo (pendientes sin resolver)")
    if texto:
        destino = carpeta_texto / (nombre_relativo.replace("\\", " __ ").replace("/", " __ ") + ".txt")
        destino.write_text(texto, encoding="utf-8")
    return fila


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    origen, salida = Path(sys.argv[1]), Path(sys.argv[2])
    carpeta_texto = salida / "texto"
    carpeta_texto.mkdir(parents=True, exist_ok=True)
    archivos = sorted(p for p in origen.rglob("*") if p.is_file() and not p.name.startswith("~$"))
    filas = []
    for ruta in archivos:
        try:
            filas.append(procesar(ruta, origen, carpeta_texto))
        except Exception as error:  # un archivo dañado no debe frenar el inventario
            filas.append({"archivo": str(ruta.relative_to(origen)), "tipo": "ERROR", "paginas": "", "kb": "",
                          "sha": "", "amarillos": "", "meta": "", "alertas": [f"no se pudo leer: {error}"]})
    lineas = [f"# Inventario de {origen}", "",
              "| Archivo | Tipo real | Págs. | KB | SHA-256 | Metadatos | Alertas |", "|---|---|---|---|---|---|---|"]
    for f in filas:
        lineas.append(f"| {f['archivo']} | {f['tipo']} | {f['paginas']} | {f['kb']} | {f['sha']} | {f['meta']} | "
                      f"{'; '.join(f['alertas'])} |")
    duplicados: dict[str, list[str]] = {}
    for f in filas:
        if f["sha"]:
            duplicados.setdefault(f["sha"], []).append(f["archivo"])
    repetidos = [v for v in duplicados.values() if len(v) > 1]
    if repetidos:
        lineas += ["", "## Archivos idénticos (mismo SHA-256)"] + [f"- {', '.join(v)}" for v in repetidos]
    (salida / "inventario.md").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(f"{len(filas)} archivos → {salida / 'inventario.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
